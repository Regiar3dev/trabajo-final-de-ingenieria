#!/usr/bin/env python3
"""Calcula el embudo de segmentación del mercado meta (Cap. 4) y lo deja disponible para los capítulos 4, 6 y 8.

Uso: scripts/mercado_meta.py
Salida: documentation/master/04_segmentacion/mercado_meta_datos.tex (macros \\mm...; se carga desde el preámbulo).
No editar ese .tex a mano: para cambiar un supuesto, modificar los parámetros de este archivo y volver a ejecutarlo.

Fuentes (INDEC, Censo 2022, resultados definitivos): población y grupos quinquenales de edad.
Los porcentajes de práctica, de uso de herramientas digitales y de disposición a pagar son supuestos del autor.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'documentation', 'master', '04_segmentacion', 'mercado_meta_datos.tex')

# ---- Datos (INDEC, Censo 2022) ----
POBLACION = {
    'Ros': 1348725,                         # departamento Rosario (Santa Fe)
    'Reg': 3544908 + 3840905 + 1425578,     # Santa Fe + Córdoba + Entre Ríos
    'Arg': 45892285,                        # total del país (población censada)
}
G15_19, G20_24, G25_29, G30_34, G35_39 = 3559019, 3510461, 3550391, 3469534, 3288769
# 16 a 35 años: se interpola de manera uniforme dentro de los grupos quinquenales de los extremos
ARG_16_35 = round(0.8 * G15_19 + G20_24 + G25_29 + G30_34 + 0.2 * G35_39)
SHARE_16_35 = ARG_16_35 / POBLACION['Arg']

# ---- Supuestos del autor ----
P_PRACTICA = 0.03       # practican juegos de rol de mesa con regularidad (entre 16 y 35 años)
JUGADORES_POR_MESA = 5  # el Cap. 6 indica de cuatro a seis jugadores por DM
P_DIGITAL = 0.75        # DMs que usan herramientas digitales para gestionar sus partidas
P_PREMIUM = 0.35        # DMs dispuestos a pagar una suscripción premium

# ---- Objetivos del Cap. 6 y 8 ----
SUSCRIPTORES = [986, 1889, 2775]            # Cap. 8 (años 1 a 3)
COBERTURA = {'Ros': 0.30, 'Reg': 0.15, 'Arg': 0.20}  # Cap. 6: mesas alcanzadas por alcance

def r(x):
    return int(x + 0.5)

def fmt(n):
    return f'{n:,}'.replace(',', '.')

def pct(x, d=1):
    return f'{x * 100:.{d}f}'.replace('.', ',')

rows = {}
for k, pob in POBLACION.items():
    edad = ARG_16_35 if k == 'Arg' else r(pob * SHARE_16_35)
    practican = r(edad * P_PRACTICA)
    dms = r(practican / (JUGADORES_POR_MESA + 1))
    jugadores = practican - dms
    digitales = r(dms * P_DIGITAL)
    meta = r(digitales * P_PREMIUM)
    rows[k] = dict(pob=pob, edad=edad, practican=practican, dms=dms, jugadores=jugadores, digitales=digitales, meta=meta,
                   mesas=r(dms * COBERTURA[k]))

macros = []
def m(name, value):
    macros.append(f'\\newcommand{{\\{name}}}{{{value}}}')

for k, d in rows.items():
    for f, v in d.items():
        m(f'mm{f.capitalize()}{k}', fmt(v))

m('mmShareEdad', pct(SHARE_16_35, 2))
m('mmPractica', pct(P_PRACTICA))
m('mmDMsPct', pct(1 / (JUGADORES_POR_MESA + 1)))
m('mmJugadoresPct', pct(JUGADORES_POR_MESA / (JUGADORES_POR_MESA + 1)))
m('mmDigital', pct(P_DIGITAL, 0))
m('mmPremium', pct(P_PREMIUM, 0))
m('mmArgDieciseis', fmt(ARG_16_35))
NOMBRES = ['Uno', 'Dos', 'Tres']
for nombre, s in zip(NOMBRES, SUSCRIPTORES):
    m(f'mmSubs{nombre}', fmt(s))
    m(f'mmPctDisponible{nombre}', pct(s / rows['Arg']['digitales']))
    m(f'mmPctMeta{nombre}', pct(s / rows['Arg']['meta']))

# Sensibilidad al porcentaje de práctica regular (el supuesto con mayor efecto sobre el mercado meta)
SENSIBILIDAD = [('A', 0.01), ('B', 0.02), ('C', 0.03), ('D', 0.05)]
for letra, p in SENSIBILIDAD:
    edad = rows['Arg']['edad']
    meta_p = r(r(r(r(edad * p) / (JUGADORES_POR_MESA + 1)) * P_DIGITAL) * P_PREMIUM)
    m(f'mmSensPractica{letra}', pct(p, 0))
    m(f'mmSensMeta{letra}', fmt(meta_p))
    m(f'mmSensPct{letra}', pct(SUSCRIPTORES[2] / meta_p))

with open(OUT, 'w') as fh:
    fh.write('% Generado por scripts/mercado_meta.py. No editar a mano.\n' + '\n'.join(macros) + '\n')

if __name__ == '__main__':
    print(f'16 a 35 años (Argentina): {fmt(ARG_16_35)} ({pct(SHARE_16_35, 2)} %)')
    for k, d in rows.items():
        print(k, {f: fmt(v) for f, v in d.items()})
    for letra, p in SENSIBILIDAD:
        edad = rows['Arg']['edad']
        meta_p = r(r(r(r(edad * p) / (JUGADORES_POR_MESA + 1)) * P_DIGITAL) * P_PREMIUM)
        print(f'Sensibilidad {pct(p, 0)} %: mercado meta {fmt(meta_p)}, participación año 3 {pct(SUSCRIPTORES[2] / meta_p)} %')
    for i, s in enumerate(SUSCRIPTORES, 1):
        print(f'Año {i}: {fmt(s)} suscriptores = {pct(s / rows["Arg"]["digitales"])} % del mercado disponible, {pct(s / rows["Arg"]["meta"])} % del mercado meta')
