"""Panels for the Barrick-suspends-Reko-Diq carousel (6 Dec 08:08 run). Own graphics only."""
from PIL import Image, ImageDraw, ImageFont
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
TX = lambda s, w="SemiBold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H = 1080, 820
BG = (10, 14, 22); INK = (245, 246, 250); SOFT = (180, 190, 206); RED = (232, 60, 52); GOLD = (236, 192, 96); GRN = (0, 170, 100); BLU = (120, 150, 200)

def panel(fn, draw):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i in range(0, W, 60): d.line([(i, 0), (i, H)], fill=(16, 21, 31))
    for j in range(0, H, 60): d.line([(0, j), (W, j)], fill=(16, 21, 31))
    draw(d); im.save(fn)

def p1(d):
    d.text((70, 160), "REKO DIQ · CHAGAI, BALOCHISTAN", font=TX(28, "Bold"), fill=GRN)
    d.text((66, 210), "ALL WORK", font=HK(168), fill=INK)
    d.text((66, 380), "STOPPED", font=HK(168), fill=RED)
    d.rectangle([70, 572, 1010, 578], fill=RED)
panel("bk1.png", p1)

def p2(d):
    d.text((70, 150), "THE TOLL, ACCORDING TO THE GOVERNMENT", font=TX(28, "Bold"), fill=GRN)
    y = 200
    for n, t, s, col in (("8", "workers killed", "1 Australian · 2 South Africans · 5 Pakistanis", RED), ("1", "soldier killed", "", GOLD), ("7", "attackers killed", "", BLU)):
        d.text((70, y), n, font=HK(120), fill=col); d.text((200, y + 22), t, font=HK(56), fill=INK)
        if s: d.text((202, y + 90), s, font=TX(27), fill=SOFT)
        y += 138
panel("bk2.png", p2)

def p3(d):
    d.text((70, 160), "EVACUATED FROM THE CAMP", font=TX(28, "Bold"), fill=GRN)
    d.text((62, 205), "1,000+", font=HK(250), fill=GOLD)
    d.text((70, 490), "employees, the government says", font=TX(36, "Bold"), fill=INK)
panel("bk3.png", p3)

def p4(d):
    d.text((70, 150), "A PROJECT UNDER PRESSURE", font=TX(28, "Bold"), fill=GRN)
    rows = [("MARCH", "Development slowed; review extended to mid-2027", GOLD), ("5 DEC", "Camp attacked. All operations suspended", RED), ("NEXT", "No restart date given", BLU)]
    y = 215; d.line([(88, y + 20), (88, y + 2 * 140 + 20)], fill=(70, 82, 104), width=4)
    for k, t, col in rows:
        d.ellipse([72, y + 4, 104, y + 36], fill=col); d.text((140, y - 8), k, font=HK(54), fill=col); d.text((140, y + 58), t, font=TX(31, "Bold"), fill=INK); y += 140
panel("bk4.png", p4)

def p5(d):
    d.text((70, 130), "NOT YET KNOWN", font=TX(28, "Bold"), fill=RED)
    y = 196
    for t in ("When work resumes", "How many were hurt", "The new timetable"):
        d.text((70, y), "?", font=HK(96), fill=GOLD); d.text((160, y + 22), t, font=HK(58), fill=INK); y += 134
panel("bk5.png", p5)
print("panels ok")
