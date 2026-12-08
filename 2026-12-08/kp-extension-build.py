# 8 Dec 16:13 single-post run: key-number + timeline card on the cabinet-approved extension of governor's rule in KP.
import sys
from PIL import Image, ImageDraw, ImageFont
R = '/home/claude/tpd-media/'; OUT = R + '2026-12-08/kp-extension'
sys.path.insert(0, R + 'toolkit'); import clip
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
HX = lambda s: ImageFont.truetype(ID + "InterDisplay-ExtraBold.otf", s)
TX = lambda s, w="SemiBold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H, M = 1080, 1350, 76
BG = (246, 242, 234); INK = (20, 26, 34); SOFT = (92, 100, 112); GRN = (0, 104, 71); AMB = (214, 120, 20); LINE = (210, 204, 192)
LOGO = Image.open(R + 'toolkit/logo.png').convert('RGBA').resize((54, 54))
c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
c.paste(LOGO, (M, M - 14), LOGO); d.text((M + 68, M - 6), "THE PAKISTAN DAILY", font=HX(28), fill=INK)
d.rectangle((M, M + 56, W - M, M + 58), fill=LINE)
d.rectangle((M, 182, M + 14, 202), fill=GRN); d.text((M + 28, 176), "KHYBER PAKHTUNKHWA", font=TX(26, "Bold"), fill=GRN)
d.text((M - 6, 196), "+2", font=HK(260), fill=INK)
d.text((M + 352, 262), "more months", font=HX(64), fill=GRN)
d.text((M + 356, 345), "of governor's rule", font=TX(38, "Bold"), fill=INK)
y = 520
for s in ["The federal cabinet approved the extension", "today. It now needs the joint sitting of", "Parliament to vote it through."]:
    d.text((M, y), s, font=TX(38, "Medium"), fill=INK); y += 52
# timeline
ty = 760; d.text((M, ty - 60), "HOW WE GOT HERE", font=TX(24, "Bold"), fill=SOFT)
X0 = M + 14; steps = [("11 Oct", "President imposes emergency and governor's rule", GRN, True),
         ("15 Oct", "Parliament endorses it in a joint sitting", GRN, True),
         ("8 Dec", "Cabinet approves 2-month extension; joint sitting called", GRN, True),
         ("11 Dec", "Extension would begin if Parliament approves", AMB, False)]
d.line((X0, ty + 14, X0, ty + 3 * 112 + 14), fill=LINE, width=4)
for i, (dt, txt, col, done) in enumerate(steps):
    yy = ty + i * 112
    if done: d.ellipse((X0 - 14, yy, X0 + 14, yy + 28), fill=col)
    else: d.ellipse((X0 - 14, yy, X0 + 14, yy + 28), fill=BG, outline=col, width=5)
    d.text((X0 + 36, yy - 4), dt, font=HX(34), fill=col)
    d.text((X0 + 200, yy + 2), txt if len(txt) < 40 else txt, font=TX(26, "Medium"), fill=INK) if len(txt) < 44 else None
    if len(txt) >= 44:
        words = txt.split(); a = ""; lines = []
        for w_ in words:
            if d.textlength(a + " " + w_, font=TX(26, "Medium")) > W - M - (X0 + 200): lines.append(a.strip()); a = w_
            else: a += " " + w_
        lines.append(a.strip())
        for k, ln in enumerate(lines): d.text((X0 + 200, yy + 2 + k * 34), ln, font=TX(26, "Medium"), fill=INK)
d.text((M, H - 64), "Sources: Business Recorder, Pakistan Times, 24 News", font=TX(20, "Medium"), fill=SOFT)
c.save(OUT + '.png'); clip.story(c).save(OUT + '-story.png')
