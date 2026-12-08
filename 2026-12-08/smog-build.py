import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/claude/tpd-media/'; sys.path.insert(0,R+'toolkit')
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,PH=1080,820
BG=(22,20,24); HAZE=(70,62,58); INK=(246,242,236); SOFT=(196,186,176); ORG=(255,140,50); RED=(230,60,60); CARD=(46,42,44); OK=(120,200,140)
P=R+'2026-12-08/'
def panel():
    c=Image.new('RGB',(W,PH),BG); d=ImageDraw.Draw(c)
    for i in range(0,PH,4): d.line([(0,i),(W,i)],fill=tuple(int(BG[k]+(HAZE[k]-BG[k])*(i/PH)) for k in range(3)))
    # haze blobs
    h=Image.new('L',(W,PH),0); hd=ImageDraw.Draw(h)
    for x,y,r in [(180,300,220),(620,240,260),(920,420,200),(400,520,240)]: hd.ellipse([x-r,y-r,x+r,y+r],fill=38)
    h=h.filter(ImageFilter.GaussianBlur(90)); c.paste(Image.new('RGB',(W,PH),(150,140,128)),(0,0),h)
    return c,ImageDraw.Draw(c)
# 1 cover: big number + skyline
c,d=panel()
d.text((W//2,300),"SMOG",font=HK(210),fill=INK,anchor='mm')
d.text((W//2,440),"SEASON IN NUMBERS",font=HX(56),fill=ORG,anchor='mm')
x=60
import random; random.seed(4)
while x<1020:
    w=random.randint(40,90); h=random.randint(40,130); d.rectangle([x,600-h,x+w,600],fill=(36,33,36)); x+=w+6
c.save(P+'sm_p1.png')
# 2 Lahore November
c,d=panel()
d.text((W//2,250),"201",font=HK(230),fill=ORG,anchor='mm')
d.text((W//2,385),"µg/m³  PM2.5",font=HX(46),fill=INK,anchor='mm')
d.rounded_rectangle([300,450,780,520],35,fill=RED); d.text((W//2,485),"+4% ON NOV 2025",font=HX(36),fill=INK,anchor='mm')
d.text((W//2,570),"LAHORE · NOVEMBER AVERAGE",font=TX(28,"Bold"),fill=SOFT,anchor='mm')
c.save(P+'sm_p2.png')
# 3 Multan vs Lahore bars
c,d=panel()
d.text((90,185),"NOVEMBER AVERAGE PM2.5 (µg/m³)",font=TX(28,"Bold"),fill=SOFT)
rows=[("Multan",223,RED),("Lahore",201,ORG),("Safe daily limit*",35,OK)]
y=250; mx=223
for k,v,col in rows:
    d.text((90,y),k,font=HX(38),fill=INK)
    bw=int(860*v/mx); d.rounded_rectangle([90,y+52,90+bw,y+102],12,fill=col)
    d.text((90+bw+14 if bw<700 else 90+bw-14,y+77),str(v),font=HK(40),fill=INK if bw<700 else BG,anchor='lm' if bw<700 else 'rm'); y+=120
d.text((90,y+5),"*Pakistan's 24-hour standard",font=TX(24,"SemiBold"),fill=SOFT)
c.save(P+'sm_p3.png')
# 4 17x WHO
c,d=panel()
d.text((W//2,270),"17×",font=HK(250),fill=ORG,anchor='mm')
for i in range(17):
    cx=156+i*48; d.ellipse([cx-18,470-18,cx+18,470+18],fill=ORG)
d.text((W//2,520),"EACH DOT = WHO'S ANNUAL GUIDELINE (5 µg/m³)",font=TX(22,"Bold"),fill=OK,anchor='mm')
d.text((W//2,575),"LAHORE JAN–NOV AVERAGE: 88.1 µg/m³",font=TX(28,"Bold"),fill=SOFT,anchor='mm')
c.save(P+'sm_p4.png')
# 5 IQAir 2 Dec
c,d=panel()
d.text((90,185),"US AQI · IQAIR · MORNING OF 2 DEC",font=TX(28,"Bold"),fill=SOFT)
rows=[("Gujranwala",638),("Muzaffargarh",572),("Lahore",552),("Kasur",551),("Faisalabad",482)]
y=235
for k,v in rows:
    d.rounded_rectangle([90,y,990,y+62],12,fill=CARD)
    bw=int(440*v/638); d.rounded_rectangle([390,y+14,390+bw,y+48],8,fill=RED if v>=500 else ORG)
    d.text((115,y+31),k,font=HX(32),fill=INK,anchor='lm'); d.text((970,y+31),str(v),font=HK(34),fill=INK,anchor='rm'); y+=72
c.save(P+'sm_p5.png')
# 6 question
c,d=panel()
d.ellipse([W//2-150,220,W//2+150,520],outline=ORG,width=14)
d.text((W//2,370),"?",font=HK(220),fill=INK,anchor='mm')
c.save(P+'sm_p6.png')
slides=[
 {"img":P+"sm_p1.png","kick":"EXPLAINER","head":"How bad is Punjab's air this winter?","body":"The latest monthly figures from the Pakistan Air Quality Initiative, and what they mean."},
 {"img":P+"sm_p2.png","kick":"LAHORE","head":"November was worse than last year","body":"Lahore's average fine-particle (PM2.5) level was about 201 µg/m³, up 4% on November 2025.","credit":"Data: Pakistan Air Quality Initiative"},
 {"img":P+"sm_p3.png","kick":"WORST IN THE REPORT","head":"Multan topped November at 223","body":"Both cities averaged roughly six times Pakistan's 24-hour standard of 35 µg/m³, for a whole month.","credit":"Data: Pakistan Air Quality Initiative"},
 {"img":P+"sm_p4.png","kick":"ALL YEAR","head":"Lahore's air: over 17x WHO's guideline","body":"January to November it averaged 88.1 µg/m³, the highest of 11 locations tracked. WHO's annual guideline is 5.","credit":"Data: PAQI, WHO"},
 {"img":P+"sm_p5.png","kick":"PEAK DAY","head":"On 2 December, Lahore led the world","body":"IQAir ranked it the most polluted major city that morning, and several Punjab cities passed 500.","credit":"Data: IQAir"},
 {"img":P+"sm_p6.png","kick":"YOUR TURN","head":"Is smog changing your day?","body":"Masks, closed windows, cancelled plans? Tell us where you are and how the air is in the comments."},
]
json.dump(slides,open(P+'smog-slides.json','w'),indent=1)
subprocess.run(['python3',R+'toolkit/carousel.py',P+'smog-slides.json',P+'smog'],check=True)
sys.path.insert(0,R+'toolkit'); import clip
