# PLAN – DNDManager: Seminario de Trabajo Final y Trabajo Final de Ingeniería

## Retomar desde otra máquina (estado al 2026-12-15)
**Rama:** `docs/revision-profesores` (publicada, todavía sin fusionar en `main`). `git clone` y `git checkout docs/revision-profesores`.

**Instalación (una vez)**
1. TeX Live con `pdflatex` y `biber` (los paquetes que carga `documentation/master/preambulo.tex`), `rsvg-convert`, `rsync`, Python 3 con Pillow (`pip install pillow`) y Docker.
2. Servidor PlantUML: `docker run -d --name plantuml -p 8080:8080 plantuml/plantuml-server:jetty` (la próxima vez, `docker start plantuml`). Si el puerto 8080 está ocupado, usar otro puerto y definir `export PLANTUML_URL=http://localhost:8081`.

**Flujo de trabajo**
- **`documentation/legacy/` es la fuente de verdad** de la documentación (fichas, diagramas `.puml`, requisitos, arquitectura, patrones, guía de prototipos). Desde el 15/12/2026 se edita ahí y ya no se sincroniza desde `MDW/documentation` (ese repositorio es solo local y quedó congelado en su commit `c0d4884`; el contenido coincide con `legacy/`; su carpeta `drafts/` no se copió). Para traer algo de otra carpeta: `DOCS_SRC=<carpeta> scripts/sync_cap10.sh ...`.
- `scripts/sync_cap10.sh regiardo_manuel main_tfi`: renderiza los diagramas, regenera los `.tex` generados (`cu_01..05`, `requisitos`, `indice_cu`, `glosario`, `arquitectura`, `patrones`: no editar a mano), compila el TFI y recalcula el informe de seguimiento. `scripts/build.sh regiardo_manuel main` compila el Seminario.
- Prototipos: originales en `documentation/assets/regiardo_manuel/prototipos-sin-numerar/`; `python3 scripts/number_prototypes.py` genera los numerados de `prototipos/`, que son los que usa el PDF (los marcadores están en el script, según la columna N.º de cada ficha).
- Los PDF (`main.pdf`, `main_tfi.pdf`) no se versionan: se compilan o se bajan del release.
- Después de cada cambio, recalcular el informe (`python3 scripts/cap10_locations.py`).

**Pendiente de mover:** el `AGENTS.md` y el `PLAN.md` del backend todavía nombran `MDW/documentation` como original; actualizarlos para que apunten a `legacy/` de este repositorio (el backend tiene cambios sin commitear: hacerlo con ellos).

## Video publicitario (opcional)
- [ ] **Guion** del video corto que promociona el proyecto (30 a 90 segundos). Manuel lo graba y lo edita antes del examen, con el formato que prefiera; no es parte del documento. Estructura sugerida: gancho (el problema de llevar la campaña en planillas y mensajes), la solución en una frase, tres funciones (campañas y sesiones con fecha votada por el grupo, diálogo de NPC generado con IA, bitácora de la sesión), cierre con llamada a la acción. Sin datos que no estén en el documento (precios, plazos, cifras).

## Demo de la aplicación (código a partir del Seminario y los prototipos)
Objetivo: mostrar la funcionalidad prevista **sin que sea literal**: lo que no aporta a la demostración se puede fijar o simular. Alcance: lo que dibujan los prototipos (Sesiones P1 a P6, Diálogo de NPC P1 a P3, sobre la base de Campañas P1 a P6).

**Punto de partida (revisado el 15/12)**
- Backend `MDW/DnDManager-backend` (rama `feat/foundation`): Express y TypeScript con **MongoDB (Mongoose) y Firebase Auth**; la documentación describe SQL Server, Prisma y JWT propio. Módulos: `auth`, `campaign`, `character`, `session`, `enemy` (solo modelo) y `event` (modelo y servicio). Sin tests, sin WebSocket y sin servicio de IA.
- Frontend `MDW/dnd_front` (React 19, Vite, Redux Toolkit, Tailwind, react-hook-form y zod): login, registro, campañas (lista, nueva, detalle, unirse), personajes y sesiones (lista, nueva, detalle).
- `MDW/docker-compose.yml`: MongoDB, migración, backend y frontend.
- **Decisión a confirmar:** para la demo mantener MongoDB y Firebase. Migrar a SQL Server, Prisma y JWT propio es mucho trabajo y no se ve en la demostración. Las normas del proyecto (`AGENTS.md`) piden confirmar cambios de esquema, dependencias y desvíos respecto de la documentación.

**Brechas respecto de los prototipos**
- *Campañas (P1 a P6):*
  - Backend: regenerar el código de invitación, remover jugador, devolver en el detalle jugadores, personajes, sesiones y sistema de reglas (fijo "D&D 5e").
  - Frontend: lista con "Campañas como DM" y "Campañas como Jugador" con mensaje vacío, tarjeta con papelera y confirmación, detalle con los paneles Jugadores, Personajes y Sesiones, diálogos Editar, Eliminar y Remover jugador.
- *Sesiones (P1 a P6):*
  - Backend: trasladar notas de la sesión anterior al crear, propuestas de fechas, voto sí/no/tal vez, fecha sugerida (más "sí"; en empate, menos "no"), confirmar fecha, reanudar, reprogramar sin cambiar el estado. La creación ya asigna el número automáticamente.
  - Frontend: panel Sesiones con la tarjeta "Nueva Sesión"; diálogos Crear sesión, Trasladar notas, Propuesta de Fechas y Reprogramar; detalle de sesión con los botones Iniciar, Pausar, Reanudar, Finalizar, Reprogramar y Planificar fechas según el estado, y los paneles de notas.
