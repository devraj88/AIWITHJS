import os
import sys
import types
import contextlib
import torch
import comfy.model_management as mm

_orig_cuda_device = torch.cuda.device
class _MPSCompatibleCudaDevice:
    def __init__(self, device):
        self._is_mps = (isinstance(device, torch.device) and device.type == "mps") or (isinstance(device, str) and device.startswith("mps"))
        self._ctx = contextlib.nullcontext() if self._is_mps else _orig_cuda_device(device)
    def __enter__(self):
        return self._ctx.__enter__()
    def __exit__(self, *args):
        return self._ctx.__exit__(*args)

torch.cuda.device = _MPSCompatibleCudaDevice

COMFY_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LIVEVAE_DIR = os.path.join(COMFY_ROOT, "LiveVAE")
if LIVEVAE_DIR not in sys.path:
    sys.path.insert(0, LIVEVAE_DIR)

def _extract_video_latent(samples_tensor):
    if hasattr(samples_tensor, "tensors"):
        for t in samples_tensor.tensors:
            if t.ndim == 5:
                return t
        return samples_tensor.tensors[0]
    if isinstance(samples_tensor, (list, tuple)):
        for t in samples_tensor:
            if hasattr(t, "ndim") and t.ndim == 5:
                return t
        return samples_tensor[0]
    return samples_tensor

def mps_fmha(q, k, v, scale=None, return_lse=False, **kwargs):
    if scale is None:
        scale = q.shape[-1] ** -0.5
    qf = q.float().permute(0, 2, 1, 3)
    kf = k.float().permute(0, 2, 1, 3)
    vf = v.float().permute(0, 2, 1, 3)
    scores = torch.matmul(qf, kf.transpose(-2, -1)) * scale
    lse = torch.logsumexp(scores, dim=-1)
    probs = torch.exp(scores - lse.unsqueeze(-1))
    out = torch.matmul(probs, vf).permute(0, 2, 1, 3).to(q.dtype)
    return (out, lse.permute(0, 2, 1)) if return_lse else out

_WINDOW_IDX_CACHE = {}

def _get_natten_2d_indices(H, W, kh, kw, device):
    key = (H, W, kh, kw, device)
    if key not in _WINDOW_IDX_CACHE:
        half_h, half_w = kh // 2, kw // 2
        ys = torch.arange(H, device=device)
        xs = torch.arange(W, device=device)
        start_y = (ys - half_h).clamp(0, max(0, H - kh))
        start_x = (xs - half_w).clamp(0, max(0, W - kw))
        win_y = start_y[:, None] + torch.arange(kh, device=device)[None, :]
        win_x = start_x[:, None] + torch.arange(kw, device=device)[None, :]
        grid_y = win_y[:, None, :, None].expand(H, W, kh, kw)
        grid_x = win_x[None, :, None, :].expand(H, W, kh, kw)
        _WINDOW_IDX_CACHE[key] = (grid_y * W + grid_x).reshape(H * W, kh * kw)
    return _WINDOW_IDX_CACHE[key]

def mps_cutlass_fna_generic(q, k, v, kernel_size, stride=(1, 1), dilation=(1, 1), is_causal=(False, False), scale=None, return_lse=False, **kwargs):
    B, H, W, Heads, D = q.shape
    kh, kw = kernel_size
    if scale is None:
        scale = D ** -0.5
    N = H * W
    idx = _get_natten_2d_indices(H, W, kh, kw, q.device)
    qf = q.float().reshape(B, N, Heads, D).permute(0, 2, 1, 3)
    kf = k.float().reshape(B, N, Heads, D)
    vf = v.float().reshape(B, N, Heads, D)
    k_win = kf[:, idx].permute(0, 3, 1, 2, 4)
    v_win = vf[:, idx].permute(0, 3, 1, 2, 4)
    scores = torch.matmul(qf.unsqueeze(-2), k_win.transpose(-2, -1)).squeeze(-2) * scale
    lse = torch.logsumexp(scores, dim=-1)
    probs = torch.exp(scores - lse.unsqueeze(-1))
    out = torch.matmul(probs.unsqueeze(-2), v_win).squeeze(-2).permute(0, 2, 1, 3).reshape(B, H, W, Heads, D).to(q.dtype)
    return (out, lse.permute(0, 2, 1).reshape(B, H, W, Heads)) if return_lse else out

