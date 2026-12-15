# CU-002-003 — Consultar Campañas y Detalle

## Objetivo
Permitir al usuario conocer las campañas en las que participa y el detalle de cada una, según su rol.

## Identificación del caso de uso
CU-002-003

## Nombre del caso de uso
Consultar Campañas y Detalle

## Descripción del caso de uso
El usuario abre la lista de sus campañas, con su rol en cada una, y selecciona una para ver su detalle. El DM ve el detalle completo; el jugador, una vista reducida sin datos exclusivos del DM.

## Precondición
- El usuario está autenticado.

## Postcondición
- El usuario ve sus campañas o el detalle de la elegida, filtrado según su rol.

## Actores primarios
DM, Jugador

## Actores secundarios
Ninguno.

## Eventos disparadores del caso de uso
El usuario quiere revisar sus campañas.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-002-001 Administrar Campañas | Siempre que se revisa una campaña |
| extend | CU-002-004 Editar Campaña | El DM actúa desde el detalle |
| extend | CU-002-006 Gestionar Código de Invitación | El DM actúa desde el detalle |

Requisitos relacionados: RF-012, RF-013, RNF-004.

## Escenario principal de éxito
1. **Usuario:** abre la lista de campañas.
2. **Sistema:** muestra las campañas en dos secciones, "Campañas como DM" y "Campañas como Jugador", con el nombre, la descripción y la cantidad de jugadores y sesiones de cada una.
3. **Usuario:** selecciona una campaña.
4. **Sistema:** muestra el detalle de la campaña según su rol: datos, sistema de reglas, jugadores, código de invitación (solo el DM), personajes y sesiones.

## Caminos alternativos
- **Paso 2 — el usuario no participa en ninguna campaña como jugador:** el sistema muestra "No tenés campañas como Jugador" en esa sección.
- **Paso 2 — el usuario no tiene ninguna campaña:** el sistema informa que todavía no tiene campañas y ofrece crear una con "Nueva Campaña".
- **Paso 4 — consulta de un jugador:** el sistema muestra una vista reducida, sin datos exclusivos del DM.
- **Usuario que no pertenece a la campaña:** el sistema rechaza la consulta.

## Criterios de aceptación
- **Dado** un usuario que es DM de una campaña y jugador de otra, **cuando** abre la lista, **entonces** ve ambas con su rol.
- **Dado** el detalle de una campaña, **cuando** lo consulta un jugador, **entonces** no recibe datos exclusivos del DM.
- **Dado** el detalle de una campaña, **cuando** lo consulta el DM, **entonces** ve los datos, los jugadores y el código de invitación.
- **Dado** un usuario que no pertenece a la campaña, **cuando** intenta consultarla, **entonces** el sistema rechaza la consulta.