- *Diálogo de NPC (P1 a P3):*
  - Backend (módulo nuevo): generar (solo con la sesión en curso), guardar en la bitácora como entrada general, historial. Para la demo, respuesta fija o un prompt simple a un modelo, **sin Blackboard ni Pipes & Filters por ahora**, detrás de una interfaz para reemplazarlo después; poder simular "Servicio no disponible".
  - Frontend: tablero de sesión (pantalla "en vivo", distinta del detalle), ícono de generar, diálogo con imagen de raza, Clase, Estado e Idea, avisos "Generando…" y de error, diálogo del texto generado con sus cuatro botones y "Diálogos guardados" con la X.

**Lo que puede fijarse en la demo:** respuestas de la IA, imágenes de raza, listas cortas de razas, clases y estados, jugadores y fichas del tablero. Sin tiempo real. Se mantiene el filtrado básico por rol (un Jugador no ve lo exclusivo del DM).

**Orden sugerido**
1. Levantar el stack actual y comprobar login, campañas y sesiones.
2. Completar Sesiones en el backend.
3. Módulo de diálogo de NPC (versión simple).
4. Frontend: panel, tablero y diálogos.
5. Guion de la demostración para la defensa.
- Normas: `AGENTS.md` del backend (commits solo si se piden; confirmar esquema, API y dependencias; pruebas por módulo; elegir Vitest o Jest al agregar la primera). Este trabajo también alimenta el testing estructural (10.5.7).

## Retomar desde aquí (estado al 2026-11-17)
**Rama de trabajo:** `docs/cap-10-carpeta-tecnica` (creada desde `docs/capitulos-1-9`); su último commit documenta este estado.

**Qué se hizo (resumen)**
- Cap. 10 (carpeta técnica) individual para Manuel, con la estructura de la cátedra: carátula, historial, documento visión, descripción global (dominio, índice de CU con trazabilidad a requisitos, casos de uso, arquitectura, patrones, clases) y pruebas. Cinco casos de uso núcleo del DM: Sesiones (cu_01), Diálogo de NPC (cu_02), RuleSets (cu_03), Campañas (cu_04) y Eventos (cu_05); en el Seminario entran solo cu_01 y cu_02. Cada uno con tabla de especificación, prototipo, y diagramas de casos de uso, robustez y secuencia.
- Requisitos completos en cinco categorías (RF, RNF, RD, RS, RE) e historias de usuario; glosario y acrónimos.
- Documentación original reestructurada (numeración `CU-CCC-XXX`, patrones por separado, arquitectura con Pipes & Filters + Blackboard como decisión arquitectónica) y copiada a `documentation/legacy/`.
- 26 diagramas en PDF vectorial en `documentation/assets/regiardo_manuel/`.
- Scripts: `scripts/sync_cap10.sh` (todo el flujo), `scripts/render_diagrams.sh` y `scripts/cap10_gen.py`.
- Cambios en archivos compartidos: `master/cuerpo.tex` incluye el Cap. 10 relativo a cada carpeta de alumno; `master/preambulo.tex` carga `longtable`, `enumitem` y `float`; Bassi tiene en su carpeta una copia de la plantilla `texto.tex` para armar su propia estructura.

**Compilación local:** `scripts/build_release.sh /tmp/opencode/dist` requiere `pdflatex` y `biber` (la versión de `biber` debe coincidir con la de `biblatex`; en esta máquina, `biblatex` 3.22a y el binario `biber` 2.22 de SourceForge). El 15/12 los seis documentos compilaron sin errores.

**Cómo retomar**
1. Ver "Retomar desde otra máquina" más arriba: instalación del servidor PlantUML y flujo de trabajo actual.
2. Editar la documentación en `documentation/legacy/` (fuente de verdad desde el 15/12/2026).
3. `scripts/sync_cap10.sh regiardo_manuel main_tfi` renderiza los diagramas, regenera los `.tex` (`cu_01..05`, `requisitos`, `indice_cu`, `glosario`, `arquitectura`, `patrones`: no editar a mano) y compila. El texto escrito a mano del Cap. 10 está en `documentation/regiardo_manuel/10_solucion_tecnologica/texto.tex` (y `anexos.tex` en la carpeta del alumno).
4. Antes de publicar: `scripts/build_release.sh /tmp/opencode/dist` compila los seis documentos; si alguno falla, el release no se genera.

**Ficha de seguimiento y revisión:** las filas de "Cambios del autor" y la fecha de creación de cada alumno están en `documentation/<alumno>/ficha_revision.tex` (`master/preliminares.tex` lo incluye si existe; si no, las tablas quedan vacías). Para Manuel: iteraciones 0.1 (19/05/2026), 0.2 (09/06/2026), 0.5 (04/08/2026), 0.7 (13/10/2026), 0.8 (27/10/2026) y 1.0 (17/11/2026, carpeta técnica). Revisiones: Sartorio, Alejandro aprobó la 0.5 el 04/08/2026; Banega, Matias aprobó la 0.8 el 10/11/2026. Agregar una fila por cada nueva iteración o revisión.

**Release:** el workflow `.github/workflows/release.yml` solo se ejecuta cuando se fusiona (merge) un Pull Request en `main`; empujar la rama no genera PDFs. `main` solo tiene el commit inicial, así que ese PR incluye también los capítulos 1 a 9. La etiqueta resultante es `entrega-AAAA-MM-DD-prN`.

