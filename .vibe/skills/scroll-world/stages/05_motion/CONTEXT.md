# 05_motion - camera clips for the World and Hybrid routes

One job: make the scroll-scrubbed camera flight, with seams no one can see. On the Layers route this stage writes `skipped: Layers route` and nothing else.

Paths and the verdict format: `skills/scroll-world/_shared/runs.md`.

## Inputs

- Working (this run): `{scroll}/01_brief/route.md`; stop here and record the skip if it says Layers
- Working (this run): `{scroll}/02_score/asset-plan.md`, the approved plates and `{scroll}/04_layers/layers.json`
- Reference (World or Hybrid): `skills/scroll-world/vendor/scroll-world/UPSTREAM-SKILL.md` (Steps 4, 5 and 8 only: camera architecture, connectors and seam QA; encoding is ScrollCraft's encode.sh in step 4 and assembly is stage 06)
- Reference (World or Hybrid): `skills/scroll-world/vendor/scroll-world/references/pipeline.md`
- Reference (World or Hybrid): `skills/scroll-world/vendor/scroll-craft/references/worldflight.md`
- Reference (World or Hybrid): `skills/scroll-world/vendor/scroll-craft/references/assets.md` (sections "Camera moves", "Encoding" and "Portrait")

Do NOT load: the Gemini notes (plates are already made), the page template.

## Process

1. Skip on the Layers route. On Hybrid, make one clip (or a short chain) for the one planned beat only; it plays as a ScrollCraft `scrub` act, not through Scroll World's page engine.
2. Use the approved plates as the first frames. Follow Scroll World's seam rule: each leg starts from the actual last frame of the leg before, so every seam is frame-identical. Generate in the background and poll; check each model's parameters before batching.
3. Make the phone chain natively in 9:16, not as a crop.
4. Encode for scrubbing with `bash skills/scroll-world/vendor/scroll-craft/scripts/encode.sh` (dense keyframes, no audio). Pull each poster from its clip's own first frame.
5. Prove the seams with `node skills/scroll-world/vendor/scroll-craft/scripts/worldflight-assert.mjs` or the PSNR check in assets.md.
6. Record every clip and its cost in `{scroll}/assets.json`. Stop and ask if the plan's count would be exceeded.

## Outputs

- encoded desktop and phone clips and their posters at `design/scroll-assets/<run-folder-name>/clips/` in the target project
- `clips.md` (each clip: leg, source frame, model, seam result) -> `{scroll}/05_motion/`

## Check

Seam checks pass for every joint, and the total spend is inside the approved plan. Write `{scroll}/05_motion/check.md`: `pass`, `fail: <joint or budget>`, or `skipped: Layers route`.
