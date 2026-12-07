from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from scipy import ndimage
R='/home/claude/tpd-media/'; ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
def LO(s):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf',s)
    try: f.set_variation_by_axes([600])
    except Exception: pass
    return f
W,H,M=1080,1350,76
BG=(10,13,22); INK=(244,246,250); SOFT=(178,186,202); RED=(222,44,54); GOLD=(236,192,96); LINE=(40,48,66)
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
    # subtle grid
    for gx in range(0,W,60): d.line((gx,0,gx,H),fill=(14,18,29))
    for gy in range(0,H,60): d.line((0,gy,W,gy),fill=(14,18,29))
    c.paste(LOGO,(M,M-14),LOGO); d.text((M+68,M-6),"THE PAKISTAN DAILY",font=HX(28),fill=INK)
    d.text((W-M,M-2),f"{n}/{N}",font=TX(24,"Bold"),fill=SOFT,anchor='ra')
    d.text((M,H-74),"Sources: official statements, Dawn, Pakistan Today, Daily Times",font=TX(19,"Medium"),fill=(110,118,136))
    return c,d
def kicker(d,y,t,col=RED):
    d.rectangle((M,y+6,M+14,y+26),fill=col); d.text((M+28,y),t,font=TX(26,"Bold"),fill=col); return y+56
def card(c,d,y,country,who,said,quote=None,h=None):
    x0,x1=M,W-M
    lines=wrap(d,TX(30,"Medium"),said,x1-x0-60)
    ql=wrap(d,LO(38),quote,x1-x0-60) if quote else []
    hh=h or (40+54+44+len(ql)*48+(12 if ql else 0)+len(lines)*42+30)
    d.rounded_rectangle((x0,y,x1,y+hh),18,fill=(17,22,36),outline=LINE,width=2)
    d.rectangle((x0,y+18,x0+6,y+hh-18),fill=RED)
    d.text((x0+30,y+30),country.upper(),font=HK(44),fill=INK)
    d.text((x0+30,y+86),who,font=TX(24,"Bold"),fill=GOLD)
    yy=y+130
    for ln in ql: d.text((x0+30,yy),ln,font=LO(38),fill=INK); yy+=48
    if ql: yy+=12
    for ln in lines: d.text((x0+30,yy),ln,font=TX(30,"Medium"),fill=SOFT); yy+=42
    return y+hh+26
# ---- map
mi0=Image.open('/mnt/user-data/uploads/97b73f6b-image.jpg').convert('RGB'); K=6
mi=np.asarray(mi0.resize((mi0.width*K,mi0.height*K),Image.LANCZOS)).astype(int)
Y0,Y1=26*K,int(mi0.height*0.86)*K
green=(mi[:,:,1]>mi[:,:,0]+25)&(mi[:,:,1]>mi[:,:,2]+10)&(mi[:,:,1]<150); green[:Y0]=False; green[Y1:]=False
lab,n=ndimage.label(green); sizes=ndimage.sum(green,lab,range(1,n+1)); keep=np.zeros_like(green)
for k in range(n):
    if sizes[k]>400*K: keep|=(lab==k+1)
