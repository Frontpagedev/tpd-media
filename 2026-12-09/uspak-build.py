import json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/claude/tpd-media/'; P=R+'2026-12-09/'
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,PH=1080,820
BG=(12,16,24); PANEL=(22,30,44); INK=(244,244,240); SOFT=(186,194,206); BLUE=(90,150,240); GRN=(0,170,100); GOLD=(236,192,96); RED=(226,72,72)
def base():
    c=Image.new('RGB',(W,PH),BG); return c,ImageDraw.Draw(c)
def wraptext(d,x,y,txt,f,maxw,fill,lh):
    line=""
    for w_ in txt.split():
        t=(line+" "+w_).strip()
        if d.textlength(t,font=f)>maxw: d.text((x,y),line,font=f,fill=fill); y+=lh; line=w_
        else: line=t
    d.text((x,y),line,font=f,fill=fill); return y+lh
# 2 the visit timeline
c,d=base()
d.text((90,175),"THE VISIT",font=TX(28,"Bold"),fill=GRN)
rows=[("WED 9 DEC","Hooker calls on PM Shehbaz Sharif"),("THU 10 DEC","Pakistan-US Bilateral Political Consultations"),("WHERE","Ministry of Foreign Affairs, Islamabad"),("WHO","Hooker leads a State Department delegation")]
for i,(a,b) in enumerate(rows):
    y=228+i*92; d.ellipse([90,y+8,110,y+28],fill=BLUE if i<2 else GOLD)
    if i<3: d.line([(100,y+30),(100,y+92)],fill=(70,80,96),width=3)
    d.text((135,y),a,font=HX(32),fill=INK); d.text((135,y+40),b,font=TX(26),fill=SOFT)
c.save(P+'us_p2.png')
# 3 terrorism
c,d=base()
d.text((90,175),"ON THE TABLE · 1",font=TX(28,"Bold"),fill=GRN)
d.text((90,215),"Counterterrorism",font=HK(72),fill=INK)
for i,t in enumerate(["PM thanked the US for its strong condemnation of the Reko Diq attack","He said the initial probe points to foreign elements and terror groups operating from Afghan territory"]):
    y=330+i*135; d.rounded_rectangle([90,y,990,y+120],12,fill=PANEL); d.rectangle([90,y,100,y+120],fill=RED)
    wraptext(d,130,y+22,t,TX(29),830,INK,40)
c.save(P+'us_p3.png')
# 4 Iran
c,d=base()
d.text((90,175),"ON THE TABLE · 2",font=TX(28,"Bold"),fill=GRN)
d.text((90,215),"US–Iran channel",font=HK(72),fill=INK)
bx=[(90,"WASHINGTON"),(690,"TEHRAN")]
for x,n in bx:
    d.rounded_rectangle([x,350,x+300,450],14,fill=PANEL); d.text((x+150,400),n,font=HX(34),fill=INK,anchor='mm')
d.rounded_rectangle([420,370,660,430],30,fill=GRN); d.text((540,400),"ISLAMABAD",font=HX(28),fill=(8,20,14),anchor='mm')
d.line([(390,400),(420,400)],fill=GRN,width=5); d.line([(660,400),(690,400)],fill=GRN,width=5)
wraptext(d,90,500,"Pakistan is ready to facilitate further US-Iran exchanges to implement the Islamabad MoU, the PM said",TX(30),900,SOFT,42)
c.save(P+'us_p4.png')
# 5 economy
c,d=base()
d.text((90,175),"ON THE TABLE · 3",font=TX(28,"Bold"),fill=GRN)
d.text((90,215),"Beyond security",font=HK(72),fill=INK)
for i,n in enumerate(["Trade","Investment","Energy","IT","Education"]):
    x=90+(i%3)*305; y=330+(i//3)*120
    d.rounded_rectangle([x,y,x+285,y+100],12,fill=PANEL); d.rectangle([x,y,x+10,y+100],fill=BLUE)
    d.text((x+40,y+50),n,font=HX(36),fill=INK,anchor='lm')
c.save(P+'us_p5.png')
# 6 know / don't know
c,d=base()
d.text((90,175),"WHAT WE DON'T KNOW YET",font=TX(28,"Bold"),fill=GOLD)
for i,t in enumerate(["Who leads Pakistan's side on Thursday","The full agenda of the consultations","Whether any agreement will be signed"]):
    y=228+i*112; d.rounded_rectangle([90,y,990,y+96],12,fill=PANEL)
    d.text((130,y+48),"?",font=HK(52),fill=GOLD,anchor='lm'); d.text((190,y+48),t,font=TX(31,"Bold"),fill=INK,anchor='lm')
c.save(P+'us_p6.png')
slides=[
 {"img":P+"pm-office-hooker-shehbaz-handout.jpg","fy":0.5,"kick":"WHAT WE KNOW · PAKISTAN–US TALKS","head":"Washington's envoy is in Islamabad. What's on the table?","body":"US Under Secretary Allison Hooker met PM Shehbaz Sharif on Wednesday, a day before formal talks.","credit":"Photo: PM Office handout"},
 {"img":P+"us_p2.png","kick":"THE TIMELINE","head":"A courtesy call, then talks","body":"Wednesday's meeting came ahead of the Bilateral Political Consultations on Thursday, the PM Office said."},
 {"img":P+"us_p3.png","kick":"TERRORISM","head":"Reko Diq was raised","body":"The PM called for close Pakistan-US cooperation against terrorism, the PM Office said."},
 {"img":P+"us_p4.png","kick":"IRAN","head":"Pakistan offers to keep mediating","body":"Hooker praised Pakistan's constructive role in regional peace, the PM Office said."},
 {"img":P+"us_p5.png","kick":"THE ECONOMY","head":"Five areas named for cooperation","body":"The PM spoke of 'positive momentum' in ties; Hooker conveyed US interest in a broad-based, forward-looking partnership."},
 {"img":P+"us_p6.png","kick":"WHAT'S NEXT","head":"Thursday's talks at the Foreign Office","body":"We will update when the two sides issue statements."},
]
json.dump(slides,open(P+'uspak-slides.json','w'),indent=1)
subprocess.run(['python3',R+'toolkit/carousel.py',P+'uspak-slides.json',P+'uspak'],check=True)
