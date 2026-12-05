"""Simple vector icons drawn with PIL primitives. draw_icon(name, size, color) -> RGBA image."""
from PIL import Image, ImageDraw
import math

def _canvas(s):
    im = Image.new("RGBA", (s * 4, s * 4), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im), s * 4

def _done(im, s):
    return im.resize((s, s), Image.LANCZOS)

def draw_icon(name, s=160, c=(255, 255, 255), c2=None):
    c2 = c2 or c
    im, d, S = _canvas(s)
    w = max(4, S // 22)
    u = S / 100.0
    P = lambda x, y: (x * u, y * u)
    def line(pts, width=w, col=c): d.line([P(*p) for p in pts], fill=col, width=width, joint="curve")
    def rect(x0, y0, x1, y1, col=c, r=0, fill=None, width=w):
        d.rounded_rectangle([P(x0, y0), P(x1, y1)], radius=r * u, outline=col, fill=fill, width=width)
    def circ(x, y, r, col=c, fill=None, width=w):
        d.ellipse([P(x - r, y - r), P(x + r, y + r)], outline=col, fill=fill, width=width)
    def poly(pts, fill=None, col=c, width=w):
        d.polygon([P(*p) for p in pts], fill=fill, outline=col, width=width)
    if name == "scales":
        line([(50, 14), (50, 84)]); line([(30, 84), (70, 84)]); line([(18, 26), (82, 26)])
        circ(50, 14, 4, fill=c)
        for x in (18, 82):
            line([(x, 26), (x - 12, 54)]); line([(x, 26), (x + 12, 54)])
            d.chord([P(x - 14, 44), P(x + 14, 66)], 0, 180, fill=c2)
    elif name == "gavel":
        poly([(22, 30), (46, 10), (62, 26), (38, 46)], fill=c)
        line([(48, 36), (80, 68)], width=w * 2)
        rect(14, 78, 58, 88, fill=c, r=2)
    elif name == "book":
        poly([(10, 22), (48, 28), (48, 84), (10, 78)]); poly([(90, 22), (52, 28), (52, 84), (90, 78)])
        for y in (40, 52, 64): line([(18, y), (40, y + 3)], width=w // 2); line([(82, y), (60, y + 3)], width=w // 2)
    elif name == "people":
        for x, r, y in ((30, 10, 34), (70, 10, 34), (50, 13, 28)):
            circ(x, y, r, fill=c if x == 50 else None)
        d.chord([P(28, 50), P(72, 96)], 180, 360, fill=c)
        d.arc([P(6, 54), P(52, 94)], 180, 300, fill=c, width=w)
        d.arc([P(48, 54), P(94, 94)], 240, 360, fill=c, width=w)
    elif name == "person":
        circ(50, 30, 14, fill=c); d.chord([P(22, 52), P(78, 108)], 180, 360, fill=c)
    elif name == "computer":
        rect(12, 16, 88, 66, r=4); rect(18, 22, 82, 60, fill=c2, width=1, col=c2)
        line([(50, 66), (50, 78)]); line([(30, 82), (70, 82)])
    elif name == "robot":
        rect(24, 30, 76, 74, r=10); circ(40, 50, 6, fill=c); circ(60, 50, 6, fill=c)
        line([(40, 64), (60, 64)]); line([(50, 30), (50, 16)]); circ(50, 13, 4, fill=c)
        line([(24, 52), (14, 52)]); line([(76, 52), (86, 52)])
    elif name == "chalkboard":
        rect(10, 14, 90, 70, r=3); line([(50, 70), (34, 90)]); line([(50, 70), (66, 90)])
        rect(30, 30, 56, 50, width=w // 2); line([(62, 34), (80, 34)], width=w // 2); line([(62, 46), (76, 46)], width=w // 2)
    elif name == "globe":
        circ(50, 50, 38); d.ellipse([P(32, 12), P(68, 88)], outline=c, width=w)
        line([(12, 50), (88, 50)]); d.arc([P(16, 20), P(84, 50)], 200, 340, fill=c, width=w // 2)
        d.arc([P(16, 50), P(84, 80)], 20, 160, fill=c, width=w // 2)
    elif name == "school":
        poly([(10, 40), (50, 14), (90, 40)], fill=c); rect(18, 40, 82, 86)
        rect(42, 60, 58, 86, fill=c); line([(10, 86), (90, 86)])
    elif name == "warning":
        poly([(50, 10), (92, 86), (8, 86)]); line([(50, 36), (50, 62)], width=w + 2); circ(50, 74, 4, fill=c)
    elif name == "check":
        circ(50, 50, 40); line([(30, 52), (44, 66), (72, 36)], width=w + 3)
    elif name == "cross":
        circ(50, 50, 40); line([(34, 34), (66, 66)], width=w + 3); line([(66, 34), (34, 66)], width=w + 3)
    elif name == "document":
        poly([(20, 8), (64, 8), (82, 26), (82, 92), (20, 92)]); line([(64, 8), (64, 26), (82, 26)])
        for y in (40, 54, 68): line([(32, y), (70, y)], width=w // 2)
    elif name == "megaphone":
        poly([(14, 40), (40, 40), (78, 18), (78, 82), (40, 60), (14, 60)])
        line([(30, 60), (36, 84)], width=w + 2); d.arc([P(80, 34), P(96, 66)], 300, 60, fill=c, width=w)
    elif name == "money":
        rect(8, 26, 92, 74, r=6); circ(50, 50, 14); circ(20, 50, 3, fill=c); circ(80, 50, 3, fill=c)
    elif name == "chart":
        line([(12, 12), (12, 88), (90, 88)])
        for i, h in enumerate((30, 48, 40, 66)):
            rect(22 + i * 17, 88 - h, 34 + i * 17, 86, fill=c, width=1)
    elif name == "clock":
        circ(50, 50, 38); line([(50, 50), (50, 26)]); line([(50, 50), (68, 58)])
    elif name == "lock":
        rect(22, 44, 78, 88, r=6, fill=c); d.arc([P(32, 14), P(68, 60)], 180, 360, fill=c, width=w + 2)
        line([(32, 37), (32, 46)], width=w + 2); line([(68, 37), (68, 46)], width=w + 2)
    elif name == "handshake":
        line([(8, 40), (30, 40), (50, 56), (70, 40), (92, 40)], width=w + 2)
        line([(30, 40), (44, 30), (60, 34)], width=w); line([(50, 56), (40, 66)], width=w); line([(58, 50), (48, 62)], width=w)
    elif name == "ballot":
        rect(14, 44, 86, 90, r=4); line([(30, 60), (70, 60)], width=w + 1)
        poly([(34, 12), (66, 12), (66, 52), (34, 52)], fill=c); line([(40, 30), (48, 38), (60, 22)], col=(44, 127, 192), width=w)
    elif name == "eye":
        d.chord([P(8, 24), P(92, 92)], 200, 340, outline=c, width=w); d.chord([P(8, 8), P(92, 76)], 20, 160, outline=c, width=w)
        circ(50, 50, 12, fill=c)
    elif name == "flag":
        line([(20, 10), (20, 92)], width=w + 1); poly([(20, 14), (80, 14), (66, 32), (80, 50), (20, 50)], fill=c)
    elif name == "building":
        poly([(8, 34), (50, 10), (92, 34)], fill=c)
        for x in (20, 38, 56, 74): rect(x, 40, x + 8, 78, fill=c, width=1)
        rect(10, 80, 90, 90, fill=c, width=1)
    elif name == "lightbulb":
        circ(50, 40, 26); rect(38, 64, 62, 78, r=3); line([(42, 86), (58, 86)])
    else:
        circ(50, 50, 38, fill=c)
    return _done(im, s)

if __name__ == "__main__":
    names = ["scales", "gavel", "book", "people", "person", "computer", "robot", "chalkboard", "globe", "school", "warning",
             "check", "cross", "document", "megaphone", "money", "chart", "clock", "lock", "handshake", "ballot", "eye", "flag", "building", "lightbulb"]
    sheet = Image.new("RGB", (160 * 9, 160 * 3), (12, 38, 66))
    for i, n in enumerate(names):
        sheet.paste(draw_icon(n, 140), (10 + (i % 9) * 160, 10 + (i // 9) * 160), draw_icon(n, 140))
    sheet.save("/home/claude/marag/icons_sheet.png")
