#!/usr/bin/env python3
"""Render original Human Code motion-graphic scenes and a thumbnail; FFmpeg assembles video."""
import argparse, csv, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
EP = ROOT / "production/human-code/episode-001"
W, H = 1920, 1080
BG = (13, 18, 30)
PANEL = (27, 37, 55)
WHITE = (245, 247, 250)
MUTED = (170, 184, 202)
YELLOW = (255, 199, 54)
ORANGE = (235, 112, 52)
GREEN = (91, 196, 150)

def font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def base_scene(kicker, title):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 120):
        d.line((x, 0, x, H), fill=(20, 29, 44), width=1)
    for y in range(0, H, 120):
        d.line((0, y, W, y), fill=(20, 29, 44), width=1)
    d.rounded_rectangle((90, 72, 1830, 1008), radius=34, outline=(55, 69, 91), width=3)
    d.text((140, 115), kicker.upper(), font=font(28, True), fill=YELLOW)
    d.text((140, 175), title, font=font(64, True), fill=WHITE)
    d.text((140, 940), "HUMAN CODE  •  PSICOLOGIA DO COTIDIANO", font=font(24, True), fill=MUTED)
    return im, d

def center_text(d, box, text, fnt, fill):
    x = (box[0] + box[2]) / 2
    y = (box[1] + box[3]) / 2
    d.multiline_text((x, y), text, font=fnt, fill=fill, anchor="mm", align="center", spacing=12)

def make_scene(index):
    titles = ["Um centavo muda tudo?","O nome da estratégia","Três preços. Três pistas.","O que dizem 40 mil pessoas?","O efeito é pequeno","E no Brasil?","A ciência continua debatendo","O contexto muda o jogo","Como usar essa informação","Não é mágica. É contexto."]
    im, d = base_scene(f"EPISÓDIO 001  /  {index+1:02d}", titles[index])
    if index == 0:
        d.rounded_rectangle((160,390,850,720),radius=28,fill=YELLOW)
        d.rounded_rectangle((1070,390,1760,720),radius=28,fill=(230,234,241))
        center_text(d,(160,390,850,720),"R$ 99,99",font(88,True),BG)
        center_text(d,(1070,390,1760,720),"R$ 100,00",font(88,True),BG)
        d.ellipse((850,485,1070,705),fill=ORANGE,outline=YELLOW,width=8)
        center_text(d,(850,485,1070,705),"1¢",font(70,True),WHITE)
        center_text(d,(450,760,1470,880),"DIFERENÇA REAL: R$ 0,01",font(44,True),YELLOW)
    elif index == 1:
        for j,(label,sub) in enumerate([("R$ 99,99","logo abaixo de R$ 100"),("R$ 100,00","preço redondo"),("R$ 94,99","outro final")]):
            x=170+j*560
            d.rounded_rectangle((x,420,x+470,720),radius=24,fill=PANEL,outline=YELLOW if j==0 else MUTED,width=5)
            center_text(d,(x,455,x+470,585),label,font(58,True),YELLOW if j==0 else WHITE)
            center_text(d,(x,590,x+470,680),sub,font(27),MUTED)
    elif index == 2:
        for j,label in enumerate(["99,99","100,00","94,99"]):
            x=250+j*530
            d.rounded_rectangle((x,410,x+400,740),radius=24,fill=PANEL)
            center_text(d,(x,430,x+400,720),label,font(75,True),YELLOW if j==0 else WHITE)
    elif index == 3:
        for j,(n,lbl) in enumerate([("69","ESTUDOS"),("362","EFEITOS"),("40.541","PARTICIPANTES")]):
            x=170+j*560
            d.rounded_rectangle((x,430,x+470,735),radius=28,fill=PANEL,outline=(74,95,125),width=3)
            center_text(d,(x,465,x+470,610),n,font(82,True),YELLOW)
            center_text(d,(x,620,x+470,700),lbl,font(30,True),WHITE)
    elif index == 4:
        d.text((220,430),"DECISÃO DE COMPRA",font=font(36,True),fill=WHITE)
        d.rounded_rectangle((220,510,1500,600),radius=22,fill=(45,58,78))
        d.rounded_rectangle((220,510,386,600),radius=22,fill=GREEN)
        d.text((220,650),"g = 0,13  •  EFEITO MÉDIO PEQUENO",font=font(44,True),fill=YELLOW)
        d.text((220,735),"Resultados variam conforme estudo e contexto.",font=font(32),fill=MUTED)
    elif index == 5:
        for j,(end,label) in enumerate([("00","FINAL REDONDO"),("99","FINAL EM 99"),("93","FINAL NÃO REPETIDO")]):
            x=190+j*550
            d.rounded_rectangle((x,430,x+450,700),radius=22,fill=PANEL)
            center_text(d,(x,455,x+450,570),"R$ 4,"+end,font(66,True),YELLOW)
            center_text(d,(x,590,x+450,665),label,font(25,True),WHITE)
        d.text((240,770),"Estudo brasileiro publicado em 2025",font=font(35,True),fill=MUTED)
    elif index == 6:
        d.rounded_rectangle((200,420,900,760),radius=28,fill=PANEL,outline=YELLOW,width=4)
        d.rounded_rectangle((1020,420,1720,760),radius=28,fill=PANEL,outline=GREEN,width=4)
        center_text(d,(200,450,900,565),"QUESTIONÁRIO",font(42,True),YELLOW)
        center_text(d,(200,570,900,710),"O que a pessoa\ndiz perceber",font(40),WHITE)
        center_text(d,(1020,450,1720,565),"MEDIDA IMPLÍCITA",font(42,True),GREEN)
        center_text(d,(1020,570,1720,710),"Associações\nmedidas em tarefa",font(40),WHITE)
    elif index == 7:
        for j in range(6):
            x=200+j*255
            d.rounded_rectangle((x,450,x+210,700),radius=20,fill=YELLOW if j==2 else PANEL)
            center_text(d,(x,480,x+210,670),"99,99" if j==2 else "100,00",font(38,True),BG if j==2 else WHITE)
        d.text((250,770),"Quando todos os preços parecem iguais, o destaque diminui.",font=font(30),fill=MUTED)
    elif index == 8:
        for j,(title,desc) in enumerate([("COMPRADOR","Compare preço por unidade"),("LOJISTA","Teste conversão e margem")]):
            x=230+j*760
            d.rounded_rectangle((x,420,x+650,760),radius=28,fill=PANEL,outline=GREEN if j else YELLOW,width=4)
            center_text(d,(x,460,x+650,565),title,font(42,True),GREEN if j else YELLOW)
            center_text(d,(x,580,x+650,700),desc,font(34),WHITE)
    else:
        d.rounded_rectangle((300,410,1620,770),radius=36,fill=PANEL,outline=YELLOW,width=4)
        center_text(d,(330,450,1590,590),"R$ 99,99  ≠  MÁGICA",font(76,True),YELLOW)
        center_text(d,(330,600,1590,720),"O NÚMERO CHAMA ATENÇÃO. O CONTEXTO AJUDA A DECIDIR.",font(30,True),WHITE)
    return im

