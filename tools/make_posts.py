import json, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BLUE = (44, 127, 192)
DARK = (18, 52, 86)
LIGHT = (234, 243, 251)
WHITE = (255, 255, 255)
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
def font(w, s): return ImageFont.truetype(F % w, s)

logo = Image.open(sys.argv[2]).convert("RGB")
# circular crop of logo
lg = logo.crop((60, 60, 964, 964)).resize((130, 130), Image.LANCZOS)
mask = Image.new("L", lg.size, 0); ImageDraw.Draw(mask).ellipse((0, 0, 129, 129), fill=255)

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(d, x, y, text, f, maxw, color, gap=1.35):
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=color); y += int(f.size * gap)
    return y

data = json.load(open(sys.argv[1]))
n = len(data["slides"])
for i, s in enumerate(data["slides"], 1):
    im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im)
    cover = s.get("type") == "cover"
    if cover:
        d.rectangle((0, 0, W, H), fill=BLUE)
        im.paste(lg.resize((220, 220)), (W//2-110, 90), mask.resize((220, 220)))
        y = 380
        d.text((W//2, y), data["issue"].upper(), font=font("Bold", 34), fill=LIGHT, anchor="mt"); y += 80
        for ln in wrap(d, s["title"], font("Black", 76), 920):
            d.text((W//2, y), ln, font=font("Black", 76), fill=WHITE, anchor="mt"); y += 92
        y += 30
        for ln in wrap(d, s.get("sub", ""), font("Medium", 38), 880):
            d.text((W//2, y), ln, font=font("Medium", 38), fill=LIGHT, anchor="mt"); y += 52
        d.text((W//2, 1120), "Qoraa: " + data["author"], font=font("SemiBold", 34), fill=WHITE, anchor="mt")
        d.text((W//2, 1240), "maragmagazine.so", font=font("Bold", 36), fill=WHITE, anchor="mt")
    else:
        d.rectangle((0, 0, W, 190), fill=BLUE)
        im.paste(lg, (50, 30), mask)
        d.text((205, 62), "MAJALADDA MARAG", font=font("Black", 40), fill=WHITE)
        d.text((205, 112), data["short"], font=font("Medium", 28), fill=LIGHT)
        if n > 1: d.text((W-60, 95), f"{i}/{n}", font=font("Bold", 36), fill=WHITE, anchor="rm")
        y = 250
        if s.get("kicker"):
            d.text((70, y), s["kicker"].upper(), font=font("Bold", 30), fill=BLUE); y += 55
        y = para(d, 70, y, s["title"], font("Black", 60), 940, DARK, 1.2) + 30
        if s.get("big"):
            d.text((70, y), s["big"], font=font("Black", 170), fill=BLUE); y += 200
            y = para(d, 70, y, s["big_label"], font("SemiBold", 38), 940, DARK) + 30
        for b in s.get("points", []):
            box_lines = wrap(d, b, font("Medium", 38), 860)
            h = len(box_lines) * 52 + 44
            d.rounded_rectangle((70, y, W-70, y+h), 20, fill=LIGHT)
            d.rectangle((70, y, 82, y+h), fill=BLUE)
            yy = y + 25
            for ln in box_lines:
                d.text((110, yy), ln, font=font("Medium", 38), fill=DARK); yy += 52
            y += h + 22
        d.line((70, H-110, W-70, H-110), fill=LIGHT, width=3)
        d.text((70, H-75), "maragmagazine.so", font=font("Bold", 32), fill=BLUE, anchor="lm")
        d.text((W-70, H-75), data["issue"], font=font("Medium", 28), fill=(110, 130, 150), anchor="rm")
    im.save(f"{sys.argv[3]}/post_{i:02d}.png")
    if y > H - 130 and not cover: print("OVERFLOW slide", i, y)
print("done", n)
