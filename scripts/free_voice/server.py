"""Free local Kokoro voice server for the app's built-in ``kokoro:`` voices.

Listens on 127.0.0.1:8880, the default [kokoro] base_url. Each request also
writes last_timing.json: [start, end, sentence] rows, for syncing visuals.
"""

import json
import os
import re
import subprocess
import tempfile
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

ROOT = Path(os.environ.get("FREE_VOICE_DIR", Path.home() / ".cache/mpt-free-voice"))
SENTENCE_GAP_SECONDS = 0.18
kokoro = Kokoro(str(ROOT / "kokoro.onnx"), str(ROOT / "voices.npz"))


def split_sentences(text: str) -> list[str]:
    # Split only where whitespace follows, so "$6.85" and "site.com" stay whole.
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if re.search(r"\w", s)]


def speak(text: str, voice: str, speed: float) -> bytes:
    parts, timing, start, rate = [], [], 0.0, 24000
    for sentence in split_sentences(text):
        audio, rate = kokoro.create(sentence, voice=voice, speed=speed, lang="en-us")
        gap = np.zeros(int(rate * SENTENCE_GAP_SECONDS), dtype=audio.dtype)
        parts += [audio, gap]
        end = start + (len(audio) + len(gap)) / rate
        timing.append([start, end, sentence])
        start = end
    if not parts:
        raise ValueError("no speakable text")
    with tempfile.TemporaryDirectory() as tmp:
        wav, mp3 = Path(tmp, "a.wav"), Path(tmp, "a.mp3")
        sf.write(wav, np.concatenate(parts), rate)
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", mp3],
            check=True,
        )
        (ROOT / "last_timing.json").write_text(json.dumps(timing, indent=1))
        return mp3.read_bytes()


class Handler(BaseHTTPRequestHandler):
    def reply(self, status: int, body: bytes, content_type: str = "application/json"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != "/v1/audio/voices":
            return self.reply(404, b"{}")
        self.reply(200, json.dumps({"voices": kokoro.get_voices()}).encode())

    def do_POST(self):
        if self.path != "/v1/audio/speech":
            return self.reply(404, b"{}")
        try:
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            speed = max(0.5, min(2.0, float(data.get("speed", 1))))
            audio = speak(data["input"], data["voice"], speed)
        except Exception as exc:
            return self.reply(400, json.dumps({"error": str(exc)}).encode())
        self.reply(200, audio, "audio/mpeg")


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8880), Handler).serve_forever()
