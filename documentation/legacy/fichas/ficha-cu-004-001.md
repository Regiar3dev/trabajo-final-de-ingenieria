# CU-004-001 — Gestionar Sesiones de Campaña

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 1.0 | Regiardo, Manuel | Versión inicial | 2026-11-17 |
| 1.1 | Regiardo, Manuel | Casos de uso incluidos, trazabilidad del prototipo y criterios de aceptación | 2026-12-11 |

## Objetivo
Permitir al DM planificar la fecha de una sesión de su campaña junto con el grupo y conducirla (iniciar, pausar, reanudar, finalizar), manteniendo a los jugadores informados de su estado y fecha.

## Identificación del caso de uso
CU-004-001

## Nombre del caso de uso
Gestionar Sesiones de Campaña

## Descripción del caso de uso
El DM crea una sesión dentro de su campaña, propone fechas candidatas y los jugadores votan sí, no o tal vez en cada una. El sistema muestra los votos de todos y sugiere una fecha, pero el DM decide y confirma. Llegado el momento, el DM inicia la sesión, puede pausarla y reanudarla en un encuentro posterior, y finalmente la finaliza. Si el grupo no puede reunirse, el DM reprograma la sesión fijando una nueva fecha. Al crear una sesión nueva, el sistema ofrece trasladar las notas de la sesión anterior.

## Precondición
- El usuario está autenticado y es DM de la campaña.

## Postcondición
- La sesión existe con su fecha de inicio confirmada (o sin fecha, si el DM aún no confirmó una) y en el estado que corresponde a la última acción del DM (`planned`, `ongoing`, `paused` o `completed`).

## Actores primarios
DM

## Actores secundarios
Jugador (vota fechas, consulta la sesión y sus propuestas).

## Eventos disparadores del caso de uso
El DM decide crear una nueva sesión o gestionar una existente de su campaña.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| include | CU-004-002 Crear Sesión | Siempre al planificar una sesión nueva |
| include | CU-004-003 Consultar Sesiones y Detalle | Siempre que se revisa el estado |
| include | CU-004-005 Proponer Fechas | Al planificar la fecha |
| include | CU-004-006 Consultar Propuestas y Resultados | Antes de confirmar |
| include | CU-004-007 Confirmar Fecha | Para fijar la fecha |
| extend | CU-004-004 Gestionar Ciclo de Vida | Al comenzar, pausar, reanudar o finalizar |
| extend | CU-004-008 Reprogramar Sesión | Sesión `planned` o `paused` |
| extend | CU-004-009 Votar Fechas | Lo realiza el Jugador |
| extend | CU-004-010 Unirse / Abandonar Sesión | Lo realiza el Jugador |
| extend | CU-008-001 Gestionar Notas de Sesión | Notas privadas y públicas; traslado entre sesiones |

Requisitos relacionados: RF-022 a RF-034, RD-004 a RD-010, RNF-001, RNF-002, RNF-004, RNF-012 (ver HU-05 a HU-09).

## Escenario principal de éxito
1. **DM:** abre el detalle de la campaña, donde ve el panel "Sesiones", y pulsa "Nueva Sesión".
2. **Sistema:** muestra el diálogo "Crear nueva sesión".
3. **DM:** ingresa título y descripción, y pulsa "Crear sesión".
4. **Sistema:** crea la sesión en estado "planificada", sin fecha de inicio y con el número siguiente de la campaña, y ofrece trasladar las notas de la sesión anterior.
5. **DM:** elige qué notas trasladar ("Notas del DM", "Notas para Jugadores" o ambas) y pulsa "Trasladar".
6. **Sistema:** agrega las notas elegidas a la sesión nueva y muestra su detalle.
7. **DM:** pulsa "Planificar fechas", que abre el diálogo "Propuesta de Fechas", pulsa "Agregar fecha" e indica una o más fechas y horarios candidatos.
8. **Sistema:** registra las propuestas y las muestra a los jugadores.
9. **Jugador:** responde sí, no o tal vez para cada fecha propuesta.
10. **Sistema:** muestra a todos los miembros los votos individuales y los totales por fecha, e indica la fecha sugerida.
11. **DM:** selecciona una de las fechas propuestas y pulsa "Confirmar fecha".
12. **Sistema:** fija la fecha de inicio de la sesión y cierra la votación.
13. **DM:** abre el detalle de la sesión el día acordado y pulsa "Iniciar".
14. **Sistema:** marca la sesión como "en curso" y conserva la fecha de inicio.
15. **DM:** pulsa "Finalizar".
16. **Sistema:** marca la sesión como "completada".

