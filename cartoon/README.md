# Cartoon survival episodes

Free 3D cartoon pipeline: Blender (`bpy`) for pictures, Kokoro for the voice, ffmpeg for the final video. No accounts or keys.

- `kit.py`: reusable materials, props and the two characters (`Hero`, `Hen`). Every episode imports this.
- `house.py`: the reusable set (house, rooms, yard, snow or rain, lights, camera). New episodes import this; episode 1 still has its own copy.
- `episodes/epNN_*.py`: one episode's set and shots. Each shot is a function `s_name(t, T)` named after a script line.
- `episodes/epNN_script.json`: the narration, as `[shot name, text]` pairs.
- `voice.py`: speaks the script and writes `out/timing.json`, which sets the length of every shot.
- `compose.py`: captions, price counter, sound effects, music and encoding. The price and effect cues in it are for episode 1.

## Setup (Python 3.13)

    pip install bpy "sherpa-onnx==1.12.39" soundfile scipy pillow fonttools brotli

sherpa-onnx 2.x fails to load this voice model, so keep the pin. Work in `~/work`, with:

- `kok/`: unpacked [kokoro-en-v0_19](https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models) (Apache 2.0)
- `font/L.ttf`: Lilita One from the npm package `@fontsource/lilita-one`, converted from woff2 to ttf (OFL)

## Make an episode (run from `~/work`)

    mkdir -p out
    SCRIPT=<repo>/cartoon/episodes/ep01_script.json python <repo>/cartoon/voice.py 1
    python <repo>/cartoon/episodes/ep01_blackout.py still tent:.5     # quick preview of one shot
    SPP=8 python <repo>/cartoon/episodes/ep01_blackout.py render      # resumes if stopped
    python <repo>/cartoon/compose.py out/final.mp4

Rendering takes about 4 to 5 seconds a frame on 4 CPU cores, at 12 frames per second of video.
Check every safety tip against an official source before writing it into a script. Show temperatures in both Celsius and Fahrenheit.
