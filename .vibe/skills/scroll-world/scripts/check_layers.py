#!/usr/bin/env python3
"""check_layers.py: prove a layer stack is usable before anyone builds on it.

    python3 check_layers.py LAYER_0 LAYER_1 [LAYER_2 ...] [--source ORIGINAL] [--out DIR]

Layers are given bottom to top (layer 0 is the background plate). Needs Pillow.

Checks, from the Nano Banana 3 layer notes in ../_shared/gemini.md:
  1. every layer has the same pixel size as layer 0 (full-canvas and registered);
  2. layer 0 is opaque: a background with holes shows the page through it;
  3. layers 1..N hold real alpha: some pixels empty (alpha < 16) and some solid.
     An RGBA file with 255 everywhere is not a cutout, whatever its colour mode says;
  4. the stack composites back to the source (when --source is given): mean
     absolute difference per channel, reported, so drift or a missing object shows.

Writes DIR/composite.png and DIR/layer-check.json, prints one line per layer, and
exits 1 when any check fails. It cannot judge edges, halos or contact points: look
at the composite and at each cutout over a contrasting colour yourself.
"""
import argparse
import json
import os
import sys

try:
    from PIL import Image, ImageChops, ImageStat
except ImportError:
    sys.exit("check_layers: needs Pillow (python3 -m pip install pillow)")

EMPTY = 16  # alpha below this counts as empty (the API can leave 1-5 in "empty" areas)


def alpha_stats(img):
    alpha = img.getchannel("A")
    histogram = alpha.histogram()
    total = img.width * img.height
    empty = sum(histogram[:EMPTY])
    solid = sum(histogram[240:])
    low, high = alpha.getextrema()
    box = alpha.point(lambda v: 255 if v >= EMPTY else 0).getbbox()
    return {
        "alpha_min": low,
        "alpha_max": high,
        "empty_share": round(empty / total, 4),
        "solid_share": round(solid / total, 4),
        "content_box": list(box) if box else None,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("layers", nargs="+")
    parser.add_argument("--source")
    parser.add_argument("--out", default=".")
    args = parser.parse_args()
    if len(args.layers) < 2:
        sys.exit("check_layers: give layer 0 and at least one foreground layer")

    os.makedirs(args.out, exist_ok=True)
    images = [Image.open(path).convert("RGBA") for path in args.layers]
    size = images[0].size
    report = {"size": list(size), "layers": [], "failures": []}

    for index, (path, img) in enumerate(zip(args.layers, images)):
        stats = alpha_stats(img)
        entry = {"index": index, "file": os.path.basename(path), "size": list(img.size), **stats}
        problems = []
        if img.size != size:
            problems.append(f"size {img.size} differs from layer 0 {size}; not registered")
        if index == 0 and stats["alpha_min"] < 250:
            problems.append("layer 0 has transparent pixels; the background plate must be opaque")
        if index > 0:
            if stats["alpha_min"] >= EMPTY:
                problems.append("no empty pixels; this is not a cutout")
            if stats["content_box"] is None:
                problems.append("no visible pixels; the layer is empty")
        entry["problems"] = problems
        report["layers"].append(entry)
        report["failures"] += [f"layer {index}: {p}" for p in problems]
        print(f"layer {index} {entry['file']}: {'ok' if not problems else '; '.join(problems)}"
              f"  (empty {stats['empty_share']:.0%}, solid {stats['solid_share']:.0%})")

    composite = images[0].copy()
    for img in images[1:]:
        if img.size != size:
            img = img.resize(size, Image.Resampling.LANCZOS)
        composite = Image.alpha_composite(composite, img)
    composite_path = os.path.join(args.out, "composite.png")
    composite.save(composite_path)
    report["composite"] = composite_path

    if args.source:
        source = Image.open(args.source).convert("RGB")
        if source.size != size:
            source = source.resize(size, Image.Resampling.LANCZOS)
        diff = ImageChops.difference(composite.convert("RGB"), source)
        mean = sum(ImageStat.Stat(diff).mean) / 3
        report["source_mean_abs_diff"] = round(mean, 2)
        print(f"composite vs source: mean absolute difference {mean:.2f} of 255"
              " (no pass mark: a dropped or moved object raises it, so compare runs and look at the composite)")

    with open(os.path.join(args.out, "layer-check.json"), "w") as handle:
        json.dump(report, handle, indent=2)
        handle.write("\n")
    if report["failures"]:
        print(f"FAIL: {len(report['failures'])} problem(s). See {args.out}/layer-check.json")
        sys.exit(1)
    print(f"PASS: {len(images)} layers registered. Now look at {composite_path}.")


if __name__ == "__main__":
    main()