## Caminos alternativos
- **Paso 3 — datos incompletos:** el sistema indica los campos faltantes y no crea la sesión.
- **Paso 1 — menú lateral y volver:** el menú lateral (Home, Campañas, Nueva Campaña, Personajes, Unirse a Campaña y Cerrar Sesión) y "Volver" navegan a otros casos de uso y no forman parte de este.
- **Paso 3 — cancelar:** el DM pulsa "Cancelar" y vuelve al detalle de la campaña sin crear nada.
- **Paso 4 — es la primera sesión:** no hay sesión anterior; el sistema no ofrece el traslado y muestra el detalle de la sesión.
- **Paso 5 — omitir el traslado:** el DM pulsa "Omitir"; el sistema muestra el detalle de la sesión sin copiar notas.
- **Paso 5 — traslado parcial:** el sistema copia solo los campos elegidos, agregándolos al final de las notas de la sesión nueva, sin vínculo posterior.
- **Paso 7 — cerrar el diálogo:** el DM pulsa la "X" y vuelve al detalle de la sesión; las propuestas se conservan.
- **Paso 7 — quitar propuesta:** el DM pulsa "Quitar" sobre una propuesta; el sistema la elimina junto con sus votos.
- **Paso 7 — sin fechas previstas:** el DM no propone fechas; la sesión queda planificada sin fecha hasta que confirme o reprograme una.
- **Paso 9 — cambio de voto:** el jugador cambia su respuesta mientras no haya fecha confirmada.
- **Paso 9 — votar con fecha confirmada:** el sistema rechaza el voto e informa que la votación está cerrada.
- **Paso 10 — empate persistente:** el sistema no sugiere una fecha y el DM decide libremente.
- **Paso 13 — día distinto al acordado:** el sistema registra como fecha de inicio el momento real en que se inició la sesión.
- **Después del paso 14 — pausar y reanudar:** el DM pulsa "Pausar"; el sistema marca la sesión como "pausada". En un encuentro posterior, el DM pulsa "Reanudar" y el sistema la marca nuevamente "en curso".
- **Reprogramar:** con la sesión planificada o pausada, el DM pulsa "Reprogramar", ingresa la nueva fecha y pulsa "Guardar" (o "Cancelar" para descartar); el sistema actualiza la fecha sin reabrir la votación ni cambiar el estado, de modo que una sesión pausada sigue pausada.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Criterios de aceptación
- **Dado** un DM de la campaña, **cuando** crea una sesión con título, **entonces** la sesión queda "planificada" y sin fecha de inicio.
- **Dado** una sesión con varias propuestas y votos, **cuando** se consultan los resultados, **entonces** se sugiere la fecha con más votos "sí" y, ante empate, la de menos votos "no".
- **Dado** una sesión con fecha confirmada, **cuando** un jugador intenta votar, **entonces** el sistema rechaza el voto.
- **Dado** una sesión planificada con fecha confirmada, **cuando** el DM la inicia el mismo día, **entonces** pasa a "en curso" y la fecha de inicio no cambia; si la inicia otro día, la fecha de inicio pasa a ser el momento real.
- **Dado** una sesión pausada, **cuando** el DM la reprograma, **entonces** conserva el estado "pausada" con la nueva fecha.
- **Dado** un usuario que no es DM de la campaña, **cuando** intenta crear una sesión, proponer o confirmar fechas, **entonces** el sistema rechaza la operación.

## Prototipo de la interfaz de usuario
Pantallas: P1 Detalle de campaña con el panel de sesiones; P2 Crear sesión (diálogo); P3 Trasladar notas (diálogo); P4 Planificar fechas (diálogo sobre el detalle de sesión); P5 Detalle de sesión; P6 Reprogramar sesión (diálogo). Cada elemento del prototipo se vincula con su frontera del diagrama de robustez y con su paso de la especificación.

El prototipo es una especificación de la interfaz y no el producto final: muestra qué datos y controles tiene cada pantalla, no su aspecto definitivo.

