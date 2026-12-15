# CU-004-003 — Consultar Sesiones y Detalle

## Objetivo
Permitir a los miembros de la campaña conocer sus sesiones, su estado y su fecha, con la información que corresponde a su rol.

## Identificación del caso de uso
CU-004-003

## Nombre del caso de uso
Consultar Sesiones y Detalle

## Descripción del caso de uso
El usuario abre la lista de sesiones de la campaña y selecciona una para ver su detalle: estado, fecha de inicio y notas. El DM ve las notas privadas y las públicas; el jugador solo ve las públicas.

## Precondición
- El usuario está autenticado y es miembro de la campaña (DM o Jugador).

## Postcondición
- El usuario ve la lista de sesiones o el detalle de la sesión elegida, filtrado según su rol.

## Actores primarios
DM, Jugador

## Actores secundarios
Ninguno.

## Eventos disparadores del caso de uso
El usuario quiere revisar el estado o la fecha de las sesiones de su campaña.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-004-001 Gestionar Sesiones de Campaña | Siempre que se revisa el estado |
| extend | CU-004-004 Gestionar Ciclo de Vida de la Sesión | El DM actúa desde el detalle |
| extend | CU-004-008 Reprogramar Sesión | El DM actúa desde el detalle |

Requisitos relacionados: RF-028, RF-029, RNF-004, RD-009.

## Escenario principal de éxito
1. **Usuario:** abre la campaña.
2. **Sistema:** muestra la lista de sesiones con número, estado, título, descripción y fechas.
3. **Usuario:** selecciona una sesión.
4. **Sistema:** muestra el detalle de la sesión: estado, fecha de inicio y notas.

## Caminos alternativos
- **Paso 2 — la campaña no tiene sesiones:** el sistema informa que todavía no hay sesiones; el DM puede pulsar "Nueva sesión".
- **Paso 4 — consulta de un jugador:** el sistema muestra solo las notas públicas.
- **Usuario que no pertenece a la campaña:** el sistema rechaza la consulta.

## Criterios de aceptación
- **Dado** una campaña con sesiones, **cuando** un miembro abre la campaña, **entonces** ve cada sesión con número, estado, título, descripción y fechas.
- **Dado** una sesión con notas privadas y públicas, **cuando** un jugador abre el detalle, **entonces** recibe solo las notas públicas.
- **Dado** una sesión con notas privadas y públicas, **cuando** el DM abre el detalle, **entonces** ve ambas.
- **Dado** un usuario que no es miembro de la campaña, **cuando** intenta consultar sus sesiones, **entonces** el sistema rechaza la consulta.
