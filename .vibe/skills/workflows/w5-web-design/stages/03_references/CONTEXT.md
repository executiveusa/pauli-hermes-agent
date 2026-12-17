# 03_references - choose references and type with the owner

One job: show the owner strong real references and typefaces, let them choose, and lock one direction before any wireframe.

Paths and the verdict format: `skills/workflows/w5-web-design/_shared/runs.md`.

## Inputs

- Working (this run): `{run}/01_grill/brief.md`
- Working (this run): `{run}/02_validate/validation.md` (only when stage 02 ran)
- Reference (every run): `skills/workflows/w5-web-design/design-references.md`
- Reference (every run): `skills/workflows/w5-web-design/_shared/taste-principles.md`
- Reference (every run): `skills/visual-independence-governor/SKILL.md` (sections 4 and 5 only)
- Reference (new brands only, outside this repository): the creative direction contract (studio/_system/contracts/CREATIVE_DIRECTION.md in executiveusa/brand-kit-builder-, on its main branch), sections "Non-negotiable sequence", 1, 2 and "Human territory selection" only, and studio/_system/skills/creative-direction/SKILL.md in the same repository

Do NOT load: the quality bar, cook, the gauntlet skills, other runs' references.

## Process

1. For a new brand (as the brief says), first run layers 1 and 2 of the creative direction contract: the governing idea, then three bounded territories, each with its distinctiveness test. Use the contract's own file names and schemas, stored in `{run}/03_references/direction/` in place of the studio's `10_strategy/`; validate each file against the contract's schema (`studio/_system/schemas/creative-direction.v1.json` in that repository), have a critic who did not write them score them at the contract's thresholds, and let the owner pick one territory. Record it in `{run}/03_references/direction.md`. Search, references and type then stay inside that territory.
2. Name the kind of business and the one main action from the brief (taste-principles.md).
3. Search in the order design-references.md gives. Collect 6 to 10 candidates that fit this kind and audience, each with its URL and one line on what it does well.
4. Share them as links, a few at a time. Ask what the owner likes and dislikes in each, and write the answers down.
5. Lock 2 to 4 references, each with a job: clarity, craft, motion, same kind of business. Mark one primary; the others lend one or two named details (the averaging ban is in `_shared/quality-bar.md`).
6. Shortlist two or three type pairings that fit the brief and the primary reference, each with licence, source URL, weights, language support (accents for Spanish) and why it fits. The owner picks.
7. Run the governor's portfolio test (section 4) and three-dimension rule (section 5); record the projects or references compared.

## Outputs

- `direction.md` and `direction/` (new brands only: governing idea, distinctiveness, critic scores, the owner's territory) -> `{run}/03_references/`
- `references.md` (URL, job, what to take, what not to take, owner's comment, governor result) -> `{run}/03_references/`
- `type.md` (faces, licence, source, weights, reason) -> `{run}/03_references/`

## Check

The approver named in `{run}/01_grill/brief.md` approves the picks. Record the date and the owner's words in `{run}/03_references/check.md` as `pass`, or `fail: <what to change>`.
