"""Marag infographic motion video (v2): vertical 1080x1920, scene types with icons, timelines, comparisons.
usage: python3 make_video2.py video.json logo.jpg audio.mp3 out.mp4
Scene types: hero, icons, steps, compare, timeline, dots, cards, outro (see tiktok/*.json examples)."""
import json, math, os, subprocess, sys, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons import draw_icon

W, H, FPS = 1080, 1920, 30
BLUE = (44, 127, 192); NAVY = (12, 38, 66); LIGHT = (234, 243, 251); WHITE = (255, 255, 255)
ACCENT = (255, 196, 61); RED = (235, 87, 87); GREEN = (72, 190, 130)
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
_fc = {}
def font(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(F % w, s)
    return _fc[k]

cfg = json.load(open(sys.argv[1])); logo_src = Image.open(sys.argv[2]).convert("RGB")
audio, out = sys.argv[3], sys.argv[4]
work = out + "_parts"; os.makedirs(work, exist_ok=True)

def circle_logo(size):
    lg = logo_src.crop((60, 60, 964, 964)).resize((size, size), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    lg.putalpha(m); return lg
LOGO_S, LOGO_L = circle_logo(120), circle_logo(300)

bg = Image.new("RGB", (W, H)); bd = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    bd.line((0, y, W, y), fill=tuple(int(NAVY[k] * (1 - t) + (20, 70, 120)[k] * t) for k in range(3)))
# subtle grid pattern
bg = bg.convert("RGBA")
grid = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(grid)
for x in range(0, W, 54):
    for y in range(240, H - 160, 54): gd.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 255, 255, 14))