sil=ndimage.binary_fill_holes(ndimage.binary_closing(keep,iterations=2*K))
inner=ndimage.binary_erosion(sil,iterations=2*K); med=np.median(mi[:,:,1][inner]); border=inner&(mi[:,:,1]>med+14); border=ndimage.binary_dilation(border,iterations=2); lb,nb=ndimage.label(border); sz=ndimage.sum(border,lb,range(1,nb+1)); border=np.isin(lb,[k+1 for k in range(nb) if sz[k]>60*K*K])
ys_,xs_=np.where(sil); PD=60; bx=(max(0,xs_.min()-PD),max(0,ys_.min()-PD),xs_.max()+PD,ys_.max()+PD)
mh=600; mw=int((bx[2]-bx[0])*(mh/(bx[3]-bx[1]))); ox=W-M-mw+40; oy=150
def up(a): return Image.fromarray((a[bx[1]:bx[3],bx[0]:bx[2]]*255).astype('uint8')).resize((mw,mh),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
S=up(sil).point(lambda v:255 if v>127 else 0).filter(ImageFilter.GaussianBlur(0.8)); Bm=up(border)
Sa=np.asarray(S)>127; row=int(mh*0.57); xs=np.where(Sa[row])[0]; PX=int(xs.min()+(xs.max()-xs.min())*0.11); PY=row
# ---- 1 cover
c,d=base(1)
glow=S.filter(ImageFilter.GaussianBlur(30)).point(lambda v:int(v*0.4))
c.paste(Image.new('RGB',(mw,mh),(150,14,24)),(ox,oy),glow); c.paste(Image.new('RGB',(mw,mh),(70,10,18)),(ox,oy),S)
c.paste(Image.new('RGB',(mw,mh),(200,80,86)),(ox,oy),Bm)
edge=S.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3)); c.paste(Image.new('RGB',(mw,mh),(230,110,110)),(ox,oy),edge)
d=ImageDraw.Draw(c); cx,cy=ox+PX,oy+PY
for r,a in ((60,40),(38,90)): d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(255,90,90),width=3)
d.ellipse((cx-13,cy-13,cx+13,cy+13),fill=RED,outline=INK,width=3)
d.line((cx,cy,cx-120,cy+130),fill=INK,width=3); d.text((cx-130,cy+138),"REKO DIQ",font=HX(30),fill=INK,anchor='ra') if cx-130>200 else d.text((M,cy+138),"REKO DIQ, CHAGAI",font=HX(30),fill=INK)
y=780; y=kicker(d,y,"THE WORLD REACTS")
y=para(d,y,"8 countries condemn the Reko Diq attack",HK(86),INK,94)
y+=18; y=para(d,y,"From Washington to Beijing, Riyadh to Moscow. Who said what after 8 workers were killed at Pakistan's biggest mine project.",TX(31,"Medium"),SOFT,44)
assert y<H-100,y; c.save('s1.png')
# ---- 2 US
c,d=base(2); y=320; y=kicker(d,y,"THE UNITED STATES")
y=para(d,y,"“Cowardly terrorist attack”",LO(76),INK,90); y+=20
y=para(d,y,"The US embassy in Islamabad condemned the attack on workers it said were “working toward Pakistan's prosperity”.",TX(33,"Medium"),SOFT,48); y+=30
d.rounded_rectangle((M,y,W-M,y+300),18,fill=(17,22,36),outline=LINE,width=2); d.rectangle((M,y+18,M+6,y+282),fill=GOLD)
d.text((M+34,y+34),"WHY IT STANDS OUT",font=TX(24,"Bold"),fill=GOLD)
para(d,y+80,"Washington thanked Pakistan's Army for its swift action, which it said saved many lives, including one American citizen, and said it stands with Pakistan against terrorists.",TX(32,"SemiBold"),INK,46,W-2*M-70,M+34)
c.save('s2.png')
# ---- 3 Australia, Canada
c,d=base(3); y=310; y=kicker(d,y,"COUNTRIES WITH PEOPLE AT THE MINE")
y=card(c,d,y,"Australia","PM Anthony Albanese · FM Penny Wong","An Australian was among those killed. Albanese condemned the attack; other Australians are safe and getting consular help.",quote="“Appalling terrorist attack.” — Wong")
y=card(c,d,y,"Canada","Foreign Minister Anita Anand","Condemned the attack, contacted Canadian miner Barrick to offer help and called Deputy PM Ishaq Dar to convey condolences.")
assert y<H-100,y; c.save('s3.png')
# ---- 4 China, Russia, Iran
c,d=base(4); y=240; y=kicker(d,y,"THE NEIGHBOURS AND BIG POWERS")
y=card(c,d,y,"China","Embassy in Pakistan","Deep sorrow, condolences to the families, and solidarity with Pakistan against all terrorism.")
y=card(c,d,y,"Russia","Embassy in Pakistan","Condemned the attack and wished the injured a swift recovery.")
y=card(c,d,y,"Iran","Embassy in Islamabad","Called it reprehensible; said terrorism threatens regional peace and needs collective action.")
assert y<H-100,y; c.save('s4.png')
# ---- 5 Saudi, Turkiye + Pakistan
c,d=base(5); y=240; y=kicker(d,y,"THE GULF AND TÜRKIYE")
y=card(c,d,y,"Saudi Arabia","Ministry of Foreign Affairs","Strongly condemned the armed assault and rejected violence against civilians.")
y=card(c,d,y,"Türkiye","Embassy in Pakistan","Strongly condemned the “heinous” attack, offered condolences and full solidarity with Pakistan.")
y=card(c,d,y,"Pakistan","President Zardari · PM Shehbaz Sharif","Both condemned the attack. The state blames groups it calls Fitna al Hindustan.")
assert y<H-100,y; c.save('s5.png')
# ---- 6 cost
c,d=base(6); y=250; y=kicker(d,y,"THE COST")
stats=[("8","workers killed: 5 Pakistanis, 3 foreign nationals"),("ALL","operations suspended at Reko Diq by Barrick"),("1","soldier also killed in the fighting")]
for big,t in stats:
    d.text((M,y-10),big,font=HK(150 if len(big)==1 else 96),fill=RED); para(d,y+30,t,TX(34,"SemiBold"),INK,46,W-2*M-230,M+230); y+=200
y+=10; d.rectangle((M,y,W-M,y+2),fill=LINE); y+=40
y=para(d,y,"Reko Diq is one of the world's largest copper and gold deposits. Canadian miner Barrick owns half; Pakistan's federal and Balochistan governments own the rest.",TX(31,"Medium"),SOFT,44)
y+=30; d.text((M,y),"Full story: thepakistandaily.com",font=HX(32),fill=INK); y+=50
assert y<H-100,y; c.save('s6.png')
sh=Image.new('RGB',(360*6,450))
for i in range(6): sh.paste(Image.open(f's{i+1}.png').resize((360,450)),(i*360,0))
sh.save('chk.jpg',quality=88)
