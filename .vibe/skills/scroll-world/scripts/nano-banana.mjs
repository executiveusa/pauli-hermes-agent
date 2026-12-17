#!/usr/bin/env node
/**
 * nano-banana.mjs: make and split scroll-site image layers with Google's Nano Banana
 * image models through the Gemini Interactions API. Node 18+, no dependencies.
 *
 *   POST https://generativelanguage.googleapis.com/v1beta/interactions
 *   header x-goog-api-key: $GEMINI_API_KEY
 *
 * Facts, limits and the date they were checked: ../_shared/gemini.md
 *
 * COMMANDS
 *   generate  "<prompt>" --out DIR [--ref img ...] [--ar 16:9] [--size 2K] [--bg auto|transparent|opaque]
 *   edit      "<prompt>" --in img [--in img ...] --out DIR [--ar ...] [--size ...] [--bg ...]
 *   decompose --in img --layer "<what>" [--layer "<what>" ...] --out DIR   (2 to 5 --layer, plus the background = 3 to 6 layers)
 *   segment   --in img --object "<what>" [--object "<what>" ...] --out DIR [--centered]
 *   upscale   --in img [--in img ...] --out DIR [--size 2K|4K|8K]
 *   depth     --in img --out DIR
 *
 * COMMON FLAGS
 *   --model ID        default $NANO_BANANA_MODEL, else gemini-nano-banana-3
 *   --thinking LEVEL  minimal | medium | high (decompose, segment and depth default to high)
 *   --name PREFIX     file prefix inside --out (default: the command name)
 *   --timeout SEC     default 600; layer splits and 4K/8K can take minutes
 *   --dry-run         print the request with image data cut short, send nothing, need no key
 *   --force           decompose or segment a source whose shape is off every supported ratio
 *                     (otherwise refused before spending; crop the source instead)
 *   --store           let Google keep the interaction (default off: store=false, because
 *                     client photos would otherwise sit in the project's logs; see gemini.md)
 *
 * Output: PREFIX-0.png, PREFIX-1.png ... in the order the API returns them (z-order for
 * decompose: 0 is the inpainted background), plus PREFIX.json with the model, prompt,
 * settings, interaction id and file list. The key is never printed or written.
 *
 * KEY: GEMINI_API_KEY from the environment, else from the nearest .env walking up from the
 * current folder (run it from the target project's root). Never pass it as a flag; never commit it.
 */

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';

const ENDPOINT = 'https://generativelanguage.googleapis.com/v1beta/interactions';
const DEFAULT_MODEL = 'gemini-nano-banana-3';
const RATIOS = ['1:1', '2:3', '3:2', '3:4', '4:3', '4:5', '5:4', '9:16', '16:9', '21:9', '1:4', '4:1', '1:8', '8:1'];
const SIZES = ['1K', '2K', '4K', '8K'];
const THINKING = ['minimal', 'medium', 'high'];
const BACKGROUNDS = ['auto', 'transparent', 'opaque'];

function fail(message) {
  console.error(`nano-banana: ${message}`);
  process.exit(1);
}

// ------------------------------------------------------------------ args ----
function parseArgs(argv) {
  const [command, ...rest] = argv;
  const opts = { command, positional: [], in: [], ref: [], layer: [], object: [] };
  const lists = new Set(['in', 'ref', 'layer', 'object']);
  const flags = new Set(['dry-run', 'centered', 'store', 'force']);
  for (let i = 0; i < rest.length; i++) {
    const arg = rest[i];
    if (!arg.startsWith('--')) {
      opts.positional.push(arg);
      continue;
    }
    const key = arg.slice(2);
    if (flags.has(key)) {
      opts[key] = true;
      continue;
    }
    const value = rest[++i];
    if (value === undefined) fail(`--${key} needs a value`);
    if (lists.has(key)) opts[key].push(value);
    else opts[key] = value;
  }
  return opts;
}

// ------------------------------------------------------------------- key ----
function findEnvFile(start) {
  let dir = path.resolve(start);
  for (let i = 0; i < 8; i++) {
    const candidate = path.join(dir, '.env');
    if (fs.existsSync(candidate)) return candidate;
    const parent = path.dirname(dir);
    if (parent === dir) break;
    dir = parent;
  }
  return null;
}