**Tareas inmediatas**
1. **Nuevo: Anexo "Despliegue"** (ver Fase 3).
2. **Revisiones después de la evaluación de los profesores (18/11):** diagramas (ajustarlos a la notación estándar de cada tipo, p. ej. el de robustez; revisar los muy grandes, como el de clases general y las secuencias) y partes del documento visión (10.4.1, 10.4.3, 10.4.4, 10.4.5). Se editan en MDW y se corre `sync_cap10.sh`.
3. Prototipos de interfaz (a mano) y especificación de casos de prueba estructurales (10.5.7, hoy con marcador visible de pendiente). El detalle de criterios está en "Informe de seguimiento (profesor Sartorio): criterios pendientes".
4. Tabla de especificación: la fila "Extensiones y condiciones" es muy alta y salta de página dejando espacio en blanco; evaluar acortarla.
5. Bassi: estructura de su Cap. 10 (su carpeta tiene la plantilla).
6. Resto del documento: CV, normas de calidad, bibliografía APA 7, `\borradorfalse` (ver Fases 5 y 6).

## Decisiones tomadas
- Nombre del proyecto: **DNDManager**.
- `master/main.tex` mantiene placeholders de autor/legajo/sede/profesores; cada carpeta de alumno los completa.
- Casos de uso **distintos** por alumno (2 en Seminario, 4 en TFI):
  - **Manuel Regiardo**: todos los CU relacionados con el **DM** (frontend web).
  - **Tomás Bassi**: todos los CU del **Jugador** (app móvil, aún sin documentar por completo; los define él).
- Código fuente (aún incompleto):
  - Backend: `/mnt/almacenamiento/Repositorios/MDW/DnDManager-backend` (`src/modules`, `docs/architecture.puml`)
  - Frontend: `/mnt/almacenamiento/Repositorios/MDW/dnd_front` (`src/pages`, `src/api`, `src/components`)
  - Documentación: `documentation/legacy/` de este repositorio es la fuente de verdad desde el 15/12/2026 (la carpeta `MDW/documentation`, solo local, quedó congelada).
- Los diagramas de `legacy/` son de Análisis y Diseño, no derivados del código: se contrastan con el código antes de incluirlos y se marca lo no implementado.
- Datos financieros del capítulo 8: el usuario los pegará al llegar a esa fase.
- Herramientas: `pdflatex` y `biber` instalados. PlantUML: contenedor Docker `plantuml` (`plantuml/plantuml-server:jetty`, puerto 8080), hoy detenido; se inicia con `docker start plantuml` solo cuando se necesite.

## Entregables por alumno
1. **Seminario de Trabajo Final**: Carátula, Resumen Ejecutivo, Cap. 1–5, Carpeta Técnica (Cap. 10) con 2 CU y sus diagramas, Contenido (Cap. 11) y Anexo.
2. **Trabajo Final de Ingeniería (TFI)**: Carátula, Resumen Ejecutivo, Cap. 1–9, Carpeta Técnica con 4 CU y sus diagramas, Contenido y Anexo.

## Flujo de trabajo por capítulo
1. Completar `estimacion.md` contra `requisito.md` y tildar **Idea estimada**.
2. Reformular en prosa formal; eliminar `(x)` y marcas de borrador.
3. Escribir `texto.tex` y tildar **Texto redactado**.
4. Revisión final y tildar **Revisado**.

## Fase 0 – Preparación
- [x] Verificar `pdflatex`/`biber` (instalados) y existencia del contenedor `plantuml` (detenido; se inicia cuando se necesite).
- [x] Crear `main_tfi.tex` (Cap. 1–9, 4 CU) y ajustar `main.tex` (Seminario: Cap. 1–5, 2 CU); capítulos compartidos vía `\input`.
- [x] Separar los CU en archivos (`10_solucion_tecnologica/cu_0N.tex`, macro `\fichacu`); el flag `\iftfi` elige 2 o 4.
- [x] Definir qué es común (master) y qué es personal (carátula, CU, CV, Anexo).
- [x] Recibir rutas del código backend/frontend.

### Estructura resultante (Fase 0)
- `documentation/master/`: `preambulo.tex` (paquetes, encabezado, flags `\iftfi` y `\ifborrador`), `preliminares.tex`, `cuerpo.tex`, `anexos.tex`, capítulos 01–11 y `main.tex` (build de referencia, contenido completo).
- `documentation/<alumno>/`: `main.tex` (Seminario), `main_tfi.tex` (TFI), `referencias.bib` (propias), `anexos.tex`, `10_solucion_tecnologica/cu_01..04.tex` (sus CU).
- Cap. 10: estructura en `master/10_solucion_tecnologica/texto.tex`; los CU de cada alumno se resuelven desde su carpeta.
- Entrega parcial (hasta el Cap. 9, sin carpeta técnica ni anexos): `scripts/build.sh <alumno> main_parcial` (flag `\parcialtrue`).
- Release automático: `.github/workflows/release.yml` (solo al fusionar un PR en `main`) compila los seis PDF con `scripts/build_release.sh` y los publica como assets de un GitHub Release con etiqueta `entrega-AAAA-MM-DD-pr<N>`. Los PDF no se versionan (`.gitignore`).
- Compilar: `scripts/build.sh <master|regiardo_manuel|bassi_tomas> <main|main_tfi>`.
- El Seminario conserva la numeración Cap. 10 para la carpeta técnica aunque omita Cap. 6–9.

