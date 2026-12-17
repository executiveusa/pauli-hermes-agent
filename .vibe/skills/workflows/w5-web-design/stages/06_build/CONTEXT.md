# 06_build - build it and cook it against the references

One job: build the approved wireframe in the locked direction and loop it against the references until fresh critics say it holds up.

Paths and the verdict format: `skills/workflows/w5-web-design/_shared/runs.md`.

## Inputs

- Working (this run): `{run}/01_grill/brief.md`
- Working (this run): `{run}/03_references/references.md`
- Working (this run): `{run}/04_wireframe/contract.md`
- Working (this run): `{run}/04_wireframe/wireframe.html` or `wireframe.svg`
- Working (new brands only): `{run}/03_references/direction.md` (the chosen territory) and `{run}/05_brand-kit/direction/` (the behavior grammar), for copy and visual choices
- Working (this run): `{run}/05_brand-kit/kit/brand-kit.manifest.json` (open the kit files it names only when placing them)
- Reference (every run): `skills/workflows/w5-web-design/_shared/quality-bar.md` (sections "Authority", "Hard bans" and "Rulings where the sources disagree", plus the "Real render" row of the ship checklist; the rest is stage 07's)
- Reference (every run): `skills/workflows/w5-web-design/_shared/taste-principles.md`
- Reference (every run): `skills/cook/PROVENANCE.md`
- Reference (every run): `skills/cook/SKILL.md`
- Reference (every run): `skills/human-voice/SKILL.md`
- Reference (every run): `skills/stop-slop/SKILL.md`
- Reference (scroll-led, layered or 3D scroll pages only): `skills/scroll-world/SKILL.md`; it runs as this stage's build and writes into `{run}/06_build/scroll/`

Do NOT load: other runs, the gauntlet skills, the files in `skills/cook/references/` (this contract and quality-bar.md already give the targets, critics and stop check), `skills/workflows/w5-web-design/design-libraries.md` (stage 04 already chose any library).

## Process

1. Write all the copy from the brief and contract only, then run it through human-voice and stop-slop.
2. For each open visual choice, generate three options with taste-principles.md and pick by the primary reference, not by taste.
3. Build in the project's own stack (or the library recorded in `contract.md`), using the kit's files, never redrawn copies. When `contract.md` calls for a scroll-led, layered or 3D scroll page, build it through `skills/scroll-world/SKILL.md` stages 01 to 07; its stage 07 pass is required before the cook loop's stop check. Finish the ad cards' headlines from the final copy.
4. Run the cook loop under the guardrails in PROVENANCE.md: shots are the locked references at the review sizes in quality-bar.md, the time cap and budget are written in `{run}/06_build/cook/BRIEF.md` first, and critics are fresh agents that see only the side-by-side images and the rubric.
5. Stop at cook's stop check or the time cap, whichever comes first. Cook's stop check includes the owner approving the stills: ask them, and record their words.
6. Where cook's own slop ban list and quality-bar.md differ, quality-bar.md wins; it is the one home for bans in this workflow.

## Outputs

- the built pages, at the paths the project's stack uses, listed in `{run}/06_build/pages.md` with their local or preview URL, the target project's commit they were built at, and the builder (person, or agent and model)
- the finished Meta and Google ad cards and link-share image, at the kit's sizes, PNG with editable SVG -> `{run}/06_build/ad-cards/`
- `BRIEF.md`, `ROUNDS.md` and the latest side-by-side images -> `{run}/06_build/cook/`

## Check

A critic who did not build the pages reads the latest round in `{run}/06_build/cook/ROUNDS.md` and writes `{run}/06_build/check.md`: `pass` with the round number when every dimension is at or above the bar by the critics' median and the owner's approval of the stills is recorded there, or `fail: <dimension below the bar>`. The builder's own score never counts.
