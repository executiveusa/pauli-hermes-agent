# Nano Banana through the Gemini API

The one home for model ids, the endpoint, limits and cost in this skill. Read from Google's documentation on **2026-12-09** (sources in `../PROVENANCE.md`). Google changes these often: before a run that spends money, re-open https://ai.google.dev/gemini-api/docs/image-generation and update this file in a pull request if anything moved.

## Models

| Name | Model id | Use here |
| --- | --- | --- |
| Nano Banana 3 | `gemini-nano-banana-3` | Default. The only one with native alpha, layer decomposition, object segmentation, depth maps, direct upsampling and 8K. |
| Nano Banana Pro | `gemini-3-pro-image` | Complex instructions, brand consistency and rendered text. No layer features. |
| Nano Banana 2.1 | `gemini-nano-banana-2.1` | Faster, cheaper drafts up to 4K. No layer features. |
| Nano Banana 2 Lite | `gemini-3.1-flash-lite-image` | Cheapest, fastest; weak with several references or multi-turn edits. |

`scripts/nano-banana.mjs` uses `gemini-nano-banana-3` unless `$NANO_BANANA_MODEL` or `--model` says otherwise. Layer commands (`decompose`, `segment`, `upscale`, `depth`, transparent `generate`) need Nano Banana 3.

## Endpoint and key

- `POST https://generativelanguage.googleapis.com/v1beta/interactions` with header `x-goog-api-key`. The layer features need `v1beta`.
- Body: `model`, `input` (a string, or a list of `{"type":"image","mime_type":...,"data":<base64>}` and `{"type":"text","text":...}` blocks), `response_format` (`type: image`, `mime_type`, `aspect_ratio`, `image_size`, `background`), `generation_config` (`thinking_level`; `image_config.task: "upscale"` for upsampling), `store`.
- Images come back in `steps[]` whose `type` is `model_output`, as `content[]` blocks of `type: image` with base64 `data`. Several images arrive in z-order.
- Key: `$GEMINI_API_KEY` from the environment or a vault, else the nearest git-ignored `.env` above the folder the script runs in (run it from the target project's root). No other variable is read. Setup in `../INSTALL.md`.
- Official SDKs (`google-genai` for Python 2.3.0+, `@google/genai` for JavaScript 2.3.0+) expose the same call as `client.interactions.create(...)`; the script uses plain `fetch` so no agent needs an install.

## Storage

The Interactions API stores each request by default (55 days on the paid tier, 1 day on the free tier) so it can be continued later. Client photos should not sit there, so the script sends `store: false` unless `--store` is passed.

## What each command does, and its rules

**generate.** Text, or text plus up to 14 reference images. Keeps up to 4 characters and 10 objects consistent in one workflow. `--bg transparent` returns an RGBA PNG. For transparency, describe only the subject; "white background" or "solid background" in the prompt leaves fringes.

**edit.** Change material, colour, light or style of an image. An RGBA input keeps its alpha when `--bg transparent` is set. For a precise area, Google also offers hard-mask edits (`image_metadata` marking a `base_image` and a `mask`); the script does not wrap that yet.

**decompose.** One image in, 3 to 6 full-canvas PNG layers out in one call. Layer 0 is the background with the subjects removed and inpainted; layers 1 to N are each named element on transparency, at its original position and scale. Rules from Google:
- Match the source's aspect ratio (the script reads it from the file and warns if the source is off a supported ratio; crop it first).
- Name each layer explicitly ("the woman in the red dress and the rock she stands on"), never "split into layers".
- Leave `background` unset and ask for PNG, or layer 0 comes back transparent or as JPEG.
- Use `high` thinking; allow several minutes (the script waits 600 s).

**segment.** Cut one or more named objects onto transparency, either in place (for compositing back) or `--centered` (for a standalone product cutout). In a crowded scene, send the clean image first and a copy with a bold red box around the target second, and ask for the boxed object from image 1 (do this with `edit`).

**upscale.** 1 to 14 images, no text, no aspect ratio, `--size 2K|4K|8K`. 8K needs a 2K-tier input (long side at least 4096 px, or more than 2048 patches of 32x32 px); go 2K first, then 8K. The script refuses a too-small input before spending.

**depth.** A metric depth map as a rainbow gradient (black 0 m to white at infinity). Useful to decide which plane is near and far, and how fast each should move.

## Sizes

Resolution tiers are by area. Common rows for Nano Banana 3:

| Ratio | 1K | 2K | 4K | 8K |
| --- | --- | --- | --- | --- |
| 16:9 | 1344x756 | 2720x1530 | 5440x3060 | 10880x6120 |
| 9:16 | 756x1344 | 1530x2720 | 3060x5440 | 6120x10880 |
| 3:4 | 864x1152 | 1752x2336 | 3504x4672 | 7008x9344 |
| 4:5 | 895x1120 | 1817x2272 | 3634x4544 | 7268x9088 |
| 1:1 | 1024x1024 | 2048x2048 | 4096x4096 | 8192x8192 |

Write `K` in capitals; lowercase is rejected. Supported ratios: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9, 1:4, 4:1, 1:8, 8:1.

## Cost

Output is billed in image tokens per image, by tier: 1K 1,120; 2K 1,680; 4K 3,780; 8K 11,340. Each upsampled input image also counts 1,120 input tokens, and thinking tokens are billed. Google's price per token is on its pricing page; look it up on the day, multiply by the plan in `{scroll}/02_score/asset-plan.md`, and record the figure. Do not write a price from memory.

## Errors

- `400 INVALID_ARGUMENT`: the request broke a rule above (lowercase size, text with upscale, transparent JPEG, ratio with upscale, 8K from a small input). Fix the request; do not retry it unchanged.
- `429` or `5xx`: wait a minute and retry once. A second failure stops the stage and is recorded in its `check.md`. Every retry counts against the asset plan.
- No image in the answer, or a refusal: the prompt or input was blocked. Read the text the API returned in the script's error, change the prompt or the input, and say what changed in `assets.json`.
- A split that comes back short (the script warns): do not build on it. Name the missing layer more plainly and split again, or lift it with `segment`.
- A timeout: raise `--timeout`; layer splits and 4K or 8K work can take several minutes.

## Limits worth knowing

- Every output carries a SynthID watermark.
- The model may return a different number of images than asked; the script warns when a split comes back short.
- `temperature`, `top_p` and `max_output_tokens` do not steer image output; leave them out.
- Best prompt languages include English and es-MX.
