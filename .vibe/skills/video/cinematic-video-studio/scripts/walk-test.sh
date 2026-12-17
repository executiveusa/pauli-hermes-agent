#!/usr/bin/env bash
set -euo pipefail

echo "=== Cinematic Video Studio — Agent Walk Test ==="
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

# 1. Core binaries
for bin in ffmpeg ffprobe melt sox convert; do
  if command -v "$bin" >/dev/null 2>&1; then
    echo "  [PASS] binary: $bin ($(command -v "$bin"))"
  else
    echo "  [FAIL] binary missing: $bin"
    exit 1
  fi
done

if command -v blender >/dev/null 2>&1; then
  echo "  [PASS] binary: blender ($(blender --version | head -n 1))"
else
  echo "  [WARN] blender not installed yet (run install-studio.sh for 3D/Grease Pencil)"
fi

PY="${STUDIO_PYTHON:-${STUDIO_VENV_DIR:-$HOME/.venvs/cinematic-video-studio}/bin/python}"
[ -x "$PY" ] || PY="python3"

# 2. Core Python cinema/audio/NLE modules
"$PY" - << 'EOF'
required = [
    "opentimelineio", "faster_whisper", "soundfile", "noisereduce",
    "pyloudnorm", "pedalboard", "scenedetect", "pysubs2", "cv2", "PIL", "scipy"
]
for pkg in required:
    __import__(pkg)
    print(f"  [PASS] python: {pkg}")

try:
    __import__("manim")
    print("  [PASS] python: manim (2D animation ready)")
except ImportError:
    print("  [WARN] python: manim not installed yet (run install-studio.sh for 2D animation)")
EOF

# 3. Functional 1-second render + faststart + OpenTimelineIO export test
ffmpeg -y -f lavfi -i color=c=black:s=640x360:d=1 -f lavfi -i anullsrc=r=48000:cl=stereo -t 1 \
  -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart "$TMP_DIR/test.mp4" -loglevel error
echo "  [PASS] functional: 1s H.264 +faststart render"

"$PY" - "$TMP_DIR" << 'EOF'
import sys, opentimelineio as otio
out = f"{sys.argv[1]}/walk_test.otio"
tl = otio.schema.Timeline(name="WalkTest")
track = otio.schema.Track(name="V1")
track.append(otio.schema.Clip(name="TestClip"))
tl.tracks.append(track)
otio.adapters.write_to_file(tl, out)
print(f"  [PASS] functional: OpenTimelineIO export ({out})")
EOF

echo "=== WALK TEST PASSED — STUDIO READY FOR ANY AGENT ==="