## Fase 1 – Capítulos 1–5 (prioridad: Seminario)
- [x] Cap. 1 Descripción general (redactado; falta tu revisión final → tildar *Revisado*)
- [x] Cap. 2 Análisis estratégico (redactado; falta tu revisión final → tildar *Revisado*)
- [x] Cap. 3 Análisis FODA (redactado; falta tu revisión final → tildar *Revisado*)
- [x] Cap. 4 Segmentación (redactado; falta tu revisión final → tildar *Revisado*)
- [x] Cap. 5 Plan de acción (refactorizado a 3 programas por etapa + cronograma Gantt; falta tu revisión final → tildar *Revisado*)

## Fase 2 – Capítulo 6
- [x] Cap. 6 Plan de marketing (redactado; falta tu revisión final → tildar *Revisado*)

## Fase 3 – Capítulo 10 (Carpeta Técnica)
Cap. 10 individual por alumno: `documentation/<alumno>/10_solucion_tecnologica/texto.tex` (master/ conserva la plantilla de la guía y Bassi tiene una copia). `master/cuerpo.tex` incluye `10_solucion_tecnologica/texto` relativo a la carpeta que compila.
Estructura de Manuel (según la lista de la cátedra): carátula, índice, historial, documento visión; descripción global: diagrama de dominio, índice de CU (con trazabilidad a requisitos), casos de uso (ficha + prototipo + casos de uso + robustez + secuencia), arquitectura (incluye Pipes & Filters + Blackboard como decisión arquitectónica), patrones de diseño, diagramas de clases, pruebas. No se incluyen DER, paquetes, componentes ni despliegue (despliegue = anexo opcional).
Reglas de redacción del Cap. 10 (indicadas por Manuel el 2026-11-17; aplican a todo texto de la tesis): (1) no mencionar qué le corresponde a otra persona o a otro integrante; (2) no mencionar qué está pendiente, diferido, "TBD", ni diferencias con el código actual (es documentación, no un informe de avance); (3) el alcance (10.4.3) no menciona diagramas ni reglas de negocio: se da por sentado; (4) no aclarar que el sistema aún no está en operación. Excepción indicada por Manuel (2026-11-17): las secciones que faltan (p. ej. casos de prueba) se dejan visibles con el marcador "[Pendiente de redacción]" para que quede claro que faltan; no se mencionan los diagramas descartados. No suponer ni mencionar que se está suponiendo: ante la duda, preguntar; las referencias a otros capítulos se nombran y se establecen sin comentarios. Las fuentes (MDW) se limpiaron en ese sentido; `cap10_gen.py` quita de las tablas las filas "Diagrama" y las referencias cruzadas.
Formato: cada caso de uso se especifica con una tabla (Objetivo, Identificación, Nombre, Descripción, Precondición, Postcondición, Actores primarios y secundarios, Eventos disparadores, Extensiones y condiciones, Escenario principal, Escenarios alternativos) seguida del prototipo y los diagramas de casos de uso, robustez y secuencia. Los diagramas más anchos que altos (relación > 1,2) se colocan en página apaisada con los márgenes normales (encabezado y numeración intactos) (macro `\figdiag` en `texto.tex`). Cada encabezado de diagrama viaja con su figura (macro `\figdiagh`) para que no queden títulos solos en una página. Los patrones de diseño se documentan uno por uno (Strategy, Decorator, Facade) con Problema, Solución, Por qué X y no Y y Comparación canónica, cada uno con su diagrama. En 10.5 hay una nota breve de que los diagramas se ajustarán a la notación estándar de cada tipo; el Anexo indica que se adjuntan los archivos individuales de cada diagrama (`regiardo_manuel/anexos.tex`). Entorno: el backend y la base de datos corren en contenedores LXC sobre Proxmox VE; solo el artefacto se construye con Dockerfile y Makefile.
Flujo de trabajo: la documentación se edita en `documentation/legacy/` (fuente de verdad); `scripts/sync_cap10.sh [alumno] [main|main_tfi]` renderiza los `.puml` a PDF vectorial en `documentation/assets/<alumno>/` (`scripts/render_diagrams.sh`, requiere el servidor PlantUML), regenera `cu_01..05`, `requisitos`, `indice_cu`, `arquitectura` y `patrones` con `scripts/cap10_gen.py` y compila. Esos `.tex` son generados: no editar a mano.
- [x] Refrescar `legacy/` desde MDW (rama `docs/cap-10-carpeta-tecnica`)
- [x] Renderizar diagramas `.puml` a `assets/regiardo_manuel/` (PDF)
- [x] CU de Manuel (DM): CU-004-001 Sesiones (cu_01), CU-007-001 Diálogo de NPC (cu_02), CU-006-001 RuleSets (cu_03), CU-002-001 Campañas (cu_04), CU-005-001 Gestionar Eventos de Sesión (cu_05, solo TFI); fichas, casos de uso, robustez, secuencia y clases generados
- [x] Requisitos completos (RF/RNF/RD/RS/RE) e historias de usuario en 10.4.2; índice de CU con trazabilidad
- [x] Arquitectura, patrones de diseño y diagramas de clases
- [x] 10.4.1 propuesta de valor, 10.4.3 alcance, 10.4.4 definiciones y acrónimos (glosario generado desde `requirements.md` §9), 10.4.5 entorno: primer borrador redactado en `texto.tex` (a revisar por Manuel)
- [ ] Pendiente del TFI: prototipos de RuleSets y Eventos (a mano, Manuel). Los casos de prueba estructurales (10.5.7) están redactados.
- [ ] Revisión del diagrama de clases general (ilegible impreso a tamaño A4; la versión PDF es vectorial y se amplía) y de las secuencias (texto pequeño)
- [ ] Tomás: copia de `texto.tex` en su carpeta lista para que arme su estructura con sus CU de Jugador
- [x] 15/12: 10.5.4.6 "Nodos y Tecnologías de Despliegue" (tabla con cliente web y móvil, Cloudflare, NGINX, backend en LXC/Proxmox VE, SQL Server y servicio de diálogo), redactada solo con RE-001 a RE-005 y la arquitectura; fuente en `legacy/architecture.md` (sección 8). El criterio "Despliegue, nodos y tecnologías documentados" del informe quedó tildado (49/59).
- [ ] **Manual de despliegue (opcional):** PDF aparte que se enlaza desde el Anexo. Contenido previsto del manual (a confirmar con Manuel, que aporta los datos reales; no inventar): Dockerfile y Makefile, contenedores LXC en Proxmox VE (backend y base de datos), NGINX como proxy inverso con reenvío de cabeceras de WebSocket, Cloudflare como DNS, variables de entorno, requisitos (SQL Server con al menos 2 GB de RAM), respaldos y continuidad (Cap. 9, 9.1), diagrama de despliegue. Fuentes ya redactadas: RE-001 a RE-005 y 10.4.5.

