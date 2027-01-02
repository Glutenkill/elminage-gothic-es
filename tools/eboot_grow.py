#!/usr/bin/env python3
"""Elminage Gothic PSP: mete traducciones más largas en el EBOOT aprovechando el relleno de alineación.
Las cadenas del EBOOT van alineadas a 4 bytes: una cadena japonesa de 4 bytes tiene 8 de hueco (hasta la
siguiente). Se escribe la traducción 'larga' si cabe en ese hueco (texto+NUL), sin tocar punteros.
Uso: eboot_grow.py EBOOT_dec_original.BIN EBOOT_actual.BIN unicos_eboot.tsv largos.tsv EBOOT_salida.BIN"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import elminage_text as e
orig, cur, uni, lar, out = sys.argv[1:6]
o = open(orig, 'rb').read(); d = bytearray(open(cur, 'rb').read())
jp = {}
for l in open(uni, encoding='utf-8').read().split('\n'):
    p = l.split('\t', 2)
    if len(p) == 3: jp[p[0]] = p[2]
n = bad = 0
for l in open(lar, encoding='utf-8').read().split('\n'):
    if '\t' not in l: continue
    i, t = l.split('\t', 1)
    if i not in jp: continue
    b = jp[i].encode('cp932'); new = e.enc(t)
    s = 0
    while True:
        k = o.find(b + b'\0', s)
        if k < 0: break
        s = k + 1
        if k % 4 or o[k-1] != 0: continue
        j = k + len(b)
        while j < len(o) and o[j] == 0: j += 1
        slot = min(j - k, ((len(b) + 1 + 3) // 4) * 4)
        if len(new) + 1 > slot: bad += 1; print('no cabe', i, t, slot - 1); continue
        d[k:k+slot] = new + b'\0' * (slot - len(new)); n += 1
open(out, 'wb').write(d); print('escritas', n, 'no caben', bad)