function readKey() {
  if (process.env.GEMINI_API_KEY) return process.env.GEMINI_API_KEY;
  const file = findEnvFile(process.cwd());
  if (!file) return null;
  for (const line of fs.readFileSync(file, 'utf8').split(/\r?\n/)) {
    const match = line.match(/^\s*(?:export\s+)?(GEMINI_API_KEY)\s*=\s*(.*)\s*$/);
    if (match && match[2]) return match[2].replace(/^['"]|['"]$/g, '');
  }
  return null;
}

// ----------------------------------------------------------------- image ----
function mimeOf(file) {
  const ext = path.extname(file).toLowerCase();
  if (ext === '.png') return 'image/png';
  if (ext === '.jpg' || ext === '.jpeg') return 'image/jpeg';
  if (ext === '.webp') return 'image/webp';
  fail(`${file}: use a .png, .jpg or .webp file`);
}

// Width and height from the file header, so the aspect ratio can match the source.
function sizeOf(file) {
  const b = fs.readFileSync(file);
  if (b.length > 24 && b.readUInt32BE(0) === 0x89504e47) return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
  if (b[0] === 0xff && b[1] === 0xd8) {
    let i = 2;
    while (i < b.length - 9) {
      if (b[i] !== 0xff) {
        i++;
        continue;
      }
      const marker = b[i + 1];
      const length = b.readUInt16BE(i + 2);
      if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker))
        return { w: b.readUInt16BE(i + 7), h: b.readUInt16BE(i + 5) };
      i += 2 + length;
    }
  }
  if (b.toString('ascii', 0, 4) === 'RIFF' && b.toString('ascii', 8, 12) === 'WEBP') {
    const chunk = b.toString('ascii', 12, 16);
    if (chunk === 'VP8X') return { w: 1 + b.readUIntLE(24, 3), h: 1 + b.readUIntLE(27, 3) };
    if (chunk === 'VP8L') {
      const bits = b.readUInt32LE(21);
      return { w: (bits & 0x3fff) + 1, h: ((bits >> 14) & 0x3fff) + 1 };
    }
    if (chunk === 'VP8 ') return { w: b.readUInt16LE(26) & 0x3fff, h: b.readUInt16LE(28) & 0x3fff };
  }
  return null;
}

function nearestRatio(size) {
  const target = size.w / size.h;
  let best = RATIOS[0];
  let bestError = Infinity;
  for (const ratio of RATIOS) {
    const [a, b] = ratio.split(':').map(Number);
    const error = Math.abs(Math.log(a / b / target));
    if (error < bestError) [best, bestError] = [ratio, error];
  }
  return { ratio: best, error: bestError };
}

function imageBlock(file) {
  if (!fs.existsSync(file)) fail(`${file} not found`);
  return { type: 'image', mime_type: mimeOf(file), data: fs.readFileSync(file).toString('base64') };
}

// --------------------------------------------------------------- prompts ----
function decomposePrompt(layers) {
  const parts = [
    '(1) the clean, fully inpainted background with all foreground subjects and text removed',
    ...layers.map((what, i) => `(${i + 2}) ${what} isolated at its exact original position and size on a transparent background`),
  ];
  return (
    `Decompose this image into ${parts.length} separate full-canvas registered layers, ` +
    'keeping every element at its EXACT original pixel coordinates and scale ' +
    '(do not re-center, enlarge, or crop any layer): ' +
    parts.slice(0, -1).join(', ') +
    ', and ' +
    parts[parts.length - 1] +
    '.'
  );
}

function segmentPrompt(objects, centered) {
  const placement = centered
    ? 'Center each isolated object on the canvas with even transparent margins and preserve all fine details.'
    : 'Keep each object at its original canvas position and scale on a transparent background, with its lighting and edge detail.';
  if (objects.length === 1)
    return `Segment and extract only ${objects[0]} onto a transparent background. ${placement} Remove all other objects and the background.`;
  const list = objects.map((what, i) => `(${i + 1}) ${what}`).join(', ');
  return `Extract ${objects.length} separate full-canvas transparent cutouts from this image, returning one image per object in order: ${list}. ${placement}`;
}

