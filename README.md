# DnDManager: Seminario de Trabajo Final y Trabajo Final de Ingeniería

Documentación del proyecto (LaTeX) y fuente de la carpeta técnica (Cap. 10). El estado y las tareas están en [`PLAN.md`](PLAN.md).

## Estructura
- `documentation/master/`: capítulos compartidos y plantilla (`preambulo.tex`, `cuerpo.tex`, capítulos 1 a 11).
- `documentation/regiardo_manuel/` y `documentation/bassi_tomas/`: documento de cada alumno (`main.tex` es el Seminario; `main_tfi.tex`, el Trabajo Final).
- `documentation/legacy/`: **fuente de verdad** de la documentación técnica: fichas de los casos de uso, diagramas PlantUML, requisitos, arquitectura y patrones.
- `documentation/assets/regiardo_manuel/`: diagramas renderizados (PDF) y prototipos (`prototipos-sin-numerar/` son los originales; `prototipos/` son los numerados que usa el PDF).
- `scripts/`: compilación, renderizado de diagramas, generación del Cap. 10 y numeración de prototipos.

## Puesta en marcha
1. Clonar el repositorio y cambiar a la rama de trabajo: `git checkout docs/revision-profesores`.
2. Instalar `pdflatex` y `biber` (TeX Live), `rsvg-convert`, `rsync`, Docker y Python 3 con Pillow (`pip install pillow`).
3. Iniciar el servidor PlantUML:
   `docker run -d --name plantuml -p 8080:8080 plantuml/plantuml-server:jetty`
   (después, `docker start plantuml`). Si el puerto 8080 está ocupado, usar otro y definir `export PLANTUML_URL=http://localhost:8081`.
4. Compilar:
   - `scripts/sync_cap10.sh regiardo_manuel main_tfi`: renderiza los diagramas, regenera los `.tex` del Cap. 10, compila el TFI y recalcula el informe de seguimiento.
   - `scripts/build.sh regiardo_manuel main`: compila el Seminario.
   - `scripts/build_release.sh <carpeta>`: compila los seis documentos para publicar.
5. Los PDF no se versionan (están en `.gitignore`): se compilan en cada máquina o se descargan del release.

## Edición
- Documentación técnica: editar en `documentation/legacy/` y volver a ejecutar `scripts/sync_cap10.sh`. Los archivos `cu_01..05.tex`, `requisitos.tex`, `indice_cu.tex`, `glosario.tex`, `arquitectura.tex` y `patrones.tex` se generan: no se editan a mano.
- Texto del Cap. 10 escrito a mano: `documentation/regiardo_manuel/10_solucion_tecnologica/texto.tex` y `anexos.tex`.
- Prototipos: copiar el dibujo nuevo a `prototipos-sin-numerar/`, ajustar sus marcadores en `scripts/number_prototypes.py` y ejecutarlo.
