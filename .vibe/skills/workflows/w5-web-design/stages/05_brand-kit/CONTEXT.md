# 05_brand-kit - make the vector brand kit and launch pack

One job: produce the vector logo, colour, type and launch assets the build and the launch need.

Paths and the verdict format: `skills/workflows/w5-web-design/_shared/runs.md`.

## Inputs

- Working (this run): `{run}/01_grill/brief.md`
- Working (this run): `{run}/03_references/type.md`
- Working (this run): `{run}/04_wireframe/contract.md` (headings and buttons for the ad-card headlines)
- Reference (every run): `skills/workflows/w5-web-design/_shared/brand-kit.md`
- Reference (every run): `skills/workflows/w5-web-design/_shared/quality-bar.md` (section "Authority" only)
- Reference (every run, outside this repository): the launch kit README. Until the launch kit pull request merges, it is at https://github.com/executiveusa/brand-kit-builder-/tree/launch-kit/kits/launch-kit; after that, at https://github.com/executiveusa/brand-kit-builder-/tree/main/kits/launch-kit
- Working (new brands only): `{run}/03_references/direction.md`
- Reference (new brands only, outside this repository): studio/_system/contracts/CREATIVE_DIRECTION.md in executiveusa/brand-kit-builder-, on its main branch, section 3 only

Do NOT load: the wireframe drawing, cook or gauntlet files.

## Process

1. Open the launch kit README listed in Inputs and follow its W5 paths.
2. Get the logo master as brand-kit.md's master logo rule says: original vector artwork (the brand's existing vector logo, or a mark drawn new as vector) as filled paths, or a redraw traced into `layers.json` with `logo_source.kind` set to `redraw`. Leave `approved_by` out for either kind until step 6.
3. For a new brand, work inside the territory in `{run}/03_references/direction.md` and run layer 3 of the creative direction contract (brand behavior grammar), scored by a critic who did not write it; save it to `{run}/05_brand-kit/direction/`.
4. Write `brand.json` (colours with roles, contrast pairs, lockups, fonts from `type.md`, headlines from the contract, `logo_source`) and `layers.json`, then, from a clone of brand-kit-builder- on the branch named in Inputs, run the README's commands with absolute paths into the target project, for example `python3 kits/launch-kit/build_launch_kit.py <project>/{run}/05_brand-kit/brand.json <project>/{run}/05_brand-kit/layers.json <project>/{run}/05_brand-kit/kit/`, where `<project>` is the target project's absolute path.
5. Run its checker, which writes `{run}/05_brand-kit/kit/kit-check.md`. Fix and rerun until its first line is `pass`, or `hold:` when only the logo approval is missing; never edit the checker.
6. Show the person who approves the logo (quality-bar.md, Authority) the contact sheet and the logo in every colour version. For a redraw, show the original beside it; once they say yes in their own words, add their name to `logo_source.approved_by` (never before, and never your own) and run the checker again until its first line is `pass`.

## Outputs

- the behavior grammar and its critic score in `direction/` (new brands only) -> `{run}/05_brand-kit/`
- `brand.json` and `layers.json` (with `logo_source`: original or redraw, and who approved it) -> `{run}/05_brand-kit/`
- the kit folder (every file the README lists) with its `kit-check.md` -> `{run}/05_brand-kit/kit/`

## Check

The person who approves the logo (quality-bar.md, Authority) approves the logo and kit after `kit/kit-check.md` passes. Write `{run}/05_brand-kit/check.md`: `pass` with the date and the approver's own words, or `fail: <what to change>`. Never write `pass` unless the first line of `kit/kit-check.md` is exactly `pass` and the name in `logo_source.approved_by` is the approver named on this file's `by:` line.
