import json, subprocess, sys
from PIL import Image
R='/home/claude/tpd-media/'; P=R+'2026-12-10/'; M=P+'munir-hooker/'
sys.path.insert(0,R+'toolkit')
slides=[
 {"img":M+"ispr_1.jpg","fy":0.38,"kick":"FIELD MARSHAL ASIM MUNIR · GHQ","head":"Army chief meets top US diplomat as Pakistan-US talks restart","body":"US Under Secretary of State Allison Hooker called on Field Marshal Asim Munir at GHQ Rawalpindi on Wednesday, ISPR said.","credit":"Photo: ISPR handout"},
 {"img":M+"ispr_2.jpg","fy":0.55,"kick":"WHAT THEY DISCUSSED","head":"Security, counterterrorism and bilateral ties","body":"Munir stressed sustained engagement to strengthen Pakistan-US ties; Hooker appreciated Pakistan's role in regional peace, ISPR said.","credit":"Photo: ISPR handout"},
 {"img":M+"ispr_2.jpg","fy":0.62,"contain":True,"kick":"WHAT'S NEXT","head":"First face-to-face talks in nearly a decade","body":"Hooker leads the US side at today's Pakistan-US Bilateral Political Consultations in Islamabad, opposite Foreign Secretary Asim Iftikhar Ahmad.","credit":"Photo: ISPR handout"},
]
json.dump(slides,open(P+'munir-slides.json','w'),indent=1)
subprocess.run(['python3',R+'toolkit/carousel.py',P+'munir-slides.json',P+'munir-hooker-ghq'],check=True)
from clip import story
story(Image.open(P+'munir-hooker-ghq_1.png')).save(P+'munir-hooker-ghq-story.png')
