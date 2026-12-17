#!/usr/bin/env python3
"""
Pluggable GPU Image-to-Video Bridge for Cinematic Video Studio.

Supports real Image-to-Video generation via stdlib urllib (zero extra deps):
  - Fal.ai GPU API (FAL_KEY) — e.g. Wan 2.1 / LTX-Video / Kling
  - Replicate GPU API (REPLICATE_API_TOKEN)
  - Self-hosted ComfyUI GPU server (COMFYUI_URL)

Usage:
  python3 gpu-i2v-bridge.py --status
  python3 gpu-i2v-bridge.py --provider fal --image frame.png --prompt "gentle camera push-in" --out clip.mp4
"""
import argparse
import base64
import json
import mimetypes
import os
import sys
import time
import urllib.parse
import urllib.request


def _http_json(url: str, payload: dict | None = None, headers: dict | None = None, method: str = "GET") -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _image_to_data_uri(path: str) -> str:
    mime, _ = mimetypes.guess_type(path)
    mime = mime or "image/png"
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def _download_file(url: str, out_path: str) -> None:
    with urllib.request.urlopen(url, timeout=180) as resp, open(out_path, "wb") as out:
        out.write(resp.read())


def generate_fal(image_path: str, prompt: str, out_path: str, model: str) -> int:
    key = os.environ.get("FAL_KEY")
    if not key:
        print("Error: FAL_KEY not set.", file=sys.stderr)
        return 1
    headers = {"Authorization": f"Key {key}", "Content-Type": "application/json"}
    res = _http_json(
        f"https://fal.run/{model}",
        payload={"image_url": _image_to_data_uri(image_path), "prompt": prompt},
        headers=headers,
        method="POST",
    )
    video_url = (res.get("video") or {}).get("url") or res.get("url")
    if not video_url:
        print(f"Error: unexpected Fal response: {res}", file=sys.stderr)
        return 1
    _download_file(video_url, out_path)
    print(f"Saved Fal I2V clip -> {out_path}")
    return 0


def generate_replicate(image_path: str, prompt: str, out_path: str, model: str) -> int:
    token = os.environ.get("REPLICATE_API_TOKEN")
    if not token:
        print("Error: REPLICATE_API_TOKEN not set.", file=sys.stderr)
        return 1
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    pred = _http_json(
        f"https://api.replicate.com/v1/models/{model}/predictions",
        payload={"input": {"image": _image_to_data_uri(image_path), "prompt": prompt}},
        headers=headers,
        method="POST",
    )
    poll_url = pred["urls"]["get"]
    while pred.get("status") not in ("succeeded", "failed", "canceled"):
        time.sleep(3)
        pred = _http_json(poll_url, headers=headers, method="GET")
    if pred.get("status") != "succeeded":
        print(f"Error: Replicate prediction failed: {pred.get('error')}", file=sys.stderr)
        return 1
    output = pred.get("output")
    video_url = output[0] if isinstance(output, list) else output
    _download_file(video_url, out_path)
    print(f"Saved Replicate I2V clip -> {out_path}")
    return 0


def generate_comfyui(workflow_path: str, out_path: str) -> int:
    base = (os.environ.get("COMFYUI_URL") or "").rstrip("/")
    if not base:
        print("Error: COMFYUI_URL not set.", file=sys.stderr)
        return 1
    with open(workflow_path, "r", encoding="utf-8") as f:
        workflow = json.load(f)
    queued = _http_json(
        f"{base}/prompt",
        payload={"prompt": workflow},
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    prompt_id = queued["prompt_id"]
    deadline = time.time() + int(os.environ.get("COMFYUI_TIMEOUT_S", "1800"))
    while time.time() < deadline:
        time.sleep(2)
        hist = _http_json(f"{base}/history/{prompt_id}", method="GET")
        if prompt_id in hist:
            outputs = hist[prompt_id].get("outputs", {})
            for node_out in outputs.values():
                items = node_out.get("gifs", []) + node_out.get("videos", []) + node_out.get("images", [])
                for item in items:
                    fname = item["filename"]
                    if not fname.lower().endswith((".mp4", ".webm", ".mov", ".gif", ".mkv")):
                        continue
                    query = urllib.parse.urlencode({
                        "filename": fname,
                        "subfolder": item.get("subfolder", ""),
                        "type": item.get("type", "output"),
                    })
                    _download_file(f"{base}/view?{query}", out_path)
                    print(f"Saved ComfyUI I2V clip -> {out_path}")
                    return 0
            print("Error: ComfyUI completed with no video output.", file=sys.stderr)
            return 1
    print("Error: timed out waiting for ComfyUI (set COMFYUI_TIMEOUT_S to wait longer).", file=sys.stderr)
    return 1


def check_status() -> int:
    providers = {
        "comfyui": bool(os.environ.get("COMFYUI_URL")),
        "fal": bool(os.environ.get("FAL_KEY")),
        "replicate": bool(os.environ.get("REPLICATE_API_TOKEN")),
    }
    print("=== GPU Image-to-Video Bridge Status ===")
    for name, configured in providers.items():
        state = "CONFIGURED" if configured else "not set"
        print(f"  [{state}] {name}")
    if not any(providers.values()):
        print("\nSet COMFYUI_URL, FAL_KEY, or REPLICATE_API_TOKEN to enable GPU image-to-video generation.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="GPU Image-to-Video Bridge")
    parser.add_argument("--status", action="store_true", help="Check configured GPU backends")
    parser.add_argument("--provider", choices=["fal", "replicate", "comfyui"], help="GPU backend to run")
    parser.add_argument("--image", help="Input image path (for fal / replicate)")
    parser.add_argument("--prompt", default="cinematic subtle camera motion, natural lighting", help="Motion prompt")
    parser.add_argument("--workflow", help="ComfyUI API workflow JSON path (for comfyui)")
    parser.add_argument("--model", help="Override default model ID")
    parser.add_argument("--out", default="i2v_output.mp4", help="Output MP4 path")
    args = parser.parse_args()

    if args.status or not args.provider:
        return check_status()
    if args.provider == "fal":
        if not args.image:
            parser.error("--image is required for --provider fal")
        return generate_fal(args.image, args.prompt, args.out, args.model or "fal-ai/wan-i2v")
    if args.provider == "replicate":
        if not args.image:
            parser.error("--image is required for --provider replicate")
        return generate_replicate(args.image, args.prompt, args.out, args.model or "wavespeedai/wan-2.1-i2v-480p")
    if args.provider == "comfyui":
        if not args.workflow:
            parser.error("--workflow is required for --provider comfyui")
        return generate_comfyui(args.workflow, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
