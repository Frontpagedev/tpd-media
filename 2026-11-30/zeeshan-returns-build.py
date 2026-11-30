"""Graphic panels for the 30 Nov carousel: Zeeshan Ali returns to Earth. Writes a1..a5.png (1080x820) and the Story."""
import os, sys, json, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
HX = lambda s: ImageFont.truetype(ID + "InterDisplay-ExtraBold.otf", s)
TX = lambda s, w="Bold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H = 1080, 820
SP = (6, 9, 20); INK = (245, 246, 250); GOLD = (236, 192, 96); GRN = (0, 170, 100); SOFT = (170, 182, 204); BLUE = (40, 110, 200)

def sky(seed):
    random.seed(seed); im = Image.new("RGB", (W, H), SP); d = ImageDraw.Draw(im)
    for _ in range(230):
        x, y = random.randrange(W), random.randrange(H); r = random.choice([1, 1, 1, 2]); v = random.randrange(90, 230)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(v, v, min(255, v + 20)))
    return im

def earth(im, cy, r, cx=W // 2):
    glow = Image.new("RGB", (W, H), (0, 0, 0)); g = ImageDraw.Draw(glow)
    g.ellipse([cx - r - 26, cy - r - 26, cx + r + 26, cy + r + 26], fill=(30, 90, 190))
    glow = glow.filter(ImageFilter.GaussianBlur(30)); im.paste(Image.composite(glow, im, glow.convert("L").point(lambda v: min(255, v * 2))))
    d = ImageDraw.Draw(im); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(14, 52, 110))
    d.ellipse([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10], fill=(12, 44, 96))
    return d

def ctext(d, y, s, f, fill, cx=W // 2):
    w = d.textlength(s, font=f); d.text((cx - w / 2, y), s, font=f, fill=fill)

def capsule(d, x, y, s=1.0, chute=True):
    if chute:
        cw, ch = int(230 * s), int(120 * s)
        d.pieslice([x - cw, y - 330 * s - ch, x + cw, y - 330 * s + ch], 180, 360, fill=(226, 92, 52))
        for k in range(-3, 4):
            if k % 2: d.pieslice([x - cw, y - 330 * s - ch, x + cw, y - 330 * s + ch], 270 + k * 25.7 - 12.9, 270 + k * 25.7 + 12.9, fill=INK)
        for k in (-1, -.5, 0, .5, 1): d.line([x + k * cw, y - 330 * s, x + k * 26 * s, y - 62 * s], fill=(200, 205, 215), width=2)
    b = [(x - 46 * s, y - 62 * s), (x + 46 * s, y - 62 * s), (x + 86 * s, y + 46 * s), (x - 86 * s, y + 46 * s)]
    d.polygon(b, fill=(214, 218, 226)); d.rectangle([x - 86 * s, y + 46 * s, x + 86 * s, y + 62 * s], fill=(96, 62, 44))
    d.ellipse([x - 20 * s, y - 28 * s, x + 20 * s, y + 12 * s], fill=(20, 40, 80), outline=(120, 130, 150), width=3)

def a1():
    im = sky(1); d = earth(im, H + 1500, 1700)
    capsule(d, 790, 470, .82)
    d.text((70, 250), "HE'S", font=HK(150), fill=INK); d.text((70, 395), "HOME.", font=HK(190), fill=GOLD)
    d.text((74, 200), "MONDAY, 30 NOVEMBER 2026", font=TX(26), fill=SOFT)
    im.save(os.path.join(HERE, "a1.png"))

def a2():
    im = sky(2); d = ImageDraw.Draw(im)
    f = HK(430); w = d.textlength("5", font=f); x0 = 150
    d.text((x0, 150), "5", font=f, fill=GOLD)
    d.text((x0 + w + 40, 300), "DAYS", font=HK(170), fill=INK)
    d.text((x0 + w + 46, 480), "ABOARD TIANGONG", font=TX(34), fill=SOFT)
    y = 670; d.line([110, y, 970, y], fill=(60, 72, 100), width=4)
    for i in range(5):
        x = 110 + i * 215; d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=GRN)
    im.save(os.path.join(HERE, "a2.png"))

