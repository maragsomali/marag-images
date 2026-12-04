"""Marag motion-graphic video: vertical 1080x1920, scenes synced to narration.
usage: python3 make_video.py video.json logo.jpg audio.mp3 out.mp4
video.json: {"short": str, "issue": str, "scenes": [{"start": s, "end": s, "kicker", "title", "sub"?, "big"?, "big_label"?, "items": [...]}]}
"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
BLUE = (44, 127, 192); NAVY = (12, 38, 66); LIGHT = (234, 243, 251); WHITE = (255, 255, 255)
ACCENT = (255, 196, 61)
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
def font(w, s): return ImageFont.truetype(F % w, s)

cfg = json.load(open(sys.argv[1])); logo_src = Image.open(sys.argv[2]).convert("RGB")
audio, out = sys.argv[3], sys.argv[4]
work = out + "_parts"; os.makedirs(work, exist_ok=True)

def circle_logo(size):
    lg = logo_src.crop((60, 60, 964, 964)).resize((size, size), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    lg.putalpha(m); return lg
LOGO_S, LOGO_L = circle_logo(120), circle_logo(320)

# background: vertical gradient + soft drifting glows
bg = Image.new("RGB", (W, H))
bd = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    bd.line((0, y, W, y), fill=tuple(int(NAVY[k] * (1 - t) + (20, 70, 120)[k] * t) for k in range(3)))
glow = Image.new("RGBA", (700, 700), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((150, 150, 550, 550), fill=(44, 127, 192, 120))
glow = glow.filter(ImageFilter.GaussianBlur(90))

def wrap(text, f, maxw):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(text, f, color, maxw, gap=1.2):
    lines = wrap(text, f, maxw); lh = int(f.size * gap)
    im = Image.new("RGBA", (maxw, lh * len(lines) + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines): d.text((0, i * lh), ln, font=f, fill=color)
    return im

def card(text, n=None):
    f = font("SemiBold", 50); lines = wrap(text, f, 740 if n else 800)
    h = len(lines) * 64 + 56
    im = Image.new("RGBA", (880, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 879, h - 1), 28, fill=(255, 255, 255, 235))
    d.rectangle((0, 18, 12, h - 18), fill=BLUE + (255,))
    x = 44
    if n:
        d.ellipse((34, 26, 94, 86), fill=BLUE); d.text((64, 56), str(n), font=font("Bold", 34), fill=WHITE, anchor="mm"); x = 116
    for i, ln in enumerate(lines): d.text((x, 28 + i * 64), ln, font=f, fill=NAVY)
    return im

def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

def build_scene(sc, idx):
    dur = sc["end"] - sc["start"]
    layers = []  # (image, x, y, appear_time)
    y = 330
    k = text_block(sc["kicker"].upper(), font("Bold", 40), ACCENT, 940); layers.append((k, 70, y, 0.1)); y += k.height + 10
    tb = text_block(sc["title"], font("Black", 84), WHITE, 940, 1.12); layers.append((tb, 70, y, 0.25)); y += tb.height + 20
    if sc.get("sub"):
        sb = text_block(sc["sub"], font("Medium", 50), LIGHT, 940); layers.append((sb, 70, y, 0.5)); y += sb.height + 30
    big = None
    items = sc.get("items", [])
    slots = len(items) + (1 if sc.get("big") else 0)
    tstart, tspan = 1.0, max(1.0, dur - 3.0)
    j = 0
    if sc.get("big"):
        big = dict(y=y, t=tstart, val=sc["big"], label=text_block(sc["big_label"], font("SemiBold", 46), LIGHT, 940))
        layers.append((big["label"], 70, y + 250, tstart + 0.4)); y += 250 + big["label"].height + 40; j += 1
    numbered = sc.get("numbered", False)
    for i, it in enumerate(items):
        c = card(it, i + 1 if numbered else None)
        t = tstart + tspan * (j / max(1, slots)); j += 1
        layers.append((c, 70, y, t)); y += c.height + 24
    if y > H - 200: print("WARN overflow scene", idx, y)
    return dur, layers, big

def big_text(val, p):
    # count up numbers like "50%" / "22%"; leave others static
    import re
    m = re.match(r"^(\D*)(\d+)(\D*)$", val)
    if not m: return val
    return f"{m.group(1)}{int(round(int(m.group(2)) * ease(p * 1.2)))}{m.group(3)}"

total = cfg["scenes"][-1]["end"]
parts = []
for si, sc in enumerate(cfg["scenes"]):
    dur, layers, big = build_scene(sc, si)
    nfr = int(round(sc["end"] * FPS)) - int(round(sc["start"] * FPS))
    tmp = f"{work}/s{si:02d}.tmp.mp4"; final = f"{work}/s{si:02d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for fi in range(nfr):
        t = fi / FPS; gt = sc["start"] + t
        fr = bg.copy().convert("RGBA")
        fr.alpha_composite(glow, (int(-150 + 120 * math.sin(gt / 6)), int(900 + 200 * math.cos(gt / 7))))
        fr.alpha_composite(glow, (int(600 + 100 * math.cos(gt / 5)), int(-100 + 150 * math.sin(gt / 8))))
        # header
        fr.alpha_composite(LOGO_S, (70, 90))
        d = ImageDraw.Draw(fr)
        d.text((215, 112), "MAJALADDA MARAG", font=font("Black", 44), fill=WHITE)
        d.text((215, 166), cfg["issue"], font=font("Medium", 32), fill=LIGHT)
        # scene fade in/out
        a_scene = min(ease(t / 0.4), ease((dur - t) / 0.35)) if si < len(cfg["scenes"]) - 1 else ease(t / 0.4)
        for im, x, y, ta in layers:
            a = ease((t - ta) / 0.5) * a_scene
            if a <= 0.01: continue
            dy = int(40 * (1 - ease((t - ta) / 0.5)))
            if a < 0.99:
                im2 = im.copy(); al = im2.getchannel("A").point(lambda v: int(v * a)); im2.putalpha(al)
            else: im2 = im
            fr.alpha_composite(im2, (x, y + dy))
        if big:
            pb = (t - big["t"]) / 1.5
            if pb > 0:
                a = ease(pb * 3) * a_scene
                d.text((70, big["y"]), big_text(big["val"], pb), font=font("Black", 220), fill=tuple(int(c * a + NAVY[k] * (1 - a)) for k, c in enumerate(ACCENT)))
        if sc.get("outro"):
            a = ease((t - 1.0) / 0.6)
            if a > 0:
                lg = LOGO_L.copy(); lg.putalpha(lg.getchannel("A").point(lambda v: int(v * a))); fr.alpha_composite(lg, (W // 2 - 160, 1330))
        # progress bar + footer
        d.rectangle((0, H - 14, int(W * gt / total), H), fill=ACCENT)
        d.text((W // 2, H - 80), "maragmagazine.so", font=font("Bold", 40), fill=WHITE, anchor="mm")
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, final)
    parts.append(final); print("scene", si, "done", flush=True)

with open(f"{work}/list.txt", "w") as f:
    for pth in parts: f.write(f"file '{os.path.abspath(pth)}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-c", "copy", f"{work}/video.mp4"], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{work}/video.mp4", "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out], check=True)
print("OK", out)
