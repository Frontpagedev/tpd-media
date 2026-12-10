import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/tpd-media/'; P=R+'2026-12-10/'
sys.path.insert(0,R+'toolkit')
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,PH=1080,820
BG=(12,16,24); PANEL=(22,30,44); INK=(244,244,240); SOFT=(186,194,206); GRN=(0,170,100); GOLD=(236,192,96); RED=(226,72,72)
def base():
    c=Image.new('RGB',(W,PH),BG); return c,ImageDraw.Draw(c)
# 2 three incidents, mapped as a timeline
c,d=base()
d.text((90,175),"THREE INCIDENTS · TWO DAYS",font=TX(28,"Bold"),fill=GRN)
rows=[("29 NOV","Fawara Chowk, Abdullah Haroon Road","Slogans at a political rally","2 held"),
      ("6 DEC","Jinnah Circle, Boat Basin","Nationalist party flags hoisted","1 held"),
      ("6 DEC","Nishan-e-Pakistan, Sea View","Clash, slogans and arson","3 held")]
for i,(a,b,t,n) in enumerate(rows):
    y=228+i*125; d.rounded_rectangle([90,y,990,y+110],12,fill=PANEL); d.rectangle([90,y,100,y+110],fill=RED)
    d.text((125,y+16),a,font=HX(30),fill=GOLD); d.text((270,y+16),b,font=TX(28,"Bold"),fill=INK)
    d.text((270,y+60),t,font=TX(26),fill=SOFT)
    d.rounded_rectangle([830,y+30,970,y+80],25,fill=GRN); d.text((900,y+55),n,font=HX(26),fill=(8,20,14),anchor='mm')
c.save(P+'kh_p2.png')
# 3 the numbers
c,d=base()
d.text((90,175),"THE POLICE COUNT",font=TX(28,"Bold"),fill=GRN)
for i,(num,lab,col) in enumerate([("13","identified",INK),("6","arrested",GRN),("7","still sought",GOLD)]):
    x=90+i*305; d.rounded_rectangle([x,240,x+285,560],16,fill=PANEL)
    d.text((x+142,370),num,font=HK(150),fill=col,anchor='mm'); d.text((x+142,500),lab,font=TX(30,"Bold"),fill=SOFT,anchor='mm')
c.save(P+'kh_p3.png')
# 4 MQM-P protests
c,d=base()
d.text((90,175),"SATURDAY 12 DECEMBER · 4PM",font=TX(28,"Bold"),fill=GRN)
d.text((90,215),"MQM-P protests",font=HK(72),fill=INK)
for i,n in enumerate(["Korangi","Malir","Gulistan-e-Jauhar","Regal Chowk","Orangi Town","Liaquatabad"]):
    x=90+(i%2)*455; y=330+(i//2)*100
    d.rounded_rectangle([x,y,x+435,y+82],12,fill=PANEL); d.rectangle([x,y,x+10,y+82],fill=GOLD)
    d.text((x+40,y+41),n,font=HX(34),fill=INK,anchor='lm')
c.save(P+'kh_p4.png')
# 5 what we don't know
c,d=base()
d.text((90,175),"WHAT WE DON'T KNOW YET",font=TX(28,"Bold"),fill=GOLD)
for i,t in enumerate(["Who organised the incidents","When the other 7 will be found","What charges the six will face"]):
    y=228+i*112; d.rounded_rectangle([90,y,990,y+96],12,fill=PANEL)
    d.text((130,y+48),"?",font=HK(52),fill=GOLD,anchor='lm'); d.text((190,y+48),t,font=TX(31,"Bold"),fill=INK,anchor='lm')
c.save(P+'kh_p5.png')
slides=[
 {"img":P+"nishan-e-pakistan-monument-karachi.jpg","fy":0.42,"kick":"KARACHI · ANTI-PAKISTAN SLOGANS","head":"Six arrested. Seven more are being hunted.","body":"Police say 13 suspects have been identified through CCTV footage after slogans and arson in the city.","credit":"Photo: King Eliot via Wikimedia Commons, CC BY-SA 4.0"},
 {"img":P+"kh_p2.png","kick":"WHAT HAPPENED","head":"Three incidents, three police cases","body":"Arrests are linked to a rally on 29 November and two incidents on 6 December, police say."},
 {"img":P+"kh_p3.png","kick":"THE NUMBERS","head":"13 identified, 6 arrested","body":"Efforts to arrest the remaining suspects are under way, a police spokesperson said on Wednesday."},
 {"img":P+"kh_p4.png","kick":"THE POLITICS","head":"MQM-P takes it to the street","body":"The party plans protests in six areas to condemn the slogans and press its demand for new administrative units."},
 {"img":P+"kh_p5.png","kick":"WHAT'S NEXT","head":"The search goes on","body":"We will update as police release more details."},
]
json.dump(slides,open(P+'karachi-slides.json','w'),indent=1)
subprocess.run(['python3',R+'toolkit/carousel.py',P+'karachi-slides.json',P+'karachi-slogans-arrests'],check=True)
from clip import story
story(Image.open(P+'karachi-slogans-arrests_1.png')).save(P+'karachi-slogans-arrests-story.png')
