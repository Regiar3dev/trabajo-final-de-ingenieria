#!/usr/bin/env python3
"""Numera los prototipos dibujados a mano.

Lee documentation/assets/regiardo_manuel/prototipos-sin-numerar/<cu>-P<n>.png (los originales) y escribe en
documentation/assets/regiardo_manuel/prototipos/ la copia con círculos rojos numerados, que es la que incluye el PDF.
El número de cada círculo es el de la columna N.º de la tabla de trazabilidad de la ficha (documentation/legacy/fichas).
Cada entrada de MARKERS es (número, x, y) en píxeles del original. Si se redibuja una pantalla, copiar el nuevo original a
prototipos-sin-numerar/, ajustar sus marcadores aquí y volver a ejecutar:  python3 scripts/number_prototypes.py [cu-004-001-P1 ...]
Requiere Pillow.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
BASE = os.path.join(ROOT, 'documentation', 'assets', 'regiardo_manuel')
SRC = os.path.join(BASE, 'prototipos-sin-numerar')
OUT = os.path.join(BASE, 'prototipos')
FONTS = ['/usr/share/fonts/TTF/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
         '/Library/Fonts/Arial Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf']
RADIUS = 15


def load_font():
    for f in FONTS:
        if os.path.exists(f):
            return ImageFont.truetype(f, 19)
    return ImageFont.load_default()


MARKERS = {

'cu-006-001-P1':[(1,298,212),(2,296,148),(2,1022,148),(3,703,214),(4,806,214),(5,911,214)],
'cu-006-001-P2':[(1,450,236),(1,872,262),(2,596,423),(2,741,423)],
'cu-006-001-P3':[(1,408,295),(2,565,395),(2,711,395)],
'cu-005-001-P1':[(1,1062,264),(2,410,318),(3,672,318),(4,610,383),(6,762,483),(7,609,494)],
'cu-005-001-P2':[(1,1060,412),(2,799,347),(3,919,347)],
'cu-005-001-P3':[(1,392,236),(1,385,310),(1,384,418),(2,490,447),(2,636,447)],
'cu-007-001-P1':[(1,1238,388),(2,852,436),(3,1220,444),(4,1220,497),(5,1240,572),(6,866,616),(7,1232,618)],
'cu-007-001-P2':[(1,1146,70),(2,470,328),(3,580,497),(4,852,497),(5,578,556),(6,856,556),(7,1376,146)],
'cu-007-001-P3':[(1,1168,380),(2,555,205),(3,1140,150)],
'cu-004-001-P1':[(1,125,420),(1,352,76),(2,526,608),(3,746,612)],
'cu-004-001-P2':[(1,548,345),(2,582,527),(3,772,527)],
'cu-004-001-P3':[(1,480,372),(2,558,442),(3,780,442)],
'cu-004-001-P4':[(1,800,318),(2,494,498),(3,983,355),(3,983,406),(3,983,457),(4,700,603),(5,1086,560),(6,1097,280)],
'cu-004-001-P5':[(1,140,430),(1,325,58),(2,306,128),(3,533,62),(4,812,134),(5,1050,140),(5,1072,60),(6,1190,140),(7,885,208)],
'cu-004-001-P6':[(1,610,345),(2,612,415),(2,848,415)],
'cu-002-001-P1':[(1,125,420),(2,462,175),(3,462,392),(4,1052,115),(5,722,302),(6,662,237)],
'cu-002-001-P3':[(1,370,68),(2,490,133),(3,1110,160),(4,1110,206),(5,1110,250),(6,465,396),(7,720,392),(8,700,608)],
'cu-002-001-P4':[(1,1000,352),(1,1006,457),(2,578,535),(2,808,535)],
'cu-002-001-P5':[(1,497,368),(2,545,420),(2,830,418)],
'cu-002-001-P6':[(1,520,402),(2,572,430),(2,866,430)],
'cu-002-001-P2':[(1,1015,276),(1,1015,392),(2,1022,507),(3,1092,571),(4,1158,148)],
}


def main():
    os.makedirs(OUT, exist_ok=True)
    font = load_font()
    names = sys.argv[1:] or list(MARKERS)
    for name in names:
        im = Image.open(os.path.join(SRC, name + '.png')).convert('RGB')
        d = ImageDraw.Draw(im)
        for n, x, y in MARKERS[name]:
            d.ellipse((x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS), fill=(214, 40, 40), outline='white', width=2)
            d.text((x, y), str(n), fill='white', font=font, anchor='mm')
        im.save(os.path.join(OUT, name + '.png'))
    print(len(names), 'prototipos numerados en', OUT)


if __name__ == '__main__':
    main()
