import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/tpd-media/'; P=R+'2026-12-09/'
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,PH=1080,820
BG=(12,16,24); PANEL=(22,30,44); INK=(244,244,240); SOFT=(186,194,206); RED=(226,72,72); GRN=(0,170,100); GOLD=(236,192,96)
def base():
    c=Image.new('RGB',(W,PH),BG); return c,ImageDraw.Draw(c)
# 1 cover
c,d=base()
d.text((W//2,175),"REKO DIQ, CHAGAI · 4–5 DECEMBER",font=TX(28,"Bold"),fill=RED,anchor='mm')
d.text((W//2,330),"8",font=HK(250),fill=INK,anchor='mm')
d.text((W//2,470),"hostages killed",font=TX(38),fill=SOFT,anchor='mm')
for i,(n,lab) in enumerate([("5","Pakistanis"),("2","South Africans"),("1","Australian")]):
    x=90+i*310; d.rounded_rectangle([x,520,x+280,610],12,fill=PANEL)
    d.text((x+30,565),n,font=HK(54),fill=GOLD,anchor='lm'); d.text((x+85,565),lab,font=TX(26,"Bold"),fill=INK,anchor='lm')
c.save(P+'rd_p1.png')
# 2 timeline
c,d=base()
d.text((90,175),"WHAT HAPPENED",font=TX(28,"Bold"),fill=GRN)
rows=[("NIGHT OF 4–5 DEC","Militants storm the mining camp"),("23","employees held hostage, officials say"),("24 HRS","standoff ends; all 7 attackers killed"),("AFTER","Barrick suspends operations at the mine")]
for i,(a,b) in enumerate(rows):
    y=235+i*92; d.ellipse([90,y+8,110,y+28],fill=RED)
    if i<3: d.line([(100,y+30),(100,y+92)],fill=(70,80,96),width=3)
    d.text((135,y),a,font=HX(32),fill=INK); d.text((135,y+40),b,font=TX(26),fill=SOFT)
c.save(P+'rd_p2.png')
# 3 Australia quote
c,d=base()
d.text((90,175),"AUSTRALIA · PM ANTHONY ALBANESE",font=TX(28,"Bold"),fill=GRN)
d.text((80,190),"“",font=HK(260),fill=(60,72,92))
for i,l in enumerate(["…unequivocally","condemns this","terrorist attack”"]):
    d.text((110,330+i*78),l,font=HX(66),fill=GOLD)
c.save(P+'rd_p3.png')
# 4 South Africa
c,d=base()
d.text((90,175),"SOUTH AFRICA",font=TX(28,"Bold"),fill=GRN)
d.text((90,215),"2",font=HK(230),fill=INK)
d.text((260,265),"South African\ncitizens killed",font=TX(36),fill=SOFT,spacing=10)
d.rounded_rectangle([90,505,990,600],12,fill=PANEL)
d.text((120,552),"Pretoria calls it a heinous act of terror",font=TX(32,"Bold"),fill=INK,anchor='lm')
c.save(P+'rd_p4.png')
# 5 grid
c,d=base()
d.text((90,175),"ALSO CONDEMNED THE ATTACK",font=TX(28,"Bold"),fill=GRN)
names=["United States","United Kingdom","China","Saudi Arabia","Türkiye","Canada"]
for i,n in enumerate(names):
    x=90+(i%2)*460; y=225+(i//2)*120
    d.rounded_rectangle([x,y,x+440,y+100],12,fill=PANEL); d.rectangle([x,y,x+10,y+100],fill=GRN)
    d.text((x+40,y+50),n,font=HX(38),fill=INK,anchor='lm')
c.save(P+'rd_p5.png')
# 6 claim vs denial
c,d=base()
d.text((90,175),"THE BLAME",font=TX(28,"Bold"),fill=GRN)
for i,(who,what,col) in enumerate([("PAKISTAN","Interior Minister Mohsin Naqvi alleges India's RAW backed the attack",GOLD),("INDIA","Foreign ministry rejects the allegations as baseless",RED)]):
    y=225+i*190; d.rounded_rectangle([90,y,990,y+170],12,fill=PANEL); d.rectangle([90,y,100,y+170],fill=col)
    d.text((130,y+25),who,font=HX(36),fill=col)
    yy=y+78
    words=what.split(); line=""
    for w_ in words:
        t=(line+" "+w_).strip()
        if d.textlength(t,font=TX(30))>820: d.text((130,yy),line,font=TX(30),fill=INK); yy+=40; line=w_
        else: line=t
    d.text((130,yy),line,font=TX(30),fill=INK)
c.save(P+'rd_p6.png')
slides=[
 {"img":P+"rd_p1.png","kick":"REACTIONS ROUNDUP","head":"Who condemned the Reko Diq attack","body":"Three countries lost citizens. Here is what governments said, and who Pakistan blames."},
 {"img":P+"rd_p2.png","kick":"THE ATTACK","head":"A day-long hostage siege","body":"The camp in Chagai, Balochistan, runs Pakistan's biggest copper-gold project, half-owned by Barrick."},
 {"img":P+"rd_p3.png","kick":"AUSTRALIA","head":"One Australian killed","body":"Albanese and Foreign Minister Penny Wong condemned the killing. Canberra is helping the family.","quote":False},
 {"img":P+"rd_p4.png","kick":"SOUTH AFRICA","head":"Two South Africans killed","body":"Foreign Minister Ronald Lamola condemned the attack. Pretoria is giving consular support to the families."},
 {"img":P+"rd_p5.png","kick":"WORLD REACTION","head":"Condemnation from around the world","body":"PM Shehbaz Sharif visited the Australian and South African high commissions on 7 December to offer condolences."},
 {"img":P+"rd_p6.png","kick":"CLAIM AND DENIAL","head":"Pakistan blames India; Delhi denies it","body":"The claims have not been independently verified."},
]
json.dump(slides,open(P+'rekodiq-slides.json','w'),indent=1)
