# 04_layers - split every plate into registered planes

One job: turn each plate into a clean background plate plus transparent cutouts that line up to the pixel, and prove they do.

Paths and the verdict format: `skills/scroll-world/_shared/runs.md`.

## Inputs

- Working (this run): `{scroll}/03_plates/plates.md` and the plates it lists
- Working (this run): `{scroll}/02_score/score.md` (the plane plan)
- Reference (every run): `skills/scroll-world/_shared/gemini.md` (section "What each command does, and its rules")
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/hero-depth.md` (section "Prepare real compositing assets")
- Reference (every run): `skills/scroll-world/scripts/check_layers.py` (its header only)
- Reference (every run): `skills/scroll-world/_shared/prompts.md` (sections "Splits" and "Variants")
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/approved-collection.md` (section "4. Generate assets for compositing, then inspect the result")

Do NOT load: the engines, the page template, Scroll World's pipeline.

## Process

1. For each plate, name its planes from the layer contract in `score.md`, back to front. Group what must move together (a person and the rock they stand on).
2. Split it: `node skills/scroll-world/scripts/nano-banana.mjs decompose --in <plate> --layer "<plane 1>" --layer "<plane 2>" ... --out <dir> --name <scene>`. Pass `--size` to match the plate. Prefer `decompose`: it rebuilds the background behind the subjects. If you use `segment` for a cutout, also make a clean layer 0 with `edit --in <plate> "Remove <the subject> and rebuild what is behind it. Change nothing else."`, or the moving cutout leaves a duplicate behind it. When near and far are unclear, run `depth` first and order planes by it.
3. Prove the stack: `python3 skills/scroll-world/scripts/check_layers.py <layer-0> <layer-1> ... --source <plate> --out {scroll}/04_layers/<scene>/`. A FAIL is fixed, not explained away.
4. Look at what the checker cannot judge: each cutout over a contrasting colour (halos, jagged or clipped edges), the composite against the plate (a dropped or moved object), and every contact point (nothing floats).
5. Make per-layer variants the score asks for (a different sky, a recoloured garment) with `edit --bg transparent` on that layer only, then re-check the stack.
6. Upscale the layers that will show large, after they pass: `upscale --in <layer> ... --size 4K` (8K needs a 2K-tier input; the script refuses smaller). Re-run the checker on the upscaled stack.
7. Write `layers.json`: for each scene, each layer's file, plane name, z-order, planned movement rate, the contact anchor it shares, and where the headline sits between planes. Do the phone stacks the same way.

## Outputs

- the layers at `design/scroll-assets/<run-folder-name>/layers/<scene>/` in the target project
- `layer-check.json` and `composite.png` for every stack -> `{scroll}/04_layers/<scene>/`
- `layers.json` (scene, z-order, plane, rate, anchor, headline slot; desktop and phone) -> `{scroll}/04_layers/`
- `{scroll}/assets.json` updated with every call

## Check

Every stack's checker report reads PASS, and a reviewer who did not make the layers has looked at each composite and cutout and names any halo, hole or floating contact point. Write `{scroll}/04_layers/check.md`: `pass` with the reviewer and model, or `fail: <scene and problem>`.
