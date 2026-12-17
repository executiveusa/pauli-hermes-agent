# Provenance

Where each part of this skill came from, its licence, and what was changed. Checked 2026-12-09.

## Vendored, unchanged except where noted

| Folder | Upstream | Pin | Licence | Changes |
| --- | --- | --- | --- | --- |
| `vendor/scroll-craft/` | https://github.com/nateherkai/scroll-craft, `plugins/nateherk-design/skills/scroll-craft/` | commit `75d81f74e83692add18cd7a8a8e078b8a887a579` (0.3.1, 2026-09-30) | MIT, Copyright (c) 2026 Nate Herk (`vendor/scroll-craft/LICENSE`) | `SKILL.md` renamed `UPSTREAM-SKILL.md` so agents that scan for skills load this skill's router, not two skills. No other change. |
| `vendor/scroll-world/` | https://github.com/executiveusa/pauli-scroll-world, `skills/scroll-world/` (a fork of https://github.com/oso95/scroll-world) | commit `4c34e4a65763aa2dbdf445bfa554d61f93a5e8d4` (2026-08-22) | MIT, Copyright (c) 2026 cyw (`vendor/scroll-world/LICENSE`) | `SKILL.md` renamed `UPSTREAM-SKILL.md`, same reason. No other change. |

The same ScrollCraft commit is the submodule pinned by pauli-scroll-world and the one `Synthia-2026-4.0/upstream/UPSTREAM.md` records, so all three repositories agree on the version.

## ScrollCraft upstream as of 2026-12-09

The owner pointed to https://github.com/nateherkai/scroll-craft again on 2026-12-09. Its `main` is still `75d81f7`, the commit vendored here, and its only tag is `nateherk-design--v0.2.0` (older). It holds no Nano Banana or Gemini code. Every reference, engine and script file in it is vendored above, and each reference is routed from a stage (a test checks this).

Twenty open pull requests from other contributors (numbers 17 and 20 to 38, opened 2026-11-20 to 2026-11-24) are not merged upstream and are not adopted here. Two bear on this skill:
- PR 20 fixes `workspace.mjs` printing nothing when run through a symlink. Not adopted, because vendored files stay unchanged; `_shared/runs.md` and `INSTALL.md` give the workaround (run it through its real path), confirmed on 2026-12-09.
- PR 17 adds Antigravity, Gemini CLI, Windows and Squarespace support to ScrollCraft itself. Not adopted; this skill's own `INSTALL.md` covers Antigravity and Gemini CLI.

## Folded in, not vendored

- **Scroll Studio** (`pauli-scroll-world/skills/scroll-studio/`, same commit): its Craft, World and Hybrid routing is rewritten in `_shared/routes.md`. Its social-media audience engine and the Scroll Media ICM stages are left out; they belong to the social-media system, not to building a site.
- **Left out on purpose:** pauli-scroll-world's `cosmos-studio/` (a video factory server with payment code) and its `01_strategy` to `08_learn` social stages.

## Gemini and Nano Banana facts

Every model id, limit and request shape in `_shared/gemini.md` and `scripts/nano-banana.mjs` was read from Google's documentation on 2026-12-09:

- Image generation guide: https://ai.google.dev/gemini-api/docs/image-generation (served at aistudio.google.com/docs/image-generation)
- Interactions API overview: https://ai.google.dev/gemini-api/docs/interactions
- Interactions API reference: https://ai.google.dev/api/interactions-api

The reference page's model list did not yet name `gemini-nano-banana-3` that day, while the image guide and the overview's supported-model table do. The script therefore lets `$NANO_BANANA_MODEL` or `--model` override the default. Re-read the guide before changing anything in `_shared/gemini.md`.

## The video that started this

"Nano Banana 3 + Claude PRINTS the Most Beautiful Web Designs", Nate Herk | AI Automation, YouTube, 2026-12-08, https://youtu.be/7DuqiSJj5kA, read from its English auto-generated captions on 2026-12-09. What it adds over the public ScrollCraft 0.3.1:

- Nano Banana 3 splits one image into layers (background plus transparent cutouts) that "line up to the pixel", so a hero can be built from a photo without hand masking.
- Single elements can be isolated and recoloured or re-materialed without touching the rest.
- A product or person stays consistent across angles and colourways from a few phone photos; output goes up to 8K.
- The key comes from Google AI Studio and is kept in a `.env` file, never in code.
- The caution it gives: AI-enhanced product shots must still represent the real product.

The video names a newer ScrollCraft that does this, offered through a members' area. That version was not read and nothing from it is here; this skill adds the layer stage itself, from Google's documentation.

## House guardrails

Repository law (`docs/governance/HOUSE-LAW.md`) and, inside a design run, `skills/workflows/w5-web-design/_shared/quality-bar.md` override every vendored file where they conflict. The rulings are in `_shared/routes.md`.
