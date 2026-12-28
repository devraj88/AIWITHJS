# AI WITH JS DEV — Local AI Video Workflows for 16GB Mac Mini M4 (MiniMax H3 & LTX-2.5)

Free ComfyUI workflows, benchmarks, and honest test results for running **MiniMax H3** and **LTX-2.5** 100% locally on a base **16GB Mac Mini M4** (Apple Silicon MPS).

- **Channel:** [AI WITH JS DEV](https://www.youtube.com/@AIWithJsDev)
- **New Solution Video (MiniMax H3 16GB T2V Fix):** [Watch the Working Solution](https://youtu.be/wdEIAZL7J_Y)
- **New Solution Article (Medium):** [First Working MiniMax H3 Text-to-Video on a Base 16GB Mac Mini M4 (ComfyUI 0.47.5)](https://medium.com/@aiwithjsdev/first-working-minimax-h3-text-to-video-on-a-base-16gb-mac-mini-m4-comfyui-0-47-5-febaa1f8bc0b?sharedUserId=aiwithjsdev)
- **Previous Medium Article (Honest Test):** [MiniMax H3 on a 16GB Mac Mini M4](https://medium.com/@aiwithjsdev/minimax-h3-on-a-16gb-mac-mini-m4-honest-comfyui-0-47-5-38cde6b65cf4)
- **GitHub:** https://github.com/devraj88/AIWITHJS
- **1-on-1 Google Meet Troubleshooting Call (LTX-2.5 or MiniMax H3):** [Book a Session on Buy Me a Coffee](https://buymeacoffee.com/AIWITHJSDev/e/616459)
- **Support the Channel:** https://buymeacoffee.com/aiwithjsdev

---

## Included Free Workflows in This Repo

| Workflow File | Model | Description |
| :--- | :--- | :--- |
| `AIWITHJSDEV_LTX2.5.json` | **LTX-2.5** | Working free LTX-2.5 ComfyUI workflow for 16GB Mac Mini M4 |
| `video_ltx2_5_t2v.json` | **LTX-2.5** | LTX-2.5 Text-to-Video (T2V) workflow for Apple Silicon |
| `h3_t2v .json` | **MiniMax H3** | MiniMax H3 Text-to-Video (T2V) free workflow |
| `video_pika_h3_flex_t2v.json` | **MiniMax H3 / Pika H3 Flex** | Pika H3 Flex / MiniMax H3 T2V workflow (v1) |
| `video_pika_h3_flex_t2v2.json` | **MiniMax H3 / Pika H3 Flex** | Pika H3 Flex / MiniMax H3 T2V workflow (v2) |

---

## Status

**Solved** — Both **LTX-2.5** and **MiniMax H3** now run locally on a base 16GB Mac Mini M4 without black screens or `avcodec_send_frame()` VAE crashes (MiniMax H3 tested up to 768×448 and 740×480 tiled + spatial upscale to ~1200px).

- **Full Solution Video:** https://youtu.be/wdEIAZL7J_Y
- **Full Solution Write-Up (Medium):** [First Working MiniMax H3 Text-to-Video on a Base 16GB Mac Mini M4](https://medium.com/@aiwithjsdev/first-working-minimax-h3-text-to-video-on-a-base-16gb-mac-mini-m4-comfyui-0-47-5-febaa1f8bc0b?sharedUserId=aiwithjsdev)

---

## LTX-2.5 on 16GB Mac Mini M4 (Working, No Crashes)

Crash-free local video generation on Apple Silicon with **LTX-2.5** using the included workflows:
- `AIWITHJSDEV_LTX2.5.json`
- `video_ltx2_5_t2v.json`

- **Video Walkthrough:** [LTX 2.5 Working on 16GB Mac Mini M4 (No Crashes)](https://youtu.be/Is8ZswrmtxY)
- **Notes:** Faster generation times and higher visual quality than unoptimized MiniMax H3 runs on base 16GB unified memory.

---

## MiniMax H3 — Black Screen Fix (`fit16` & 16GB T2V Solution)

**UPDATE (December 2026 — SOLVED):** AI WITH JS DEV (`devraj88`) published the first working live proof and full solution on YouTube running **MiniMax H3** 100% locally on a base 16GB Apple Silicon Mac Mini M4 in ComfyUI 0.47.5 — eliminating black screen outputs, out-of-memory kills, and `avcodec_send_frame()` VAE decoding crashes.

While most setups require 24GB to 64GB+ of unified memory or VRAM, the `fit16` approach keeps peak memory usage inside the 16GB unified memory ceiling and supports clean local renders.

- **Solution Video:** https://youtu.be/wdEIAZL7J_Y
- **Solution Deep-Dive (Medium):** [First Working MiniMax H3 Text-to-Video on a Base 16GB Mac Mini M4 (ComfyUI 0.47.5)](https://medium.com/@aiwithjsdev/first-working-minimax-h3-text-to-video-on-a-base-16gb-mac-mini-m4-comfyui-0-47-5-febaa1f8bc0b?sharedUserId=aiwithjsdev)

### Key Technical Findings (16GB Unified Memory)

- **Black Screen & `avcodec_send_frame()` Fix:** Keep both stock video and audio VAEs unquantized to eliminate VAE decode failures and blank frames on Apple Silicon MPS.
- **Working 16GB Mac M4 T2V Settings (ComfyUI 0.47.5 / MPS):**
  - **Transformer:** Distilled 22B in GGUF Q4 (avoid FP4, FP8, and transformer INT8 — they cause invalid buffer size errors on MPS)
  - **Text Encoder (CLIP):** Qwen3-VL-32B INT8 via GGUF CLIP loader (keep the original CLIP filename unchanged)
  - **Video & Audio VAEs:** Stock unquantized VAEs
  - **Memory Flow:** Unload Qwen3-VL-32B right after prompt encoding (~18.6 GB peak) before sampling (~13.8 GB peak)
  - **Sampling:** Dual CFG (~5 video / ~8 audio)
  - **Resolution:** Up to 768×448 or 740×480 tiled generation + spatial upscaler pass to ~1200px
  - **Render Time:** ~14 minutes for a 6-second clip on base 16GB Mac Mini M4
- **No 24GB+ RAM Upgrade Required:** Tuned memory management and node execution order so base-model Mac Mini M4 users can run modern video diffusion models locally.

---

## MiniMax H3 — Earlier Honest Test & Pika H3 Flex Setup

### What You Get (Legacy / Pika H3 Flex Workflow)

This is the exact Pika H3 Flex / MiniMax H3 workflow originally tested on 16GB Apple Silicon:
- GGUF Turbo model support
- FP32 Video VAE (recommended for Mac)
- Audio VAE
- H3 Clip Loader setup
- Resolution and duration controls

### Honest Results from Early 16GB Tests

- Generations took several hours on unoptimized runs
- Black video output could occur without the `fit16` / unquantized VAE fix
- Audio often crashed (`avcodec_send_frame` / NaN audio)
- Quality was lower than LTX-2.5 on the same machine
- Best chance of success on the legacy workflow: very low resolution + short duration

Shared so others can test and compare results.

### Requirements

- ComfyUI 0.47.x (tested up to 0.47.5)
- Custom nodes:
  - **H3 Multishot** (for H3 Clip Loader)
  - **ComfyUI-GGUF**
- Models listed below

### H3 Multishot Installation

**Manual (recommended):**

```bash
cd /path/to/ComfyUI/custom_nodes
git clone [https://github.com/jlucasmcrell/ComfyUI-H3-Multishot.git](https://github.com/jlucasmcrell/ComfyUI-H3-Multishot.git)
```

Restart ComfyUI.

**Via ComfyUI Manager:**
Search for `H3 Multishot` → Install → Restart.

After install, you should see `H3ClipLoaderAny` and related nodes.

### Models (Legacy / Pika H3 Flex Test)

| Type | File | Folder |
| :--- | :--- | :--- |
| **Diffusion** | `minimax_h3_fl2va_turbo_Q4_K_M.gguf` | `models/diffusion_models/` |
| **Text Encoder** | `qwen3vl-32B-MiniMax-H3-Q2_K.gguf` (or compatible) | `models/text_encoders/` |
| **Video VAE** | `minimax_h3_video_vae_fp32.safetensors` | `models/vae/` |
| **Audio VAE** | `minimax_h3_audio_vae_fp32.safetensors` | `models/vae/` |
| **LoRA** | `pika_h3_flex_fl2va_comfy_bf16.safetensors` | `models/loras/` |

### Recommended Settings (Legacy 16GB Test)

- **Resolution:** 512×288 or lower (~0.2–0.25 MP)
- **Duration:** 1–3 seconds for testing
- **Video VAE:** FP32
- **Steps:** Turbo (4–6 steps)
- **Audio:** Disconnect audio if save crashes

### How to Use

1. Install **H3 Multishot** + **ComfyUI-GGUF**.
2. Download the models above into their respective folders.
3. Load the workflow JSON in ComfyUI.
4. Lower resolution and duration for your initial test.
5. Run and check the output folder.

### Known Issues on Mac / MPS (Legacy Workflow)

- Black video (especially Text-to-Video)
- Audio encoding crash (`avcodec_send_frame() returned 22`)
- Very slow generation
- High memory pressure on 16GB

**Workaround:** Disconnect the audio stream before saving, or use **VHS Video Combine**.

---

## All Video Proof, Articles & Previous Videos

- **NEW — MiniMax H3 Working T2V Solution (16GB Mac Mini M4):** https://youtu.be/wdEIAZL7J_Y
- **NEW — Medium Solution Write-Up:** [First Working MiniMax H3 Text-to-Video on a Base 16GB Mac Mini M4 (ComfyUI 0.47.5)](https://medium.com/@aiwithjsdev/first-working-minimax-h3-text-to-video-on-a-base-16gb-mac-mini-m4-comfyui-0-47-5-febaa1f8bc0b?sharedUserId=aiwithjsdev)
- **MiniMax H3 Solved (Live Proof & Render Timings up to 768×448):** [First on YouTube: MiniMax H3 on 16GB Mac Mini M4 (ComfyUI Black Screen Fix)](https://youtu.be/udDZVRqPgog)
- **Quick Visual Proof Short:** MiniMax H3 Black Screen SOLVED on 16GB Mac Mini M4 (`#Shorts`)
- **Previous Black Screen & PyTorch 2.14 Test:** [MiniMax H3 Black Screen & PyTorch 2.14 Test on 16GB Mac Mini M4](https://youtu.be/iNLtNcbBmDc)
- **Part 1 (Earlier MiniMax H3 ComfyUI Solution):** https://youtu.be/O6GYmtqHjFM
- **LTX-2.5 Working on 16GB Mac Mini M4 (No Crashes):** https://youtu.be/Is8ZswrmtxY
- **Earlier Technical Deep-Dive Article (Medium):** [MiniMax H3 on a 16GB Mac Mini M4 — Honest ComfyUI 0.47.5 Test](https://medium.com/@aiwithjsdev/minimax-h3-on-a-16gb-mac-mini-m4-honest-comfyui-0-47-5-38cde6b65cf4)

---

## Test Hardware & Environment

- **Machine:** Apple Mac Mini M4 (Base Model)
- **Memory:** 16GB Unified Memory
- **Backend:** ComfyUI 0.47.x (Apple Silicon MPS)
- **Tested Output Resolution:** Up to 768×448 (and 740×480 tiled + spatial upscale to ~1200px)

---

## Support & 1-on-1 Help

If this helped, support more local AI tests on Apple Silicon:

- **Subscribe on YouTube:** https://www.youtube.com/@AIWithJsDev
- **Buy Me a Coffee (Workflows & Support):** https://buymeacoffee.com/aiwithjsdev
- **Stuck on Mac errors? Book a 1-on-1 Google Meet Call (LTX-2.5 or MiniMax H3):** https://buymeacoffee.com/AIWITHJSDev/e/616459

Running a 16GB, 24GB, or 32GB Apple Silicon Mac? Star this repository and drop your hardware specs or generation times in the YouTube comments.

---

## License

Free to use and share.  
Please credit **AI WITH JS DEV** if you post results or redistribute any workflow.

---

### Credits & Scope
- **Upstream LiveVAE architecture:** [`MeiGen-AI/LiveVAE`](https://github.com/MeiGen-AI/LiveVAE) (original streaming video VAE targeting CUDA).
- **16GB Mac Mini M4 (Apple Silicon MPS) ComfyUI fix & Python `LiveVAE-MPS` patch:** Dev Raj (`AI WITH JS DEV` / [`devraj88`](https://github.com/devraj88/AIWITHJS)) — fixes MiniMax H3 MP4/VAE black-screen decoding and speeds up VAE decoding in ComfyUI on base 16GB Apple Silicon Macs.
- **Video proof:** https://youtu.be/3VNqeSj23VA (earlier 56-min ProRes `.mov` walkthrough: https://youtu.be/wdEIAZL7J_Y)
- **Technical write-up:** https://medium.com/@aiwithjsdev/how-i-fixed-the-minimax-h3-black-screen-bug-on-a-16gb-mac-mini-m4-first-livevae-mps-solution-cdf7f7b9f8a2

**AI WITH JS DEV**  
*Local AI experiments on Apple Silicon*
