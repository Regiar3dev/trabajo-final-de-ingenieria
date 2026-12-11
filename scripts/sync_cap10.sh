#!/bin/bash
# Refresca el Cap. 10 de un alumno desde la documentación original (MDW):
# 1) copia MDW/documentation -> documentation/legacy, 2) renderiza los diagramas a PDF, 3) regenera los .tex, 4) compila.
# Requiere el contenedor "plantuml" en marcha (docker start plantuml). Uso: scripts/sync_cap10.sh [alumno] [main|main_tfi]
set -e
alumno=${1:-regiardo_manuel}; main=${2:-main_tfi}
root=$(cd "$(dirname "$0")/.." && pwd)
src=/mnt/almacenamiento/Repositorios/MDW/documentation
# MDW tiene un repositorio git local (sin remoto): avisar si hay cambios sin registrar antes de copiarlos.
if [ -n "$(git -C "$src" status --porcelain 2>/dev/null)" ]; then
  echo "AVISO: MDW/documentation tiene cambios sin commitear (git -C $src status)." >&2
fi
rsync -rt --delete --exclude .obsidian --exclude drafts "$src/" "$root/documentation/legacy/"
diagramas="domain-diagram component-architecture component-npc-dialogue-service class-ruleset-patterns class-ai-provider-facade class-full"
for c in 002-001 004-001 005-001 006-001 007-001; do
  diagramas="$diagramas uc-cu-$c robustness-cu-$c sequence-cu-$c class-cu-$c"
done
"$root/scripts/render_diagrams.sh" "$alumno" $diagramas
python3 "$root/scripts/cap10_gen.py" "$alumno"
"$root/scripts/build.sh" "$alumno" "$main"
# Con el TFI compilado, recalcula las ubicaciones del informe de seguimiento (documentation/informe-seguimiento.md).
if [ "$main" = "main_tfi" ] && [ "$alumno" = "regiardo_manuel" ]; then
  python3 "$root/scripts/cap10_locations.py"
fi
