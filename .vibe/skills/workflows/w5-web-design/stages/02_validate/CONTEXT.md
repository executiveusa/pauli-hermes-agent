# 02_validate - test a new concept first

One job: run a new product or concept through Proven-Better-New and then the MVP cut, before design time is spent.

Paths and the verdict format: `skills/workflows/w5-web-design/_shared/runs.md`.

## Inputs

- Working (this run): `{run}/01_grill/brief.md`
- Reference (every run): `skills/workflows/w5-web-design/_shared/validation.md`

Do NOT load: design references, brand files or build files.

## Process

1. If the brief says existing product, write `{run}/02_validate/check.md` as `pass: skipped, existing product` and stop. This counts as passed.
2. Load the owner's `proven-better-new` and `mvp` skills when they are installed; otherwise follow validation.md, which says why they are not in this repository.
3. Research the analogs with web search; link every one. Never treat "nothing like this exists" as a fact.
4. Write the instinct, analogs, better, new, MVP cut and a recommendation: proceed, reshape or stop.

## Outputs

- `validation.md` -> `{run}/02_validate/`

## Check

The approver named in `{run}/01_grill/brief.md` answers proceed, reshape or stop. Record the answer in `{run}/02_validate/check.md`: `pass` for proceed, `fail: <reshape or stop, and why>` otherwise.
