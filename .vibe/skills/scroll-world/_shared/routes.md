# Routes, and rulings where the sources disagree

Stage 01 picks one route and writes it in `{scroll}/01_brief/route.md` with the owner's words that decided it.

## Layers (default)

The page is distinct scenes. Depth comes from real image layers that move at different rates, text set between planes, and ScrollCraft's device kit (pin, reveal, pan, scrub, pointer). Plates are supplied photos or Nano Banana stills; stage 04 splits them; stage 05 is skipped; stage 06 builds on `vendor/scroll-craft/engine/`.

Choose it for client sites, products, food and drink, services, fundraising and portfolios: nearly everything.

## World

The whole page is one continuous place the camera flies through, scroll driving pre-rendered video with frame-identical seams. Stage 05 makes the clips with the Scroll World pipeline; stage 06 builds on `vendor/scroll-world/references/scrub-engine.js`.

Choose it only when the owner's answer to "one unbroken world, or distinct scenes?" is the unbroken world, in their words. It is the most expensive and most fragile route.

## Hybrid

Layers for the page, with one camera flight for a single beat (usually the peak). Stage 05 runs for that beat only. The flight plays as a ScrollCraft `scrub` act inside the ScrollCraft page; Scroll World's own page engine is for the World route only. The score in stage 02 counts it as one `scrub` device.

## Rulings where the sources disagree

Each ruling is **proposed** until the owner confirms it. Confirmations are recorded in this repository's `DECISIONS/ADR-005-scroll-world-skill.md`, because they change the skill for every project.

1. **Art direction.** Scroll World defaults to a clay diorama; ScrollCraft bans clay as a default and wants photographic unless the brand is illustrated. Ruling: photographic by default. Clay or any illustrated world only when the brief names it.
2. **Continuous chain.** Scroll World is built on one; ScrollCraft says not to chain. Ruling: the route decides (above). No chain unless the owner chose World.
3. **Still images.** ScrollCraft generates stills on kie.ai (Seedream); Scroll World on Higgsfield. Ruling: Nano Banana 3 through `scripts/nano-banana.mjs` is the default for stills and layers, because it returns registered transparent layers and keeps a product consistent (the owner's request, 2026-12-09). Supplied photos come before any generator. kie.ai and Higgsfield stay for video clips in stage 05.
4. **Bans.** ScrollCraft's "Hard rules" table and W5's `quality-bar.md` both list bans. Ruling: inside a W5 run, `quality-bar.md` is the one home for bans and wins where they differ; alone, ScrollCraft's table applies. Either way, no em dash, no scroll cue, no section counters, no text baked into an image, no invented numbers.
5. **Engines.** Both upstreams say never edit the engine. Ruling: kept. Bespoke behaviour goes in the page's own script. Hiding Scroll World's scroll hint and counters (`.sw-hint`, `.sw-copy__num`) from the page stylesheet is theming, not an edit, and is required on World because ruling 4 bans both.
6. **Fingerprint gate.** ScrollCraft's 4-of-6 gate against earlier builds applies to every route, including World.
