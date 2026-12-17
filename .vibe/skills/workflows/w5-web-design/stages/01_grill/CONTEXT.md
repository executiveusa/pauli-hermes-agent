# 01_grill - agree the brief with the owner

One job: interview the owner until the brief, the main action and every open question are written down.

Paths and the verdict format: `skills/workflows/w5-web-design/_shared/runs.md`.

## Inputs

- Source (read only, not a Working input, so later changes to it never make this stage stale): the live site, repo or files the owner names
- Reference (every run): `skills/grill/SKILL.md`
- Reference (every run): `skills/workflows/w5-web-design/_shared/landing-page-strategy.md`
- Reference (every run, read once at the start of the run): `docs/governance/DIGITAL-PRINCIPLES.md`

Do NOT load: references, fonts, brand kit or build files; other stages' contracts; the quality bar.

## Process

1. Create `{run}/01_grill/` (where `{run}` lives, including for a business with no repository yet, is in runs.md) and write `brief.md` before the first question. Save it after every answer: the file, not the chat, is the record of the brief. Settled project terms still go where `skills/grill/SKILL.md` says.
2. Look in the repo, site and files first. Never ask the owner for something they already show.
3. Ask one question at a time, each with your recommended answer, until every project-lock field in landing-page-strategy.md has an answer or is marked unknown.
4. Mark each answer: owner said, found (with the path or URL), or unknown. Never fill an unknown with a guess.
5. Write who approves each stage: for client work, the client signs the logo in stage 05 and the owner says which of stages 01 to 04 the client also signs; otherwise the owner signs them all (the rule is in quality-bar.md, Authority).
6. Write two lines: new product or concept (stage 02 runs) or existing product (stage 02 is skipped); and new brand (creative direction runs in stages 03, 05 and 07) or existing brand.
7. Read the brief back to the owner.

## Outputs

- `brief.md` -> `{run}/01_grill/`

## Check

The approver of stage 01, as the brief names, reads the brief and says it is right. Write `{run}/01_grill/check.md`: first line `pass`, then the date and the owner's words; or `fail: <what is still open>`.
