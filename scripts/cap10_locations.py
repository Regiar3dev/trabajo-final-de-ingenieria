#!/usr/bin/env python3
"""Calcula las ubicaciones (página, sección y figura) del PDF del TFI y completa el informe de seguimiento.

Uso:
  scripts/cap10_locations.py --list                 # muestra páginas de secciones y figuras
  scripts/cap10_locations.py                        # genera documentation/informe-seguimiento.md desde la plantilla
  scripts/cap10_locations.py --pdf otro.pdf --out salida.md

Las páginas son las impresas ("Página N de M"), no el índice del PDF. La plantilla
(documentation/informe-seguimiento.tpl.md) usa marcadores {{TIPO:argumento}}:
  P:10.5.3.1            página donde empieza esa sección
  PB:10.5.5             página anterior al inicio de esa sección (fin de la sección previa)
  PL:10.5.3.1,10.5.3.2  lista de páginas de varias secciones ("67, 78 y 88")
  F:prefijo             número de la primera figura cuya leyenda empieza con el prefijo
  FL:prefijo            lista de números de las figuras que coinciden ("8, 11 y 14"; rangos como "28 a 32")
  FP:prefijo            lista de páginas de las figuras que coinciden
  H:título              lista de secciones 10.x.x.x cuyo título empieza con ese texto
  DATE, PAGES, COUNT, TOTAL
"""
import argparse
import datetime
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DEFAULT_PDF = os.path.join(ROOT, 'documentation', 'regiardo_manuel', 'main_tfi.pdf')
TEMPLATE = os.path.join(ROOT, 'documentation', 'informe-seguimiento.tpl.md')
OUTPUT = os.path.join(ROOT, 'documentation', 'informe-seguimiento.md')


# Líneas del encabezado de página que el PDF intercala entre el número de una sección y su título.
RUNNING_HEADER = {'DNDManager', 'DnDManager', 'Regiardo, Manuel', 'Bassi, Tomás'}


def read_pdf(pdf):
    out = subprocess.check_output(['pdftotext', pdf, '-']).decode('utf-8', 'ignore')
    return out.split('\f')


def analyze(pdf):
    """Devuelve secciones {numero: (pagina, titulo)}, todas las cabeceras, figuras y datos del documento."""
    sections, headings, figures = {}, [], []
    seguimiento = None
    pages = read_pdf(pdf)
    total = None
    for raw in pages:
        lines = [l.strip() for l in raw.split('\n')]
        m = re.search(r'Página (\d+) de (\d+)', raw)
        if not m:
            continue
        printed, total = int(m.group(1)), int(m.group(2))
        if sum(1 for l in lines if re.search(r'(\. ){4,}', l)) >= 5:
            continue  # página del índice general
        for i, l in enumerate(lines):
            h = re.match(r'^(10(?:\.\d+)+)\.?(?:\s+(.+))?$', l)
            if h:
                title = h.group(2)
                if not title:
                    j = i + 1
                    while j < len(lines) and (not lines[j] or lines[j] in RUNNING_HEADER):
                        j += 1
                    title = lines[j] if j < len(lines) else ''
                if re.search(r'(\. ){3,}', title):
                    continue
                num = h.group(1)
                if int(num.split('.')[1]) > 5:
                    continue  # el capítulo 10 solo tiene las secciones 10.1 a 10.5
                headings.append((num, title, printed))
                sections.setdefault(num, (printed, title))
            f = re.match(r'^Figura (\d+):\s*(.+)$', l)
            if f:
                figures.append((int(f.group(1)), f.group(2), printed))
            if seguimiento is None and l == 'Ficha de Seguimiento y Revisión':
                seguimiento = printed
    return {'sections': sections, 'headings': headings, 'figures': figures, 'total': total, 'seguimiento': seguimiento}


def lista(nums):
    """Formatea una lista en castellano: '8, 11 y 14'; corridas de tres o más consecutivos como '28 a 32'."""
    nums = sorted(set(nums))
    parts, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j - i >= 2:
            parts.append('%d a %d' % (nums[i], nums[j]))
        else:
            parts.extend(str(n) for n in nums[i:j + 1])
        i = j + 1
    if len(parts) <= 1:
        return ''.join(parts)
    return ', '.join(parts[:-1]) + ' y ' + parts[-1]


def lista_secciones(items):
    items = list(items)
    if len(items) <= 1:
        return ''.join(items)
    return ', '.join(items[:-1]) + ' y ' + items[-1]


def sec_page(data, num):
    if num == 'SEGUIMIENTO':
        return data['seguimiento']
    if num not in data['sections']:
        raise KeyError('Sección %s no encontrada en el PDF' % num)
    return data['sections'][num][0]


def resolver(data, kind, arg):
    figs = data['figures']
    if kind == 'P':
        return str(sec_page(data, arg))
    if kind == 'PB':
        return str(sec_page(data, arg) - 1)
    if kind == 'PL':
        return lista([sec_page(data, s.strip()) for s in arg.split(',')])
    match = [f for f in figs if f[1].startswith(arg)]
    if kind in ('F', 'FL', 'FP') and not match:
        raise KeyError('Ninguna figura empieza con "%s"' % arg)
    if kind == 'F':
        return str(match[0][0])
    if kind == 'FL':
        return lista([f[0] for f in match])
    if kind == 'FP':
        return lista([f[2] for f in match])
    if kind == 'H':
        found = [n for n, t, p in data['headings'] if t.startswith(arg)]
        return lista_secciones(dict.fromkeys(found))
    raise KeyError('Marcador desconocido: %s' % kind)


def render(template, data):
    def sub(m):
        kind, arg = m.group(1), m.group(2)
        if kind == 'DATE':
            return datetime.date.today().strftime('%d/%m/%Y')
        if kind == 'PAGES':
            return str(data['total'])
        return resolver(data, kind, arg)
    text = re.sub(r'\{\{([A-Z]+)(?::([^}]*))?\}\}', sub, template)
    rows = [l for l in text.split('\n') if re.match(r'^\| (✅|⬜) ', l)]
    ok = sum(1 for l in rows if l.startswith('| ✅'))
    text = text.replace('@COUNT@', str(ok)).replace('@TOTAL@', str(len(rows)))
    return text, ok, len(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--pdf', default=DEFAULT_PDF)
    ap.add_argument('--template', default=TEMPLATE)
    ap.add_argument('--out', default=OUTPUT)
    ap.add_argument('--list', action='store_true', help='solo lista secciones y figuras con su página')
    a = ap.parse_args()
    if not os.path.exists(a.pdf):
        sys.exit('No existe %s (compilar antes con scripts/build.sh regiardo_manuel main_tfi)' % a.pdf)
    data = analyze(a.pdf)
    if a.list:
        print('Documento: %s páginas impresas | Ficha de seguimiento: página %s' % (data['total'], data['seguimiento']))
        for n, t, p in data['headings']:
            print('  sec %-14s pág %3d  %s' % (n, p, t[:60]))
        for n, c, p in data['figures']:
            print('  Figura %-3d      pág %3d  %s' % (n, p, c[:60]))
        return
    text, ok, total = render(open(a.template, encoding='utf-8').read(), data)
    open(a.out, 'w', encoding='utf-8').write(text)
    print('Informe generado: %s (%d/%d criterios referenciados, %s páginas)' % (a.out, ok, total, data['total']))


if __name__ == '__main__':
    main()
