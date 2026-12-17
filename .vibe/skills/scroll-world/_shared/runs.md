# Run files: where a scroll run lives and how its state is read

Every stage of this skill reads this file for paths and for how a verdict is written. It holds no design rules.

## Paths

- `skills/scroll-world/...` in any stage means this skill's own folder, wherever it is installed (for example `.agents/skills/scroll-world/` in another project). Read and run those files from there.
- Run every command from the target project's root, not from this repository: the ScrollCraft scripts and `nano-banana.mjs` find the workspace, the fingerprint registry and `.env` from the folder they run in.
- Inside a Vibe design run, `{scroll}` is `{run}/06_build/scroll/`, where `{run}` is the W5 run folder (`skills/workflows/w5-web-design/_shared/runs.md`). Stage 01 then reads the W5 brief, contract and kit instead of asking again.
- Alone, `{scroll}` is `design/runs/<YYYY-MM-DD>-<slug>/scroll/` in the target project, `<slug>` being the project or page name in lowercase words joined by hyphens.
- Each stage writes into `{scroll}/<NN_stage>/`, for example `{scroll}/04_layers/`.
- Paths that start with `skills/` are in this repository; `{scroll}` paths are in the target project.
- Generated images and clips live in the target project, never in this repository.
- The ScrollCraft fingerprint registry is wherever `workspace.mjs --ensure` resolves it when run from the target project's root; stage 02 reads it and stage 07 appends to it. When the skill is a symlink (as INSTALL.md suggests), run that script through its real path, `node "$(realpath <skill folder>)/vendor/scroll-craft/scripts/workspace.mjs" --ensure`: run through the link it exits 0 and prints nothing (upstream ScrollCraft 0.3.1; an unmerged upstream fix, nateherkai/scroll-craft PR 20, changes this).
- Generated files go to `design/scroll-assets/<run-folder-name>/` in the target project (`plates/`, `layers/<scene>/`, `clips/`), so two runs never overwrite each other.
- Inside a W5 run, this skill's stage 06 also writes or updates `{run}/06_build/pages.md` with the same pages, commit and builder, because W5 stages 06 and 07 read that file. Copy written in W5 stage 06 step 1 is reused, not written again.

## Verdicts

Each stage writes `{scroll}/<NN_stage>/check.md` in the same three-line format as W5:

1. `pass` (optionally `pass: <note>`) or `fail: <why>`, or `skipped: <why>` for stage 05 on the Layers route
2. `date: <YYYY-MM-DD HH:MM>` with the time zone
3. `by: <who>`: the owner's or client's name and their words for an approval, or the reviewing agent with its model and session or run id

## Status

- The run is at the stage after the last stage in an unbroken line of passes (or a recorded skip) from 01.
- A pass is stale when an earlier stage's `check.md` has a later date, or when a file the stage lists as a Working input changed after its date. Redo the stale stage and every stage after it.
- `{scroll}/06_build/pages.md` names the builder: a person, or an agent with its model and session or run id. Stage 07's reviewer must be a different person, or a different session; a different model family where one is available. A `by:` line in stage 07 that matches the builder voids that pass.
- Alone, the owner's yes to launch goes in `{scroll}/launch.md` in the same three-line format, with `SHIP` or `HOLD` on the first line, before anything is published or deployed.

## Spend

Every paid call (Nano Banana, Higgsfield, kie.ai) is planned in `{scroll}/02_score/asset-plan.md` with its count and size before it is made, and recorded in `{scroll}/assets.json` after. Retries count against the plan. The owner's yes to the planned spend is in stage 02's `check.md`. A run that would go over the plan stops and asks.

`{scroll}/assets.json` is one JSON array. After each call, append one entry built from the sidecar `*.json` the script writes next to its images: `{ "file", "stage", "command", "model", "prompt", "inputs", "created", "usage", "cost_note" }`, one entry per output file. Owned photos get an entry too, with `command: "owned"` and where they came from.

## Preflight (once per run, before stage 03)

From the target project's root: `node skills/scroll-world/vendor/scroll-craft/scripts/doctor.mjs` and `node skills/scroll-world/scripts/nano-banana.mjs generate "test" --dry-run`. The screenshot harness in stage 07 needs `playwright-core` in the target project; ask the owner before installing it, and record their yes in stage 01's `check.md`. World and Hybrid also need the Higgsfield CLI signed in (`../INSTALL.md`).
