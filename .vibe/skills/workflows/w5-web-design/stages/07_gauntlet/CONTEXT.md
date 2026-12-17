# 07_gauntlet - independent review before launch

One job: reviewers who did not build it try to break it, and nothing moves to launch until every ship check passes.

Paths and the verdict format: `skills/workflows/w5-web-design/_shared/runs.md`.

## Inputs

- Working (this run): `{run}/06_build/check.md` and `{run}/06_build/pages.md`
- Working (this run): `{run}/06_build/ad-cards/` and `{run}/05_brand-kit/kit/brand-kit.manifest.json` (to compare the cards with the kit's files and sizes)
- Working (this run): `{run}/01_grill/brief.md` (unknowns and sources, for the Brief and Truth rows)
- Working (this run): `{run}/01_grill/check.md`, `{run}/02_validate/check.md` (it may record the stage as skipped), `{run}/03_references/check.md` and `{run}/04_wireframe/check.md`
- Working (this run): `{run}/03_references/references.md`
- Working (this run): `{run}/04_wireframe/contract.md` (the states list)
- Working (this run): `{run}/05_brand-kit/check.md`, `{run}/05_brand-kit/kit/kit-check.md`, and `{run}/05_brand-kit/brand.json` and `layers.json` (to confirm the kit check is current)
- Reference (every run): `skills/workflows/w5-web-design/_shared/quality-bar.md`
- Working (new brands only): `{run}/03_references/direction.md`, `{run}/03_references/direction/` and `{run}/05_brand-kit/direction/` (the layer 1 to 3 scores)
- Reference (new brands only, outside this repository): the creative direction contract (studio/_system/contracts/CREATIVE_DIRECTION.md in executiveusa/brand-kit-builder-, on its main branch), sections 2, 4 and 5 only
- Reference (every run): `skills/workflows/w5-web-design/_shared/landing-page-strategy.md` (section "Reviewers for stage 07" only)
- Reference (every run): `skills/icm-awwwards-taste-gauntlet-audit/SKILL.md` (sections 9, 12 and 19 only)
- Reference (every run): `factory/icm/template/shared/SUBTRACTION_GAUNTLET_STANDARD.md`
- Reference (every run): `skills/mobile-first-site-proof/SKILL.md` (steps 2, 3, 5 and 6 only: inspect and prove; never repair, score or write its evidence file here, because fixes go back to stage 06)

Do NOT load: the builder's notes or self-scores, other runs, the rest of the gauntlet skill.

## Process

1. Confirm every earlier stage is passed and current under runs.md, and that you are not the builder named in `pages.md`, as the Authority section of quality-bar.md requires; it is the rule's home. Review the commit named in `pages.md`.
2. Run Judge A and Judge B (section 12), the Krug test (section 9) and the Subtraction Gauntlet; take the reviewer roles from landing-page-strategy.md.
3. Check the real pages in a browser at the review sizes in quality-bar.md, every state, with screenshots.
4. Compare blind against the primary reference and name the one biggest gap (section 19).
5. For a new brand, run layers 4 and 5 of the creative direction contract on the built pages (application stress test, including its repeat of the distinctiveness test on the selected design, and commercial desirability) at its thresholds. Write its files, with the contract's names, to `{run}/07_gauntlet/direction/`.
6. Record each ship-checklist row as pass or fail with its evidence. On any fail, return to stage 06 for that gap and any P0 or P1 finding only, then review again.

## Outputs

- `gauntlet.md` (the target project's commit reviewed, for new brands the application stress test and commercial desirability scores, every ship-checklist row, evidence, biggest gap, P0 to P2 findings) -> `{run}/07_gauntlet/`
- the layer 4 and 5 files (new brands only) -> `{run}/07_gauntlet/direction/`
- screenshots -> `{run}/07_gauntlet/screens/`

## Check

The reviewer writes `{run}/07_gauntlet/check.md`: `pass` only when every ship-checklist row passes, otherwise `fail: <rows>`. Launch then goes through `skills/workflows/w4-ship-and-operate/WORKFLOW.md`, with `gauntlet.md` as its proof receipt.
