# CU-004-007 — Confirmar Fecha

## Objetivo
Fijar la fecha de inicio de la sesión entre las propuestas, cerrando la votación.

## Identificación del caso de uso
CU-004-007

## Nombre del caso de uso
Confirmar Fecha

## Descripción del caso de uso
El DM elige una de las fechas propuestas, sea o no la sugerida. El sistema la guarda como fecha de inicio de la sesión y deja de admitir votos y cambios en las propuestas. Los jugadores ven la fecha actualizada al consultar la sesión.

## Precondición
- El usuario está autenticado y es DM de la campaña.
- La sesión tiene al menos una propuesta y no tiene fecha confirmada.

## Postcondición
- La fecha de inicio de la sesión es la elegida y la votación queda cerrada.

## Actores primarios
DM

## Actores secundarios
Jugador (ve la fecha confirmada).

## Eventos disparadores del caso de uso
El DM decide cuándo se juega la sesión.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-004-001 Gestionar Sesiones de Campaña | Para fijar la fecha |
| extend | CU-004-008 Reprogramar Sesión | La fecha confirmada debe cambiar |

Requisitos relacionados: RF-033, RD-005, RD-008.

## Escenario principal de éxito
1. **DM:** pulsa "Confirmar fecha" sobre una de las propuestas.
2. **Sistema:** guarda esa fecha como fecha de inicio de la sesión.
3. **Sistema:** cierra la votación y muestra la fecha confirmada.

## Caminos alternativos
- **Paso 1 — fecha distinta de la sugerida:** el sistema acepta la elegida; la sugerencia no condiciona al DM.
- **Sesión con fecha ya confirmada:** el sistema rechaza una nueva confirmación; para cambiarla, el DM usa "Reprogramar".
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Criterios de aceptación
- **Dado** una sesión con propuestas, **cuando** el DM confirma una fecha, **entonces** la fecha de inicio de la sesión es esa y los jugadores la ven.
- **Dado** una fecha confirmada, **cuando** un jugador intenta votar, **entonces** el sistema rechaza el voto.
- **Dado** una fecha sugerida distinta de la elegida, **cuando** el DM confirma la elegida, **entonces** el sistema la acepta.
- **Dado** un usuario que no es DM, **cuando** intenta confirmar una fecha, **entonces** el sistema rechaza la operación.