bg.alpha_composite(grid)
glow = Image.new("RGBA", (700, 700), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((150, 150, 550, 550), fill=(44, 127, 192, 120))
glow = glow.filter(ImageFilter.GaussianBlur(90))

def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def back(t):
    t = max(0.0, min(1.0, t)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

def wrap(text, f, maxw):
    d = ImageDraw.Draw(Image.new("L", (1, 1))); lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def text_img(text, f, color, maxw, gap=1.18, align="left"):
    lines = wrap(text, f, maxw); lh = int(f.size * gap)
    im = Image.new("RGBA", (maxw, lh * len(lines) + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        if align == "center": d.text((maxw // 2, i * lh), ln, font=f, fill=color, anchor="ma")
        else: d.text((0, i * lh), ln, font=f, fill=color)
    return im

def icon_badge(name, size, ring=BLUE, fg=WHITE, fill=(44, 127, 192, 255)):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, size - 1, size - 1), fill=fill)
    ic = draw_icon(name, int(size * 0.58), fg)
    im.alpha_composite(ic, ((size - ic.width) // 2, (size - ic.height) // 2)); return im

def tile(icon, label, w=440, h=300, color=WHITE, sub=None):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=(255, 255, 255, 30), outline=(255, 255, 255, 70), width=2)
    b = icon_badge(icon, 120); im.alpha_composite(b, ((w - 120) // 2, 26))
    t = text_img(label, font("Bold", 38), color, w - 40, 1.12, "center"); im.alpha_composite(t, (20, 160))
    return im

def card(text, num=None, icon=None, w=940):
    f = font("SemiBold", 46); x0 = 40
    if num is not None or icon: x0 = 130
    lines = wrap(text, f, w - x0 - 40); h = max(110, len(lines) * 58 + 48)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 28, fill=(255, 255, 255, 238))
    if icon:
        b = icon_badge(icon, 80); im.alpha_composite(b, (30, (h - 80) // 2))
    elif num is not None:
        d.ellipse((30, (h - 76) // 2, 106, (h + 76) // 2), fill=BLUE)
        d.text((68, h // 2), str(num), font=font("Black", 40), fill=WHITE, anchor="mm")
    for i, ln in enumerate(lines): d.text((x0, 24 + i * 58), ln, font=f, fill=NAVY)
    return im

class Layer:
    def __init__(s, im, x, y, t, kind="fade"): s.im, s.x, s.y, s.t, s.kind = im, x, y, t, kind

def header_layers(sc, y=320):
    L = []
    k = text_img(sc["kicker"].upper(), font("Bold", 40), ACCENT, 940); L.append(Layer(k, 70, y, 0.1)); y += k.height + 6
    t = text_img(sc["title"], font("Black", 80), WHITE, 940, 1.1); L.append(Layer(t, 70, y, 0.25)); y += t.height + 18
    if sc.get("sub"):
        s_ = text_img(sc["sub"], font("Medium", 46), LIGHT, 940); L.append(Layer(s_, 70, y, 0.45)); y += s_.height + 20
    return L, y + 20

def spread(n, dur, start=0.9):
    span = max(1.0, dur - start - 2.0)
    return [start + span * i / max(1, n) for i in range(n)]

def build(sc):
    dur = sc["end"] - sc["start"]; typ = sc.get("type", "cards")
    L, y = header_layers(sc) if typ != "hero" else ([], 0)
    extra = {}
    if typ == "hero":
        ic = icon_badge(sc.get("icon", "document"), 300, fill=(44, 127, 192, 255))
        L.append(Layer(ic, (W - 300) // 2, 360, 0.15, "pop")); extra["ring"] = (W // 2, 510, 175)
        k = text_img(sc["kicker"].upper(), font("Bold", 40), ACCENT, 940, align="center"); L.append(Layer(k, 70, 720, 0.4))
        t = text_img(sc["title"], font("Black", 84), WHITE, 940, 1.1, "center"); L.append(Layer(t, 70, 790, 0.6))
        yy = 790 + t.height + 20
        if sc.get("sub"):
            s_ = text_img(sc["sub"], font("Medium", 46), LIGHT, 900, align="center"); L.append(Layer(s_, 90, yy, 0.9)); yy += s_.height + 30
        if sc.get("note"):
            n = text_img(sc["note"], font("SemiBold", 38), LIGHT, 860, align="center")
            box = Image.new("RGBA", (920, n.height + 50), (0, 0, 0, 0)); ImageDraw.Draw(box).rounded_rectangle((0, 0, 919, n.height + 49), 26, fill=(255, 255, 255, 34))
            box.alpha_composite(n, (30, 24)); L.append(Layer(box, 80, yy + 10, 1.3))
    elif typ == "icons":
        items = sc["items"]; ts = spread(len(items), dur)
        cols = 2; tw, th = 450, 310
        for i, (ic, lab) in enumerate(items):
            r, c = divmod(i, cols)
            n_in_row = min(cols, len(items) - r * cols)
            x = (W - (n_in_row * tw + (n_in_row - 1) * 30)) // 2 + c * (tw + 30)
            L.append(Layer(tile(ic, lab, tw, th), x, y + r * (th + 30), ts[i], "pop"))
    elif typ == "steps":
        items = sc["items"]; ts = spread(len(items), dur)
        x_line = 115; yy = y; nodes = []
        for i, it in enumerate(items):
            ic, lab = it if isinstance(it, list) else (None, it)
            f = font("SemiBold", 44); lines = wrap(lab, f, 760); h = max(120, len(lines) * 54 + 30)
            im = Image.new("RGBA", (900, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            for j, ln in enumerate(lines): d.text((120, (h - len(lines) * 54) // 2 + j * 54), ln, font=f, fill=WHITE)
            b = icon_badge(ic, 96) if ic else None
            if b is None:
                b = Image.new("RGBA", (96, 96), (0, 0, 0, 0)); bd_ = ImageDraw.Draw(b); bd_.ellipse((0, 0, 95, 95), fill=ACCENT)
                bd_.text((48, 48), str(i + 1), font=font("Black", 46), fill=NAVY, anchor="mm")
            im.alpha_composite(b, (0, (h - 96) // 2))
            L.append(Layer(im, x_line - 48, yy, ts[i], "slide")); nodes.append((yy + h // 2, ts[i])); yy += h + 26
        extra["vline"] = (x_line, nodes)
    elif typ == "compare":
        a, b = sc["left"], sc["right"]; ts = spread(2, dur, 0.9)
        pw, gap = 455, 70; panels = []
        for side in (a, b):
            ts_ = [text_img("• " + p, font("SemiBold", 40), WHITE, pw - 50, 1.15) for p in side["points"]]
            panels.append((side, ts_, 330 + sum(t_.height + 16 for t_ in ts_) + 20))
        ph = max(p_[2] for p_ in panels)
        for k_, (side, ts_, _) in enumerate(panels):
            x = (W - 2 * pw - gap) // 2 + k_ * (pw + gap)
            im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            cc = {"green": GREEN, "red": RED, "blue": BLUE}[side.get("color", "green")]
            d.rounded_rectangle((0, 0, pw - 1, ph - 1), 34, fill=(255, 255, 255, 26), outline=cc + (255,), width=4)
            d.rounded_rectangle((0, 0, pw - 1, 96), 34, fill=cc + (255,)); d.rectangle((0, 50, pw - 1, 96), fill=cc + (255,))
            d.text((pw // 2, 48), side["label"], font=font("Black", 42), fill=WHITE, anchor="mm")
            ic = icon_badge(side["icon"], 180, fill=cc + (255,)); im.alpha_composite(ic, ((pw - 180) // 2, 122))
            yy = 330
            for t_ in ts_: im.alpha_composite(t_, (26, yy)); yy += t_.height + 16
            L.append(Layer(im, x, y, ts[k_], "pop"))
        extra["vs"] = (W // 2, y + 210, ts[1])
    elif typ == "timeline":
        items = sc["items"]; ts = spread(len(items), dur)
        x_line = 260; yy = y + 10; nodes = []
        for i, (yr, lab) in enumerate(items):
            t = text_img(lab, font("SemiBold", 42), WHITE, 640, 1.15); h = max(130, t.height + 30)
            im = Image.new("RGBA", (940, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.text((150, h // 2), yr, font=font("Black", 58), fill=ACCENT, anchor="rm")
            d.ellipse((172, h // 2 - 18, 208, h // 2 + 18), fill=ACCENT)
            im.alpha_composite(t, (250, (h - t.height) // 2 + 6))
            L.append(Layer(im, x_line - 190, yy, ts[i], "slide")); nodes.append((yy + h // 2, ts[i])); yy += h + 30
        extra["vline"] = (x_line, nodes)
    elif typ == "dots":
        n, k = sc.get("total", 100), sc["highlight"]; extra["dots"] = (y + 40, n, k, 1.0)
        lab = text_img(sc["big_label"], font("SemiBold", 46), LIGHT, 940)
        big = text_img(sc["big"], font("Black", 170), ACCENT, 940)
        L.append(Layer(big, 70, y + 560, 1.2, "pop")); L.append(Layer(lab, 70, y + 760, 1.6))
        yy = y + 780 + lab.height + 20
        for i, it in enumerate(sc.get("items", [])):
            c = card(it, icon=sc.get("item_icon")); L.append(Layer(c, 70, yy, 2.5 + i * 1.5)); yy += c.height + 20
    else:  # cards (with optional icons / numbers / big stat)
        if sc.get("big"):
            extra["big"] = (y, sc["big"], 1.0)
            lab = text_img(sc["big_label"], font("SemiBold", 46), LIGHT, 940); L.append(Layer(lab, 70, y + 240, 1.4)); y += 240 + lab.height + 30
        items = sc.get("items", []); ts = spread(len(items) + (1 if sc.get("big") else 0), dur)[(1 if sc.get("big") else 0):]
        for i, it in enumerate(items):
            ic, txt = (it if isinstance(it, list) else (None, it))
            c = card(txt, num=(i + 1) if sc.get("numbered") else None, icon=ic)
            L.append(Layer(c, 70, y, ts[i], "slide")); y += c.height + 22
    if typ in ("icons", "compare", "steps", "timeline", "cards") and not sc.get("big"):
        nh = 3 if sc.get("sub") else 2
        body = L[nh:]
        if body:
            top = min(l.y for l in body); bot = max(l.y + l.im.height for l in body)
            off = max(0, ((H - 170) - bot) // 2)
            off = min(off, 160)
            for l in body: l.y += off
            if "vline" in extra:
                xl, nodes = extra["vline"]; extra["vline"] = (xl, [(ny + off, nt) for ny, nt in nodes])
            if "vs" in extra:
                cx, cy, tv = extra["vs"]; extra["vs"] = (cx, cy + off, tv)
    if sc.get("outro"): extra["outro"] = True
    return dur, L, extra

def count_text(val, p):
    m = re.match(r"^(\D*)(\d+)(\D*)$", val)
    if not m or len(m.group(2)) == 4: return val  # leave years static
    return f"{m.group(1)}{int(round(int(m.group(2)) * ease(p)))}{m.group(3)}"

total = cfg["scenes"][-1]["end"]; parts = []
for si, sc in enumerate(cfg["scenes"]):
    dur, L, ex = build(sc)
    nfr = int(round(sc["end"] * FPS)) - int(round(sc["start"] * FPS))
    tmp = f"{work}/s{si:02d}.tmp.mp4"; final = f"{work}/s{si:02d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    last = si == len(cfg["scenes"]) - 1
    for fi in range(nfr):
        t = fi / FPS; gt = sc["start"] + t
        fr = bg.copy()
        fr.alpha_composite(glow, (int(-150 + 120 * math.sin(gt / 6)), int(900 + 200 * math.cos(gt / 7))))
        fr.alpha_composite(glow, (int(600 + 100 * math.cos(gt / 5)), int(-100 + 150 * math.sin(gt / 8))))
        fr.alpha_composite(LOGO_S, (70, 90)); d = ImageDraw.Draw(fr)
        d.text((215, 112), "MAJALADDA MARAG", font=font("Black", 44), fill=WHITE)
        d.text((215, 166), cfg["issue"], font=font("Medium", 32), fill=LIGHT)
        A = ease(t / 0.4) if last else min(ease(t / 0.4), ease((dur - t) / 0.35))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        if "ring" in ex:
            cx, cy, r = ex["ring"]; pr = ease(t / 1.2)
            od.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * pr, fill=ACCENT + (255,), width=10)
            r2 = r + 22 + 6 * math.sin(gt * 2)
            od.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), outline=(255, 255, 255, 40), width=3)
        if "vline" in ex:
            xl, nodes = ex["vline"]
            if nodes:
                y0 = nodes[0][0]; yl = y0
                for (ny, nt) in nodes:
                    if t >= nt: yl = ny
                    else:
                        prev = [n for n in nodes if n[1] <= t]
                        if prev: yl = prev[-1][0] + (ny - prev[-1][0]) * ease((t - prev[-1][1]) / 0.6) * 0  # hold
                        break
                od.line((xl, y0, xl, yl), fill=ACCENT + (200,), width=8)
        if "dots" in ex:
            y0, n, k, ts_ = ex["dots"]; cols = 10; sp = 92; x0 = (W - cols * sp) // 2 + sp // 2
            for i in range(n):
                r_, c_ = divmod(i, cols); cx, cy = x0 + c_ * sp, y0 + r_ * 52 + 20
                appear = ease((t - ts_ - i * 0.008) / 0.3)
                if appear <= 0: continue
                rr = 16 * appear
                col = ACCENT + (255,) if i < k and t > ts_ + 1.2 else (255, 255, 255, 70)
                od.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col)
        if "vs" in ex:
            cx, cy, tv = ex["vs"]; a = back((t - tv) / 0.5)
            if t > tv:
                r = 46 * a; od.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ACCENT + (255,))
                if a > 0.6: od.text((cx, cy), "VS", font=font("Black", 36), fill=NAVY + (255,), anchor="mm")
        for ly in L:
            p_ = (t - ly.t) / 0.55
            if p_ <= 0: continue
            a = ease(p_) * A
            if a <= 0.01: continue
            im = ly.im; x, y = ly.x, ly.y
            if ly.kind == "pop":
                s = 0.6 + 0.4 * back(p_)
                if abs(s - 1) > 0.01:
                    nw, nh = max(1, int(im.width * s)), max(1, int(im.height * s))
                    im = im.resize((nw, nh), Image.BILINEAR); x += (ly.im.width - nw) // 2; y += (ly.im.height - nh) // 2
            elif ly.kind == "slide": x += int(-60 * (1 - ease(p_)))
            else: y += int(36 * (1 - ease(p_)))
            if a < 0.99:
                im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
            ov.alpha_composite(im, (max(0, x), max(0, y)))
        if "big" in ex:
            yb, val, tb = ex["big"]; pb = (t - tb) / 1.4
            if pb > 0: od.text((70, yb), count_text(val, pb), font=font("Black", 210), fill=ACCENT + (int(255 * min(1, pb * 3) * A),))
        if ex.get("outro"):
            a = ease((t - 1.2) / 0.6)
            if a > 0:
                lg = LOGO_L.copy(); lg.putalpha(lg.getchannel("A").point(lambda v: int(v * a))); ov.alpha_composite(lg, (W // 2 - 150, 1300))
        if A < 0.99 and not last:
            ov.putalpha(ov.getchannel("A").point(lambda v: int(v * max(A, 0))))
        fr.alpha_composite(ov)
        d = ImageDraw.Draw(fr)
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
