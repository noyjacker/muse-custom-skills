#!/usr/bin/env python3
"""Render video vertikal 1080x1920 dari brief.json, lokal / GitHub Actions.
Tanpa layanan video AI eksternal, jadi tidak kena blokir region."""
import json, math, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=fnt) <= max_w:
                cur = t
            else:
                lines.append(cur); cur = w
        lines.append(cur)
    return lines

def draw_character(d, cx, cy, t, talk=0.0, color=(255, 190, 60)):
    """Procedural mascot: bobbing body, blinking eyes, waving arm,
    mouth opens with narration amplitude (talk 0..1)."""
    bob = math.sin(t * 3.2) * 14
    cy = cy + bob
    # waving arm
    ang = -0.9 + math.sin(t * 6) * 0.45
    hx, hy = cx + 150 + math.cos(ang) * 120, cy - 40 + math.sin(ang) * 120
    d.line([cx + 130, cy + 40, hx, hy], fill=color, width=34)
    d.ellipse([hx - 30, hy - 30, hx + 30, hy + 30], fill=color)
    # body + head
    d.rounded_rectangle([cx - 150, cy - 40, cx + 150, cy + 260], 70, fill=(30, 60, 140))
    d.ellipse([cx - 140, cy - 300, cx + 140, cy - 20], fill=color)
    # eyes (blink every ~3s)
    blink = (t % 3.0) > 2.88
    for ex in (cx - 55, cx + 55):
        if blink:
            d.line([ex - 22, cy - 190, ex + 22, cy - 190], fill=(20, 20, 30), width=8)
        else:
            d.ellipse([ex - 24, cy - 216, ex + 24, cy - 164], fill=(255, 255, 255))
            d.ellipse([ex - 11, cy - 203, ex + 11, cy - 177], fill=(20, 20, 30))
    # mouth synced to narration amplitude
    mh = 10 + talk * 46
    d.ellipse([cx - 42, cy - 120 - mh / 2, cx + 42, cy - 120 + mh / 2],
              fill=(120, 40, 40))
    # cheeks
    for ex in (cx - 95, cx + 95):
        d.ellipse([ex - 26, cy - 140, ex + 26, cy - 100], fill=(255, 140, 120, 160))

def frame(brief, t, total, talk=0.0):
    img = Image.new("RGB", (W, H), (10, 18, 38))
    d = ImageDraw.Draw(img, "RGBA")
    # latar: lingkaran cahaya bergerak pelan
    for i in range(5):
        cx = W/2 + math.sin(t*0.4 + i*1.3) * 320
        cy = 420 + i*260 + math.cos(t*0.3 + i) * 60
        r = 260 - i*28
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(30, 90, 200, 26))
    scenes = brief["scenes"]
    per = total / len(scenes)
    idx = min(int(t // per), len(scenes)-1)
    local = (t - idx*per) / per
    scene = scenes[idx]
    fade = min(1.0, local*6, (1-local)*6 + 0.15)
    # judul kecil di atas
    d.text((W/2, 150), brief.get("channel", "Kok Bisa?"),
           font=font(FONT_B, 54), fill=(255, 210, 60), anchor="mm")
    # teks utama tengah, muncul naik pelan
    y = 660 - int(40 * min(1, local*3))
    fnt = font(FONT_B, 84)
    lines = wrap(d, scene["text"], fnt, W-160)
    for ln in lines:
        d.text((W/2, y), ln, font=fnt,
               fill=(255, 255, 255, int(255*fade)), anchor="mm",
               stroke_width=2, stroke_fill=(0, 0, 0, int(160*fade)))
        y += 108
    if scene.get("sub"):
        f2 = font(FONT_R, 48)
        for ln in wrap(d, scene["sub"], f2, W-200):
            d.text((W/2, y+30), ln, font=f2,
                   fill=(180, 210, 255, int(255*fade)), anchor="mm")
            y += 64
    if brief.get("character", True):
        draw_character(d, W // 2, 1330, t, talk)
    # captions: scene text pinned low, word-highlight by progress
    if brief.get("captions", True):
        words = scene["text"].split()
        upto = max(1, int(len(words) * min(1.0, local * 1.15)))
        cap = " ".join(words[:upto])
        f3 = font(FONT_B, 52)
        yy = 1620
        for ln in wrap(d, cap, f3, W - 140):
            d.rounded_rectangle([70, yy - 44, W - 70, yy + 44], 24,
                                fill=(0, 0, 0, 150))
            d.text((W / 2, yy), ln, font=f3, fill=(255, 240, 160), anchor="mm")
            yy += 96
    # progress bar bawah
    d.rectangle([60, H-90, W-60, H-74], fill=(255, 255, 255, 50))
    d.rectangle([60, H-90, 60 + (W-120)*(t/total), H-74], fill=(255, 210, 60))
    return img

def make_music(total):
    """Generated chord-pad music bed, fully local, no assets needed."""
    import struct, tempfile, wave
    sr = 22050
    path = os.path.join(tempfile.gettempdir(), "bebas-music.wav")
    chords = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6),
              (174.6, 220.0, 261.6), (196.0, 246.9, 294.0)]
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        frames = bytearray()
        for i in range(int(total * sr)):
            t = i / sr
            chord = chords[int(t // 2) % len(chords)]
            fade = min(1.0, (t % 2) * 4, (2 - t % 2) * 4)
            v = sum(math.sin(2 * math.pi * f * t) for f in chord) / len(chord)
            v += 0.35 * math.sin(2 * math.pi * chord[0] * 2 * t + math.sin(t * 2))
            frames += struct.pack("<h", int(max(-1, min(1, v * fade)) * 9000))
        w.writeframes(bytes(frames))
    return path

def main():
    brief_path = sys.argv[1] if len(sys.argv) > 1 else "brief.json"
    out = sys.argv[2] if len(sys.argv) > 2 else "out/video.mp4"
    brief = json.load(open(brief_path, encoding="utf-8"))
    total = float(brief.get("duration", 30))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    audio = brief.get("audio")
    has_audio = bool(audio and os.path.exists(audio))
    music_path = None
    if brief.get("music", True):
        music_path = make_music(total)
    if has_audio:
        cmd += ["-i", audio]
    if music_path:
        cmd += ["-i", music_path]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19",
            "-preset", "medium"]
    if has_audio and music_path:
        cmd += ["-filter_complex",
                "[1:a]volume=1.0[v];[2:a]volume=0.16[m];[v][m]amix=inputs=2:duration=first[a]",
                "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "160k", "-shortest"]
    elif has_audio or music_path:
        cmd += ["-c:a", "aac", "-b:a", "160k", "-shortest"]
    cmd += [out]
    talk_env = []
    if audio and os.path.exists(audio):
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "8000",
             "-f", "s16le", "-"], capture_output=True).stdout
        import struct
        n = len(raw) // 2
        samples = struct.unpack(f"<{n}h", raw[: n * 2]) if n else []
        per_frame = max(1, int(8000 / FPS))
        for i in range(int(total * FPS)):
            seg = samples[i * per_frame:(i + 1) * per_frame]
            talk_env.append(min(1.0, (sum(abs(x) for x in seg) / max(1, len(seg))) / 6000))
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(int(total*FPS)):
        talk = talk_env[i] if i < len(talk_env) else (0.35 + 0.3 * abs(math.sin(i / FPS * 7)))
        proc.stdin.write(frame(brief, i/FPS, total, talk).tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode != 0:
        sys.exit("ffmpeg gagal")
    print(f"OK {out}")

if __name__ == "__main__":
    main()
