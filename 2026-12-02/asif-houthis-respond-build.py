"""Panels for the 2 Dec carousel: Khawaja Asif on the Houthis. Natural-colour photos (not the red duotone of 1 Dec). Writes a1..a4.png (1080x820) and the Story."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
TX = lambda s, w="Bold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H = 1080, 820
BG = (10, 14, 22); INK = (245, 246, 250); GOLD = (236, 192, 96); GRN = (0, 170, 100); SOFT = (170, 182, 204)

def photo(src, box, out, fade=300):
    im = Image.open(src).convert("RGB").crop(box).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    m = Image.new("L", (1, H)); [m.putpixel((0, i), int(225 * max(0, i - (H - fade)) / fade)) for i in range(H)]
    im.paste(Image.new("RGB", (W, H), BG), (0, 0), m.resize((W, H))); im.save(os.path.join(HERE, out))

def portrait(src, out, fade=300):
    """Vertical interview frame: the part below the outlet's corner logo, centred over a blurred fill of itself."""
    from PIL import ImageFilter
    im = Image.open(src).convert("RGB").crop((0, 250, 720, 950))
    bg = ImageEnhance.Brightness(im.crop((0, 80, 720, 627)).resize((W, H)).filter(ImageFilter.GaussianBlur(28))).enhance(.55)
    fg = im.resize((843, 820), Image.LANCZOS); bg.paste(fg, ((W - 843) // 2, 0))
    m = Image.new("L", (1, H)); [m.putpixel((0, i), int(225 * max(0, i - (H - fade)) / fade)) for i in range(H)]
    bg.paste(Image.new("RGB", (W, H), BG), (0, 0), m.resize((W, H))); bg.save(os.path.join(HERE, out))

def ct(d, cx, y, s, f, fill): d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)

def a4():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i in range(H): d.line([0, i, W, i], fill=(10, 14 + int(26 * i / H), 22 + int(8 * i / H)))
    ct(d, 540, 125, "NOT SAID SO FAR", TX(34), GOLD)
    for i, (q, a) in enumerate([("HOW MANY TROOPS", "?"), ("FOR HOW LONG", "?"), ("WHAT RESPONSE", "?")]):
        y = 195 + i * 138; d.rounded_rectangle([130, y, 950, y + 112], 14, outline=(0, 110, 70), width=3)
        d.text((170, y + 26), q, font=HK(56), fill=INK); d.text((860, y + 8), a, font=HK(84), fill=GOLD)
    im.save(os.path.join(HERE, "a4.png"))

def story(first, out):
    im = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(im)
    s = Image.open(first).convert("RGB").resize((810, 1012), Image.LANCZOS)   # card at 75% width
    d.rounded_rectangle([131, 450, 949, 1470], 6, outline=(0, 110, 70), width=4); im.paste(s, (135, 454))
    ct(d, 540, 1530, "SWIPE THROUGH ON OUR FEED", TX(30, "SemiBold"), SOFT); im.save(os.path.join(HERE, out))

if __name__ == "__main__":
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3])
    else:
        portrait(sys.argv[1], "a1.png"); portrait(sys.argv[2], "a3.png")
        photo(sys.argv[3], (100, 60, 1143, 852), "a2.png", 260); a4()