def _make_pkg(name):
    m = types.ModuleType(name)
    m.__path__ = []
    sys.modules[name] = m
    return m

_make_pkg("natten")
_make_pkg("natten._libnatten").hopper_na2d_forward = None
_make_pkg("natten.backends")
_make_pkg("natten.backends.configs")
_make_pkg("natten.backends.configs.cutlass_hopper").check_cutlass_hopper_fna_forward_config = None
_make_pkg("natten.backends.fna").cutlass_fna_generic = mps_cutlass_fna_generic
_make_pkg("natten.functional").attention = mps_fmha
tp_mod = _make_pkg("natten.token_permute")
tp_mod.maybe_pad = None
tp_mod.token_permute = None
_make_pkg("natten.utils")
_make_pkg("natten.utils.checks").check_all_args = None

class _DummyTritonConfig:
    def __init__(self, *args, **kwargs):
        pass

triton_mod = _make_pkg("triton")
triton_mod.jit = lambda fn=None, **kw: (fn if fn is not None else (lambda f: f))
triton_mod.autotune = lambda *a, **kw: (lambda f: f)
triton_mod.heuristics = lambda *a, **kw: (lambda f: f)
triton_mod.Config = _DummyTritonConfig
triton_mod.cdiv = lambda x, y: (x + y - 1) // y
triton_mod.next_power_of_2 = lambda n: 1 << (n - 1).bit_length()
tl_mod = _make_pkg("triton.language")
tl_mod.constexpr = int
tc_mod = _make_pkg("triton.compiler")
tc_mod.CompiledKernel = object
_make_pkg("transformer_engine")
_make_pkg("transformer_engine.pytorch")

fused_stub = types.ModuleType("livevae.fused_attention")
fused_stub.fused_local_carrier_attention = None
fused_stub.fused_qk_norm_rope = None
sys.modules["livevae.fused_attention"] = fused_stub

import livevae.causal_window as cw
cw.resolve_backend = lambda backend: "cutlass-fna"
cw.compiled = lambda fn: fn
cw.select = lambda fn, region, regions: fn

from livevae import LiveVAE

class ComfyLiveVAEWrapper:
    def __init__(self, config_path, target_dtype):
        self.config_path = config_path
        self.target_dtype = target_dtype
        old_cwd = os.getcwd()
        try:
            os.chdir(LIVEVAE_DIR)
            self.vae = LiveVAE(config_path, device="cpu", parts=("encoder", "decoder"))
        finally:
            os.chdir(old_cwd)

    def encode(self, pixel_samples):
        device = mm.get_torch_device()
        x = pixel_samples
        if x.ndim == 4:
            x = x.unsqueeze(0)
        x = (x[..., :3].permute(0, 4, 1, 2, 3) * 2.0 - 1.0).to(device=device, dtype=self.target_dtype)

        self.vae.device = device
        self.vae.encoder.to(device=device, dtype=self.target_dtype)
        latents_list = []
        with torch.inference_mode():
            for lat in self.vae.encode_stream([x]):
                latents_list.append(lat.float().cpu())
        self.vae.encoder.to("cpu")
        self.vae.device = torch.device("cpu")
        if torch.backends.mps.is_available():
            torch.mps.empty_cache()
        return torch.cat(latents_list, dim=2)

    def decode(self, samples_in):
        device = mm.get_torch_device()
        mm.unload_all_models()
        mm.soft_empty_cache()

        raw_latents = _extract_video_latent(samples_in)
        self.vae.device = device
        self.vae.decoder.to(device=device, dtype=self.target_dtype)
        latents = raw_latents.to(device=device, dtype=self.target_dtype)

        decoded_chunks = []
        with torch.inference_mode():
            for frames in self.vae.decode_stream(latents.split(1, dim=2)):
                frames = torch.nan_to_num(
                    (frames[0].permute(1, 2, 3, 0).float() + 1.0) * 0.5,
                    nan=0.0, posinf=1.0, neginf=0.0
                ).clamp(0.0, 1.0)
                decoded_chunks.append(frames.cpu())

        self.vae.decoder.to("cpu")
        self.vae.device = torch.device("cpu")
        if torch.backends.mps.is_available():
            torch.mps.empty_cache()
        return torch.cat(decoded_chunks, dim=0)

