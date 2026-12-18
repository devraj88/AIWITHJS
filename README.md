# MiniMax H3 on a 16GB Mac Mini M4 — Honest ComfyUI Test

Free workflow and honest results from testing **MiniMax H3** on a base **16GB Mac Mini M4** with ComfyUI 0.47.x.

**Channel:** [AI WITH JS DEV](https://www.youtube.com/@AIWithJsDev)  
**Medium Article:** https://medium.com/@aiwithjsdev/minimax-h3-on-a-16gb-mac-mini-m4-honest-comfyui-0-47-5-38cde6b65cf4?sharedUserId=aiwithjsdev  
**GitHub:** https://github.com/devraj88/AIWITHJS.git

---

## What You Get

This is the exact Pika H3 Flex / MiniMax H3 workflow I tested on 16GB Apple Silicon.

Included:
- GGUF Turbo model support
- FP32 Video VAE (recommended for Mac)
- Audio VAE
- H3 Clip Loader setup
- Resolution and duration controls

---

## Honest Results on 16GB Mac Mini M4

- Generations take **several hours**
- You can get **black video** output
- Audio often crashes (`avcodec_send_frame` / NaN audio)
- Quality is lower than **LTX 2.5** on the same machine
- Best chance of success: very low resolution + short duration

Shared so others can test and compare results.

---

## Requirements

- ComfyUI 0.47.x (tested up to 0.47.5)
- Custom nodes:
  - H3 Multishot (for H3 Clip Loader)
  - ComfyUI-GGUF
- Models listed below

---

## H3 Multishot Installation

### Manual (recommended)

```bash
cd /path/to/ComfyUI/custom_nodes
git clone https://github.com/jlucasmcrell/ComfyUI-H3-Multishot.git
```

Restart ComfyUI.

### Via ComfyUI Manager

Search for **H3 Multishot** → Install → Restart.

After install you should see `H3ClipLoaderAny` and related nodes.

---

## Models

| Type | File | Folder |
|------|------|--------|
| Diffusion | `minimax_h3_fl2va_turbo_Q4_K_M.gguf` | `models/diffusion_models/` |
| Text Encoder | `qwen3vl-32B-MiniMax-H3-Q2_K.gguf` (or compatible) | `models/text_encoders/` |
| Video VAE | `minimax_h3_video_vae_fp32.safetensors` | `models/vae/` |
| Audio VAE | `minimax_h3_audio_vae_fp32.safetensors` | `models/vae/` |
| LoRA | `pika_h3_flex_fl2va_comfy_bf16.safetensors` | `models/loras/` |

---

## Recommended Settings (16GB Mac)

- Resolution: **512×288** or lower (~0.2–0.25 MP)
- Duration: **1–3 seconds** for testing
- Video VAE: **FP32**
- Steps: Turbo (4–6 steps)
- Disconnect audio if save crashes

---

## How to Use

1. Install H3 Multishot + ComfyUI-GGUF
2. Download the models above
3. Load the workflow JSON
4. Lower resolution and duration
5. Run and check the output folder

---

## Known Issues on Mac / MPS

- Black video (especially Text-to-Video)
- Audio encoding crash (`avcodec_send_frame() returned 22`)
- Very slow generation
- High memory pressure on 16GB

**Workaround:** Disconnect the audio stream before saving, or use VHS Video Combine.

---

## Links

- **Medium (full write-up):** https://medium.com/@aiwithjsdev/minimax-h3-on-a-16gb-mac-mini-m4-honest-comfyui-0-47-5-38cde6b65cf4?sharedUserId=aiwithjsdev
- **YouTube Video:** https://youtu.be/iNLtNcbBmDc
- **GitHub:** https://github.com/devraj88/AIWITHJS.git
- **Buy Me a Coffee:** https://buymeacoffee.com/aiwithjsdev

---

## Support

If this helped, support more local AI tests on Apple Silicon:

- Subscribe: https://www.youtube.com/@AIWithJsDev
- Comment your Mac model + RAM

---

## License

Free to use and share.  
Please credit **AI WITH JS DEV** if you post results or redistribute the workflow.

---

**AI WITH JS DEV**  
Local AI experiments on Apple # MiniMax H3 on 16GB Mac Mini M4 — ComfyUI Black Screen Fix (`fit16`)
**Solved & Documented by [AI WITH JS DEV](https://youtube.com) (`devraj88`)**

# MiniMax H3 on 16GB Mac Mini M4 — ComfyUI Black Screen Fix (`fit16`)
**Solved & Documented by [AI WITH JS DEV](https://youtube.com) (`devraj88`)**

* **Live Screen Proof & Generation Times (Up to 768x448):** First on YouTube: MiniMax H3 on 16GB Mac Mini M4 (ComfyUI Black Screen Fix) https://youtu.be/udDZVRqPgog
* **Status:** Solved (No black screens, no `avcodec_send_frame()` VAE crashes on 16GB unified memory). Full `fit16` JSON workflow & launch flags uploading soon.
* UPDATE (December 2026 — SOLVED): AI WITH JS DEV (devraj88) has published the first live proof on YouTube running MiniMax H3 100% locally on a base 16GB Mac Mini M4 in ComfyUI—eliminating black screens and avcodec_send_frame() VAE crashes up to 768x448 resolution using the fit16 workflow. Watch the live screen proof and generation times: https://youtu.be/udDZVRqPgog