const DEPTH_PROMPT =
  'Produce a metric depth map of this image using a continuous rainbow gradient: black at 0m, dark red at 0.38m, ' +
  'red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, ' +
  'cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink ' +
  'at 50m, and white at infinity. Blend depth smoothly without original colors, textures, or shadows. For ' +
  'transparent surfaces like glass, ignore them and predict the depth of the scene behind them.';

// ---------------------------------------------------------------- request ---
function checkChoice(name, value, allowed) {
  if (value !== undefined && !allowed.includes(value)) fail(`--${name} must be one of ${allowed.join(', ')}`);
}

function buildRequest(opts) {
  const model = opts.model || process.env.NANO_BANANA_MODEL || DEFAULT_MODEL;
  checkChoice('ar', opts.ar, RATIOS);
  checkChoice('size', opts.size, SIZES);
  checkChoice('bg', opts.bg, BACKGROUNDS);
  checkChoice('thinking', opts.thinking, THINKING);

  const format = { type: 'image', mime_type: 'image/png' };
  if (opts.size) format.image_size = opts.size;
  let input;
  let prompt = null;
  let thinking = opts.thinking;

  const matchSource = (file) => {
    if (opts.ar) return opts.ar;
    const size = sizeOf(file);
    if (!size) fail(`could not read the size of ${file}; pass --ar`);
    const { ratio, error } = nearestRatio(size);
    if (error > 0.03) {
      const message = `${file} is ${size.w}x${size.h}; nearest supported ratio is ${ratio}. Crop the source to ${ratio} first or the layers will not register.`;
      if (!opts.force) fail(`${message} (--force sends it anyway)`);
      console.error(`nano-banana: warning: ${message}`);
    }
    return ratio;
  };

  switch (opts.command) {
    case 'generate': {
      prompt = opts.positional[0];
      if (!prompt) fail('generate needs a prompt');
      input = opts.ref.length ? [...opts.ref.map(imageBlock), { type: 'text', text: prompt }] : prompt;
      if (opts.ar) format.aspect_ratio = opts.ar;
      if (opts.bg) format.background = opts.bg;
      break;
    }
    case 'edit': {
      prompt = opts.positional[0];
      if (!prompt || !opts.in.length) fail('edit needs a prompt and at least one --in image');
      input = [...opts.in.map(imageBlock), { type: 'text', text: prompt }];
      if (opts.ar) format.aspect_ratio = opts.ar;
      if (opts.bg) format.background = opts.bg;
      break;
    }
    case 'decompose': {
      if (opts.in.length !== 1) fail('decompose takes exactly one --in image');
      if (opts.layer.length < 2 || opts.layer.length > 5)
        fail('decompose needs 2 to 5 --layer descriptions (the background is added as layer 0, for 3 to 6 layers in all)');
      if (opts.bg && opts.bg !== 'auto') fail('decompose must leave --bg unset or auto, or layer 0 loses its pixels');
      prompt = decomposePrompt(opts.layer);
      input = [imageBlock(opts.in[0]), { type: 'text', text: prompt }];
      format.aspect_ratio = matchSource(opts.in[0]);
      format.image_size ??= '2K';
      thinking ??= 'high';
      break;
    }
    case 'segment': {
      if (opts.in.length !== 1 || !opts.object.length) fail('segment needs one --in image and at least one --object');
      prompt = segmentPrompt(opts.object, opts.centered);
      input = [imageBlock(opts.in[0]), { type: 'text', text: prompt }];
      format.background = 'transparent';
      format.image_size ??= '2K';
      if (!opts.centered) format.aspect_ratio = matchSource(opts.in[0]);
      thinking ??= opts.object.length > 1 ? 'high' : undefined;
      break;
    }
    case 'upscale': {
      if (!opts.in.length || opts.in.length > 14) fail('upscale takes 1 to 14 --in images and no prompt');
      if (opts.ar) fail('upscale keeps each image\'s own ratio; drop --ar');
      if (thinking) fail('thinking has no effect on upscale; drop --thinking');
      input = opts.in.map(imageBlock);
      format.image_size ??= '4K';
      if (format.image_size === '8K') {
        for (const file of opts.in) {
          const size = sizeOf(file);
          const patches = size ? Math.ceil(size.w / 32) * Math.ceil(size.h / 32) : 0;
          if (size && patches <= 2048 && Math.max(size.w, size.h) < 4096)
            fail(`${file} is ${size.w}x${size.h}; 8K needs a 2K-tier input. Upscale it to 2K first, then that result to 8K.`);
        }
      }
      break;
    }
    case 'depth': {
      if (opts.in.length !== 1) fail('depth takes exactly one --in image');
      prompt = DEPTH_PROMPT;
      input = [imageBlock(opts.in[0]), { type: 'text', text: prompt }];
      format.image_size ??= '2K';
      thinking ??= 'high';
      break;
    }
    default:
      fail('command must be one of: generate, edit, decompose, segment, upscale, depth (see the header of this file)');
  }

  const body = { model, input, response_format: format, store: Boolean(opts.store) };
  const generation = {};
  if (thinking) generation.thinking_level = thinking;
  if (opts.command === 'upscale') generation.image_config = { task: 'upscale' };
  if (Object.keys(generation).length) body.generation_config = generation;
  return { body, prompt, model };
}