class LiveVAELoaderMPS:
    def __init__(self):
        self.cached = None
        self.cached_key = None

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "config_name": (["configs/h3.json", "configs/wan2.2.json"], {"default": "configs/h3.json"}),
                "precision": (["bf16", "fp16", "fp32"], {"default": "bf16"}),
            }
        }

    RETURN_TYPES = ("VAE",)
    FUNCTION = "load_vae"
    CATEGORY = "loaders"

    def load_vae(self, config_name, precision):
        dtype_map = {"fp16": torch.float16, "fp32": torch.float32, "bf16": torch.bfloat16}
        config_path = os.path.join(LIVEVAE_DIR, config_name)
        key = (config_path, precision)
        if self.cached is None or self.cached_key != key:
            self.cached = ComfyLiveVAEWrapper(config_path, dtype_map[precision])
            self.cached_key = key
        return (self.cached,)

class LiveVAEDecodeMPS:
    def __init__(self):
        self.vae = None
        self.loaded_config = None

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "samples": ("LATENT",),
                "config_name": (["configs/h3.json", "configs/wan2.2.json"], {"default": "configs/h3.json"}),
                "precision": (["bf16", "fp16", "fp32"], {"default": "bf16"}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "decode"
    CATEGORY = "latent/video"

    def decode(self, samples, config_name, precision):
        device = mm.get_torch_device()
        dtype_map = {"fp16": torch.float16, "fp32": torch.float32, "bf16": torch.bfloat16}
        target_dtype = dtype_map[precision]
        config_path = os.path.join(LIVEVAE_DIR, config_name)

        if self.vae is None or self.loaded_config != config_name:
            old_cwd = os.getcwd()
            try:
                os.chdir(LIVEVAE_DIR)
                self.vae = LiveVAE(config_path, device="cpu", parts=("decoder",))
                self.loaded_config = config_name
            finally:
                os.chdir(old_cwd)

        mm.unload_all_models()
        mm.soft_empty_cache()

        raw_latents = _extract_video_latent(samples["samples"])
        self.vae.device = device
        self.vae.decoder.to(device=device, dtype=target_dtype)
        latents = raw_latents.to(device=device, dtype=target_dtype)

        decoded_chunks = []
        with torch.inference_mode():
            for frames in self.vae.decode_stream(latents.split(1, dim=2)):
                frames = torch.nan_to_num(
                    (frames[0].permute(1, 2, 3, 0).float() + 1.0) * 0.5,
                    nan=0.0, posinf=1.0, neginf=0.0
                ).clamp(0.0, 1.0)
                decoded_chunks.append(frames.cpu())
        self.vae.decoder.to("cpu")
        self.vae.device = torch.device("cpu")
        if torch.backends.mps.is_available():
            torch.mps.empty_cache()
        return (torch.cat(decoded_chunks, dim=0),)


NODE_CLASS_MAPPINGS = {
    "LiveVAELoaderMPS": LiveVAELoaderMPS,
    "LiveVAEDecodeMPS": LiveVAEDecodeMPS,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "LiveVAELoaderMPS": "LiveVAE Loader (Mac MPS)",
    "LiveVAEDecodeMPS": "LiveVAE Decode (Mac MPS)",
}