## Devolución de los profesores (2026-12-11) y examen del Seminario (martes 15/12)
El examen del Seminario incluye solo los dos primeros casos de uso (Sesiones, cu_01, y Diálogo de NPC, cu_02); el testing no entra y se hace después de programar. Prioridades: (1) especificar los casos de uso incluidos, (2) diagramas de clases, (3) prototipos; los criterios de aceptación se agregan en el mismo paso que las especificaciones.
Devolución:
1. La especificación de cada caso de uso núcleo debe incluir también la de sus casos de uso **include**.
2. El diagrama de clases debe ser general **y** uno por caso de uso núcleo, con solo las entidades y clases significativas o con interacciones importantes; deben verse herencia, patrones de diseño, interfaces y propiedades. Las interfaces encierran el "secreto" de la clase (Parnas). Evitar controladores, routers y similares.
3. Declarar criterios de aceptación por requisito y por caso de uso, para elegir luego un caso de uso significativo y hacerle una prueba de caja blanca en la sección de testing.
Hecho el 11/12 (rama `docs/revision-profesores`):
- [x] Sesiones y Diálogo de NPC: especificaciones de los include (CU-004-002, 003, 005, 006, 007 y CU-007-002, 003, 004), fila "Criterios de aceptación" en las tablas, escenarios con los botones del prototipo y tabla de trazabilidad pantalla-elemento-frontera-paso. Los include se renderizan como subapartados de cada núcleo (`INCLUDES` en `cap10_gen.py`).
- [x] Diagramas de robustez de Sesiones y Diálogo de NPC con una frontera por pantalla o diálogo (P1..P6 y P1..P3) y los botones en las flechas.
- [x] Diagramas de clases nuevos: general y uno por núcleo (5), con herencia, patrones (Strategy, Decorator, Factory, Facade), interfaces con su secreto y repositorios como interfaz. Diseño nuevo: los tipos de evento son una Strategy (`IEventEffect`), la entrega en tiempo real es `IEventPublisher`, las entradas de bitácora y los overrides usan herencia.
- [x] Criterio de aceptación para los 101 requisitos (10.4.2).
- [x] Guía de dibujo `prototipos.md` (en MDW y en `legacy/`): lista de dibujos con nombres de archivo `documentation/assets/regiardo_manuel/prototipos/cu-<código>-P<n>.png`; el generador los incluye solo.
Pendiente:
- [x] 13/12: columna N.º en las tablas de trazabilidad (numeración por pantalla; el número de la llamada del dibujo es el N.º de la fila), oración que aclara que el prototipo es una especificación, alcance y propuesta de valor por documento (el Seminario solo incluye Sesiones y Diálogo de NPC en "Dentro del alcance" y lista los otros tres núcleos en "Fuera del alcance"; el TFI incluye los cinco) y sección de pruebas oculta en el Seminario (visible con marcador en el TFI).
- [x] 15/12: Seminario cerrado: se quitó la nota "se ajustarán" de 10.5, la robustez usa los íconos estándar y quedaron tildados los criterios de Prototipo aplicables.
- [x] 15/12: prototipos de Sesiones (P1..P6), Diálogo de NPC (P1..P3) y Campañas (P1..P6) dibujados, numerados según la columna N.º e incluidos en los PDF (originales sin numerar en `assets/regiardo_manuel/prototipos-sin-numerar/`; los numerados, en `prototipos/`). Fichas, robustez y secuencia alineadas con los dibujos; el número de sesión lo asigna el sistema (RF-022). Robustez con los íconos estándar de Actor, Boundary, Control y Entity. Informe de seguimiento 48/59 (quedan sin tildar: prototipo revisado con usuarios y RRR). Faltan los dibujos de RuleSets y Eventos (TFI).
- [ ] **Prototipos de RuleSets y Eventos (Manuel, TFI):** dibujar sus pantallas, guardarlos con ese nombre y regenerar (`scripts/sync_cap10.sh`).
- [x] RuleSets (cu_03), Campañas (cu_04) y Eventos (cu_05): especificaciones de sus include (2, 2 y 2), criterios de aceptación, escenarios con los botones del prototipo, tabla de trazabilidad y robustez por pantalla (12/12). No aparecen en el Seminario (`\iftfi`). Prototipos a dibujar de estos tres: Campañas P1-P6, RuleSets P1-P3, Eventos P1-P3 (ver las tablas de cada ficha).
- Los diagramas de secuencia mantienen controlador, servicio y repositorio (decisión de Manuel: interactúan con las funciones y son responsables de las entidades); solo se quitan del diagrama de clases para que no quede enorme. Se alinearon los nombres de Diálogo de NPC y Eventos con las clases nuevas (`HttpDialogueClient`, `SocketEventPublisher`) y se agregaron los repositorios de la bitácora.
- [x] 16/12: Testing estructural (10.5.7): unidades `DateSuggestionPolicy.suggest` y `CampaignRuleSetDecorator.isBanned`, grafos de flujo (`cfg-*.puml`), cobertura de ramas 100 % medida con `npm run test:structural` en el backend (rama `SAP_tfi`), 18 pruebas con TEST-ID. Informe en 57/59.
- [x] 16/12: Diagramas de clases y secuencias de CU-002, 004, 005, 006 y 007 alineados con el código implementado (módulos por dominio, `IEventEffect` con validate/apply/describe, `IBannedItemsLookup`, Factory con `register`). El código está en las ramas `SAP_tfi` (backend y frontend), con 46 pruebas unitarias, 74 comprobaciones de API y 17 de interfaz.
- [x] Ubicaciones del informe de seguimiento recalculadas el 11/12 en `documentation/informe-seguimiento.md` (44/59; TFI de 130 páginas, Seminario de 81). Recalcular tras cada cambio; al insertar los prototipos las páginas se corren y se podrán referenciar los 5 criterios de Prototipo.

