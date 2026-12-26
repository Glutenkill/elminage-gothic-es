#!/usr/bin/env python3
"""Elminage Gothic PSP: fuente ASCII estrecha (7 px) con tildes, como hace el parche inglés de fiksr.
- Redibuja FONT10_16 (ANIME.BIN, 4bpp swizzled 256x128 en OFF) con celdas de 7x16, 36 por fila, desde 0x20.
- 0xA6..0xB4 = á é í ó ú ñ ¡ ¿ Á É Í Ó Ú Ñ ü (igual que font_accents.py); el resto de katakana se escala.
- EBOOT descifrado: vaddr 0x7B53C 'ori $t2,$zero,10' -> 7 (ancho medio). Offset fichero = vaddr+0xC0.
Uso: font_narrow.py ANIME.BIN ANIME_sal.BIN EBOOT_dec.BIN EBOOT_sal.BIN [previa.png]"""
import sys, struct
from PIL import Image, ImageDraw, ImageFont
OFF=0x401910; P=128; H=128; W=7
FONT='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
ACC='áéíóúñ¡¿ÁÉÍÓÚÑü'
a_in,a_out,e_in,e_out=sys.argv[1:5]
b=bytearray(open(a_in,'rb').read()); d=b[OFF:OFF+P*H]
def unsw(d):
    o=bytearray(len(d));i=0
    for by in range(H//8):
        for bx in range(P//16):
            for r in range(8): q=(by*8+r)*P+bx*16;o[q:q+16]=d[i:i+16];i+=16
    return o
def sw(u):
    o=bytearray(len(u));i=0
    for by in range(H//8):
        for bx in range(P//16):
            for r in range(8): q=(by*8+r)*P+bx*16;o[i:i+16]=u[q:q+16];i+=16
    return o
u=unsw(d); old=[[(u[y*P+x//2]>>(4*(x&1)))&15 for x in range(256)] for y in range(H)]
new=[[0]*256 for _ in range(H)]
font=ImageFont.truetype(FONT,15)
def render(ch):
    im=Image.new('L',(30,22),0); ImageDraw.Draw(im).text((8,13),ch,fill=255,font=font,anchor='ls')
    bb=im.getbbox(); g=[[0]*W for _ in range(16)]
    if not bb: return g
    x0,_,x1,_=bb; cr=im.crop((x0,0,x1,16)); w=x1-x0
    if w>W-1: cr=cr.resize((W-1,16),Image.LANCZOS); w=W-1
    pad=(W-1-w)//2; p=cr.load()
    for y in range(16):
        for x in range(w):
            a=p[x,y]
            if a>24: g[y][pad+x]=min(15,max(2,(int(((a-24)/231)**0.6*255)+8)//17))
    return g
def put(slot,g):
    x0=(slot%36)*W; y0=(slot//36)*16
    if y0+16>H: return
    for y in range(16): new[y0+y][x0:x0+W]=g[y]
for s in range(192):
    c=0x20+s
    if c<0x7f: g=render(chr(c))
    elif 0xa6<=c<0xa6+len(ACC): g=render(ACC[c-0xa6])
    elif c==0xb5: g=render(',')  # coma alternativa (la ASCII sale con un ';' encima)
    else:
        ox=(s%25)*10; oy=(s//25)*16
        im=Image.new('L',(10,16)); im.putdata([old[oy+y][ox+x]*17 for y in range(16) for x in range(10)])
        im=im.resize((W,16),Image.LANCZOS); p=im.load()
        g=[[min(15,(p[x,y]+8)//17) for x in range(W)] for y in range(16)]
    put(s,g)
u2=bytearray(P*H)
for y in range(H):
    for x in range(0,256,2): u2[y*P+x//2]=new[y][x]|(new[y][x+1]<<4)
b[OFF:OFF+P*H]=sw(u2); open(a_out,'wb').write(b)
e=bytearray(open(e_in,'rb').read()); o=0x7B53C+0xC0
assert struct.unpack_from('<I',e,o)[0] in (0x340a000a,0x340a0007)
struct.pack_into('<I',e,o,0x340a0007); open(e_out,'wb').write(e)
if len(sys.argv)>5:
    im=Image.new('L',(256,H)); im.putdata([v*17 for r in new for v in r]); im.resize((1024,512),Image.NEAREST).save(sys.argv[5])
print('ok')
