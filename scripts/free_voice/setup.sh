#!/usr/bin/env bash
# Install a free, offline Kokoro voice server. Needs only npm and PyPI access.
set -euo pipefail
DIR="${FREE_VOICE_DIR:-$HOME/.cache/mpt-free-voice}"
MODEL_SHA=fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478
mkdir -p "$DIR/shards" "$DIR/kokoro-js"
if ! echo "$MODEL_SHA  $DIR/kokoro.onnx" | sha256sum -c --status 2>/dev/null; then
  curl -fsSL https://registry.npmjs.org/kokoro-q8-shards/-/kokoro-q8-shards-1.0.0.tgz | tar xz -C "$DIR/shards"
  cat "$DIR"/shards/package/kokoro-q8.part{0..5}.bin > "$DIR/kokoro.onnx"
  echo "$MODEL_SHA  $DIR/kokoro.onnx" | sha256sum -c -
fi
curl -fsSL https://registry.npmjs.org/kokoro-js/-/kokoro-js-1.2.1.tgz | tar xz -C "$DIR/kokoro-js"
[ -x "$DIR/venv/bin/python" ] || uv venv -q --python 3.12 "$DIR/venv"
uv pip install -q --python "$DIR/venv/bin/python" kokoro-onnx soundfile numpy
"$DIR/venv/bin/python" - "$DIR" <<'PY'
import sys
from pathlib import Path

import numpy as np

root = Path(sys.argv[1])
voices = {
    p.stem: np.fromfile(p, dtype=np.float32).reshape(-1, 1, 256)
    for p in (root / "kokoro-js/package/voices").glob("*.bin")
}
np.savez(root / "voices.npz", **voices)
print(f"{len(voices)} voices ready")
PY
echo "Start it with: $DIR/venv/bin/python $(cd "$(dirname "$0")" && pwd)/server.py"