## Corrección del profesor: mercado meta (16/12/2026)
El profesor pidió, en Segmentación, partir de un número exacto de consumidores y segmentar sucesivamente (Kotler) hasta el mercado meta, de forma consecuente con Marketing (Cap. 6) y con el plan financiero (Cap. 8).
- [x] 16/12: se añadió 4.1.5 "Determinación del mercado meta" (tabla con tres alcances: departamento Rosario, Región Centro-Litoral y Argentina). Los cálculos están en `scripts/mercado_meta.py`, que genera `documentation/master/04_segmentacion/mercado_meta_datos.tex` (macros `\mm...` cargadas desde el preámbulo y usadas en los Cap. 4, 6 y 8). Para cambiar un supuesto, editar el script y volver a ejecutarlo; no editar el `.tex` a mano.
- Datos: población, grupos quinquenales de edad (15-19: 3.559.019; 20-24: 3.510.461; 25-29: 3.550.391; 30-34: 3.469.534; 35-39: 3.288.769) y totales de INDEC, Censo 2022 (población censada 45.892.285; Santa Fe 3.544.908; Córdoba 3.840.905; Entre Ríos 1.425.578; departamento Rosario 1.348.725). Los cuadros por edad se tomaron de fuentes que reproducen el Cuadro 5 del INDEC; conviene verificarlos contra el cuadro original.
- Supuestos del autor (sin encuesta con resultados): 3,0 % del segmento de 16 a 35 años juega con regularidad; 1 de cada 6 integrantes de una mesa es DM (cinco jugadores por mesa); 75 % de los DMs usa herramientas digitales (mercado disponible); 35 % de ellos pagaría el plan premium (mercado meta). Resultado nacional: 421.061 jugadores, 70.177 DMs, 52.633 en el mercado disponible y 18.422 en el mercado meta.
- Consistencia: el Cap. 8 no cambió (986, 1.889 y 2.775 suscriptores). Equivalen al 1,9 %, 3,6 % y 5,3 % del mercado disponible y al 5,4 %, 10,3 % y 15,1 % del mercado meta; el 5,3 % del año 3 coincide con el 5 % nacional que ya figuraba en el Cap. 6. El Cap. 6 mide la participación a nivel nacional (el producto es digital) y la cobertura en mesas por alcance (30 %, 15 % y 20 %); el Cap. 8 incluye la fila "Participación del mercado meta" en la tabla del punto de equilibrio.
- Los suscriptores del año 1 (986) superan el mercado meta del departamento Rosario (541): provienen del foco local y de la captación digital en el resto del país.
- [x] 16/12: fuentes argentinas citadas en 4.1.5 (solo donde respaldan el paso): Maudet (2020, mesas de cuatro a seis jugadores), Gómez Garrido (2026, 135 DMs de España y Latinoamérica: 90 % usa alguna herramienta digital), Pukacz (2024, Censo Rolero de Tomate20 con 2.902 respuestas), La Capital (2025) y Rosario3 (2023) sobre Rosario Juega Rol y Cultura en Juego. Ninguna cuantifica a los jugadores regulares: el 3,0 % sigue siendo una estimación propia. Se agregó una tabla de sensibilidad (1 %, 2 %, 3 % y 5 %; en el TFI incluye la participación necesaria en el año 3: 45,2 %, 22,6 %, 15,1 % y 9,0 %).
- Dato en contra, no incluido en el texto: una nota de Portal Universidad (enero de 2026) cita a un organizador de Mar del Plata que estima unos 40 narradores activos y entre 500 y más de 1.000 jugadores en la ciudad (aprox. 0,07 a 0,15 % de la población, frente al 0,92 % que implica el embudo). Rosario probablemente es más densa, pero no hay una cifra. Crack Bang Boom (80.000 asistentes) e Invictvs no respaldan la tasa de práctica: son una convención de historietas y una tienda; sirven solo como canales de marketing.
- [ ] Reemplazar los supuestos por los resultados de la encuesta de 6.4.4 cuando estén disponibles.

