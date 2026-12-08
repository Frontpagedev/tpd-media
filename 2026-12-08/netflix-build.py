import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/tpd-media/'; sys.path.insert(0,R+'toolkit')
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,PH=1080,820
BG=(22,8,20); PLUM=(48,16,42); ROSE=(236,72,110); INK=(250,244,246); SOFT=(206,180,196); GOLD=(240,196,100)
def panel():
    c=Image.new('RGB',(W,PH),BG); d=ImageDraw.Draw(c)
    for i in range(0,PH,4): d.line([(0,i),(W,i)],fill=tuple(int(BG[k]+(PLUM[k]-BG[k])*i/PH) for k in range(3)))
    return c,d
P=R+'2026-12-08/'
# 1 cover: giant No.1
c,d=panel()
d.text((W//2,200),"No.",font=HK(120),fill=SOFT,anchor='mm')
d.text((W//2,410),"1",font=HK(400),fill=ROSE,anchor='mm')
d.text((W//2,600),"IN PAKISTAN ON NETFLIX",font=HX(40),fill=INK,anchor='mm')
c.save(P+'nf_p1.png')
# 2 rankings
c,d=panel()
rows=[("Pakistan","1"),("Bangladesh","1"),("Bahrain","2"),("Oman","2"),("UAE","Top 2"),("Qatar","Top 10"),("Saudi Arabia","Top 10")]
y=185
d.text((90,140),"WHERE IT RANKS",font=TX(28,"Bold"),fill=ROSE)
for n,(k,v) in enumerate(rows):
    big=v in("1","2")
    d.rounded_rectangle([90,y,990,y+52],12,fill=(70,24,60) if n<2 else (40,14,36))
    d.text((115,y+26),k,font=HX(34),fill=INK,anchor='lm')
    d.text((965,y+26),("No. "+v) if big else v,font=HK(36) if big else HX(30),fill=GOLD if n<2 else SOFT,anchor='rm')
    y+=58
c.save(P+'nf_p2.png')
# 3 cast names
c,d=panel()
names=["FAWAD KHAN","MAHIRA KHAN","HANIA AAMIR","SANAM SAEED","AHAD RAZA MIR","HAMZA ALI ABBASI","IQRA AZIZ","MAYA ALI"]
y=165
for i,nm in enumerate(names):
    f=HK(64) if i<2 else HX(44)
    d.text((W//2,y),nm,font=f,fill=ROSE if i<2 else INK,anchor='mt'); y+= 78 if i<2 else 52
c.save(P+'nf_p3.png')
# 4 a first
c,d=panel()
d.text((W//2,250),"4 DEC",font=HK(200),fill=INK,anchor='mm')
d.text((W//2,420),"WORLDWIDE PREMIERE",font=HX(44),fill=ROSE,anchor='mm')
for i,t in enumerate(["7 EPISODES OUT","PART 2 STILL TO COME"]):
    d.rounded_rectangle([150+i*400,500,520+i*400,570],35,outline=GOLD,width=3)
    d.text((335+i*400,535),t,font=TX(26,"Bold"),fill=GOLD,anchor='mm')
c.save(P+'nf_p4.png')
# 5 India
c,d=panel()
d.text((W//2,230),"INDIA",font=HK(220),fill=(90,40,80),anchor='mm')
d.line([(250,330),(830,130)],fill=ROSE,width=18)
d.text((W//2,470),"NOT RELEASED THERE, REPORTEDLY",font=HX(40),fill=INK,anchor='mm')
c.save(P+'nf_p5.png')
# 6 question
c,d=panel()
d.text((W//2,330),"?",font=HK(420),fill=ROSE,anchor='mm')
d.text((W//2,580),"YOUR VERDICT",font=HX(48),fill=INK,anchor='mm')
c.save(P+'nf_p6.png')
S=[
 {"img":P+"nf_p1.png","kick":"NETFLIX","head":"Pakistan's first Netflix original is No.1 at home","body":"Jo Bachay Hain Sang Samait Lo entered Netflix's Top 10 within days of its 4 December premiere."},
 {"img":P+"nf_p2.png","kick":"THE CHARTS","head":"Top of the list in Pakistan and Bangladesh","body":"Second in Bahrain and Oman, and in the Top 10 across the Gulf, on daily country rankings.","credit":"Rankings: FlixPatrol via Gulf News, Minute Mirror"},
 {"img":P+"nf_p3.png","kick":"THE CAST","head":"Pakistan's biggest stars in one show","body":"Created and directed by Momina Duraid, from Farhat Ishtiaq's novel."},
 {"img":P+"nf_p4.png","kick":"A FIRST","head":"The first Pakistani series made for Netflix","body":"It premiered worldwide on 4 December. Seven episodes are out; the second part is still to come."},
 {"img":P+"nf_p5.png","kick":"THE INDIA ROW","head":"Not on Netflix in India","body":"Netflix reportedly did not release it there. Pakistan's PTA has taken the matter up with Netflix."},
 {"img":P+"nf_p6.png","kick":"OVER TO YOU","head":"Have you watched it?","body":"Tell us your verdict in the comments: hit, or overhyped?"}]
json.dump(S,open(P+'netflix-slides.json','w'),indent=1)
subprocess.run(['python3',R+'toolkit/carousel.py',P+'netflix-slides.json',P+'netflix'],check=True)
from clip import story
story(Image.open(P+'netflix_1.png').convert('RGB')).save(P+'netflix-story.png')
