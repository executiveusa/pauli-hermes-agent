---
name: scroll-world
description: Builds premium scroll-driven websites with real depth. Layered heroes whose planes move apart as the visitor scrolls, text that passes behind the subject, and, only when the brief asks for one continuous journey, a scroll-scrubbed camera flight. Plans the journey, feeling curve, peak and signature move; makes and splits image layers with Google's Nano Banana 3 through the Gemini API (an inpainted background plate plus transparent cutouts); builds semantic HTML on a vendored scroll engine; verifies desktop, phone and reduced motion. Use for "scroll site", "3D scroll site", "layered hero", "parallax hero", "scrollytelling", "scroll world", "ScrollCraft", "Nano Banana layers", or a brand that should feel like an experience. Runs alone, or as the build inside Vibe design (W5) stage 06.
---

# Scroll world

One skill for scroll-led sites: ScrollCraft's planning and taste, Scroll World's continuous flights, and Nano Banana 3 layers, run as seven ICM stages. Any agent that reads `SKILL.md` can run it: Claude Code, Gemini CLI, Google Antigravity, Codex. Setup for each is in [INSTALL.md](INSTALL.md).

This file only routes. Rules live in `_shared/`; each stage's job lives in its own `CONTEXT.md`. Open one stage at a time and only what its Inputs list.

## Before stage 01

- Default: run it inside Vibe design (W5). W5 stages 01 to 05 come first; this skill is how W5 stage 06 builds a scroll-led page, and W5 stage 07 still reviews it.
- Run it alone only when the owner asks for a scroll page without a design run, or the project already has an approved brand and copy. Then start at stage 01 here.
- Run every command from the target project's root. Paths written `skills/scroll-world/...` mean this folder wherever it is installed; see `_shared/runs.md`.
- Run paths and verdicts: [\_shared/runs.md](_shared/runs.md).

## Stages

| #   | Stage                      | Contract                                                     | Runs                                   |
| --- | -------------------------- | ------------------------------------------------------------ | -------------------------------------- |
| 01  | Brief, journey and route   | [stages/01_brief/CONTEXT.md](stages/01_brief/CONTEXT.md)     | always                                 |
| 02  | Score and asset plan       | [stages/02_score/CONTEXT.md](stages/02_score/CONTEXT.md)     | always                                 |
| 03  | Plates                     | [stages/03_plates/CONTEXT.md](stages/03_plates/CONTEXT.md)   | always                                 |
| 04  | Layers                     | [stages/04_layers/CONTEXT.md](stages/04_layers/CONTEXT.md)   | always                                 |
| 05  | Camera clips               | [stages/05_motion/CONTEXT.md](stages/05_motion/CONTEXT.md)   | World or Hybrid route; else skipped    |
| 06  | Build the page             | [stages/06_build/CONTEXT.md](stages/06_build/CONTEXT.md)     | always                                 |
| 07  | Verify by scrolling        | [stages/07_verify/CONTEXT.md](stages/07_verify/CONTEXT.md)   | always                                 |

## Shared rules (read when a stage names them)

- [\_shared/runs.md](_shared/runs.md): run paths, verdict format, status.
- [\_shared/routes.md](_shared/routes.md): the Layers, World and Hybrid routes, and the rulings where the sources disagree.
- [\_shared/gemini.md](_shared/gemini.md): the one home for Nano Banana model ids, the endpoint, the key, limits and cost. Nothing else in this skill names a model id.
- [\_shared/prompts.md](_shared/prompts.md): prompt patterns for plates, consistent subjects, splits and single-layer variants.
- [\_shared/truth.md](_shared/truth.md): what generated images may and may not show.

## Tools

- `scripts/nano-banana.mjs`: generate, edit, decompose, segment, upscale and depth through the Gemini API. Node 18+, no dependencies, key from `$GEMINI_API_KEY`.
- `scripts/check_layers.py`: proves a layer stack is registered and its cutouts are real alpha. Needs Pillow.
- `vendor/scroll-craft/`: ScrollCraft 0.3.1 by Nate Herk (MIT): engine, references, preflight, screenshot harness. Its `UPSTREAM-SKILL.md` is read only where a stage points to it.
- `vendor/scroll-world/`: Scroll World by cyw (MIT), as kept in executiveusa/pauli-scroll-world: the camera-flight pipeline and scrub engine.

Never edit a vendored file. Pins, licences and what was changed: [PROVENANCE.md](PROVENANCE.md).