## Informe de seguimiento (profesor Sartorio): criterios pendientes
El profesor Sartorio entregó un informe que lista los criterios de la carpeta técnica y la ubicación de cada uno en el documento (se genera a partir del PDF del release). Estado al 2026-11-17: **43/59 criterios con ubicación**. Los 16 pendientes y su plan:
1. **Recalcular las ubicaciones.** Las páginas, secciones y figuras del informe cambian con cada modificación del documento (revisiones del 18/11, nuevas figuras, anexo). Volver a calcularlas después de cada cambio. Opcional: un script que liste la página de cada sección y figura del PDF, para no contarlas a mano. Las páginas del informe son las impresas (página del PDF menos uno).
2. **Requisitos: criterio de aceptación por requisito** (1 criterio). Definir al menos un criterio de aceptación por requisito en 10.4.2; decidir el alcance (los 97, o al menos RF y RD). Requiere extender `requirements.md` en MDW y el generador.
3. **Hito RRR revisado con interesados** (1 criterio). Hacer la revisión de requisitos con los interesados y dejar evidencia en el documento (entrada en el historial de revisión o en la tabla "Revisiones").
4. **Prototipo** (5 criterios). Pantallas dibujadas a mano y sus estados relevantes (vacío, error, éxito) para cada núcleo; cada pantalla vinculada a su caso de uso y actor; controles y datos coherentes con la tabla de especificación; revisión con usuarios (quién y cuándo); aclarar que el prototipo se usa como especificación y no como producto final.
5. **Despliegue, nodos y tecnologías** (1 criterio, en Arquitectura). Además del Anexo "Despliegue" (Fase 3), documentar nodos y tecnologías en 10.5.4, o referenciar el anexo desde allí, para que el criterio tenga ubicación en Arquitectura.
6. **Testing estructural** (8 criterios). Redactar 10.5.7. Requiere código real (ver el PLAN del backend, Fase 1). Unidades candidatas: cálculo de la fecha sugerida, Decorator que aplica overrides, validación del código de invitación y manejo de fallas del cliente de IA. Para cada unidad: especificación y dominio de entrada; grafo de flujo de control; criterio de cobertura declarado; conjunto de pruebas que lo satisface; cobertura medida con evidencia adjunta; casos normales, límites y fallas; pruebas re-ejecutables con su resultado; trazabilidad hasta un identificador TEST.
7. **Secuencias de los patrones.** Incorporar a 10.5.5 la secuencia existente del RuleSet con overrides (Strategy, Decorator y Factory) y decidir si hace falta una secuencia para el Facade. Hoy el criterio apunta solo a la Figura 16. Al agregarla se corren las páginas posteriores (ver punto 1).
8. **Consistencia con el código.** Los diagramas de clases son el diseño objetivo y el backend todavía no está alineado (ver Fase 1 del PLAN del backend). Cerrarlo cuando el código esté alineado.
9. **Revisiones del diagrama** después de la evaluación de los profesores (notación estándar de cada tipo, diagramas muy grandes): ver "Tareas inmediatas".

**Recalcular las ubicaciones:** `scripts/cap10_locations.py` lee el PDF del TFI (`documentation/regiardo_manuel/main_tfi.pdf`) y genera `documentation/informe-seguimiento.md` a partir de la plantilla `documentation/informe-seguimiento.tpl.md`, que usa marcadores (`{{P:sección}}`, `{{FL:leyenda}}`, etc.; ver el encabezado del script). `scripts/sync_cap10.sh regiardo_manuel main_tfi` lo ejecuta al final. Con `--list` muestra la página de cada sección y figura. Para cambiar un criterio o su estado (por ejemplo, tildar un criterio de Prototipo), editar la plantilla y volver a ejecutarlo.

Referencias ya cargadas en el informe para Robustez, Secuencia, Clases y Patrones (25 criterios), y los hitos PDR y CDR apuntan a la ficha de seguimiento (página 1) y a 10.3 (página 48).

## Fase 4 – Capítulos 7–9 (solo TFI)
- [x] Cap. 7 Operaciones (redactado con organigramas; falta tu revisión final → tildar *Revisado*): resolver los `(x)`, organigramas
- [x] Cap. 8 Plan financiero (redactado, flujos antes de impuestos; falta tu revisión final → tildar *Revisado*): cargar datos del usuario; ingresos, egresos, inversión, amortizaciones, impuestos, remuneraciones, flujo de caja, VAN/TIR/recupero/punto de equilibrio, 3 escenarios, contingencia y salida (planilla de respaldo como anexo)
- [x] Cap. 9 Factibilidades (redactado; falta tu revisión final → tildar *Revisado*): técnica, comercial, administrativa, legal

