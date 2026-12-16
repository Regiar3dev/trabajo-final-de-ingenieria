#!/bin/bash
# Refresca el Cap. 10 de un alumno desde documentation/legacy/ (fuente de verdad):
# 1) renderiza los diagramas a PDF, 2) regenera los .tex, 3) compila.
# Para importar cambios desde otra carpeta (por ejemplo, una copia vieja de MDW/documentation), definir DOCS_SRC=<carpeta>: se copia sobre legacy/ antes de renderizar.
# Requiere el servidor PlantUML (ver README.md; URL en PLANTUML_URL, por defecto http://localhost:8080).
# Uso: scripts/sync_cap10.sh [alumno] [main|main_tfi]
set -e
alumno=${1:-regiardo_manuel}; main=${2:-main_tfi}
root=$(cd "$(dirname "$0")/.." && pwd)
if [ -n "${DOCS_SRC:-}" ]; then
  rsync -rt --delete --exclude .git --exclude .obsidian --exclude drafts "$DOCS_SRC/" "$root/documentation/legacy/"
fi
diagramas="cfg-suggest cfg-isbanned domain-diagram component-architecture component-npc-dialogue-service class-ruleset-patterns class-ai-provider-facade class-full"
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