def a3():
    im = sky(3); d = ImageDraw.Draw(im)
    d.rectangle([0, 640, W, H], fill=(60, 44, 30)); d.polygon([(0, 640), (260, 590), (520, 640)], fill=(60, 44, 30)); d.polygon([(480, 640), (820, 600), (W, 640)], fill=(60, 44, 30))
    capsule(d, 300, 575, .8)
    d.text((560, 250), "TOUCHDOWN", font=TX(30), fill=GRN)
    d.text((556, 292), "DONGFENG", font=HK(88), fill=INK)
    d.text((560, 398), "INNER MONGOLIA,", font=TX(34), fill=SOFT); d.text((560, 444), "NORTHERN CHINA", font=TX(34), fill=SOFT)
    im.save(os.path.join(HERE, "a3.png"))

def a4():
    im = sky(4); d = ImageDraw.Draw(im)
    f = HK(360); d.text((90, 170), "1", font=f, fill=GOLD); w = d.textlength("1", font=f)
    d.text((90 + w + 6, 215), "ST", font=HK(130), fill=GOLD)
    x = 90 + w + 250
    d.text((x, 250), "FOREIGN", font=HK(92), fill=INK); d.text((x, 350), "ASTRONAUT", font=HK(92), fill=INK)
    d.text((x + 4, 462), "ON CHINA'S SPACE STATION", font=TX(30), fill=SOFT)
    # station sketch
    cx, cy = 540, 680; d.rectangle([cx - 150, cy - 16, cx + 150, cy + 16], fill=(200, 205, 215)); d.rectangle([cx - 16, cy - 70, cx + 16, cy + 16], fill=(200, 205, 215))
    for sx in (-1, 1):
        d.rectangle([cx + sx * 160 - (130 if sx < 0 else 0), cy - 34, cx + sx * 160 + (130 if sx > 0 else 0), cy + 34], fill=BLUE)
        for k in range(1, 4): xx = cx + sx * (160 + k * 32); d.line([xx, cy - 34, xx, cy + 34], fill=SP, width=3)
    im.save(os.path.join(HERE, "a4.png"))

def a5():
    im = sky(5); d = ImageDraw.Draw(im)
    ctext(d, 170, "JOINT CHINA-PAKISTAN EXPERIMENTS", TX(32), SOFT)
    bw, gap = 200, 26; x0 = (W - 4 * bw - 3 * gap) // 2
    for i in range(4):
        x = x0 + i * (bw + gap); d.rounded_rectangle([x, 260, x + bw, 560], 22, fill=(18, 26, 46), outline=GOLD if i == 3 else (60, 72, 100), width=4)
        f = HK(170); s = str(i + 1); w = d.textlength(s, font=f); d.text((x + (bw - w) / 2, 310), s, font=f, fill=GOLD if i == 3 else (120, 132, 158))
    ctext(d, 610, "FOUR, IN FIVE DAYS", HX(48), INK)
    im.save(os.path.join(HERE, "a5.png"))

def story(first):
    im = Image.new("RGB", (1080, 1920), SP); random.seed(9); d = ImageDraw.Draw(im)
    for _ in range(300):
        x, y = random.randrange(1080), random.randrange(1920); v = random.randrange(80, 200); d.point((x, y), fill=(v, v, v))
    s = Image.open(first).convert("RGB").resize((810, 1012), Image.LANCZOS)   # card at 75% width
    d.rounded_rectangle([131, 450, 949, 1470], 6, outline=(60, 72, 100), width=4); im.paste(s, (135, 454))
    ctext(d, 1530, "SWIPE THROUGH ON OUR FEED", TX(30), SOFT)
    im.save(os.path.join(HERE, "zeeshan-ali-returns-story.png"))

if __name__ == "__main__":
    if len(sys.argv) > 1: story(sys.argv[1])
    else: a1(); a2(); a3(); a4(); a5()
