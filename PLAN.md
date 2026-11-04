# PLAN – DNDManager: Seminario de Trabajo Final y Trabajo Final de Ingeniería

## Decisiones tomadas
- Nombre del proyecto: **DNDManager**.
- `master/main.tex` mantiene placeholders de autor/legajo/sede/profesores; cada carpeta de alumno los completa.
- Casos de uso **distintos** por alumno (2 en Seminario, 4 en TFI):
  - **Manuel Regiardo**: todos los CU relacionados con el **DM** (frontend web).
  - **Tomás Bassi**: todos los CU del **Jugador** (app móvil, aún sin documentar por completo; los define él).
- Código fuente (aún incompleto):
  - Backend: `/mnt/almacenamiento/Repositorios/MDW/DnDManager-backend` (`src/modules`, `docs/architecture.puml`)
  - Frontend: `/mnt/almacenamiento/Repositorios/MDW/dnd_front` (`src/pages`, `src/api`, `src/components`)
  - Documentación original: `/mnt/almacenamiento/Repositorios/MDW/documentation` (`documentation/legacy/` es una copia; solo difiere el formato de tablas).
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
- [ ] 10.1–10.4 Carátula, índice, historial, documento visión (desde `documentation/legacy/` y el código real)
- [ ] 10.5.1–10.5.2 Mapa de navegación e índice de CU
- [ ] Renderizar diagramas `.puml` a `assets/`
- [ ] Elegir y confirmar los CU de Manuel (DM) entre los de `legacy/use-cases.md` (campañas, sesiones, enemigos, RuleSets, diálogo NPC) según qué esté implementado
- [ ] CU 1 y 2 (Seminario) con ficha, secuencia y prototipo
- [ ] CU 3 y 4 (TFI) con ficha, secuencia y prototipo
- [ ] Diagramas de paquetes, componentes, clases, DER + diccionario, despliegue
- [ ] Casos de prueba
- [ ] Tomás: estructura lista para sus CU de Jugador (los completa él)

## Fase 4 – Capítulos 7–9 (solo TFI)
- [x] Cap. 7 Operaciones (redactado con organigramas; falta tu revisión final → tildar *Revisado*): resolver los `(x)`, organigramas
- [x] Cap. 8 Plan financiero (redactado, flujos antes de impuestos; falta tu revisión final → tildar *Revisado*): cargar datos del usuario; ingresos, egresos, inversión, amortizaciones, impuestos, remuneraciones, flujo de caja, VAN/TIR/recupero/punto de equilibrio, 3 escenarios, contingencia y salida (planilla de respaldo como anexo)
- [x] Cap. 9 Factibilidades (redactado; falta tu revisión final → tildar *Revisado*): técnica, comercial, administrativa, legal

## Fase 5 – Cap. 11, Anexos y Resumen Ejecutivo
- [ ] Normas de calidad
- [ ] Anexos (CV, planilla financiera, normas, manual de funciones)
- [ ] Bibliografía real en APA 7 (`referencias.bib`)
- [x] Resumen Ejecutivo (carpeta `master/00_resumen_ejecutivo/`, incluido en `preliminares.tex`; falta tu revisión; ver puntos a conciliar abajo)

## Fase 6 – Compilación final
- [ ] `\borradorfalse`, sin marcadores "Pendiente de redacción"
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
- Pendiente de escribir: cap. 10 (carpeta técnica), cap. 11, anexos, bibliografía real, y el desbloqueo final (`\borradorfalse`).

## Pendientes del usuario
- Resumen Ejecutivo: ya conciliado con el cap. 8; falta tu revisión.
- Cap. 9: validar con tu configuración real las medidas de continuidad del servidor (9.1); revisar con el asesor legal el uso de "DnD" en el nombre y anexar copias de las normas; incluir la leyenda de atribución del SRD 5.1 en la app y en los términos.
- Cap. 7: cargar los CV de ambos socios en `anexos.tex` de cada carpeta de alumno; definir si el manual de funciones se anexa.
- Cap. 6: encuesta de 6.4.4 (resultados), política de descuentos propuesta (validar), plan de medios del primer año (no incluido), cuotas de mercado sin conciliar con el cap. 8, identidad visual (logo).
- Redibujar la figura de cadena de valor (2.2.2) con texto más legible y reemplazar `documentation/assets/2.2.2 Analisis de Cadena de Valor.png` (encabezados en inglés aceptables; ver también la nota sobre infraestructura en "Inconsistencias").
- Tomás: definir y documentar sus CU de Jugador (app móvil).
- Carátula: Regiardo completa (legajo B00072252-T1). Sede (120 UAI - REGIONAL ROSARIO) y profesores (Sartorio, Alejandro Roberto; Banega, Matias Pablo) cargados para ambos alumnos. **Falta solo el legajo de Bassi.**
