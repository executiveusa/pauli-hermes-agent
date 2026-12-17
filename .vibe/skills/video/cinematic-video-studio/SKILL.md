---
name: cinematic-video-studio
description: Full open-source Pixar-grade film, 3D/2D animation, image-to-video, and broadcast finishing suite for any local machine or cloud VM. Includes Blender headless (3D + Grease Pencil 2D + OpenUSD), Manim (2D motion), MLT melt + OpenTimelineIO (.otio/.fcpxml/.edl), FFmpeg 10-bit ProRes/H.264, EBU R128 broadcast audio (-16 LUFS), faster-whisper + pysubs2 bilingual subtitles, a pluggable GPU Image-to-Video bridge (ComfyUI / Fal / Replicate), and an automated Walk Test.
---

# Cinematic Video Studio (Pixar-Grade Open-Source Suite)

A portable, ICM-structured, CLI-native studio that **any agent** can drop into on a local computer or cloud VM, bootstrap in one command, and verify with the automated **Walk Test**.

## Quick Start (Walk Test in 2 Commands)

```bash
# 1. Bootstrap the full open-source studio (Linux apt-get or macOS brew + Python pip)
bash skills/video/cinematic-video-studio/scripts/install-studio.sh

# 2. Run the Walk Test (verifies every pillar + renders a 1s test clip & .otio timeline)
bash skills/video/cinematic-video-studio/scripts/walk-test.sh
```

## Directory Map (ICM Walkable)

| Path | Role |
| --- | --- |
| `SKILL.md` | Master routing map, tool matrix, and verified finishing recipes |
| `scripts/install-studio.sh` | Cross-platform one-command installer (Ubuntu/Debian + macOS + Python) |
| `scripts/walk-test.sh` | Automated agent Walk Test (checks binaries, Python DSP/NLE, 1s render, `.otio` export) |
| `scripts/gpu-i2v-bridge.py` | Pluggable GPU Image-to-Video bridge (ComfyUI / Wan / LTX-Video / Fal.ai / Replicate) |
| `recipes/vox-explainer/` | Hosted one-prompt Vox-style explainer pipeline (upstream MIT skill, see its PROVENANCE.md; spends hosted API credits, get the owner's word before running) |

---

## Full Open-Source Studio Matrix

| Pillar | Tools | Purpose |
| --- | --- | --- |
| **3D Animation & 2D Grease Pencil** | `blender` (headless + `bpy` + OpenUSD) | 3D character rigs, Cycles/EEVEE lighting, 2D hand-drawn cartoons in 3D space, Pixar OpenUSD |
| **2D Cartoons & Motion Graphics** | `manim`, `playwright` (60fps HTML/SVG), `PIL`, `convert` | Programmatic 2D cartoons, kinetic typography, BAYON black-screen serif title cards (`?render=1`) |
| **Image-to-Video (GPU Bridge)** | `scripts/gpu-i2v-bridge.py` → ComfyUI (`Wan 2.1/2.2`, `LTX-Video`), Fal.ai, or Replicate | Animate stills into video with character consistency, then pull clips straight into the local NLE |
| **Multi-Track NLE & Interchange** | `melt` (MLT Framework), `opentimelineio` (ASWF/Pixar), `frei0r-plugins` | Multi-track XML timelines, J/L-cuts, DaVinci Resolve / Premiere / FCP `.otio`/`.fcpxml`/`.edl` export |
| **Editing, Clean-Plates & Mastering** | `ffmpeg`, `ffprobe`, `scenedetect`, `cv2` (OpenCV) | Frame-accurate cuts, non-AI locked-tripod clean-plates, 3D `.cube` LUTs, 10-bit ProRes 422 HQ & web H.264 (`+faststart`) |
| **Broadcast Audio Finishing** | `noisereduce`, `pedalboard` (Spotify C++ DSP), `sox`, `soundfile`, `pyloudnorm` | Spectral dialogue cleanup, HPF/compressor/limiter, verified `-16 LUFS` / `-2 dBTP` EBU R128 mastering |
| **Bilingual Subtitles & Speech** | `faster-whisper`, `pysubs2` | Millisecond word timestamps, EN/ES `.srt`/`.vtt`/`.ass` generation & time-shifting |

---

## Mandatory Studio Rules (Zero-Slop Finishing)

1. **Always run Visual QA before delivery:** Pull a 1–2 fps timestamped contact sheet of every cut, title card, B-roll insert, and clean-plate, and inspect the pixels before shipping.
2. **Preserve mastered audio:** When patching video-only B-roll or clean-plates, stream-copy audio (`-c:a copy`) for zero sync drift, and verify `-16 LUFS` / `≤ -2 dBTP` via FFmpeg `loudnorm`.
3. **Prefer real pixels over generative AI for cleanup:** On locked-tripod shots, use feathered clean-plates sampled from adjacent real fabric/wall rather than generative inpainting.
4. **Never commit API keys:** `gpu-i2v-bridge.py` reads `COMFYUI_URL`, `FAL_KEY`, or `REPLICATE_API_TOKEN` strictly from environment variables.

---

## Agentic Multi-Shot Animation & Storyboarding (`HKUDS/ViMax`)

- **Repository:** `https://github.com/HKUDS/ViMax` (MIT, Python 3.12 / `uv`)
- **Best used for:** Animated cartoons, stylized explainers, and multi-shot Image-to-Video (`Idea2Video` / `Script2Video`) where character references and first/last keyframes must stay consistent across cuts (supports Seedance 2.0 Fast, MiniMax H3 Max, Google Omni, OpenRouter).
- **Quick install (optional, separate from documentary finishing):**
  ```bash
  git clone https://github.com/HKUDS/ViMax.git ~/.tools/ViMax && cd ~/.tools/ViMax && uv sync
  ```
- **Rule:** Use ViMax for **animation, storyboards, and clearly labeled creative visuals** — never to fabricate real documentary footage (real documentary work stays in FFmpeg / MLT `melt` / OpenTimelineIO).
