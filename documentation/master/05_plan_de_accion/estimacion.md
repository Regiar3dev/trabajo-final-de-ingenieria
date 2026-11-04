# Estimación – 5. Plan de Acción

> Refactorizado en la Fase 1. El borrador original (4 programas, sin cronograma) está en el historial de git (commit inicial).

## Idea preliminar
Horizonte de 36 meses (mes 0 = concreción de la inversión; unidad = meses), organizado en 3 etapas coherentes con los cap. 6, 7 y 8: **Lanzamiento** (M1–12), **Consolidación** (M13–24), **Expansión** (M25–36).

### Programa 1. Lanzamiento (M0–12)
- MVP = aplicación web para DMs (campañas, jugadores, personajes, ciclo de sesiones, tiempo real con WebSockets, notas públicas/privadas, RuleSets, diálogos por IA externa) + aplicación móvil para jugadores.
- Plan gratuito/premium y pasarela de pagos habilitados antes del lanzamiento (el modelo financiero del cap. 8 tiene ingresos premium desde el año 1).
- Lanzamiento local en Rosario (eventos, comunidades) y validación con usuarios.

### Programa 2. Consolidación (M13–24)
- Refinamiento funcional según la validación; Línea Esencial (contenido propio); expansión provincial/regional; incorporación de 3 profesionales (desarrollo, marketing, administración y finanzas); preparación del marketplace (M19–24, con piloto de creadores).

### Programa 3. Expansión (M25–36)
- Lanzamiento y operación del marketplace; expansión nacional; ampliación del equipo (hasta 10); seguimiento de indicadores durante los 36 meses.
- Otros sistemas de juego e integraciones de terceros: línea futura, fuera del horizonte.

### Cronograma (meses)
| Cód. | Acción | Meses |
|---|---|---|
| 1.1 | Equipamiento, constitución legal y puesta en marcha del servidor propio | 0–3 |
| 1.2 | Campañas, jugadores y personajes (web) | 1–2 |
| 1.3 | Sesiones y tiempo real | 1–3 |
| 1.4 | Notas públicas y privadas | 2–3 |
| 1.5 | RuleSets y personalización | 2–4 |
| 1.6 | Servicio externo de diálogos | 3–4 |
| 1.7 | Pruebas del MVP web | 4 |
| 1.8 | App móvil: diseño y desarrollo | 1–7 |
| 1.9 | App móvil: pruebas y publicación | 7–8 |
| 1.10 | Despliegue, CI/CD y demo | 3–5 |
| 1.11 | Plan premium y pasarela de pagos | 4–5 |
| 1.12 | Lanzamiento local en Rosario (web M6, móvil M9) | 6–12 |
| 1.13 | Validación con usuarios | 6–12 |
| 2.1 | Incorporación de profesionales | 13–15 |
| 2.2 | Refinamiento funcional | 13–18 |
| 2.3 | Línea Esencial | 15–24 |
| 2.4 | Expansión provincial y regional | 13–24 |
| 2.5 | Preparación del marketplace | 19–24 |
| 2.6 | Evaluación de capacidad de la infraestructura | 19–24 |
| 3.1 | Lanzamiento del marketplace | 25–36 |
| 3.2 | Expansión nacional | 25–36 |
| 3.3 | Ampliación del equipo | 25–30 |
| 3.4 | Escalado a la nube (condicional) | 25–36 |
| T.1 | Seguimiento de indicadores | 1–36 |
| T.2 | Monitoreo de capacidad de la infraestructura | 1–36 |

### Hitos
H1 MVP web completo (M4) · H2 Lanzamiento web en Rosario (M6) · H3 App móvil disponible (M9) · H4 Primer grupo de profesionales (M15) · H5 Lanzamiento del marketplace (M25).

## Decisiones acordadas (revisión)
- Lanzamiento escalonado: web en M6 (tras plan premium y pasarela en M4–5), móvil en M9, para alinear con los ingresos del año 1 del cap. 8.
- Infraestructura inicial **on-premise** (servidor propio, según la inversión del cap. 8.3); la nube queda como opción de escalado futuro según la cantidad de usuarios (acciones 2.6, 3.4 y T.2; el umbral se define con mediciones reales).
- Se agrega hitos H1–H5 y la nota de que los meses son de planificación (cap. 7: el paso entre etapas no depende solo del tiempo).
- Redacción de la nube alineada en cap. 1 (1.4), 2.2.2, 3.2 y en `estimacion.md` de los cap. 6, 8 y 9 (solo redacción, sin cifras).

## Decisiones acordadas (original)
- Estructura de 3 programas por etapa (no 4). Fechas del lanzamiento (web M1–4, móvil M1–8, lanzamiento M9) propuestas por el asistente y aceptadas; **a validar con el avance real del código**.
- Marketplace en la etapa 3, con preparación en el año 2. Línea Esencial en el año 2.
- No se muestra el hito de punto de equilibrio ni se incluye cierre para inversores (decisión del autor).
- Sin referencias a los cap. 6–9 (el Seminario solo incluye 1–5).
- Pendiente: contrastar las duraciones con el estado real del backend/frontend (`/mnt/almacenamiento/Repositorios/MDW/`) y con los 74 semanas del PERT de `AdminDeProyectos.docx` (trabajo grupal de Administración de Proyectos, 2025).

## Estado
- [x] Idea estimada
- [x] Texto redactado
- [ ] Revisado
