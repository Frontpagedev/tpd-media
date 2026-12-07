import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/claude/tpd-media/'; sys.path.insert(0,R+'toolkit/geo'); import mapdata
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,H,M=1080,1350,76
# new look: deep forest green, cream ink, coral accent
BG=(10,24,18); INK=(246,242,230); SOFT=(184,198,186); ACC=(255,122,89); MINT=(120,214,160); LINE=(36,62,50); CARD=(17,36,28)
LOGO=Image.open(R+'toolkit/logo.png').convert('RGBA').resize((54,54))
def wrap(d,f,t,w):
    out=[];cur=''
    for wd in t.split():
        n=(cur+' '+wd).strip()
        if d.textlength(n,font=f)<=w: cur=n
        else: out.append(cur); cur=wd
    if cur: out.append(cur)
    return out
def para(d,y,t,f,fill,lh,w=W-2*M,x=M):
    for ln in wrap(d,f,t,w): d.text((x,y),ln,font=f,fill=fill); y+=lh
    return y
N=6
def base(n):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    c.paste(LOGO,(M,M-14),LOGO); d.text((M+68,M-6),"THE PAKISTAN DAILY",font=HX(28),fill=INK)
    d.text((W-M,M-2),f"{n}/{N}",font=TX(24,"Bold"),fill=SOFT,anchor='ra')
    d.rectangle((M,M+56,W-M,M+58),fill=LINE)
    d.text((M,H-74),"Sources: Express Tribune, HUM News, Pakistan Today",font=TX(19,"Medium"),fill=(118,140,126))
    return c,d
def kicker(d,y,t,col=ACC):
    d.rectangle((M,y+6,M+14,y+26),fill=col); d.text((M+28,y),t,font=TX(26,"Bold"),fill=col); return y+56
# ---- map: whole Pakistan incl. AJK and GB, AJK highlighted
P=mapdata.provinces(); allp=[pt for v in P.values() for poly in v for pt in poly]
lo0,lo1=min(p[0] for p in allp),max(p[0] for p in allp); la0,la1=min(p[1] for p in allp),max(p[1] for p in allp)
mh=560; sc=mh/(la1-la0); mw=int((lo1-lo0)*sc); ox=W-M-mw+10; oy=150
def pr(p): return (ox+(p[0]-lo0)*sc, oy+(la1-p[1])*sc)
HL={'Azad Kashmir'}
glow=Image.new('L',(W,H),0); dg=ImageDraw.Draw(glow)
for n,polys in P.items():
    for poly in polys:
        if n in HL: dg.polygon([pr(p) for p in poly],fill=170)
glow=glow.filter(ImageFilter.GaussianBlur(26))
MAP=Image.new('RGB',(W,H),BG); MAP.paste(Image.new('RGB',(W,H),(140,60,40)),(0,0),glow)
dm=ImageDraw.Draw(MAP)
for n,polys in P.items():
    for poly in polys:
        dm.polygon([pr(p) for p in poly],fill=ACC if n in HL else (30,58,46),outline=(255,214,196) if n in HL else (74,108,92))
rx,ry=pr((73.76,33.86))
# ---- 1 cover
c,d=base(1); c.paste(MAP.crop((0,140,W,740)),(0,140)); d=ImageDraw.Draw(c)
d.ellipse((rx-10,ry-10,rx+10,ry+10),fill=INK,outline=BG,width=3)
lx=M; ly=ry+150
d.multiline_text((lx,ly-18),"RAWALAKOT\nAzad Kashmir",font=HX(30),fill=INK,spacing=4)
d.line((lx+200,ly-2,rx-8,ry+8),fill=INK,width=3)
y=770; y=kicker(d,y,"AZAD KASHMIR · AFTER SIX MONTHS")
y=para(d,y,"The Rawalakot sit-ins are over. Now what?",HK(80),INK,88)
y+=16; y=para(d,y,"The banned JAAC called off its protest on Sunday. How it began, what it wanted, what it cost, and what is still unknown.",TX(31,"Medium"),SOFT,44)
assert y<H-100,y; c.save('rawalakot_1.png')
# ---- 2 timeline (horizontal-ish stacked cards, different from KP's vertical rail)
c,d=base(2); y=200; y=kicker(d,y,"HOW IT GOT HERE")
ev=[("2023","The JAAC emerges","A protest movement over flour and electricity prices in Azad Kashmir"),
    ("OCT 2025","An agreement with the government","The JAAC later says it was not implemented"),
    ("6 JUNE","The AJK government bans the JAAC","Days before a planned 9 June long march on Muzaffarabad"),
    ("JUNE","Sit-ins begin around Rawalakot","The main camp at Dairik, on the town's outskirts"),
    ("6 DEC","The JAAC calls the sit-ins off","After six months, citing assurances from local elders")]
