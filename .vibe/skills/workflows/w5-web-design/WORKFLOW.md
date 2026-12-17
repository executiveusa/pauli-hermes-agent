# Vibe design

Load when: any website, app, product surface or brand is designed, redesigned or launched.
Input: an owner request and whatever already exists. Output: a built surface with its vector brand kit, reviewed by someone other than its builder, ready for the owner's launch decision.

This file only routes. Rules live in `_shared/`; each stage's job lives in its own `CONTEXT.md`. Open one stage at a time and only what its Inputs list.

## Run files

Paths, the verdict format, status and stale passes are in [\_shared/runs.md](_shared/runs.md).

## Stages

| #   | Stage                     | Contract                                                           | Runs                                                  |
| --- | ------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------- |
| 01  | Grill the brief           | [stages/01_grill/CONTEXT.md](stages/01_grill/CONTEXT.md)           | always                                                |
| 02  | Validate a new concept    | [stages/02_validate/CONTEXT.md](stages/02_validate/CONTEXT.md)     | new product or concept; otherwise recorded as skipped |
| 03  | References and type       | [stages/03_references/CONTEXT.md](stages/03_references/CONTEXT.md) | always                                                |
| 04  | Journey and wireframe     | [stages/04_wireframe/CONTEXT.md](stages/04_wireframe/CONTEXT.md)   | always                                                |
| 05  | Brand kit and launch pack | [stages/05_brand-kit/CONTEXT.md](stages/05_brand-kit/CONTEXT.md)   | always                                                |
| 06  | Build and cook            | [stages/06_build/CONTEXT.md](stages/06_build/CONTEXT.md)           | always                                                |
| 07  | Gauntlet                  | [stages/07_gauntlet/CONTEXT.md](stages/07_gauntlet/CONTEXT.md)     | always                                                |

After 07 passes, launch continues in [W4 ship and operate](../w4-ship-and-operate/WORKFLOW.md).

## Shared rules (read when a stage names them)

- [\_shared/runs.md](_shared/runs.md): run paths, verdict format, status and stale passes.
- [\_shared/quality-bar.md](_shared/quality-bar.md): authority (who approves what), bans, rulings and the ship checklist.
- [\_shared/taste-principles.md](_shared/taste-principles.md): generating options without defaults; never a judge.
- [\_shared/landing-page-strategy.md](_shared/landing-page-strategy.md): project lock, conversion contract, CTA rules, reviewers.
- [\_shared/validation.md](_shared/validation.md): Proven-Better-New and the MVP cut.
- [\_shared/brand-kit.md](_shared/brand-kit.md): the vector kit and launch-pack contract.
- [design-references.md](design-references.md): where references come from, in the owner's order, and what may be studied.
- [design-libraries.md](design-libraries.md): optional component libraries.
- Conduct in every stage: [Digital Principles](../../../docs/governance/DIGITAL-PRINCIPLES.md), read once at the start of the run (stage 01 lists it), not loaded with each stage.

Awwwards MCP is one optional research tool inside stage 03 (see design-references.md). Do not preload Inspo, Awwwards and every visual library at once.

Optional, inside stage 06 or 03: to recreate a reference animation as original, restyled motion, use [skills/reanimate](../../reanimate/SKILL.md) (a pointer note; read its PROVENANCE.md first). Clone the movement, never the creative; output stays a private preview until the owner says yes. For an ordinary build, skip it.

Optional, stage 03 or 06: to study how an existing site, app or game works, or to rebuild one as the owner's own version, use [skills/craft-anything](../../craft-anything/SKILL.md) (a pointer note; read its PROVENANCE.md first). Study mode is free; rebuild mode needs the owner's yes. Output stays a private preview. For an ordinary build, skip it.
