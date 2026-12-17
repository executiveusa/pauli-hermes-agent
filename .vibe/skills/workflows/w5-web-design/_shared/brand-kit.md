# Brand kit and launch pack

What stage 05 must deliver for every product, so it can launch without a designer redoing files.

## Where the tool and its rules live

The generator and its checker live in the owner's brand kit repository (PARÉ), https://github.com/executiveusa/brand-kit-builder-, folder `kits/launch-kit/`. Its `README.md` is the one home for the commands, the input fields, the full list of files and sizes (with the Meta and Google pages they were read from), the redraw steps and the paths for a W5 run. Read it there; do not copy its tables here. The governing-idea and distinctiveness layers are `studio/_system/contracts/CREATIVE_DIRECTION.md` in the same repository. Use branch `launch-kit` until the launch kit pull request merges, then `main`, and record the commit in `{run}/05_brand-kit/kit/kit-check.md`. If that repository is unreachable, stop the stage and tell the owner; do not hand-draw a substitute kit.

## Master logo rule

The master logo is vector: filled shapes only (paths, or rect, circle, ellipse and polygon), no embedded raster image, no live text, no strokes. A generated raster image is never the master (PARÉ quality law). This rule is repeated in the README on purpose, because each repository must stand alone; for this workflow, this file is its home. When the client has original artwork, use it; when only a small raster exists, redraw it as described in the README and leave it unapproved until the person who approves the logo (quality-bar.md, Authority) compares it with the original.

## What the kit covers

Logo lockups in four colour versions as SVG, PDF and PNG; web and app icons; colour and type files; social images; Meta and Google ad cards; a short guide and a contact sheet. Sizes were read on 2026-12-08; check them again before a paid campaign.

Ad cards are templates: brand colour, logo and a headline from stage 04's headings, finished in stage 06 from the final copy. Uploading and spending follow the Authority section of `quality-bar.md`.

## Check

The kit's own checker writes `kit-check.md` (vector master, every lockup in every colour version, every required file at its size, contrast pairs, font licences, where the logo came from). The owner's approval of the logo is stage 05's `check.md`.
