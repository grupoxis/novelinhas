"""Mosaico numerado: python mosaico.py saida.jpg colunas img1 img2 ..."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
o, c, fs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
W, H = 560, 315; m = Image.new("RGB", (W*c, H*((len(fs)+c-1)//c)))
f = ImageFont.truetype("arial.ttf", 34)
for i, p in enumerate(fs):
    m.paste(Image.open(p).convert("RGB").resize((W, H)), (i % c*W, i//c*H))
    ImageDraw.Draw(m).text((i % c*W+8, i//c*H+4), os.path.basename(p)[:3], font=f, fill="yellow", stroke_width=3, stroke_fill="black")
m.save(o, quality=85)
