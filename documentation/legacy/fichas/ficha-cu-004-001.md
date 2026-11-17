# CU-004-001 — Gestionar Sesiones de Campaña

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 0.1 | Regiardo, Manuel | Versión inicial | 2026-11-16 |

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
- La campaña tiene al menos un jugador para que la votación tenga sentido (no es obligatorio para crear la sesión).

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
1. **DM:** solicita crear una sesión e ingresa título, descripción y número de sesión.
2. **Sistema:** crea la sesión en estado "planificada" sin fecha de inicio y ofrece trasladar las notas de la sesión anterior.
3. **DM:** acepta o rechaza el traslado de notas.
4. **DM:** propone una o más fechas candidatas.
5. **Sistema:** registra las propuestas y las muestra a los jugadores.
6. **Jugador:** responde sí, no o tal vez para cada fecha.
7. **Sistema:** registra los votos y muestra a todos los miembros los votos individuales y los totales por fecha.
8. **DM:** consulta los resultados; el sistema indica la fecha sugerida (más "sí"; ante empate, menos "no").
9. **DM:** confirma una fecha.
10. **Sistema:** fija la fecha de inicio de la sesión y cierra la votación.
11. **DM:** inicia la sesión el día acordado.
12. **Sistema:** marca la sesión como "en curso" y conserva la fecha de inicio.
13. **DM:** finaliza la sesión.
14. **Sistema:** marca la sesión como "completada".

## Caminos alternativos
- **Paso 1 — sin fecha prevista:** el DM no propone fechas; la sesión queda planificada sin fecha hasta que confirme o reprograme una.
- **Paso 2 — es la primera sesión:** no hay sesión anterior; el sistema no ofrece traslado de notas.
- **Paso 3 — traslado de notas:** el DM elige qué trasladar (privadas, públicas o ambas); el sistema agrega ese texto al final de las notas de la nueva sesión, sin vínculo posterior.
- **Paso 4 — quitar propuesta:** el DM elimina una propuesta; el sistema elimina también sus votos.
- **Paso 6 — cambio de voto:** el jugador cambia su respuesta mientras no haya fecha confirmada.
- **Paso 6 — votar con fecha confirmada:** el sistema rechaza el voto e informa que la votación está cerrada.
- **Paso 8 — empate persistente:** el sistema no sugiere una fecha y el DM decide libremente.
- **Paso 11 — día distinto al acordado:** el sistema registra como fecha de inicio el momento real en que se inició la sesión.
- **Después del paso 11 — pausar:** el DM pausa la sesión; el sistema la marca como "pausada" y el DM la reanuda en un encuentro posterior.
- **Reprogramar:** con la sesión planificada o pausada, el DM fija una nueva fecha; el sistema la actualiza sin reabrir la votación ni cambiar el estado (una sesión pausada sigue pausada).
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Prototipo de la interfaz de usuario
Pantallas: Crear Sesión; Planificar Fechas (propuestas, votos por jugador, fecha sugerida, botón Confirmar); Detalle de Sesión (estado, fecha, notas, botones Iniciar / Pausar / Finalizar / Reprogramar).

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-004-001.puml`
- Robustez: `../diagrams/robustness-cu-004-001.puml`
- Secuencia: `../diagrams/sequence-cu-004-001.puml`
- Clases: `../diagrams/class-cu-004-001.puml`
