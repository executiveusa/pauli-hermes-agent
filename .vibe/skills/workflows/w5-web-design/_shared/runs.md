# Run files: where a run lives and how its state is read

Every stage of the vibe design workflow reads this file for paths and for how a verdict is written. It holds no design rules.

## Paths

- `{run}` means `design/runs/<YYYY-MM-DD>-<slug>/` in the target project, where `<slug>` is the project or page name in lowercase words joined by hyphens.
- Paths that start with `skills/`, `factory/` or `docs/` are in this repository; `{run}` paths are in the target project.
- A new business may have no project repository yet. Stage 01 then asks the owner one question first: which GitHub account or organization to use, and whether to create it as a governed project (`npm run factory:new`, see `factory/icm/README.md`) or a plain repository. On their yes, it creates the repository, private, named `<slug>`, and `{run}` lives in it from the start; stage 06 builds in the same repository.
- The cook loop works in `{run}/06_build/cook/` (its `BRIEF.md`, `ROUNDS.md` and side-by-side images).

## Verdicts

Each stage writes `{run}/<stage>/check.md` in three lines:

1. `pass` (optionally `pass: <note>`) or `fail: <why>`
2. `date: <YYYY-MM-DD HH:MM>` with the time zone
3. `by: <who>`: the owner's or client's name and their words for an approval, or the reviewing agent and its model for stages 06 and 07

## Status

- The run is at the stage after the last stage in an unbroken line of passes from 01. That stage's `check.md`, if it has one, says why it is held.
- A pass is stale when an earlier stage's `check.md` has a later date, or when a file the stage lists as a Working input changed after its date. Redo the stale stage and every stage after it before going on.
- For stages 06 and 07, the built pages are part of what passed. `{run}/06_build/pages.md` records the commit of the target project they were built at, and `gauntlet.md` records the commit it reviewed. Compare them with the project's latest commit that changes anything outside `design/runs/` (`git log -1 --format=%H -- . ':!design/runs'`), so committing the run's own records never makes a pass stale. When that commit differs from the one in `gauntlet.md`, stage 07's pass is stale; when it differs from `pages.md`, stage 06's is.
- A pass is also stale when the stage's own outputs change after its date, because the approval covered the earlier version.
- Stage 05's pass is also stale when `brand.json` or `layers.json` no longer match the hashes recorded in `{run}/05_brand-kit/kit/kit-check.md`.
- `pages.md` also names the builder (person, or agent and model). A `by:` line in stage 06 or 07 that names that builder makes the pass void.

## Handoff to launch

The proof receipt that W4 ship and operate asks for is `{run}/07_gauntlet/gauntlet.md` with a passing, current `{run}/07_gauntlet/check.md`. W4 releases only the commit named in `gauntlet.md`, with the ad cards in `{run}/06_build/ad-cards/` as the launch creative. The owner's yes to launch is recorded in `{run}/launch.md`, in the same three-line format with `SHIP` or `HOLD` on the first line (this is the record `skills/ship/SKILL.md` asks for), before anything is published, deployed or paid for.
