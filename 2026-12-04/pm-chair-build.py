"""Panels for the 4 Dec carousel: three coalition figures on the Prime Minister's chair in two weeks (Asif, Naqvi, Bilawal).
New: slide 1 is a question joining three statements, not one quote, event or number; slide 5 is a dated timeline.
Writes c1..c5.png (1080x820) and the Story."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
TX = lambda s, w="Bold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H = 1080, 820
BG = (10, 14, 22); INK = (245, 246, 250); GOLD = (236, 192, 96); GRN = (0, 170, 100); SOFT = (170, 182, 204)
P = lambda n: os.path.join(HERE, n)

def crop(src, box, b=1.0):
    im = Image.open(P(src)).convert("RGB").crop(box); s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x = (im.width - W) // 2; y = (im.height - H) // 2
    return ImageEnhance.Contrast(ImageEnhance.Brightness(im.crop((x, y, x + W, y + H))).enhance(b)).enhance(1.05)

def fade(im, n=260):
    m = Image.new("L", (1, H)); [m.putpixel((0, i), int(225 * max(0, i - (H - n)) / n)) for i in range(H)]
    im.paste(Image.new("RGB", (W, H), BG), (0, 0), m.resize((W, H))); return im

def ct(d, cx, y, s, f, fill): d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)

def c1():
    im = fade(crop("src-shehbaz2.jpg", (500, 60, 1920, 1140), .5)); d = ImageDraw.Draw(im)
    ct(d, 540, 170, "WHO WANTS", HK(120), INK); ct(d, 540, 300, "THE PM'S CHAIR?", HK(120), GOLD)
    ct(d, 540, 470, "ASIF  ·  NAQVI  ·  BILAWAL", TX(40), INK); ct(d, 540, 540, "THREE STATEMENTS, 20 NOVEMBER TO 3 DECEMBER", TX(26), SOFT)
    im.save(P("c1.png"))

def c5():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i in range(H): d.line([0, i, W, i], fill=(10, 14 + int(26 * i / H), 22 + int(8 * i / H)))
    ct(d, 540, 112, "WHO SAID WHAT ABOUT THE PM", TX(32), GOLD)
    rows = [("20 NOV", "BILAWAL", "Wants Shehbaz to complete five years"), ("3 DEC", "NAQVI", "Shehbaz is the system's “linchpin”"), ("3 DEC", "ASIF", "PML-N has candidates. “Not me.”")]
    for i, (a, b, c) in enumerate(rows):
        y = 185 + i * 138; d.rounded_rectangle([80, y, 1000, y + 116], 14, outline=(0, 110, 70), width=3)
        d.text((112, y + 22), a, font=TX(28), fill=GRN); d.text((112, y + 64), b, font=TX(28), fill=GOLD)
        d.text((290, y + 34), c, font=HK(34), fill=INK)
    im.save(P("c5.png"))

def story(first, out):
    im = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(im)
    s = Image.open(first).convert("RGB").resize((810, 1012), Image.LANCZOS)   # card at 75% width
    d.rounded_rectangle([131, 450, 949, 1470], 6, outline=(0, 110, 70), width=4); im.paste(s, (135, 454))
    ct(d, 540, 1530, "SWIPE THROUGH ON OUR FEED", TX(30, "SemiBold"), SOFT); im.save(P(out))

if __name__ == "__main__":
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3])
    else:
        c1()
        fade(crop("src-asif2.jpg", (0, 330, 960, 1060), .95)).save(P("c2.png"))
        fade(crop("src-naqvi.jpg", (900, 180, 1920, 955))).save(P("c3.png"))
        fade(crop("src-bilawal.jpg", (480, 60, 1597, 908))).save(P("c4.png"))
        c5()
