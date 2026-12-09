import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/tpd-media/'; P=R+'2026-12-09/'
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,PH=1080,820
BG=(14,18,24); L=(28,52,72); RT=(78,52,34); INK=(244,244,240); SOFT=(190,196,204); BLUE=(110,180,230); SAND=(232,170,100); AMB=(250,200,60)
def base(split=False):
    c=Image.new('RGB',(W,PH),BG); d=ImageDraw.Draw(c)
    if split:
        d.rectangle([0,0,W//2-3,PH],fill=L); d.rectangle([W//2+3,0,W,PH],fill=RT)
    # faint grid
    for x in range(0,W,60): d.line([(x,170),(x,600)],fill=(255,255,255,0) if False else tuple(min(255,v+8) for v in BG),width=1) if not split else None
    return c,d
def stamp(d,y,t="NOT INDEPENDENTLY VERIFIED"):
    f=TX(26,"Bold"); w=d.textlength(t,font=f)+44
    d.rounded_rectangle([W//2-w/2,y,W//2+w/2,y+52],8,outline=AMB,width=3); d.text((W//2,y+26),t,font=f,fill=AMB,anchor='mm')
# 1 cover: split claims
c,d=base(True)
d.text((W//4,215),"PAKISTAN SAYS",font=TX(30,"Bold"),fill=BLUE,anchor='mm')
d.text((3*W//4,215),"AFGHANISTAN SAYS",font=TX(30,"Bold"),fill=SAND,anchor='mm')
d.text((W//4,360),"36+",font=HK(190),fill=INK,anchor='mm')
d.text((3*W//4,360),"24",font=HK(190),fill=INK,anchor='mm')
d.text((W//4,475),"militants killed\nin Nimroz",font=TX(30),fill=SOFT,anchor='mm',align='center')
d.text((3*W//4,475),"killed or wounded\nin Nushki",font=TX(30),fill=SOFT,anchor='mm',align='center')
stamp(d,540); c.save(P+'st_p1.png')
# 2 Pakistan's account
c,d=base()
d.text((90,190),"NIGHT OF 7–8 DECEMBER",font=TX(28,"Bold"),fill=BLUE)
d.text((90,235),"36+",font=HK(230),fill=INK)
d.text((90,480),"killed in a strike on a\n'planning complex' in Nimroz",font=TX(34),fill=SOFT)
c.save(P+'st_p2.png')
# 3 Kabul's account of Nimroz
c,d=base()
d.text((90,190),"KABUL'S ACCOUNT OF NIMROZ",font=TX(28,"Bold"),fill=SAND)
for i,(n,lab) in enumerate([("3","personnel killed"),("4","wounded")]):
    x=90+i*470; d.text((x,240),n,font=HK(230),fill=INK); d.text((x+10,500),lab,font=TX(36),fill=SOFT)
c.save(P+'st_p3.png')
# 4 Nushki counter-claim: simple map-free timeline
c,d=base()
d.text((90,190),"AFGHAN DEFENCE MINISTRY CLAIM",font=TX(28,"Bold"),fill=SAND)
d.text((90,240),"10:30pm",font=HK(120),fill=INK); d.text((640,300),"KABUL TIME, 8 DEC",font=TX(28,"Bold"),fill=SOFT)
d.text((90,380),"Strikes on an ISI-linked site",font=HX(44),fill=INK)
d.text((90,440),"Nushki, Balochistan",font=TX(36),fill=SOFT)
stamp(d,520,"PAKISTAN HAD NOT COMMENTED"); c.save(P+'st_p4.png')
# 5 why: chain
c,d=base()
steps=[("5 DEC","Militants attack the Reko Diq mine camp; BLF claims it"),("7–8 DEC","Pakistan strikes Nimroz, Afghanistan"),("8 DEC","Kabul says it hit back in Nushki")]
y=200
for i,(a,b) in enumerate(steps):
    d.ellipse([90,y+8,124,y+42],fill=SAND if i==2 else BLUE)
    if i<2: d.line([(107,y+46),(107,y+130)],fill=SOFT,width=4)
    d.text((150,y),a,font=TX(28,"Bold"),fill=AMB); d.text((150,y+40),b,font=TX(32),fill=INK); y+=135
c.save(P+'st_p5.png')
# 6 unknowns
c,d=base()
d.text((90,190),"STILL UNKNOWN",font=TX(28,"Bold"),fill=AMB)
for i,t in enumerate(["Independent casualty figures","Pakistan's answer to Kabul's claim","Whether the strikes stop here"]):
    y=260+i*105; d.rounded_rectangle([90,y,990,y+80],14,fill=(30,36,46)); d.text((130,y+40),"?  "+t,font=HX(38),fill=INK,anchor='lm')
c.save(P+'st_p6.png')
slides=[
 {"img":P+"st_p1.png","kick":"PAKISTAN · AFGHANISTAN","head":"Strike and counter-claim","body":"Pakistan says it hit militants in Afghanistan. Kabul says it hit back. Neither side's figures can be verified."},
 {"img":P+"st_p2.png","kick":"PAKISTAN'S ACCOUNT","head":"'More than three dozen' killed","body":"The government says the dead include Sudais Baloch, whom it accuses of helping plan the Reko Diq attack and of being a go-between for India's RAW and the Taliban."},
 {"img":P+"st_p3.png","kick":"KABUL'S ACCOUNT","head":"Kabul says its own men died","body":"Afghan officials say the strikes hit one of their own sites, killing 3 security personnel and wounding 4. Kabul denies sheltering militants."},
 {"img":P+"st_p4.png","kick":"OVERNIGHT","head":"Kabul claims it struck back","body":"Afghanistan's Defence Ministry says strikes in Nushki killed or wounded 24 Pakistani officers. Reuters could not verify it, and Pakistan had not commented by early Wednesday."},
 {"img":P+"st_p5.png","kick":"HOW WE GOT HERE","head":"It began at Reko Diq","body":"Pakistan blames India and Afghan authorities for the mine attack. New Delhi and Kabul deny it."},
 {"img":P+"st_p6.png","kick":"WHAT WE DON'T KNOW","head":"Three open questions","body":"We will update as Pakistan responds."}]
json.dump(slides,open(P+'strikes-slides.json','w'),indent=1)
subprocess.run(['python3',R+'toolkit/carousel.py',P+'strikes-slides.json',P+'strikes'],check=True)
sys.path.insert(0,R+'toolkit'); import clip
from PIL import Image as _I; clip.story(_I.open(P+"strikes_1.png").convert("RGB")).save(P+"strikes-story.png")
