"""Panels for the 1 Dec carousel: Bilawal's 'dangerous game' warning on new provinces. Writes b1..b5.png (1080x820) and the Story."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
TX = lambda s, w="Bold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H = 1080, 820
BG = (10, 14, 22); INK = (245, 246, 250); GOLD = (236, 192, 96); GRN = (0, 170, 100); SOFT = (170, 182, 204); RED = (196, 30, 40)

def duo(src, box, out, fade=0):
    im = Image.open(src).convert("RGB").crop(box).resize((W, H), Image.LANCZOS)
    g = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(1.15)
    im = ImageOps.colorize(g, (14, 4, 6), (255, 222, 214), mid=(170, 30, 36))
    if fade:   # darken the lower part so the kicker stays readable over a busy picture
        m = Image.new("L", (1, H)); [m.putpixel((0, i), int(235 * max(0, i - (H - fade)) / fade)) for i in range(H)]
        im.paste(Image.new("RGB", (W, H), BG), (0, 0), m.resize((W, H)))
    im.save(os.path.join(HERE, out))

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i in range(H): d.line([0, i, W, i], fill=(10 + int(34 * i / H), 14 - int(6 * i / H), 22 - int(6 * i / H)))
    return im, d

def ct(d, cx, y, s, f, fill):
    d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)

def b2():
    im, d = base()
    cells = [("20", "PROVINCES", INK), ("12", "PROVINCES", INK), ("3", "PARTS OF SINDH", GOLD), ("4", "PARTS OF PUNJAB", GOLD)]
    for i, (n, lab, col) in enumerate(cells):
        cx = 300 + (i % 2) * 480; y = 140 + (i // 2) * 245
        d.rounded_rectangle([cx - 210, y, cx + 210, y + 225], 14, outline=(110, 40, 48), width=3)
        ct(d, cx, y + 4, n, HK(150), col); ct(d, cx, y + 172, lab, TX(28), SOFT)
    
    im.save(os.path.join(HERE, "b2.png"))

def b4():
    im, d = base()
    ct(d, 540, 125, "TWO-THIRDS", HK(120), INK); ct(d, 540, 255, "THREE TIMES OVER", TX(34), GOLD)
    for i, lab in enumerate(["NATIONAL ASSEMBLY", "SENATE", "THE PROVINCE'S OWN ASSEMBLY"]):
        y = 345 + i * 92; d.rounded_rectangle([150, y, 930, y + 66], 10, fill=(34, 16, 22))
        d.rounded_rectangle([150, y, 150 + 520, y + 66], 10, fill=RED); d.line([670, y - 8, 670, y + 74], fill=INK, width=4)
        d.text((172, y + 16), lab, font=TX(28), fill=INK); d.text((690, y + 16), "2/3", font=TX(28), fill=SOFT)
    im.save(os.path.join(HERE, "b4.png"))

def story(first):
    im = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(im)
    s = Image.open(first).convert("RGB").resize((810, 1012), Image.LANCZOS)   # card at 75% width
    d.rounded_rectangle([131, 450, 949, 1470], 6, outline=(110, 40, 48), width=4); im.paste(s, (135, 454))
    ct(d, 540, 1530, "SWIPE THROUGH ON OUR FEED", TX(30, "SemiBold"), SOFT)
    im.save(os.path.join(HERE, "bilawal-dangerous-game-story.png"))

if __name__ == "__main__":
    if len(sys.argv) > 2: duo(sys.argv[1], (530, 70, 1400, 731), "b1.png", 300); duo(sys.argv[2], (0, 0, 1422, 1080), "b3.png", 380); b2(); b4()
    else: story(sys.argv[1])
