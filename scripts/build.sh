#!/bin/bash
# Compila un entregable. Uso: scripts/build.sh <master|regiardo_manuel|bassi_tomas> <main|main_tfi>
# Los auxiliares quedan en /tmp/opencode/out y el PDF final se copia a la carpeta del alumno.
set -e
d=${1:?carpeta}; m=${2:-main}
root=$(cd "$(dirname "$0")/.." && pwd)
o=/tmp/opencode/out/$d-$m; mkdir -p "$o"
cd "$root/documentation/$d"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$o" "$m.tex" >"$o/p1.log" || { grep -m5 -A3 '^!' "$o/$m.log"; exit 1; }
biber --input-directory="$o" --output-directory="$o" "$m" >"$o/b.log" 2>&1 || true
pdflatex -interaction=nonstopmode -output-directory="$o" "$m.tex" >/dev/null
pdflatex -interaction=nonstopmode -output-directory="$o" "$m.tex" >"$o/p3.log"
cp "$o/$m.pdf" "$root/documentation/$d/$m.pdf"
echo "OK: documentation/$d/$m.pdf"
