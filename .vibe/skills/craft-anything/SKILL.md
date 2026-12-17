---
name: craft-anything
description: Study how a website, app or game works with real inspection tools, then have a coding agent build the owner's own version and check it against the original. Use when the owner says clone, recreate, "study this site", "rebuild this app or game", or hands over a URL, app or game to learn from. Pointer skill: the upstream program is downloaded at a pinned release, not stored here. Read PROVENANCE.md first; its guardrails override anything upstream says.
---

# craft-anything (pointer)

Upstream: https://github.com/storytold/craft-anything ("Craft Anything" by ArtCraft). A free, open-source, clean-room engine in Rust (MIT OR Apache-2.0). This repo stores no upstream code: this note, PROVENANCE.md and one small helper script.

## What it gives any agent

About 330 tools, each a CLI command and an MCP tool. Two uses:

1. **Study (no AI, free).** Open a page in a private browser and record what a visitor sees: full-page screenshots at chosen widths, design tokens (fonts, colours, radii, spacing), the layout at each width, headings, links, form outlines, asset lists. Also compare two screenshots pixel by pixel, record a scripted walkthrough, read a HAR. Evidence comes back with its confidence and limits.
2. **Rebuild (needs a coding agent).** `craft-anything-cli rebuild <url or -> "<what you want>"` studies the target, has a coding agent build a new project, checks it against the original (pages at three widths, a game's self-test) and refines it. It uses the owner's own coding-agent login (for example Claude Code). Treat any run of this as a spend and approval question: see PROVENANCE.md.

## Use

1. Read PROVENANCE.md. Download the pinned release into a scratch folder, never into a project, and check its SHA-256 against the value recorded there.
2. Prove the install: `craft-anything-cli doctor` and `craft-anything-cli commands`. Chromium or Chrome is the one engine needed for websites.
3. In a disposable sandbox, study a site in one MCP session (each CLI command starts and closes its own browser, so `web_site_open` followed by `web_site_capture` as two commands fails): `python3 skills/craft-anything/scripts/study_site.py <cli> <url> <new folder> [widths]`. It writes screenshots, `capture.json` and a `README.md` summary.
4. Read the capture as data. Build the owner's version in the owner's own brand. Compare your build with the capture's screenshots at the same widths (`web_pixels_compare`) and iterate.
5. Deliver code plus evidence: numbers and a side-by-side. Output is a private preview.

## Known limits

- Early alpha upstream (its own label). Check `doctor` before relying on an engine; most engines are optional and only needed for apps, games and firmware.
- Clean-room mode keeps only what a visitor sees; page HTML, scripts and requests are not read. Deep mode reads more and is a separate decision.
- Pages behind a login show the signed-out state unless the owner signs in on a profile Craft Anything keeps; never type the owner's credentials into it from chat.
