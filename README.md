# MiniMax H3 ComfyUI Workflow (16GB Mac Mini)

Free workflow for testing **MiniMax H3** on a **16GB Mac Mini M4** with ComfyUI.

**Channel:** [AI WITH JS DEV](https://www.youtube.com/@AIWithJsDev)  
**GitHub:** https://github.com/devraj88/AIWITHJS.git

---

## What this workflow is

This is the Pika H3 Flex / MiniMax H3 workflow I tested on a base 16GB Mac Mini M4.

It includes:
- GGUF model support (Turbo Q4)
- FP32 Video VAE (recommended on Mac)
- Audio VAE
- H3 Clip Loader setup
- Resolution and duration controls

---

## Important Notes (Honest Results)

On **16GB Mac Mini M4**:

- Generations can take **several hours**
- You may get **black video** or audio errors (`avcodec_send_frame` / NaN audio)
- Quality is lower than LTX 2.5 on the same hardware
- Best results need very low resolution and short duration

This workflow is shared so others can test and report results.

---

## Requirements

- ComfyUI (tested on 0.47.x)
- Custom nodes:
  - H3 Multishot / H3 Clip Loader
  - ComfyUI-GGUF (for GGUF models)
- Models (place in the correct folders):

---

## H3 Multishot Installation

You need the **H3 Multishot** custom nodes for the H3 Clip Loader to work.

### Option 1: Manual install (recommended)

1. Open terminal and go to your ComfyUI folder:
   ```bash
   cd /path/to/ComfyUI/custom_nodes
   ```

2. Clone the repo:
   ```bash
   git clone https://github.com/jlucasmcrell/ComfyUI-H3-Multishot.git
   ```

3. Restart ComfyUI.

### Option 2: ComfyUI Manager

1. Open ComfyUI Manager
2. Search for **H3 Multishot**
3. Install and restart

After installation you should see nodes like:
- `H3ClipLoaderAny`
- Other H3-related loaders

---

### Models

| Type | File | Folder |
|------|------|--------|
| Diffusion | `minimax_h3_fl2va_turbo_Q4_K_M.gguf` | `models/diffusion_models/` |
| Text Encoder | `qwen3vl-32B-MiniMax-H3-Q2_K.gguf` (or compatible) | `models/text_encoders/` |
| Video VAE | `minimax_h3_video_vae_fp32.safetensors` | `models/vae/` |
| Audio VAE | `minimax_h3_audio_vae_fp32.safetensors` | `models/vae/` |
| LoRA | `pika_h3_flex_fl2va_comfy_bf16.safetensors` | `models/loras/` |

---

## Recommended Settings for 16GB Mac

- Resolution: **512×288** or lower (or ~0.2–0.25 megapixels)
- Duration: **1–3 seconds** for testing
- Video VAE: **FP32**
- Steps: Turbo settings (4–6 steps)
- Disconnect audio if you hit save errors

---

## How to Use

1. Install required custom nodes
2. Download the models above
3. Load the workflow JSON
4. Adjust resolution and duration
5. Run and check the output folder

---

## Known Issues on Mac / MPS

- Black video output (especially T2V)
- Audio encoding crash (`avcodec_send_frame() returned 22`)
- Very slow generation
- Memory pressure on 16GB

Workaround: disconnect audio before saving, or use VHS Video Combine.

---

## Support & Updates

**Workflow & Source:** https://github.com/devraj88/AIWITHJS.git

If this helped you, consider supporting more local AI experiments:

**Buy Me a Coffee:** https://buymeacoffee.com/aiwithjsdev

- Subscribe: https://www.youtube.com/@AIWithJsDev
- Comment your Mac model + RAM so others can compare results

---

## License

Free to use and share.  
Please credit **AI WITH JS DEV** if you post results or redistribute the workflow.

---

**AI WITH JS DEV**  
Local AI experiments on Apple Silicon