| N.º | Pantalla | Elemento | Frontera en el diagrama de robustez | Paso de la especificación |
|---|---|---|---|---|
| 1 | P1 Detalle de campaña | Menú lateral (Home, Campañas, Nueva Campaña, Personajes, Unirse a Campaña, Cerrar Sesión) y "Volver" | Detalle de Campaña | Alternativo, paso 1; abren otros casos de uso |
| 2 | P1 Detalle de campaña | Panel "Sesiones" con una tarjeta por sesión (número, estado, título, descripción, inicio y fin) | Panel de Sesiones | CU-004-003, pasos 1 y 2 |
| 3 | P1 Detalle de campaña | Tarjeta "Nueva Sesión" | Panel de Sesiones | Paso 1 |
| 1 | P2 Crear sesión | Campos "Título" y "Descripción" | Diálogo Crear Sesión | Paso 3 |
| 2 | P2 Crear sesión | Botón "Crear sesión" | Diálogo Crear Sesión | Paso 3 |
| 3 | P2 Crear sesión | Botón "Cancelar" | Diálogo Crear Sesión | Alternativo, paso 3 |
| 1 | P3 Trasladar notas | Casillas "Notas del DM" y "Notas para Jugadores" | Diálogo Trasladar Notas | Paso 5 |
| 2 | P3 Trasladar notas | Botón "Trasladar" | Diálogo Trasladar Notas | Paso 5 |
| 3 | P3 Trasladar notas | Botón "Omitir" | Diálogo Trasladar Notas | Alternativo, paso 5 |
| 1 | P4 Planificar fechas | Lista de propuestas (fecha y hora) con los votos de cada jugador y los totales; la propuesta se selecciona | Diálogo Planificar Fechas | Pasos 10 y 11 |
| 2 | P4 Planificar fechas | Botón "Agregar fecha" y selector de fecha y hora | Diálogo Planificar Fechas | Paso 7 |
| 3 | P4 Planificar fechas | Botón "Quitar" de cada propuesta | Diálogo Planificar Fechas | Alternativo, paso 7 |
| 4 | P4 Planificar fechas | Indicador "Fecha sugerida" | Diálogo Planificar Fechas | Paso 10 |
| 5 | P4 Planificar fechas | Botón "Confirmar fecha" | Diálogo Planificar Fechas | Paso 11 |
| 6 | P4 Planificar fechas | Botón "X" (cerrar) | Diálogo Planificar Fechas | Alternativo, paso 7 |
| 1 | P5 Detalle de sesión | "Volver a campaña" y menú lateral | Pantalla Detalle de Sesión | Alternativo, paso 1 |
| 2 | P5 Detalle de sesión | Título, estado, fecha de inicio, descripción y paneles "Notas del DM" y "Notas para Jugadores" | Pantalla Detalle de Sesión | CU-004-003, paso 3 |
| 3 | P5 Detalle de sesión | Botón "Planificar fechas" | Pantalla Detalle de Sesión | Paso 7 |
| 4 | P5 Detalle de sesión | Botón "Iniciar" | Pantalla Detalle de Sesión | Paso 13 |
| 5 | P5 Detalle de sesión | Botones "Pausar" y "Reanudar" | Pantalla Detalle de Sesión | Alternativo, después del paso 14 |
| 6 | P5 Detalle de sesión | Botón "Finalizar" | Pantalla Detalle de Sesión | Paso 15 |
| 7 | P5 Detalle de sesión | Botón "Reprogramar" | Pantalla Detalle de Sesión | Alternativo, Reprogramar |
| 1 | P6 Reprogramar sesión | Selector de nueva fecha y hora | Diálogo Reprogramar Sesión | Alternativo, Reprogramar |
| 2 | P6 Reprogramar sesión | Botones "Guardar" y "Cancelar" | Diálogo Reprogramar Sesión | Alternativo, Reprogramar |

## Casos de uso incluidos
CU-004-002, CU-004-003, CU-004-005, CU-004-006, CU-004-007

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-004-001.puml`
- Robustez: `../diagrams/robustness-cu-004-001.puml`
- Secuencia: `../diagrams/sequence-cu-004-001.puml`
- Clases: `../diagrams/class-cu-004-001.puml`
