import sys
from PIL import Image, ImageDraw
page=sys.argv[1]
rows=[]
for l in open('tools/data/othaim-ny-rows.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    f=l.rstrip('\n').split('|')
    if f[0]==page: rows.append(f)
im=Image.open(f'magazines/abdullah-alothaim-markets/new-year-21-december-2-january/p{page.zfill(2)}.jpg').convert('RGB')
W,H=im.size
strips=[]
for i,f in enumerate(rows):
    x,y,w,h=[float(v) for v in f[7].split(',')]
    y0=int((y+0.66*h)/100*H); y1=int((y+1.0*h)/100*H)
    x0=int(x/100*W); x1=int((x+w)/100*W)
    c=im.crop((x0,y0,x1,y1))
    s=3 if c.width<700 else 2
    c=c.resize((c.width*s,c.height*s),Image.LANCZOS)
    lab=Image.new('RGB',(c.width+60,c.height+6),'white')
    lab.paste(c,(60,3))
    d=ImageDraw.Draw(lab); d.text((4,c.height//2),str(i+1),fill='red')
    strips.append(lab)
wt=max(s.width for s in strips)
CH=7
for k in range(0,len(strips),CH):
    grp=strips[k:k+CH]
    out=Image.new('RGB',(wt,sum(s.height for s in grp)+4*len(grp)),'white')
    yy=0
    for s in grp:
        out.paste(s,(0,yy)); yy+=s.height+4
    out.save(f'/downloads/sb/cap{page.zfill(2)}-{k//CH+1}.png')
    print(out.size)