## Fase 5 – Cap. 11, Anexos y Resumen Ejecutivo
- [x] 15/12: Normas de calidad (11.1) redactadas en `master/11_contenido/texto.tex`, compartido por todos los documentos: modelo ISO/IEC 25010 y correspondencia con los RNF-001 a RNF-012; la referencia a las normas legales del Cap. 9 solo aparece en el TFI. Falta tu revisión.
- [x] 16/12: **Anexos** con variante TFI (`\iftfi`): cinco casos de uso y ramas `SAP_tfi` del backend y del frontend; el Seminario conserva `SAP_demo`.
- [x] 15/12: **Anexos** (`regiardo_manuel/anexos.tex` y `bassi_tomas/anexos.tex`, mismo texto): repositorio de la documentación, repositorios del código (rama `SAP_demo` del backend y del frontend) y los currículos de ambos socios **adjuntos en el Anexo** (`documentation/assets/CV_Manuel_Regiardo.pdf` y `CV_Tomas_Bassi.pdf`, insertados con `pdfpages`; el Cap. 7 dice que los currículos se incluyen en el anexo). Es la excepción a la regla de "solo enlaces". En los `anexos.tex` no usar `\subsection*`: el modo borrador lo redefine y imprime "11.4. *"; usar un título en negrita en línea (`\noindent\textbf{...}`).
- [ ] Anexos: manual de despliegue (PDF aparte), manuales adicionales y copias de las normas citadas en el Cap. 9 (solo TFI), si se decide incluirlos. Agregar cada entrada cuando se tenga el archivo o el enlace, sin dejar marcadores en el texto.
- [x] 15/12: Bibliografía: se agregaron ISO/IEC 25010:2011 (citada en 11.1) y el SRD 5.1 (citado en el Cap. 9, solo TFI); el Seminario lista ISO, Kotler y Porter. Verificar los datos de edición (año y enlace del SRD 5.1).
- [x] 16/12: Bibliografía: las seis leyes del Cap. 9 (11.723, 22.362, 24.240, 25.326, 27.349 y 27.506) cargadas como `@legislation` y citadas con `\textcite`. Avisar a Tomás: el Cap. 9 es compartido.
- [x] Resumen Ejecutivo (carpeta `master/00_resumen_ejecutivo/`, incluido en `preliminares.tex`; falta tu revisión; ver puntos a conciliar abajo)

## Fase 6 – Compilación final
- [x] 15/12: Seminario de Manuel en modo final: `regiardo_manuel/main.tex` define `\newcommand{\borradorfinal}{}` antes de cargar `master/preambulo.tex` (sin ese comando el documento sigue en modo borrador, como el de Tomás). Sin marcadores "Pendiente de redacción" en el PDF.
- [ ] Pasar el TFI de Manuel y los documentos de Tomás a modo final cuando estén completos.
- [ ] Compilar PDFs finales: Seminario y TFI de cada alumno (la entrega parcial de Regiardo ya está en `Entrega_Parcial_Regiardo_Manuel.pdf`)
- [ ] Revisar índice, numeración, encabezado, logos, figuras y referencias

## Orden sugerido
Fase 0 → 1 → 3 (2 CU) → Resumen → **Seminario listo** → 2 → 3 (2 CU extra) → 4 → 5 → 6 → **TFI listo**.

## Decisiones de alcance (Fase 1, capítulos 5–9)
- Horizonte: 36 meses; mes 0 = inversión; unidad = meses. Etapas: Lanzamiento (M1–12), Consolidación (M13–24), Expansión (M25–36).
- App móvil de jugadores forma parte del lanzamiento. Marketplace en la etapa 3 (preparación en el año 2). Línea Esencial en el año 2.
- Forma jurídica S.A.S.; participación 50/50.
- Moneda: USD (los cobros pueden emitirse en ARS). Financiación solo con fondos propios. Sueldo de los fundadores tras el punto de equilibrio.
- Infraestructura inicial **on-premise** (servidor propio); nube = escalado futuro según cantidad de usuarios (cap. 5: acciones 2.6, 3.4, T.2).
- Lanzamiento escalonado: web en M6, app móvil en M9. Hitos H1–H5 en el cap. 5.
- Info de los cap. 6–9 pegada en sus `estimacion.md` sin modificar; backups del estado previo en `/tmp/opencode/backup/`.

## Inconsistencias a resolver en los cap. 6–9 (pendiente)
- 8.1 no modela comisiones del marketplace (todo el ingreso es suscripción premium); sin IIBB en los flujos.
- Figura de cadena de valor (2.2.2): al rehacerla, reemplazar "cloud" por infraestructura propia con nube como opción de escalado.

## Estado general (resumen)
- Redactados (falta tu revisión final y tildar *Revisado*): Resumen Ejecutivo y cap. 1–9.
- Cap. 10 de Manuel: redactado en borrador (ver "Retomar desde aquí"); falta el anexo de despliegue, los prototipos, los casos de prueba y las revisiones posteriores a la evaluación.
- Pendiente de escribir: cap. 11, anexos, bibliografía real, y el desbloqueo final (`\borradorfalse`).

## Pendientes del usuario
- Resumen Ejecutivo: ya conciliado con el cap. 8; falta tu revisión.
- Cap. 9: validar con tu configuración real las medidas de continuidad del servidor (9.1); revisar con el asesor legal el uso de "DnD" en el nombre y anexar copias de las normas; incluir la leyenda de atribución del SRD 5.1 en la app y en los términos.
- Cap. 7: cargar los CV de ambos socios en `anexos.tex` de cada carpeta de alumno; definir si el manual de funciones se anexa.
- Cap. 6: encuesta de 6.4.4 (resultados), política de descuentos propuesta (validar), plan de medios del primer año (no incluido), cuotas de mercado sin conciliar con el cap. 8, identidad visual (logo).
- Redibujar la figura de cadena de valor (2.2.2) con texto más legible y reemplazar `documentation/assets/2.2.2 Analisis de Cadena de Valor.png` (encabezados en inglés aceptables; ver también la nota sobre infraestructura en "Inconsistencias").
- Tomás: definir y documentar sus CU de Jugador (app móvil).
- Carátula: Regiardo completa (legajo B00072252-T1) y Bassi Completa(B00078482-T1). Sede (120 UAI - REGIONAL ROSARIO) y profesores (Sartorio, Alejandro Roberto; Banega, Matias Pablo) cargados para ambos alumnos.