for i,(dt,h,b) in enumerate(ev):
    hot=dt=="6 DEC"; col=ACC if hot else MINT
    hh=150
    d.rounded_rectangle((M,y,W-M,y+hh),16,fill=CARD if not hot else (48,34,28),outline=col if hot else LINE,width=2)
    d.text((M+28,y+24),dt,font=HK(34),fill=col)
    yy=para(d,y+22,h,TX(31,"Bold"),INK,40,W-2*M-280,M+250); para(d,yy+2,b,TX(25,"Medium"),SOFT,33,W-2*M-280,M+250)
    y+=hh+16
assert y<H-90,y; c.save('rawalakot_2.png')
# ---- 3 what they wanted
c,d=base(3); y=230; y=kicker(d,y,"WHAT THE JAAC WANTED")
d.text((M,y-20),"12",font=HK(300),fill=ACC)
para(d,y+40,"seats in the AJK Legislative Assembly reserved for Kashmiri refugees settled in Pakistan",TX(36,"Bold"),INK,48,W-2*M-420,M+420)
y+=330
y=para(d,y,"Abolishing them became the movement's central demand.",TX(34,"SemiBold"),INK,46); y+=30
d.rectangle((M,y,W-M,y+2),fill=LINE); y+=36
for t in ["It also wants an end to the privileges of the political elite.","It began in 2023 over the price of flour and electricity, then widened into political demands."]:
    d.ellipse((M,y+12,M+14,y+26),fill=MINT); y=para(d,y,t,TX(31,"Medium"),SOFT,44,W-2*M-40,M+40)+22
assert y<H-100,y; c.save('rawalakot_3.png')
# ---- 4 the cost
c,d=base(4); y=220; y=kicker(d,y,"WHAT IT COST")
stats=[("6","months of sit-ins and blockades around Rawalakot"),("3","JAAC members killed during the unrest, the committee says: Shahzaib Habib, Usman and Fahad Barkat")]
for b,t in stats:
    d.text((M,y-18),b,font=HK(150),fill=ACC)
    yy=para(d,y+20,t,TX(32,"SemiBold"),INK,44,W-2*M-200,M+200); y=max(y+200,yy+40)
d.rectangle((M,y,W-M,y+2),fill=LINE); y+=36
y=para(d,y,"The bodies of the three were handed to their families on Sunday, the day the sit-ins ended. The JAAC remains a banned organisation. It says transport and markets will reopen across Azad Kashmir.",TX(30,"Medium"),SOFT,42)
assert y<H-100,y; c.save('rawalakot_4.png')
# ---- 5 how it ended: two voices
c,d=base(5); y=210; y=kicker(d,y,"HOW IT ENDED")
def side(y,who,col,head,body):
    hl=wrap(d,HX(40),head,W-2*M-80); bl=wrap(d,TX(29,"Medium"),body,W-2*M-80)
    hh=30+50+len(hl)*50+16+len(bl)*40+34
    d.rounded_rectangle((M,y,W-M,y+hh),18,fill=CARD,outline=LINE,width=2); d.rectangle((M,y+18,M+6,y+hh-18),fill=col)
    d.text((M+34,y+28),who,font=TX(26,"Bold"),fill=col); yy=y+80
    for l in hl: d.text((M+34,yy),l,font=HX(40),fill=INK); yy+=50
    yy+=16
    for l in bl: d.text((M+34,yy),l,font=TX(29,"Medium"),fill=SOFT); yy+=40
    return y+hh+30
y=side(y,"THE JAAC",ACC,"“Firm assurances” from Rawalakot's elders","Core member Umar Nazir Kashmiri announced the end at the main sit-in on Sunday. He said the decision followed assurances from the area's respected representatives.")
y=side(y,"THE ADMINISTRATION",MINT,"Thanks to local notables and civil society","Rawalakot's deputy commissioner, Raja Sadaqat Khan, credited local elders and said the administration would work to fully establish the writ of the state.")
assert y<H-100,y; c.save('rawalakot_5.png')
# ---- 6 what we don't know
c,d=base(6); y=220; y=kicker(d,y,"WHAT WE DON'T KNOW YET")
qs=["What exactly was promised: the assurances have not been set out in public","Whether the ban on the JAAC will be lifted","What happens to the demand to abolish the 12 refugee seats"]
for i,q in enumerate(qs):
    d.text((M,y-6),f"{i+1}",font=HK(84),fill=ACC); y=max(y+100,para(d,y+8,q,TX(34,"SemiBold"),INK,46,W-2*M-110,M+110)+40)
y+=10; d.rectangle((M,y,W-M,y+2),fill=LINE); y+=40
y=para(d,y,"Any of the three will show whether this is a settlement or a pause.",TX(31,"Medium"),SOFT,44)
y+=30; d.text((M,y),"thepakistandaily.com",font=HX(34),fill=INK); y+=50
assert y<H-100,y; c.save('rawalakot_6.png')
sh=Image.new('RGB',(360*6,450))
for i in range(6): sh.paste(Image.open(f'rawalakot_{i+1}.png').resize((360,450)),(i*360,0))
sh.save('/tmp/claude-0/-home-claude/e52bc669-f6df-5933-a32e-9c2b84cfe40b/scratchpad/chk.jpg',quality=88)
