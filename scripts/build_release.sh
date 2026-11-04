#!/bin/bash
# Compila los seis documentos de entrega (Seminario, TFI y Entrega parcial de cada alumno)
# y los deja en el directorio indicado (por defecto, dist/). Usado por el workflow de release.
# Uso: scripts/build_release.sh [directorio_salida]
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
out=${1:-"$root/dist"}
mkdir -p "$out"

# carpeta:sufijo del archivo
alumnos=("regiardo_manuel:Regiardo_Manuel" "bassi_tomas:Bassi_Tomas")
# main:prefijo del archivo
documentos=("main:Seminario" "main_tfi:TFI" "main_parcial:Entrega_Parcial")

for a in "${alumnos[@]}"; do
  dir=${a%%:*}; suf=${a##*:}
  for d in "${documentos[@]}"; do
    main=${d%%:*}; pref=${d##*:}
    "$root/scripts/build.sh" "$dir" "$main"
    cp "$root/documentation/$dir/$main.pdf" "$out/${pref}_${suf}.pdf"
  done
done
ls -l "$out"
