# 03_plates - the base images

One job: get one finished, full-resolution image for every scene in the plan, desktop and phone, consistent as one shoot and true to the product.

Paths and the verdict format: `skills/scroll-world/_shared/runs.md`.

## Inputs

- Working (this run): `{scroll}/02_score/asset-plan.md` and `score.md`
- Working (this run): the owner's photos listed in `{scroll}/01_brief/owned-assets.md`
- Working (inside a W5 run): `{run}/05_brand-kit/kit/brand-kit.manifest.json` for colours and any product references
- Reference (every run): `skills/scroll-world/_shared/gemini.md`
- Reference (every run): `skills/scroll-world/_shared/truth.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/worlds.md`
- Reference (every run): `skills/scroll-world/scripts/nano-banana.mjs` (its header only, for the commands)
- Reference (every run): `skills/scroll-world/_shared/prompts.md` (sections "Plates" and "Consistency")

Do NOT load: the engines, the layer checker, Scroll World's pipeline.

## Process

1. Use owned photos first. Crop each to a supported ratio before anything else touches it.
2. For each image still needed, write one style preamble (worlds.md) and reuse it verbatim in every prompt, built on the patterns in prompts.md. Pass the real product or person as `--ref` images so they stay consistent.
3. Compose each plate for the planned planes: the subject clear of the background, room above or beside it for the headline, nothing that should move separately fused to the background.
4. Generate with `node skills/scroll-world/scripts/nano-banana.mjs generate ...` at 2K. Look at every result before using it; reroll rather than keep a bad frame. Stay inside the planned count.
5. Make the phone plates as their own compositions (9:16 or 3:4), not crops of the desktop plate, when the plane plan says the subject sits differently.
6. Do not upscale plates here. Stage 04 splits the 2K plates and upscales the layers, so no detail is lost twice.
7. Add each file to `{scroll}/assets.json` with the script's sidecar record.

## Outputs

- the plates, desktop and phone, at `design/scroll-assets/<run-folder-name>/plates/` in the target project
- `plates.md` (each plate: file, scene, source, owned or generated, the preamble used) -> `{scroll}/03_plates/`
- `{scroll}/assets.json` updated, and the spend so far against the plan

## Check

The owner looks at the plates (a contact sheet is fine) and confirms they are true to the product and on brief, per truth.md. Write `{scroll}/03_plates/check.md`: `pass` with their words, or `fail: <which plate and why>`.
