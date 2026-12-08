# 8 Dec 12:47 clip run (no clean footage): animated key-number card with a locator map.
# Afghan officials say Pakistani jets bombed a security post in Nimroz on Monday night: 3 killed, 4 injured.
import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/tpd-media/'; OUT = R + '2026-12-08/nimroz-card'
sys.path.insert(0, R + 'toolkit'); sys.path.insert(0, R + 'toolkit/geo'); import clip, mapdata
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
HX = lambda s: ImageFont.truetype(ID + "InterDisplay-ExtraBold.otf", s)
TX = lambda s, w="SemiBold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H, M = 1080, 1350, 76
BG = (11, 14, 20); INK = (244, 246, 250); SOFT = (178, 186, 200); RED = (236, 74, 60); AMB = (255, 184, 48)
LINE = (40, 46, 60); DIM = (112, 120, 136); LAND = (30, 36, 50); EDGE = (70, 80, 100)
LOGO = Image.open(R + 'toolkit/logo.png').convert('RGBA').resize((54, 54))
FPS, DUR = 30, 9.0
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def mix(c, a, bg=BG): return tuple(int(bg[i] + (c[i] - bg[i]) * max(0, min(1, a))) for i in range(3))
# map box (right half, under the headline block)
BX0, BY0, BX1, BY1 = 500, 240, W - M, 640
LON0, LON1, LAT0, LAT1 = 58.5, 72.5, 24.0, 38.6
def P(lon, lat):
    x = BX0 + (lon - LON0) / (LON1 - LON0) * (BX1 - BX0)
    y = BY1 - (lat - LAT0) / (LAT1 - LAT0) * (BY1 - BY0); return (x, y)
C = mapdata.topo_countries(['Afghanistan', 'Pakistan', 'Iran'])
af = json.load(open(R + 'toolkit/geo/af-all.geo.json'))
NIM = [f for f in af['features'] if f['properties']['name'] == 'Nimruz'][0]['geometry']['coordinates']
def map_layer(t):
    m = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(m)
    a = ease((t - .3) / .8)
    for n, polys in C.items():
        for p in polys:
            d.polygon([P(*q) for q in p], fill=mix(LAND, a), outline=mix(EDGE, a))
    pa = ease((t - 1.0) / .6)
    for ring in NIM: d.polygon([P(*q) for q in ring], fill=mix(RED, pa * .85), outline=mix(RED, pa))
    for name, lon, lat in [("AFGHANISTAN", 67.8, 33.4), ("PAKISTAN", 68.6, 27.6), ("IRAN", 60.0, 35.6)]:
        d.text(P(lon, lat), name, font=TX(20, "Bold"), fill=mix(SOFT, a), anchor='mm')
    x, y = P(61.9, 30.6); la = ease((t - 1.5) / .5)
    d.line((x, y, x + 20, y - 80), fill=mix(INK, la), width=3)
    d.text((x + 20, y - 86), "NIMROZ", font=HX(30), fill=mix(INK, la), anchor='ms')
    return m
MASK = Image.new('L', (W, H), 0); ImageDraw.Draw(MASK).rounded_rectangle((BX0 - 14, BY0 - 14, BX1 + 14, BY1 + 14), 18, fill=255)
def frame(t):
    c = Image.new('RGB', (W, H), BG); c.paste(map_layer(t), (0, 0), MASK); d = ImageDraw.Draw(c)
    # pulse on Nimroz
    if t > 1.6:
        x, y = P(62.1, 30.8); r = 12 + 26 * ((t - 1.6) % 1.4) / 1.4; al = 1 - ((t - 1.6) % 1.4) / 1.4
        d.ellipse((x - r, y - r, x + r, y + r), outline=mix(AMB, al, mix(RED, .85)), width=3)
    c.paste(LOGO, (M, M - 14), LOGO); d.text((M + 68, M - 6), "THE PAKISTAN DAILY", font=HX(28), fill=INK)
    d.rectangle((M, M + 56, W - M, M + 58), fill=LINE)
    a = ease(t / .5)
    d.rectangle((M, 182, M + 14, 202), fill=mix(RED, a)); d.text((M + 28, 176), "AFGHAN OFFICIALS' CLAIM", font=TX(26, "Bold"), fill=mix(RED, a))
    n = min(3, int(1 + 3 * ease((t - .2) / 1.0))) if t > .2 else 0
    d.text((M - 8, 196), str(n) if n else "", font=HK(300), fill=mix(INK, ease(t / .4)))
    d.text((M, 520), "security personnel killed,", font=TX(34, "Bold"), fill=mix(INK, ease((t - .9) / .5)))
    d.text((M, 562), "4 injured", font=TX(34, "Bold"), fill=mix(AMB, ease((t - 1.1) / .5)))
    ha = ease((t - 1.8) / .6); y = 700
    for i, s in enumerate(["Afghan officials say Pakistani jets", "bombed a security post in", "Nimroz province on Monday night."]):
        d.text((M, y + i * 64), s, font=HX(52), fill=mix(INK, ha))
    fa = ease((t - 3.2) / .6); y = 945
    for s in ["The figures come from Nimroz's Information", "and Culture Directorate",
              "Pakistan had not commented, Reuters reported",
              "Days after the attack on the Reko Diq mine camp"]:
        if s.startswith("and"):
            d.text((M + 28, y - 8), s, font=TX(30, "Medium"), fill=mix(INK, fa)); y += 54; continue
        d.ellipse((M, y + 14, M + 12, y + 26), fill=mix(RED, fa)); d.text((M + 28, y), s, font=TX(30, "Medium"), fill=mix(INK, fa)); y += 46 if s.endswith("Information") else 54
    d.text((M, H - 92), "Claim not independently verified. Map: Nimroz province, Afghanistan.", font=TX(20, "Medium"), fill=DIM)
    d.text((M, H - 64), "Sources: Reuters, BBC Urdu, TOLOnews", font=TX(20, "Medium"), fill=DIM)
    return c
if __name__ == '__main__':
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT + '.mp4'], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(DUR); cov.save(OUT + '-cover.png'); clip.story(cov).save(OUT + '-story.png')
