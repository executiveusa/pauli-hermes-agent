# Prompt patterns for plates, splits and variants

Starting points, not house style. Fill the brackets from the brief and the layer contract; keep the style preamble verbatim across a run. The patterns follow Google's Nano Banana prompting guide and layer notes (sources in `../PROVENANCE.md`) and ScrollCraft's compositing rules (`../vendor/scroll-craft/references/hero-depth.md`). Commands and flags are in `../scripts/nano-banana.mjs`.

## Plates

A plate is made to be split later, so compose for the planes, not for a finished poster.

```
[style preamble]

[Scene in one sentence, from the beat it serves.] [Camera: e.g. wide-angle, eye level, 35mm.]
The [focal subject] stands clear of the background, with visible space behind it, and rests on
[the support it shares with the ground: rock, counter, plinth]. [Near foreground element] frames
the [left/right/lower] edge without covering the subject. Leave open [sky/wall/space] above the
subject for a headline. No text, letters or logos in the image. [Ratio and phone or desktop.]
```

- Describe what should be there instead of what should not ("an empty terrace at dawn", not "no people").
- Product shots follow Google's product template: a studio-lit photograph of [product] on [surface], [lighting setup] to [purpose], camera angle [type] to show [feature], sharp focus on [detail].
- Pass the owner's product or person photos as `--ref`; say which image is which ("Image 1 is the real tin; keep its label and colours exactly").

## Consistency

For one product or person across scenes and angles (the video's "same character, different outfits"; a product in several colourways):

- Keep one multi-turn thread per subject, or pass the earlier approved results back as `--ref` on each new call.
- Ask for one change at a time: "Same tin, same label, now seen from 45 degrees to the left. Keep everything about the tin unchanged."
- To preserve a face or a logo through an edit, describe it in detail in the prompt along with the change.
- A colourway or outfit that does not exist yet is a concept image under `truth.md`.

## Splits

Name every plane, back to front. The script writes the documented decompose wording around these names.

- Person in a landscape (the far mountains and sky become layer 0 by themselves): `--layer "the rocks in the middle distance"`, `--layer "the woman in the red dress together with the rock she stands on"`, `--layer "the mist and grass in the near foreground"`.
- Product on a surface: `--layer "the tin with its contact shadow"`, `--layer "the loose tea leaves in the foreground"`.
- Food or drink: `--layer "the cup and saucer with the steam"`, `--layer "the garnish and spoon in the foreground"`.
- Keep what must move together in one layer (a person and what they stand on), or the contact point floats.
- Glass, smoke, steam and soft shadow: say "semi-transparent in the alpha channel" for that element.
- In a crowded scene, mark the target with a red box on a copy and use `edit` with both images (see `gemini.md`, segment).

## Variants

Change one layer and leave the rest alone, so the page can cross-fade just that element by scroll:

```
node <skill>/scripts/nano-banana.mjs edit "Turn this sky into a warm golden-hour sky. Keep the horizon line, framing and every edge exactly as they are." --in layers/hero/hero-0.png --out layers/hero --name sky-dusk
node <skill>/scripts/nano-banana.mjs edit "Change only the dress to deep emerald silk. Keep the silhouette, folds, pose and transparency intact." --in layers/hero/hero-2.png --bg transparent --out layers/hero --name dress-emerald
node <skill>/scripts/nano-banana.mjs edit "Turn on warm lights inside the house windows. Change nothing else." --in layers/hero/hero-1.png --bg transparent --out layers/hero --name lights-on
```

Re-run `check_layers.py` with the variant in place of its base layer before the page uses it.
