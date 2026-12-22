![BebasRender Muse](banner.png)

# BebasRender Muse — AI Video Without Region Blocks

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](render.py)
[![Format: 1080x1920](https://img.shields.io/badge/Video-1080x1920%20vertical-green.svg)](examples/brief.json)

An agent skill for making vertical videos right on your own machine,
with no external AI video service. **No region blocks, no datacenter
IP blocks, free, always works.**

AI video tools often reject agents because the IP is a server IP or
the region is not supported yet. Here the video is rendered with code
(Python + Pillow + ffmpeg), so it runs anywhere: your laptop, an agent
VM, or GitHub Actions.

## Features

- Vertical **1080x1920**, 30fps, H.264, ready for Shorts / Reels / TikTok
- Animated mascot character: bobbing, blinking, waving, mouth synced to narration amplitude
- Word-by-word captions and a generated music bed, mixed under narration
- Scene by scene: big text + subtext, smooth fades and motion
- Optional narration: merge a local mp3 (e.g. TTS output) automatically, mouth follows the voice
- Built-in progress bar and channel name
- One `render.py` file, no heavy dependencies

## Quick start

```bash
pip install pillow
python render.py examples/brief.json out/video.mp4
```

Requires ffmpeg and the DejaVu font.

## Brief format

```json
{
  "channel": "Your Channel",
  "duration": 24,
  "audio": "narration.mp3",
  "character": true,
  "captions": true,
  "music": true,
  "scenes": [
    {"text": "Why does rice in a rice cooker spoil so fast?", "sub": "It was cooked this morning"},
    {"text": "Bacillus cereus bacteria survive the heat", "sub": "Its spores do not die while cooking"},
    {"text": "Warm mode is a bacteria comfort zone", "sub": "40-60 degrees, bacteria multiply fast"}
  ]
}
```

`audio` is optional. A full example lives in `examples/brief.json`.

## Sample videos

Three rendered samples live in `examples/`, each 12 seconds,
1080x1920 vertical:

- `sample-rice-spoilage.mp4` — why rice cooker rice spoils fast
- `sample-ice-tongue.mp4` — why ice sticks to your tongue
- `sample-wrinkly-fingers.mp4` — why fingers wrinkle in water

Click a file on GitHub to watch it right away.

## As an agent skill

Copy this folder into your agent's skills folder, then ask:

> Make a 24-second vertical video about why ice sticks to your
> tongue, using the bebas-render-muse skill.

Full agent rules are in `SKILL.md`.

## GitHub Actions

The workflow in `.github/workflows/render.yml` runs manually from the
Actions tab, and `video.mp4` comes back as an artifact. Rendering
happens on GitHub machines, so it stays region-free.

## Honest limits

This is a procedural animation renderer, not an AI video
generator: it does not unblock Meta/Veo/Kling region restrictions,
it routes around them by rendering locally. Its strength: always
works, free, fast, with a living character, captions, music, and
voice-synced mouth.

## License

MIT, free to use and modify.

---

Built by [Kok Bisa?](https://www.youtube.com/@KokBisaOfficiallIDN) ·
[Facebook](https://www.facebook.com/KokBisaOfficialIDN) ·
[TikTok](https://www.tiktok.com/@kokbisaofficiallidn)
