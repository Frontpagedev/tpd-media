"""Panels for the 3 Dec carousel: US Treasury moves against UBL's UAE branches. Slide 1 carries a giant number over the photo
(new: the number is the hook, not a quote); slide 4 is a covered / not covered panel. Writes u1..u5.png (1080x820) and the Story."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
TX = lambda s, w="Bold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H = 1080, 820
BG = (10, 14, 22); INK = (245, 246, 250); GOLD = (236, 192, 96); GRN = (0, 170, 100); SOFT = (170, 182, 204); RED = (214, 72, 60)

def fit(src, fy=.5):
    im = Image.open(src).convert("RGB"); s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x = (im.width - W) // 2; y = int(max(0, min(im.height - H, fy * im.height - H / 2))); return im.crop((x, y, x + W, y + H))

def fade(im, n=260):
    m = Image.new("L", (1, H)); [m.putpixel((0, i), int(225 * max(0, i - (H - n)) / n)) for i in range(H)]
    im.paste(Image.new("RGB", (W, H), BG), (0, 0), m.resize((W, H))); return im

def ct(d, cx, y, s, f, fill): d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)

def u1(src):
    im = ImageEnhance.Brightness(fit(src, .45)).enhance(.42); im = fade(im); d = ImageDraw.Draw(im)
    ct(d, 540, 150, "$775", HK(250), GOLD); ct(d, 540, 410, "MILLION", HK(112), INK)
    ct(d, 540, 548, "US TREASURY ESTIMATE, SINCE JANUARY 2024", TX(28), SOFT); im.save(os.path.join(HERE, "u1.png"))

def photo(src, out, fy=.5, b=1.0):
    fade(ImageEnhance.Contrast(ImageEnhance.Brightness(fit(src, fy)).enhance(b)).enhance(1.05)).save(os.path.join(HERE, out))

def grad():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i in range(H): d.line([0, i, W, i], fill=(10, 14 + int(26 * i / H), 22 + int(8 * i / H)))
    return im, d

def u3():
    im, d = grad()
    ct(d, 540, 112, "WHAT THE TREASURY ALLEGES", TX(32), GOLD)
    for i, (a, b) in enumerate([("WHO", "UBL's UAE branches"), ("WHAT", "Over $775m in transactions"), ("SINCE", "January 2024"), ("FOR", "Firms it links to Iran")]):
        y = 180 + i * 108; d.rounded_rectangle([110, y, 970, y + 90], 14, outline=(0, 110, 70), width=3)
        d.text((145, y + 28), a, font=TX(30), fill=GRN); d.text((300, y + 17), b, font=HK(48), fill=INK)
    im.save(os.path.join(HERE, "u3.png"))

def u4():
    im, d = grad()
    ct(d, 540, 115, "THE PROPOSED US RULE", TX(32), GOLD)
    d.rounded_rectangle([90, 170, 990, 320], 16, outline=RED, width=4)
    d.text((130, 188), "COVERED", font=TX(28), fill=RED); d.text((130, 232), "UBL branches in the UAE", font=HK(60), fill=INK)
    d.rounded_rectangle([90, 350, 990, 600], 16, outline=GRN, width=4)
    d.text((130, 368), "NOT COVERED", font=TX(28), fill=GRN)
    d.text((130, 412), "UBL in Pakistan", font=HK(60), fill=INK); d.text((130, 496), "UBL in other countries", font=HK(60), fill=INK)
    im.save(os.path.join(HERE, "u4.png"))

def story(first, out):
    im = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(im)
    s = Image.open(first).convert("RGB").resize((810, 1012), Image.LANCZOS)   # card at 75% width
    d.rounded_rectangle([131, 450, 949, 1470], 6, outline=(0, 110, 70), width=4); im.paste(s, (135, 454))
    ct(d, 540, 1530, "SWIPE THROUGH ON OUR FEED", TX(30, "SemiBold"), SOFT); im.save(os.path.join(HERE, out))

if __name__ == "__main__":
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3])
    else:
        u1(sys.argv[1]); photo(sys.argv[2], "u2.png", .52); u3(); u4(); photo(sys.argv[3], "u5.png", .6, .92)
