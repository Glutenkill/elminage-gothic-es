#!/usr/bin/env python3
"""Reescribe etiquetas sueltas (sin caja) de un atlas GIM de ANIME.BIN con fondo transparente, dejando limpio.
Config TSV:  offset_hex  x0 y0 x1 y1  texto  [c|l]
Primero borra TODO el rectángulo a transparente y después dibuja el texto con los grises opacos de la paleta.
Uso: atlas_text.py ANIME_entrada.BIN config.tsv ANIME_salida.BIN"""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,__file__.rsplit('/',1)[0]); import gimraw_lib as g
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf'
b=bytearray(open(sys.argv[1],'rb').read()); cache={}
def fit(t,w,h):
    for s in range(10,5,-1):
        f=ImageFont.truetype(FONT,s); bb=f.getbbox(t); hb=f.getbbox('Ág')
        if bb[2]-bb[0]<=w and hb[3]-hb[1]<=h+2: return f
    return ImageFont.truetype(FONT,6)
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[2],encoding='utf-8') if l.strip() and not l.startswith('#')]
for c in rows:
    p=int(c[0],16)
    if p not in cache: cache[p]=[g.read(b,p),g.pal_before(b,p)]
    idx,pal=cache[p]; rgb=pal[:,:3].astype(int); al=pal[:,3].astype(int); lum=rgb.mean(1)
    trans=int(np.argmin(al)); opq=[i for i in range(len(pal)) if al[i]>=250 and np.ptp(rgb[i])<30]
    white=max(opq,key=lambda i:lum[i])
    x0,y0,x1,y1=map(int,c[1:5]); t=c[5]; a_=c[6] if len(c)>6 else 'c'
    idx[y0:y1+1,x0:x1+1]=trans
    W,H=x1-x0+1,y1-y0+1; f=fit(t,W,H)
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); bb=f.getbbox(t); hb=f.getbbox('H')
    x=1-bb[0] if a_=='l' else (W-(bb[2]-bb[0]))//2-bb[0]
    d.text((x,(H-(hb[3]-hb[1]))//2-hb[1]),t,font=f,fill=255)
    a=np.asarray(im)/255.0
    # sólo dos niveles: píxel lleno (blanco) o medio (gris oscuro opaco) -> texto nítido sin halos sucios
    mid=min(opq,key=lambda i:abs(lum[i]-lum[white]*0.55))
    reg=idx[y0:y1+1,x0:x1+1]
    reg[a>=0.6]=white; reg[(a>=0.3)&(a<0.6)]=mid
for p,(idx,pal) in cache.items(): g.write(b,p,idx)
open(sys.argv[3],'wb').write(b); print('ok',len(rows))
