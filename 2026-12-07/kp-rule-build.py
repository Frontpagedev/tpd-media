import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/claude/tpd-media/'; sys.path.insert(0,R+'toolkit/geo'); import mapdata
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
def LO(s):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf',s)
    try: f.set_variation_by_axes([600])
    except Exception: pass
    return f
W,H,M=1080,1350,76
BG=(9,16,20); INK=(244,246,250); SOFT=(178,190,200); TEAL=(0,178,150); GOLD=(236,192,96); LINE=(36,52,58); CARD=(15,26,32)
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
    d.text((M,H-74),"Sources: Dawn, Geo News, Arab News, Pakistan Times, Express Tribune, ARY",font=TX(19,"Medium"),fill=(110,124,134))
    return c,d
def kicker(d,y,t,col=TEAL):
    d.rectangle((M,y+6,M+14,y+26),fill=col); d.text((M+28,y),t,font=TX(26,"Bold"),fill=col); return y+56
# ---- map
P=mapdata.provinces(); allp=[pt for v in P.values() for poly in v for pt in poly]
lo0,lo1=min(p[0] for p in allp),max(p[0] for p in allp); la0,la1=min(p[1] for p in allp),max(p[1] for p in allp)
mh=560; sc=mh/(la1-la0); mw=int((lo1-lo0)*sc); ox=W-M-mw+20; oy=150
def pr(p): return (ox+(p[0]-lo0)*sc, oy+(la1-p[1])*sc)
KP={'N.W.F.P.','F.A.T.A.'}
c0=Image.new('RGB',(W,H),BG); dm=ImageDraw.Draw(c0)
glow=Image.new('L',(W,H),0); dg=ImageDraw.Draw(glow)
for n,polys in P.items():
    for poly in polys:
        if n in KP: dg.polygon([pr(p) for p in poly],fill=150)
glow=glow.filter(ImageFilter.GaussianBlur(28))
c1=Image.new('RGB',(W,H),BG); c1.paste(Image.new('RGB',(W,H),(120,90,30)),(0,0),glow)
dm=ImageDraw.Draw(c1)
for n,polys in P.items():
    for poly in polys:
        dm.polygon([pr(p) for p in poly],fill=GOLD if n in KP else (28,48,54),outline=(70,96,104) if n not in KP else (255,230,170))
kx=[pr(p) for n in KP for poly in P[n] for p in poly]; kcx=sum(p[0] for p in kx)/len(kx); kcy=sum(p[1] for p in kx)/len(kx)
MAP=c1
# ---- 1 cover
c,d=base(1); c.paste(MAP.crop((0,140,W,740)),(0,140)); d=ImageDraw.Draw(c)
d.multiline_text((M,kcy+10),"KHYBER\nPAKHTUNKHWA",font=HX(30),fill=INK,spacing=4); d.line((M+250,kcy+26,kcx-6,kcy+4),fill=INK,width=3); d.ellipse((kcx-9,kcy-5,kcx+9,kcy+13),fill=INK)
y=770; y=kicker(d,y,"TOMORROW IN PARLIAMENT · 2PM")
y=para(d,y,"Two more months of governor's rule in KP?",HK(80),INK,88)
y+=16; y=para(d,y,"A joint sitting votes on Tuesday to extend it. How the province got here, what the vote decides, and what is still unknown.",TX(31,"Medium"),SOFT,44)
assert y<H-100,y; c.save('kp_1.png')
# ---- 2 timeline
c,d=base(2); y=200; y=kicker(d,y,"HOW WE GOT HERE")
ev=[("11 OCT","Governor's rule and an emergency imposed in KP","President Zardari, on PM Shehbaz Sharif's advice, under Articles 232 and 234"),
    ("15 OCT","Parliament approves the move","A joint sitting endorses it amid opposition protests"),
    ("8 DEC","Joint sitting on an extension","Tuesday, 2pm, summoned by the President"),
    ("11 DEC","First two months run out","The minister says approval must come before then"),
    ("APRIL","Six-month limit","Governor's rule cannot run longer than six months in total")]
x0=M+190
d.line((x0,y+20,x0,y+5*178-60),fill=LINE,width=4)
for i,(dt,h,b) in enumerate(ev):
    hot=dt=="8 DEC"; col=GOLD if hot else TEAL
    d.ellipse((x0-13,y+8,x0+13,y+34),fill=col if hot else BG,outline=col,width=4)
    d.text((M,y+2),dt,font=HK(38),fill=col)
    yy=para(d,y,h,TX(32,"Bold"),INK,42,W-M-x0-34,x0+34); para(d,yy+2,b,TX(26,"Medium"),SOFT,36,W-M-x0-34,x0+34)
    y+=178
