# Vibe design quality bar

The one home, for design work, for who approves what, what counts as slop, how the owner's sources were reconciled, and what must pass before anything ships. It applies the factory's general `factory/icm/template/shared/NO_SLOP_STANDARD.md` to design. Stages 06 and 07 load this file, and stage 05 loads its Authority section; the other files point here.

Sources are named per line. The full texts stay where they are; open one only when a line here is unclear.

## Authority

- The owner is the person who commissioned the run. For client work, the client always approves the logo in stage 05; the owner writes in `{run}/01_grill/brief.md` which of stages 01 to 04 the client also signs, and records the client's words in those stages' `check.md`.
- Otherwise the owner approves stages 01, 02 (when it runs), 03, 04 and 05. The owner always says yes before anything is published, deployed or paid for, ad spend included.
- Stages 06 and 07 are passed only by agents that did not build the work, a different model family where one is available. A fresh session of the builder's own model counts only when no other family is available, and its check says so.
- The owner approves the final stills in stage 06 (cook's stop check).
- Sub-agents may research, generate options and critique. They never pass their own work and never message the owner.

## Hard bans

This table wins over any ban list in a skill a stage loads, cook's included.

A banned pattern may appear only when the brief or a locked reference justifies it in writing, in `references.md`: "chosen because <specific reason for this project>".

| Area       | Banned by default                                                                                                               | Source                                                      |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Colour     | Indigo or violet accents (`#6366f1`, `#8b5cf6`, `#7c3aed`), purple-blue gradients, neon glows                                   | refero anti-ai-slop #1; Leonxlnx taste-skill §6             |
| Colour     | Dark mode nobody asked for; "premium dark" made of blue-black gradients and cyan                                                | refero #3; Uncodixfy                                        |
| Colour     | Warm ivory with olive, clay or terracotta chosen because it feels safe; colour spread evenly with no accent hierarchy           | refero #4                                                   |
| Type       | A face chosen because it is safe or common (Inter, Roboto, Arial, system stacks) when the product does not already use it       | design gauntlet; Uncodixfy; visual-independence-governor §9 |
| Type       | One word swapped into italic serif or a new colour to look tasteful; serif headline with system sans as a shortcut to "premium" | refero #4; Uncodixfy                                        |
| Type       | Eyebrow labels in small uppercase with letter-spacing as decoration                                                             | Uncodixfy                                                   |
| Layout     | Cards as the default container; cards in cards; three equal cards in a row; metric-card grids first                             | refero #2; Seven-Lens lens 4; Uncodixfy                     |
| Layout     | Arbitrary bento grids; every section in the same rhythm; everything centred with no tension                                     | Taste Gauntlet Judge B; refero                              |
| Layout     | Left text plus right image hero by reflex; hero sections inside app screens                                                     | refero; Uncodixfy                                           |
| Decoration | Glass shells, glowing orbs, blobs, blur haze, decorative 3D, conic donuts                                                       | Taste Gauntlet Judge B; Uncodixfy                           |
| Decoration | A coloured side stripe that means nothing; decorative `01 / 02 / 03` numbering; emoji as icons                                  | refero #5, #6; design gauntlet                              |
| Decoration | Fake charts, fake dashboards, CSS drawn in place of the real photo or product the reference relies on                           | Uncodixfy; refero #9                                        |
| Motion     | Motion that explains nothing; parallax because it exists; every heading revealed the same way; hover-only information           | Taste Gauntlet laws 04, 05, Judge B; the Extractor          |
| Copy       | delve, foster, robust, bespoke, seamless, empower, transformative, elevate, unleash, next-gen                                   | design gauntlet; taste-skill                                |
| Copy       | "Get started" or "Learn more" where a verb and object would say what happens; slogans doing the job of explanation              | Landing Page Director, CTA doctrine                         |
| Truth      | Invented customers, testimonials, logos, figures, awards, press or urgency; stock photographs passed off as the client's        | Digital Principles; Landing Page Director; taste-skill §6   |
| Truth      | The same trust block, CTA or fact twice on one screen                                                                           | design gauntlet; the Extractor                              |
| Process    | Averaging strong references into a safe middle; changing what a reference's colour, radius or component is for                  | refero #7, #8                                               |
| Process    | Copying a reference site's code, copy, pictures, logo or signature effect                                                       | taste-skill §6; Landing Page Director; replica-skill        |
| Brand      | A raster image as the master logo (rule in `brand-kit.md`)                                                                      | PARÉ quality law                                            |

## Rulings where the sources disagree

Status: **owner** means Bambu ruled it; **proposed** means it stands until he rules.

1. **Corners (proposed).** The design gauntlet's zero-hard-edge ovals are one house option, not a law. Geometry is chosen per brand in stage 03 from the locked references.
2. **Cards (proposed).** refero's card test decides: if removing border, shadow, background and radius hurts neither use nor understanding, it is not a card.
3. **Calm editorial look (proposed).** Serif display with warm paper or pastels only when `references.md` answers refero's four questions: why editorial, why serif, why these colours, which references.
4. **Fonts (proposed).** No fixed replacement list. Type comes from the brief and the locked references in stage 03, with its licence recorded.
5. **Motion (proposed).** Motion must explain, orient, confirm or delight. One signature motion system per site, with a reduced-motion version.
6. **Layout tension (proposed).** App and dashboard screens follow Uncodixfy's "keep it normal"; marketing pages follow refero and the locked references.
7. **Dark or light (proposed).** The brief and references decide; neither is a default.
8. **Scores (proposed).** Scores are notes for the next round. The ship checklist below is the gate.
9. **Sample data (proposed).** Missing facts are labelled placeholders such as `[customer quote]`, never invented names or numbers.
10. **Taste skill (owner, 2026-12-08).** Leonxlnx's taste skill is adapted for generating options only (`taste-principles.md`); it never judges.

## Ship checklist

One fail is a hold. No average covers a fail. Stage 07's reviewer records each row in `{run}/07_gauntlet/gauntlet.md`.

| Check                | Passes when                                                                                                                                                                          |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Brief                | `{run}/01_grill/check.md` passes; unknowns are marked unknown                                                                                                                        |
| References           | 2 to 4 named, fetchable references with jobs; one primary direction kept                                                                                                             |
| Distinct             | visual-independence-governor sections 4 and 5 pass, recorded in `{run}/03_references/references.md`                                                                                  |
| Clarity              | A fresh visitor answers what is this, who is it for and what to do next within about 2 seconds                                                                                       |
| Bans                 | Nothing from the hard-ban table without a written reason                                                                                                                             |
| Two judges           | Taste Gauntlet Judge A (content) and Judge B (visual) both pass, run by a reviewer who did not build it                                                                              |
| Subtraction          | Subtraction Gauntlet verdict PASS, with the quality that stops further removal named                                                                                                 |
| Reference comparison | Holds its own beside the primary reference in a blind comparison; the biggest gap is fixed or accepted by the owner                                                                  |
| Truth                | Every claim, number, quote and logo traces to a source or is a labelled placeholder                                                                                                  |
| Real render          | Screenshots from a real browser at the review sizes, 1440x900 desktop and 390x844 mobile; mobile composed for the thumb, not shrunk; no console errors; no sideways scroll           |
| States               | Loading, empty, error, success, longest and shortest real content                                                                                                                    |
| Accessibility        | Text contrast 4.5:1 (3:1 large); targets 44x44 px; keyboard and visible focus; labels; alt text; reduced motion; 200% zoom holds                                                     |
| Brand kit            | `{run}/05_brand-kit/kit/kit-check.md` and `{run}/05_brand-kit/check.md` both pass                                                                                                    |
| Creative direction   | New brands only: layers 1 and 2 (stage 03), 3 (stage 05), and 4 and 5 (stage 07) each pass at the creative direction contract's thresholds, scored by someone who did not write them |
| Launch assets        | The finished ad cards in `{run}/06_build/ad-cards/` match the kit's sizes, use the kit's logo files and the final copy, and pass the Truth and Bans rows                             |
| Approvals            | Stages 01 to 05 carry the named approver's words in their `check.md`; the owner's yes to launch comes after stage 07, in W4                                                          |