def make_thumbnail():
    im=Image.new("RGB",(1280,720),(12,17,29))
    d=ImageDraw.Draw(im)
    d.ellipse((850,-180,1450,420),fill=(39,50,70))
    d.text((64,55),"HUMAN CODE  •  PSICOLOGIA DO COTIDIANO",font=font(25,True),fill=YELLOW)
    d.text((64,145),"POR QUE R$",font=font(68,True),fill=WHITE)
    d.text((64,225),"99,99",font=font(150,True),fill=YELLOW)
    d.text((64,400),"PARECE MAIS BARATO?",font=font(56,True),fill=WHITE)
    d.rounded_rectangle((820,250,1190,510),radius=28,fill=(239,188,56))
    center_text(d,(820,260,1190,390),"R$ 100,00",font(48,True),BG)
    center_text(d,(820,390,1190,490),"R$ 0,01",font(54,True),BG)
    d.text((64,625),"A CIÊNCIA POR TRÁS DO PREÇO PSICOLÓGICO",font=font(24,True),fill=MUTED)
    return im

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--episode",default=str(EP))
    ep=Path(p.parse_args().episode)
    out=ep/"build"
    scenes_dir=out/"scenes"
    scenes_dir.mkdir(parents=True,exist_ok=True)
    with (ep/"storyboard.csv").open(encoding="utf-8",newline="") as f:
        scenes=list(csv.DictReader(f))
    for i,_scene in enumerate(scenes):
        make_scene(i).save(scenes_dir/f"scene-{i+1:02d}.png",optimize=True)
    make_thumbnail().save(out/"thumbnail.png",optimize=True)
    (out/"render-manifest.json").write_text(json.dumps({
        "channel":"human-code","episode":"001","resolution":"1920x1080",
        "fps":30,"scenes":len(scenes),"thumbnail":"thumbnail.png",
        "video":"human-code-episode-001.mp4","requires_human_review":True
    },ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"Generated {len(scenes)} original scenes and thumbnail in {out}")

if __name__=="__main__":
    main()