c.save('kp_2.png')
# ---- 3 what the vote decides
c,d=base(3); y=300; y=kicker(d,y,"WHAT TUESDAY'S VOTE DECIDES")
y=para(d,y,"Two measures, two clocks",HK(76),INK,84); y+=30
def box(y,title,col,lines):
    hh=58+sum(len(wrap(d,TX(33,"Medium"),l,W-2*M-80))*46+14 for l in lines)+30
    d.rounded_rectangle((M,y,W-M,y+hh),18,fill=CARD,outline=LINE,width=2); d.rectangle((M,y+18,M+6,y+hh-18),fill=col)
    d.text((M+34,y+26),title,font=HX(34),fill=col); yy=y+80
    for l in lines: yy=para(d,yy,l,TX(33,"Medium"),INK,46,W-2*M-80,M+34)+14
    return y+hh+26
y=box(y,"GOVERNOR'S RULE",GOLD,["Parliament must approve it every two months. Tuesday's vote is on two more, from 11 December.","Six months at most: the minister says it will end then."])
y=box(y,"THE EMERGENCY",TEAL,["Has no end date. The government says it stays until terrorism is defeated."])
assert y<H-100,y; c.save('kp_3.png')
# ---- 4 who runs KP
c,d=base(4); y=230; y=kicker(d,y,"WHO RUNS KP NOW")
big=[("1","governor, Faisal Karim Kundi, holds the province's executive powers"),("11","members of a technocratic advisory council assist him"),("6","months is the most governor's rule can last; the clock started on 11 October")]
for b,t in big:
    d.text((M,y-12),b,font=HK(150),fill=GOLD); para(d,y+24,t,TX(33,"SemiBold"),INK,46,W-2*M-250,M+250); y+=230
y+=10; d.rectangle((M,y,W-M,y+2),fill=LINE); y+=36
y=para(d,y,"The elected PTI-led provincial government has been suspended since 11 October; the governor runs KP on behalf of the federal government.",TX(31,"Medium"),SOFT,44)
assert y<H-100,y; c.save('kp_4.png')
# ---- 5 two sides
c,d=base(5); y=210; y=kicker(d,y,"TWO SIDES")
def side(y,who,col,quote,body):
    ql=wrap(d,LO(42),quote,W-2*M-80); bl=wrap(d,TX(29,"Medium"),body,W-2*M-80)
    hh=30+50+len(ql)*52+16+len(bl)*40+34
    d.rounded_rectangle((M,y,W-M,y+hh),18,fill=CARD,outline=LINE,width=2); d.rectangle((M,y+18,M+6,y+hh-18),fill=col)
    d.text((M+34,y+28),who,font=TX(26,"Bold"),fill=col); yy=y+80
    for l in ql: d.text((M+34,yy),l,font=LO(42),fill=INK); yy+=52
    yy+=16
    for l in bl: d.text((M+34,yy),l,font=TX(29,"Medium"),fill=SOFT); yy+=40
    return y+hh+30
y=side(y,"THE GOVERNMENT",GOLD,"“Deliberate disengagement” from the fight against terrorism","That is how the Centre described the PTI provincial government when it imposed the rule. The parliamentary affairs minister says the emergency will remain “until terrorism is completely wiped out”.")
y=side(y,"PTI",TEAL,"Rejects the case for the takeover","The party, whose provincial government was suspended, rejects the militancy allegations and has challenged the emergency and governor's rule in the Peshawar High Court.")
assert y<H-100,y; c.save('kp_5.png')
# ---- 6 what we don't know
c,d=base(6); y=220; y=kicker(d,y,"WHAT WE DON'T KNOW YET")
qs=["How the opposition will respond on the floor on Tuesday","When the Peshawar High Court will rule on PTI's challenge","What replaces governor's rule when the six months end in April, and how long the emergency lasts after that"]
for i,q in enumerate(qs):
    d.text((M,y-6),f"{i+1}",font=HK(84),fill=GOLD); y=max(y+100,para(d,y+8,q,TX(34,"SemiBold"),INK,46,W-2*M-110,M+110)+40)
y+=10; d.rectangle((M,y,W-M,y+2),fill=LINE); y+=40
y=para(d,y,"The government expects its coalition partners, the PPP among them, to back the extension.",TX(31,"Medium"),SOFT,44)
y+=30; d.text((M,y),"thepakistandaily.com",font=HX(34),fill=INK); y+=50
assert y<H-100,y; c.save('kp_6.png')
sh=Image.new('RGB',(360*6,450))
for i in range(6): sh.paste(Image.open(f'kp_{i+1}.png').resize((360,450)),(i*360,0))
sh.save('/tmp/claude-0/-home-claude/6d591c59-6c49-55e0-8684-643d1f19b176/scratchpad/chk.jpg',quality=88)
