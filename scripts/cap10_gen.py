#!/usr/bin/env python3
"""Genera los .tex del Cap. 10 (carpeta técnica) a partir de documentation/legacy (copia de la documentación en Markdown).

Uso: scripts/cap10_gen.py <alumno>
Salida (documentation/<alumno>/10_solucion_tecnologica/): cu_01..04.tex, requisitos.tex, indice_cu.tex,
arquitectura.tex, patrones.tex. No editar a mano esos archivos: se regeneran desde legacy/.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LEGACY = os.path.join(ROOT, 'documentation', 'legacy')

# Orden de los casos de uso núcleo: cu_01 y cu_02 son los del Seminario.
CORES = [('cu_01', '004-001'), ('cu_02', '007-001'), ('cu_03', '006-001'), ('cu_04', '002-001'), ('cu_05', '005-001')]

# Casos de uso incluidos que se especifican con su propia tabla (fichas/ficha-cu-<id>.md).
INCLUDES = {
    '004-001': ['004-002', '004-003', '004-005', '004-006', '004-007'],
    '007-001': ['007-002', '007-003', '007-004'],
    '006-001': ['006-002', '006-003'],
    '002-001': ['002-002', '002-003'],
    '005-001': ['005-002', '005-003'],
}

UNI = {'→': r'$\rightarrow$', '↔': r'$\leftrightarrow$', '≥': r'$\geq$', '≤': r'$\leq$', '≈': r'$\approx$',
       '⚙': '', '✓': r'$\checkmark$', '×': r'$\times$', '▸': '--'}


def esc(t):
    t = t.replace('\\', r'\textbackslash{}')
    for a, b in (('&', r'\&'), ('%', r'\%'), ('$', r'\$'), ('#', r'\#'), ('_', r'\_'), ('{', r'\{'), ('}', r'\}'),
                 ('~', r'\textasciitilde{}'), ('^', r'\textasciicircum{}')):
        t = t.replace(a, b)
    for a, b in UNI.items():
        t = t.replace(a, b)
    return t


def code(t):
    t = esc(t)
    t = t.replace(r'\_', r'\_\allowbreak{}').replace('/', r'/\allowbreak{}').replace('.', r'.\allowbreak{}')
    return r'\texttt{' + t + '}'


INLINE = re.compile(r'(`[^`]+`|\*\*[^*]+\*\*|\*[^*\s][^*]*\*|\[[^\]]+\]\([^)]*\)|<br>)')


def inline(t):
    out = []
    for p in INLINE.split(t):
        if not p:
            continue
        if p == '<br>':
            out.append(r'\newline{}')
        elif p.startswith('`'):
            out.append(code(p[1:-1]))
        elif p.startswith('**'):
            out.append(r'\textbf{' + inline(p[2:-2]) + '}')
        elif p.startswith('*') and p.endswith('*') and len(p) > 2:
            out.append(r'\textit{' + inline(p[1:-1]) + '}')
        elif p.startswith('['):
            m = re.match(r'\[([^\]]+)\]\(([^)]*)\)', p)
            label = m.group(1)
            out.append(inline(label))
        else:
            out.append(esc(p))
    return ''.join(out)


def widths(header):
    h = [c.strip() for c in header]
    spec = {
        ('Versión', 'Responsable', 'Descripción de la revisión', 'Fecha'): [1.6, 3.6, 7.6, 2.4],
        ('Relación', 'Caso de uso', 'Condición'): [2.6, 5.6, 7.2],
        ('Título', 'Contenido'): [3.4, 12.0],
        ('Código', 'Nombre', 'Tipo', 'Actor primario', 'Requisitos'): [2.0, 4.6, 1.8, 2.6, 4.2],
        ('Pantalla', 'Elemento', 'Frontera en el diagrama de robustez', 'Paso de la especificación'): [3.0, 4.8, 3.8, 3.8],
        ('N.º', 'Pantalla', 'Elemento', 'Frontera en el diagrama de robustez', 'Paso de la especificación'): [0.8, 2.5, 5.1, 3.4, 3.5],
        ('Requisito', 'Casos de uso que lo cubren'): [2.4, 13.0],
        ('Término', 'Definición'): [4.2, 11.2],
    }
    key = tuple(re.sub(r'\*', '', x) for x in h)
    n = len(h)
    w = spec.get(key, [1.0] * n)
    avail = 15.9 - n * 0.29
    k = avail / sum(w)
    return [x * k for x in w]


def clean_ref(c):
    c = re.sub(r'Ver sección \d+ de este documento(?: y \[[^\]]*\]\([^)]*\)(?: \([^)]*\))?)?\.?\s*', '', c)
    c = re.sub(r'\s*\[`diagrams/[^`]*`\]\([^)]*\)', '', c)
    return c.strip()


def table(rows):
    header = [c.strip() for c in rows[0].strip().strip('|').split('|')]
    body = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows[2:]]
    body = [r for r in body if re.sub(r'\*', '', r[0]).strip() != 'Diagrama']
    body = [[clean_ref(c) for c in r] for r in body]
    w = widths(header)
    spec = ''.join(r'p{%.1fcm}' % x for x in w)
    size = r'\footnotesize' if (len(header) >= 5 or header[0] == 'Pantalla') else r'\small'
    tight = header[0] == 'N.º'
    o = [r'{' + size + (r'\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.0}' if tight else r'\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.15}'),
         r'\begin{longtable}{|' + '|'.join(r'>{\raggedright\arraybackslash}p{%.1fcm}' % x for x in w) + '|}', r'\hline']
    o.append(' & '.join(r'\textbf{' + inline(c) + '}' for c in header) + r' \\ \hline\endhead')
    for r in body:
        r = (r + [''] * len(header))[:len(header)]
        o.append(' & '.join(inline(c) for c in r) + r' \\ \hline')
    o.append(r'\end{longtable}}')
    return '\n'.join(o)


def blocks(lines):
    """Convierte líneas Markdown (sin encabezados) a LaTeX: párrafos, listas y tablas."""
    out = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s or s == '---':
            i += 1
        elif s.startswith('|'):
            j = i
            while j < len(lines) and lines[j].strip().startswith('|'):
                j += 1
            out.append(table(lines[i:j]))
            i = j
        elif s.startswith('```'):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith('```'):
                j += 1
            body = '\n'.join(x.replace('→', '->') for x in lines[i + 1:j])
            out.append('\\begin{verbatim}\n' + body + '\n\\end{verbatim}')
            i = j + 1
        elif re.match(r'^\s*([-*]|\d+\.)\s+', ln):
            j = i
            items = []
            while j < len(lines) and (re.match(r'^\s*([-*]|\d+\.)\s+', lines[j]) or
                                      (lines[j].startswith('  ') and lines[j].strip() and items)):
                if re.match(r'^\s*([-*]|\d+\.)\s+', lines[j]):
                    m = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)$', lines[j])
                    items.append((len(m.group(1)), m.group(2), m.group(3)))
                else:
                    ind, mk, tx = items[-1]
                    items[-1] = (ind, mk, tx + ' ' + lines[j].strip())
                j += 1
            out.append(listtex(items))
            i = j
        elif s.startswith('>') or re.match(r'^Diagramas?:', s):
            i += 1
        else:
            j = i
            para = []
            while j < len(lines) and lines[j].strip() and not lines[j].strip().startswith(('|', '```', '>')) \
                    and not re.match(r'^\s*([-*]|\d+\.)\s+', lines[j]):
                para.append(lines[j].strip())
                j += 1
            out.append(inline(' '.join(para)) + '\n')
            i = j
    return '\n'.join(out)


def listtex(items):
    out = []
    stack = []  # (indent, env)

    def env_for(mk):
        return 'enumerate' if mk[0].isdigit() else 'itemize'

    for ind, mk, tx in items:
        while stack and ind < stack[-1][0]:
            out.append(r'\end{%s}' % stack.pop()[1])
        if not stack or ind > stack[-1][0]:
            e = env_for(mk)
            out.append(r'\begin{%s}[itemsep=2pt,topsep=2pt]' % e)
            stack.append((ind, e))
        out.append(r'\item ' + inline(tx))
    while stack:
        out.append(r'\end{%s}' % stack.pop()[1])
    return '\n'.join(out)


def split_h(text, level):
    """Divide en [(titulo, [lineas])] por encabezados del nivel dado (## = 2). El texto previo tiene título None."""
    pre = '#' * level + ' '
    parts = [(None, [])]
    for ln in text.split('\n'):
        if ln.startswith(pre):
            parts.append((ln[len(pre):].strip(), []))
        else:
            parts[-1][1].append(ln)
    return parts


def strip_num(t):
    return re.sub(r'^\d+(\.\d+)*\.?\s+', '', t)


def figure(fn, caption, h=0.9, head=''):
    """Figura a página completa; el encabezado viaja con la figura para no quedar solo en una página."""
    return r'\figdiagh{%s}{%s}{%s}{%s}' % (head, fn, caption, h)


FIELDS = [('Objetivo', 'Objetivo'), ('Identificación del caso de uso', 'Identificación'),
          ('Nombre del caso de uso', 'Nombre'), ('Descripción del caso de uso', 'Descripción'),
          ('Precondición', 'Precondición'), ('Postcondición', 'Postcondición'),
          ('Actores primarios', 'Actores primarios'), ('Actores secundarios', 'Actores secundarios'),
          ('Eventos disparadores del caso de uso', 'Eventos disparadores'),
          ('Extensiones y condiciones', 'Extensiones y condiciones'),
          ('Escenario principal de éxito', 'Escenario principal'), ('Caminos alternativos', 'Escenarios alternativos'),
          ('Criterios de aceptación', 'Criterios de aceptación')]


def ext_list(body):
    """La tabla de extensiones se convierte en lista para poder anidarla en la celda de la ficha."""
    out = []
    items = []
    for ln in body:
        if ln.strip().startswith('|'):
            c = [x.strip() for x in ln.strip().strip('|').split('|')]
            if c[0] in ('Relación',) or set(c[0]) <= set('-'):
                continue
            items.append((0, '-', '**%s**: %s. %s' % (c[0], c[1], c[2])))
        elif ln.strip():
            if items:
                out.append(listtex(items))
                items = []
            out.append(inline(ln.strip()) + '\n')
    if items:
        out.insert(0, listtex(items))
    return '\n'.join(out)


def spec_table(secs):
    """Tabla de especificación de un caso de uso (campos de la guía más los criterios de aceptación)."""
    o = [r'{\small\setlength{\tabcolsep}{5pt}\renewcommand{\arraystretch}{1.2}',
         r'\begin{longtable}{|>{\raggedright\arraybackslash\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{11.9cm}|}',
         r'\hline']
    for key, label in FIELDS:
        body = secs.get(key, [])
        if key == 'Criterios de aceptación' and not any(l.strip() for l in body):
            continue
        cell = ext_list(body) if key == 'Extensiones y condiciones' else blocks(body)
        o.append(r'%s & %s \\ \hline' % (label, cell.strip()))
    o.append(r'\end{longtable}}')
    return '\n'.join(o)


def read_ficha(path):
    txt = open(path, encoding='utf-8').read()
    m = re.search(r'^# (CU-\d{3}-\d{3}) — (.+)$', txt, re.M)
    return m.group(1), m.group(2).strip(), {t: b for t, b in split_h(txt, 2)[1:]}


def prototype_figures(cid):
    """Imágenes del prototipo (dibujadas a mano) si existen: assets/<alumno>/prototipos/<cu>-P<n>.png|jpg|pdf."""
    out = []
    d = os.path.join(ROOT, 'documentation', 'assets', 'regiardo_manuel', 'prototipos')
    n = 1
    while True:
        found = None
        for ext in ('png', 'jpg', 'jpeg', 'pdf'):
            f = os.path.join(d, '%s-P%d.%s' % (cid.lower(), n, ext))
            if os.path.exists(f):
                found = 'regiardo_manuel/prototipos/%s-P%d.%s' % (cid.lower(), n, ext)
                break
        if not found:
            break
        out.append(figure(found, 'Prototipo P%d de %s.' % (n, esc(cid)), 0.8))
        n += 1
    return out


def gen_ficha(path, core):
    cid, name, secs = read_ficha(path)
    o = [r'\paragraph{%s -- %s}' % (cid, esc(name)), spec_table(secs)]
    for inc in INCLUDES.get(cid[3:], []):
        icid, iname, isecs = read_ficha(os.path.join(os.path.dirname(path), 'ficha-cu-%s.md' % inc))
        o.append(r'\subparagraph{%s -- %s (caso de uso incluido)}' % (icid, esc(iname)))
        o.append(spec_table(isecs))
    o.append(r'\subparagraph{Prototipo de la interfaz de usuario}')
    o.append(blocks(secs.get('Prototipo de la interfaz de usuario', [])))
    o.extend(prototype_figures(cid))
    fid = cid.lower()
    o.append(figure('regiardo_manuel/uc-%s' % fid, 'Diagrama de casos de uso de %s.' % esc(cid),
                    head=r'\subparagraph{Diagrama de casos de uso}'))
    o.append(figure('regiardo_manuel/robustness-%s' % fid, 'Diagrama de robustez de %s.' % esc(cid),
                    head=r'\subparagraph{Diagrama de robustez}'))
    o.append(figure('regiardo_manuel/sequence-%s' % fid, 'Diagrama de secuencia de %s.' % esc(cid),
                    head=r'\subparagraph{Diagrama de secuencia}'))
    return '\n'.join(o) + '\n'


def gen_requisitos():
    txt = open(os.path.join(LEGACY, 'requirements.md'), encoding='utf-8').read()
    o = []
    for title, body in split_h(txt, 2)[1:]:
        if re.match(r'^[2-6]\.', title):
            o.append(r'\paragraph{%s}' % esc(strip_num(re.sub(r'\s*\([A-Z]+\)$', '', title))))
            for sub, sb in split_h('\n'.join(body), 3):
                if sub:
                    o.append(r'\subparagraph{%s}' % esc(strip_num(sub)))
                o.append(reqlist(sb))
        elif title.startswith('7.'):
            o.append(r'\paragraph{Historias de usuario}')
            rows = [l for l in body if l.strip().startswith('|')][2:]
            o.append(r'\begin{description}[leftmargin=2.2cm,labelwidth=2cm,itemsep=3pt]')
            for r in rows:
                c = [x.strip() for x in r.strip().strip('|').split('|')]
                o.append(r'\item[%s] %s \textit{(Requisitos: %s)}' % (esc(c[0]), inline(c[1]), esc(c[2])))
            o.append(r'\end{description}')
    return '\n'.join(o) + '\n'


def reqlist(lines):
    items = []
    intro = []
    for ln in lines:
        m = re.match(r'^- ((?:RF|RNF|RD|RS|RE)-\d{3})(?: \(([^)]*)\))?: (.*)$', ln)
        if m:
            txt = ('(%s) ' % m.group(2) if m.group(2) else '') + m.group(3)
            items.append((m.group(1), txt))
        elif ln.strip() and not items:
            intro.append(ln)
    o = []
    if intro:
        o.append(blocks(intro))
    if items:
        o.append(r'\begin{description}[leftmargin=2.2cm,labelwidth=2cm,itemsep=2pt]')
        for tag, tx in items:
            crit = ''
            if ' Criterio de aceptación: ' in tx:
                tx, crit = tx.split(' Criterio de aceptación: ', 1)
                crit = r' \par\textit{Criterio de aceptación:} ' + inline(crit)
            o.append(r'\item[%s] %s%s' % (esc(tag), inline(tx), crit))
        o.append(r'\end{description}')
    return '\n'.join(o)


def gen_glosario():
    txt = open(os.path.join(LEGACY, 'requirements.md'), encoding='utf-8').read()
    for title, body in split_h(txt, 2)[1:]:
        if title.startswith('9.'):
            return blocks(body) + '\n'
    return ''


def gen_indice():
    txt = open(os.path.join(LEGACY, 'use-case-index.md'), encoding='utf-8').read()
    o = []
    for title, body in split_h(txt, 2)[1:]:
        if title.startswith('Notas'):
            continue
        if title.startswith('Trazabilidad'):
            o.append(r'\paragraph{Trazabilidad de requisitos}')
        else:
            o.append(r'\paragraph{Componente %s}' % esc(title.replace(' — ', ' -- ')))
        o.append(blocks(body))
    return '\n'.join(o) + '\n'


def gen_md_sections(fname, skip_titles=(), skip_h3=(), extra=None, drop_first=True):
    txt = open(os.path.join(LEGACY, fname), encoding='utf-8').read()
    o = []
    for title, body in split_h(txt, 2)[1:]:
        if any(title.startswith(s) for s in skip_titles):
            continue
        o.append(r'\paragraph{%s}' % esc(strip_num(title)))
        for sub, sb in split_h('\n'.join(body), 3):
            if sub is not None:
                if sub in skip_h3:
                    continue
                o.append(r'\subparagraph{%s}' % esc(strip_num(sub)))
            o.append(blocks(sb))
        if extra and extra.get(strip_num(title)):
            o.append(extra[strip_num(title)])
    return '\n'.join(o) + '\n'


def main():
    alumno = sys.argv[1] if len(sys.argv) > 1 else 'regiardo_manuel'
    out = os.path.join(ROOT, 'documentation', alumno, '10_solucion_tecnologica')
    os.makedirs(out, exist_ok=True)

    def w(name, s):
        with open(os.path.join(out, name), 'w', encoding='utf-8') as f:
            f.write('% Generado por scripts/cap10_gen.py desde documentation/legacy. No editar a mano.\n' + s)

    for cu, cid in CORES:
        w(cu + '.tex', gen_ficha(os.path.join(LEGACY, 'fichas', 'ficha-cu-%s.md' % cid), cu))
    w('requisitos.tex', gen_requisitos())
    w('indice_cu.tex', gen_indice())
    w('glosario.tex', gen_glosario())
    w('arquitectura.tex', gen_md_sections('architecture.md', skip_titles=('5.', '6.')))
    w('patrones.tex', gen_md_sections('design-patterns.md', skip_h3=('Diagramas',), extra={
        'Strategy — Asignación de RuleSets': figure('regiardo_manuel/class-ruleset-patterns',
                                                    'Patrones Strategy, Decorator y Factory para los RuleSets.'),
        'Facade — Selección de Proveedor de IA': figure('regiardo_manuel/class-ai-provider-facade',
                                                        'Patrón Facade para la selección del proveedor de IA.')}))
    print('Cap. 10 generado en', out)


if __name__ == '__main__':
    main()
