#!/usr/bin/env bash
set -euo pipefail

echo "=== Installing Cinematic Video Studio (Pixar-Grade Open-Source Suite) ==="

if command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update -qq
  sudo apt-get install -y -qq ffmpeg melt frei0r-plugins sox imagemagick blender python3-venv libcairo2-dev libpango1.0-dev pkg-config
elif command -v brew >/dev/null 2>&1; then
  brew install ffmpeg mlt sox imagemagick cairo pango pkg-config
  brew install --cask blender || true
else
  echo "Warning: neither apt-get nor brew found; install ffmpeg, melt, sox, imagemagick, and blender manually."
fi

# Use a dedicated venv so Ubuntu 24.04+ (PEP 668 externally-managed-environment) never fails
VENV_DIR="${STUDIO_VENV_DIR:-$HOME/.venvs/cinematic-video-studio}"
if [ ! -d "$VENV_DIR" ]; then
  python3 -m venv "$VENV_DIR"
fi

"$VENV_DIR/bin/python" -m pip install -q --upgrade pip
"$VENV_DIR/bin/python" -m pip install -q --upgrade \
  opentimelineio \
  faster-whisper \
  soundfile \
  noisereduce \
  pyloudnorm \
  pedalboard \
  scenedetect \
  pysubs2 \
  opencv-python-headless \
  Pillow \
  scipy \
  manim

echo "=== Install complete (venv: $VENV_DIR). Running Walk Test... ==="
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STUDIO_PYTHON="$VENV_DIR/bin/python" bash "$SCRIPT_DIR/walk-test.sh"
