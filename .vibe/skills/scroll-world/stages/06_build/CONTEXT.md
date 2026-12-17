# 06_build - build the page

One job: build the scored page as real HTML in the target project, on an untouched engine, with the layers moving as planned on desktop, phone and with motion reduced.

Paths and the verdict format: `skills/scroll-world/_shared/runs.md`.

## Inputs

- Working (this run): `{scroll}/02_score/score.md`, `{scroll}/04_layers/layers.json`, `{scroll}/05_motion/clips.md` when it exists
- Working (this run): `{scroll}/01_brief/BRIEF.md` for copy; inside a W5 run, `{run}/04_wireframe/contract.md` and the brand kit instead
- Reference (every run): `skills/scroll-world/_shared/routes.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/approved-collection.md` (sections "5. Make the entire page specific to its visitor" and "6. Art-direct and verify the mobile scene separately")
- Reference (Layers or Hybrid): `skills/scroll-world/vendor/scroll-craft/UPSTREAM-SKILL.md` (section "Step 4: Build the page" and the "Hard rules" table)
- Reference (Layers or Hybrid): `skills/scroll-world/vendor/scroll-craft/references/template.html`
- Reference (Layers or Hybrid): `skills/scroll-world/vendor/scroll-craft/references/taste.md`
- Reference (Layers or Hybrid): `skills/scroll-world/vendor/scroll-craft/references/hero-depth.md` (sections "Choreograph restrained motion" and "Art-direct mobile separately")
- Reference (World only): `skills/scroll-world/vendor/scroll-world/references/scrub-engine.js` (its usage header) and `skills/scroll-world/vendor/scroll-world/references/index-template.html`

Do NOT load: the Gemini notes, the generator scripts, other runs.

## Process

1. Copy the engine the route needs into the project unchanged: `vendor/scroll-craft/engine/scrollcraft.js` and `.css` for Layers and Hybrid (Hybrid's flight is a `scrub` act with `data-sc-scrub`), `vendor/scroll-world/references/scrub-engine.js` for World only. Record their hashes.
   On World, Scroll World's engine draws a scroll hint and `01 / 06` counters, both banned. Hide them from the page's own stylesheet (`.sw-hint, .sw-copy__num { display: none; }`); the engine shows its hint even when `hint` is empty. That is theming, not an edit.
2. Write semantic HTML: real headings, paragraphs, links and reading order. All copy is text, none of it in an image. Inside a W5 run, write the copy from the contract and run it through `skills/human-voice/SKILL.md` and `skills/stop-slop/SKILL.md`.
3. Stack each scene's layers from `layers.json` in z-order, each a positioned image driven by the shared scroll progress with `transform` and `opacity` only. Set the headline between the planes the plan names. Keep shared contact points pinned.
4. Theme with tokens from the brand kit; never edit the engine. The signature move is the page's own script. Where the score uses a layer variant (dusk sky, lights on, another colourway), stack it on its base layer and cross-fade it by scroll progress in the page's script, so only that element changes. Pointer response on fine pointers is optional and additive; never pointer lock.
5. Build the phone composition from the phone stacks, with its own crop, order and travel. Under `prefers-reduced-motion`, show a complete static composition with the depth still visible and no extra pinned scroll.
6. Load each scene's layers together before swapping out its poster, so no half-built scene ever shows.

## Outputs

- the page in the target project at the path its stack uses
- `pages.md` (URL or local path, the target project's commit, the route, the engine hashes, and the builder: person, or agent with model and session or run id) -> `{scroll}/06_build/`, and inside a W5 run also `{run}/06_build/pages.md`

## Check

Anyone can run this check: the page serves locally with no console errors, the engine files' hashes match the vendored ones, no image holds page copy, no scroll hint or section counter shows, and reduced motion shows every beat. Write `{scroll}/06_build/check.md`: `pass` with who ran it, or `fail: <which item>`. Whether it is any good is stage 07's question.
