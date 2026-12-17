# 02_score - grammar, score, signature move and the asset plan

One job: decide what each beat does on screen, prove the plan is not a repeat of an earlier build, and plan every asset and its cost before anything is generated.

Paths and the verdict format: `skills/scroll-world/_shared/runs.md`.

## Inputs

- Working (this run): `{scroll}/01_brief/BRIEF.md`, `route.md` and `owned-assets.md`
- Working (every run): the fingerprint registry that `workspace.mjs` resolves for the target project
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/UPSTREAM-SKILL.md` (section "Step 2: Grammar, gate, then score" only)
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/uniqueness.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/devices.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/hero-depth.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/approved-collection.md` (sections "2. Design the first viewport as a physical composition" and "3. Choose the rendering method for the subject")
- Reference (every run): `skills/scroll-world/_shared/gemini.md` (sections "Sizes" and "Cost" only)
- Reference (World or Hybrid): `skills/scroll-world/vendor/scroll-world/references/pipeline.md`, to count the clips (dives, connectors and the phone chain) and their credits

Do NOT load: the engines, the scripts, Scroll World's pipeline (stage 05 loads it if the route needs it).

## Process

1. Pick a grammar from uniqueness.md and say in one line why each other grammar lost.
2. Invent one signature move that lives on this site alone, seeded by the brief's answer to "one thing no site you have seen does".
3. Run the fingerprint gate: the plan differs from every registry row on at least 4 of 6 dimensions. If it fails, change the plan, never the registry.
4. Score each beat with a device, in a table (beat, device, why). Check ScrollCraft's rules: four or more device families, none twice in a row, at most two `scrub` acts, one peak with the largest span, no filler.
5. Write the hero's layer contract as the table in approved-collection.md section 2 (plane, asset and depth, independent movement, contact or occlusion rule), using only the planes the scene needs, plus the opening, midpoint and resolved exit in plain words. Choose the rendering method per section 3 (photograph, generated photograph, or a 3D render). Plan the phone composition separately.
6. Write the asset plan: every plate, layer stack and clip, its source (owned, Nano Banana, or a clip generator for World and Hybrid), ratio and size, and the count of paid calls. Price it from gemini.md's token table and the provider's price page on the day.

## Outputs

- `score.md` (grammar and why the others lost, signature move, fingerprint gate result against each row, score table, plane plan for desktop and phone) -> `{scroll}/02_score/`
- `asset-plan.md` (every asset, source, size, paid calls and the priced total with the date the price was read) -> `{scroll}/02_score/`

## Check

Two things, both written to `{scroll}/02_score/check.md`: a reviewer who did not write the score confirms the gate and the score rules hold (name the reviewer and model), and the owner approves the priced total in `asset-plan.md` (their words). `fail: <rule or budget>` otherwise. No paid call happens before this pass.
