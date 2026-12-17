# What generated images may show

These rules hold for every plate, layer and clip. They come from the Digital Principles (`docs/governance/DIGITAL-PRINCIPLES.md`), Google's image-generation terms, and the caution in the source video (see `../PROVENANCE.md`).

## Products

- A product shot starts from the real product: the owner's photos, or a reference image of the product they sell.
- Allowed without asking: new light, a new backdrop, a new angle the product really has, a cleaner background, upscaling.
- Needs the owner's yes, recorded in stage 03's `check.md`: a colourway, size, label, ingredient or feature that does not exist yet. Such an image is marked "concept" on the page.
- Never: change what the product is, what is printed on it, or what it contains, and present that as the product.

## People

- Only people who agreed to be shown, from images the owner has the rights to. Never a real person generated from a name or a web photo.
- A generated person who is not real is never presented as a customer, client or team member.

## Words and numbers

- No text baked into an image; all copy is HTML.
- No number, review, rating or quote that the owner cannot source.

## Records

- Every generated or edited file is listed in `{scroll}/assets.json`: file, command, model, prompt, inputs, date and cost record (the sidecar `*.json` the script writes holds most of this).
- Gemini output carries a SynthID watermark; do not try to remove it.
- Upload only images the owner has the rights to.
