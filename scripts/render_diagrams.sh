#!/bin/bash
# Renderiza los .puml de documentation/legacy/diagrams a PDF vectorial en documentation/assets/<alumno>/.
# Requiere el servidor PlantUML (URL en PLANTUML_URL, por defecto http://localhost:8080) y rsvg-convert. Uso: scripts/render_diagrams.sh <alumno> <diagrama>...
# Ejemplo: scripts/render_diagrams.sh regiardo_manuel domain-diagram uc-cu-004-001
set -e
alumno=${1:?alumno}; shift
root=$(cd "$(dirname "$0")/.." && pwd)
out="$root/documentation/assets/$alumno"; mkdir -p "$out"
for d in "$@"; do
  src="$root/documentation/legacy/diagrams/$d.puml"
  [ -f "$src" ] || { echo "No existe $src" >&2; exit 1; }
  svg=$(mktemp --suffix=.svg)
  curl -s -f -X POST --data-binary @"$src" -H "Content-Type: text/plain; charset=utf-8" "${PLANTUML_URL:-http://localhost:8080}/svg" -o "$svg"
  grep -qi "syntax error" "$svg" && { echo "Error de sintaxis en $d" >&2; rm -f "$svg"; exit 1; }
  rsvg-convert -f pdf "$svg" -o "$out/$d.pdf"
  rm -f "$svg"
  echo "OK $d"
done
