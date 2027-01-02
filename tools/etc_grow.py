#!/usr/bin/env python3
"""Elminage Gothic PSP: rehace ETC.BIN permitiendo textos MÁS LARGOS que el japonés.
ETC.BIN es un contenedor Mps2: tabla cifrada (XOR con tabla de 256 claves que está en el EBOOT, vaddr 0x16CC68)
y cada entrada con sus 32 primeros bytes y unos bytes sueltos (0x20+c*7 por cada letra del nombre) cifrados
con una clave que depende de offset y tamaño. Aquí se descifra cada hoja CSV, se sustituye cada campo japonés
por su traducción SIN límite de longitud y se vuelve a cifrar con el tamaño nuevo, siempre que quepa en el hueco
hasta la siguiente entrada (alineada a 0x800). Si una hoja no cabe, se usan las traducciones cortas en esa hoja.
Uso: etc_grow.py ETC_original.BIN EBOOT_dec.BIN unicos_etc.tsv salida.BIN cortos1.tsv ... -- largos1.tsv ...
(los ficheros 'largos' tienen prioridad; 'cortos' son los de siempre)."""
import sys, re, struct
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import elminage_text as e
args = sys.argv[1:]; etc, ebt, uni, out = args[:4]; rest = args[4:]
k = rest.index('--') if '--' in rest else len(rest); cortos, largos = rest[:k], rest[k+1:]
KEY = struct.unpack_from('<256I', open(ebt, 'rb').read(), 0x16CC68 + 0xC0)
JP = re.compile(rb'[\x81-\x9f\xe0-\xef][\x40-\xfc]')
def xor_entry(b, off, sz, name):
    key = ((~off & 0xFFFFFFFF) + sz) & 0xFFFFFFFF
    for i in range(min(8, sz // 4)):
        struct.pack_into('<I', b, i*4, struct.unpack_from('<I', b, i*4)[0] ^ key); key = (key - 0x3E5) & 0xFFFFFFFF
    for ch in name.upper():
        p = 0x20 + ord(ch) * 7
        if p < sz: b[p] ^= (~ord(ch)) & 0xFF
def load(fs):
    tr = {}
    for f in fs:
        for l in open(f, encoding='utf-8').read().split('\n'):
            if '\t' in l:
                i, t = l.split('\t', 1)
                if t == '@JP': tr.pop(i, None)
                else: tr[i] = t
    return tr
ids = {}
for l in open(uni, encoding='utf-8').read().split('\n'):
    if l.count('\t') < 2: continue
    i, n, t = l.split('\t', 2)
    try: ids[t.encode('cp932')] = i
    except UnicodeEncodeError: pass
TC, TL = load(cortos), load(largos)
WRAP = {'EVENT_TEXT.CSV': 28}  # hojas cuyo texto el juego corta cada N bytes: se rellena con espacios para no partir palabras
def wrapb(b, w):
    words = b.split(b' '); lines = []; cur = b''
    for x in words:
        if not cur: cur = x
        elif len(cur) + 1 + len(x) <= w: cur += b' ' + x
        else: lines.append(cur); cur = x
    lines.append(cur)
    return b''.join(l.ljust(w) for l in lines[:-1]) + lines[-1]
CUR = ['']
# campos en inglés (ASCII) que también se traducen: fichero 'ascii_es.tsv' junto a este script si existe
ASC = {}
import os
_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ascii_es.tsv')
if len(sys.argv) and os.environ.get('ETC_ASCII'): _f = os.environ['ETC_ASCII']
if os.path.exists(_f):
    for l in open(_f, encoding='utf-8').read().split('\n'):
        if '\t' in l: a_, b_ = l.split('\t', 1); ASC[a_.encode('ascii')] = b_
def apply_ascii(plain):
    if not ASC: return plain
    o = bytearray(); last = 0
    for m in re.finditer(rb'(?<=,)[^,\r\n"\x00]+(?=,)', plain):
        s_ = m.group()
        if s_ in ASC:
            o += plain[last:m.start()] + e.enc(ASC[s_]); last = m.end()
    return bytes(o + plain[last:])
def apply(plain, tr, pad):
    o = bytearray(); last = 0; n = 0
    for m in re.finditer(rb'[^,\r\n"\x00]+', plain):
        s = m.group()
        if not JP.search(s): continue
        i = ids.get(s)
        if i is None or i not in tr: continue
        try: b = e.enc(tr[i])
        except Exception: continue
        if CUR[0] in WRAP and len(b) > WRAP[CUR[0]]: b = wrapb(b, WRAP[CUR[0]])
        if pad:
            if len(b) > len(s): continue
            b = b + b' ' * (len(s) - len(b))
        o += plain[last:m.start()] + b; last = m.end(); n += 1
    return bytes(o + plain[last:]), n
d = bytearray(open(etc, 'rb').read())
cnt = struct.unpack_from('<I', d, 4)[0]; hs = 0x18 + cnt * 24
hdr = bytearray(d[:hs])
for i in range(6, hs // 4): struct.pack_into('<I', hdr, i*4, struct.unpack_from('<I', hdr, i*4)[0] ^ KEY[0xFF - (i & 0xFF)])
ents = [struct.unpack_from('<II16s', hdr, 0x18 + i*24) for i in range(cnt)]
starts = sorted(o for o, s, n in ents) + [len(d)]
grow = short = 0
for idx, (off, sz, rn) in enumerate(ents):
    name = rn.split(b'\0')[0].decode('ascii'); CUR[0] = name
    plain = bytearray(d[off:off+sz]); xor_entry(plain, off, sz, name)
    plain = bytearray(apply_ascii(bytes(plain)))
    room = min(x for x in starts if x > off) - off
    both = dict(TC); both.update(TL)
    new, n = apply(bytes(plain), both, False)
    if n == 0 and bytes(plain) == bytes(d[off:off+sz]) : continue
    if len(new) > room:
        # no cabe todo: se aceptan los textos largos que menos crecen hasta llenar el hueco
        base, _ = apply(bytes(plain), TC, True)
        extra = room - len(base); cand = []
        for i_, t_ in TL.items():
            if i_ in TC:
                try: g_ = len(e.enc(t_)) - len(e.enc(TC[i_]))
                except Exception: continue
            else: g_ = 0
            cand.append((g_, i_))
        cand.sort(); sel = dict(TC)
        for lo in range(len(cand), -1, -1):
            sel = dict(TC); sel.update({i_: TL[i_] for g_, i_ in cand[:lo]})
            new, n = apply(bytes(plain), sel, False)
            if len(new) <= room: break
        else:
            new, n = base, 0
        short += 1
    else: grow += 1
    enc = bytearray(new); xor_entry(enc, off, len(new), name)
    d[off:off+room] = enc + b'\0' * (room - len(enc))
    struct.pack_into('<I', hdr, 0x18 + idx*24 + 4, len(new))
for i in range(6, hs // 4): struct.pack_into('<I', hdr, i*4, struct.unpack_from('<I', hdr, i*4)[0] ^ KEY[0xFF - (i & 0xFF)])
d[:hs] = hdr; open(out, 'wb').write(d)
print('hojas con textos largos', grow, 'hojas con textos cortos (no cabían)', short)
