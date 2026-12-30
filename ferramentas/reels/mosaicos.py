"""python mosaicos.py <pasta> img|vid  -> mosaico_N.jpg (imagens) ou quadros_N.jpg (quadro 3s de cada video)"""
import sys,glob,json,os,subprocess
from PIL import Image,ImageDraw,ImageFont
os.chdir(sys.argv[1])
if sys.argv[2]=='vid':
    s=json.load(open('videos_state.json'));os.makedirs('quadros',exist_ok=True)
    for k in sorted(s):
        subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',s[k]['tries'][-1]['file'],'-frames:v','1','-vf','scale=270:480',f'quadros/{k}.jpg'])
    fs=sorted(glob.glob('quadros/*.jpg'));n='quadros'
else: fs=sorted(glob.glob('imagens/*.jpg'));n='mosaico'
f=ImageFont.truetype("arial.ttf",34)
for i0 in range(0,len(fs),24):
    g=fs[i0:i0+24];m=Image.new('RGB',(270*8,480*((len(g)+7)//8)))
    for i,p in enumerate(g):
        m.paste(Image.open(p).convert('RGB').resize((270,480)),(i%8*270,i//8*480))
        ImageDraw.Draw(m).text((i%8*270+8,i//8*480+4),p[-7:-4],font=f,fill='yellow',stroke_width=3,stroke_fill='black')
    m.save(f'{n}_{i0//24+1}.jpg',quality=85)
    print(f'{n}_{i0//24+1}.jpg')
