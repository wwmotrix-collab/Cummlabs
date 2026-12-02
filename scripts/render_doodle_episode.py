#!/usr/bin/env python3
"""Create six original childlike doodle scenes for the 90-second crossover pilot."""
import csv, json, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]
EP=ROOT/"production/human-code/episode-002"
W,H=1080,1920
PAPER=(250,247,235); INK=(35,39,42); RED=(220,83,65); BLUE=(70,125,170); GOLD=(226,177,54); GREEN=(94,151,105)
def font(size,bold=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,size)
def scribble(d,pts,fill=INK,width=9):
    d.line(pts,fill=fill,width=width,joint="curve")
def text_center(d,y,s,size=62,fill=INK):
    d.multiline_text((W//2,y),s,font=font(size,True),fill=fill,anchor="mm",align="center",spacing=14,stroke_width=0)
def coin(d,x,y,r=95):
    d.ellipse((x-r,y-r,x+r,y+r),outline=GOLD,width=14)
    d.arc((x-r+18,y-r+18,x+r-18,y+r-18),10,300,fill=INK,width=6)
    scribble(d,[(x-25,y),(x+25,y)],INK,8)
def scene(i):
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im)
    random.seed(200+i)
    for _ in range(75):
        x=random.randint(20,W-20); y=random.randint(20,H-20)
        d.ellipse((x,y,x+4,y+4),fill=(230,225,210))
    labels=["QUEM INVENTOU\nO DINHEIRO?","ANTES DA MOEDA...","A MOEDA CUNHADA","E O PRIMEIRO BANCO?","OS BANQUEIROS ANTIGOS","DINHEIRO: UMA LONGA HISTÓRIA"]
    text_center(d,210,labels[i],68)
    if i==0:
        # chicken and sandals, deliberately naive
        d.ellipse((260,690,680,1080),outline=RED,width=15); d.ellipse((560,610,790,840),outline=RED,width=12)
        d.ellipse((640,690,675,725),fill=INK); scribble(d,[(690,755),(780,785),(700,810)],GOLD,14)
        scribble(d,[(340,1080),(300,1270),(220,1310)],INK,14); scribble(d,[(540,1080),(600,1260),(690,1300)],INK,14)
        d.rounded_rectangle((150,1430,480,1540),radius=38,outline=BLUE,width=12); d.rounded_rectangle((550,1430,900,1540),radius=38,outline=BLUE,width=12)
        text_center(d,1680,"UMA GALINHA POR SANDÁLIAS?!",42,RED)
    elif i==1:
        d.polygon([(240,700),(820,700),(770,1190),(300,1190)],outline=INK,fill=(202,167,122))
        for y in range(770,1140,85): scribble(d,[(320,y),(730,y+random.randint(-8,8))],INK,7)
        d.ellipse((180,1300,390,1510),outline=GOLD,width=12); text_center(d,1410,"CEVADA",32)
        coin(d,760,1400,105); text_center(d,1640,"CONTAS • DÍVIDAS • CRÉDITO",38,BLUE)
    elif i==2:
        # map-ish outline and coin with lion scribble
        scribble(d,[(180,750),(340,670),(520,720),(690,640),(900,760),(820,1030),(620,1100),(390,1030),(210,1120),(180,750)],GREEN,15)
        coin(d,540,1370,190); scribble(d,[(440,1390),(510,1310),(610,1360),(650,1450),(540,1510),(450,1450)],RED,13)
        text_center(d,1710,"LÍDIA • ATUAL TURQUIA • c. 650 a.C.",34,BLUE)
    elif i==3:
        d.rectangle((250,780,830,1210),outline=INK,width=15); d.polygon([(200,790),(540,570),(880,790)],outline=RED,fill=(242,221,176))
        d.rectangle((430,920,650,1210),outline=INK,width=12)
        scribble(d,[(260,1390),(800,1390)],GOLD,15); coin(d,530,1390,85)
        text_center(d,1640,"EMPRÉSTIMOS ANTES DAS MOEDAS",38,BLUE)
    elif i==4:
        d.rectangle((180,850,900,1230),outline=INK,width=14); d.arc((300,690,780,1040),180,360,fill=RED,width=14)
        coin(d,360,1370,90); coin(d,700,1370,90)
        scribble(d,[(470,1370),(590,1370)],BLUE,12); text_center(d,1640,"CAMBISTAS E BANQUEIROS",42,BLUE)
    else:
        for x,col in [(180,GREEN),(420,BLUE),(660,GOLD),(900,RED)]:
            d.ellipse((x-65,1050,x+65,1180),outline=col,width=12)
        scribble(d,[(170,1010),(900,1010)],INK,8)
        text_center(d,1370,"CEVADA → PRATA → MOEDA",40)
        text_center(d,1580,"NINGUÉM INVENTOU TUDO DE UMA VEZ.",35,RED)
    scribble(d,[(70,1780),(250,1760),(430,1790),(650,1760),(1000,1780)],INK,5)
    text_center(d,1850,"HUMAN CODE × ECONÔMICA",28,INK)
    return im
def main():
    out=EP/"build"; sd=out/"scenes"; sd.mkdir(parents=True,exist_ok=True)
    with (EP/"storyboard.csv").open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
    for i,_ in enumerate(rows): scene(i).save(sd/f"scene-{i+1:02d}.png",optimize=True)
    (out/"render-manifest.json").write_text(json.dumps({"channel":"human-code-x-economica","episode":"002","resolution":"1080x1920","fps":30,"scenes":len(rows),"target_seconds":90,"requires_human_review":True},ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"Generated {len(rows)} vertical doodle scenes")
if __name__=="__main__": main()