function redact(body) {
  return JSON.parse(
    JSON.stringify(body, (key, value) => (key === 'data' && typeof value === 'string' ? `<${value.length} base64 chars>` : value)),
  );
}

// ----------------------------------------------------------------- send ----
async function send(body, key, timeoutSec) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutSec * 1000);
  try {
    const response = await fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'content-type': 'application/json', 'x-goog-api-key': key },
      body: JSON.stringify(body),
      signal: controller.signal,
    });
    const text = await response.text();
    if (!response.ok) fail(`API ${response.status}: ${text.slice(0, 800)}`);
    return JSON.parse(text);
  } catch (error) {
    if (error.name === 'AbortError') fail(`no answer after ${timeoutSec}s; raise --timeout (splits and 4K/8K can take minutes)`);
    throw error;
  } finally {
    clearTimeout(timer);
  }
}

function imagesFrom(interaction) {
  const images = [];
  for (const step of interaction.steps || []) {
    if (step.type !== 'model_output') continue;
    for (const block of step.content || []) if (block.type === 'image' && block.data) images.push(block);
  }
  return images;
}

// ------------------------------------------------------------------ main ----
const opts = parseArgs(process.argv.slice(2));
const { body, prompt, model } = buildRequest(opts);

if (opts['dry-run']) {
  console.log(JSON.stringify({ endpoint: ENDPOINT, body: redact(body) }, null, 2));
  process.exit(0);
}

if (!opts.out) fail('--out DIR is required');
const key = readKey();
if (!key) fail('no GEMINI_API_KEY in the environment or a .env file. Get one at Google AI Studio and keep it out of the repository.');

const started = new Date();
const interaction = await send(body, key, Number(opts.timeout || 600));
const images = imagesFrom(interaction);
if (!images.length) fail(`the API answered with no image. Interaction ${interaction.id || '(no id)'}; status ${interaction.status || 'unknown'}.`);

fs.mkdirSync(opts.out, { recursive: true });
const prefix = opts.name || opts.command;
const files = images.map((block, i) => {
  const ext = block.mime_type === 'image/jpeg' ? '.jpg' : '.png';
  const file = path.join(opts.out, `${prefix}-${i}${ext}`);
  fs.writeFileSync(file, Buffer.from(block.data, 'base64'));
  return { file: path.basename(file), mime_type: block.mime_type };
});

const record = {
  command: opts.command,
  model,
  endpoint: ENDPOINT,
  interaction_id: interaction.id || null,
  status: interaction.status || null,
  created: started.toISOString(),
  inputs: [...opts.in, ...opts.ref],
  prompt,
  response_format: body.response_format,
  generation_config: body.generation_config || null,
  usage: interaction.usage || null,
  outputs: files,
};
fs.writeFileSync(path.join(opts.out, `${prefix}.json`), JSON.stringify(record, null, 2) + '\n');
console.log(`${files.length} image(s) -> ${opts.out}/${prefix}-*.  Record: ${prefix}.json`);
if (opts.command === 'decompose' && files.length !== opts.layer.length + 1)
  console.error(`nano-banana: warning: asked for ${opts.layer.length + 1} layers, got ${files.length}. Check them before use.`);
