#!/bin/bash
# shot2.sh "acciones1" "acciones2" -> g.png con dos capturas lado a lado (PPSSPP en puerto 45000)
C="python3 -I /home/claude/tools/psp/ppsspp_ctl.py 45000"
$C "$1; vram /tmp/a.png" >/dev/null; $C "$2; vram /tmp/b.png" >/dev/null
python3 -I -c "
from PIL import Image
a,b=Image.open('/tmp/a.png'),Image.open('/tmp/b.png');W=Image.new('RGB',(960,272));W.paste(a,(0,0));W.paste(b,(480,0));W.save('g.png')"
