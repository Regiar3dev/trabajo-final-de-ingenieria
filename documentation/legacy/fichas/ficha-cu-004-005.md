# CU-004-005 — Proponer Fechas

## Objetivo
Permitir al DM presentar al grupo las fechas candidatas para una sesión.

## Identificación del caso de uso
CU-004-005

## Nombre del caso de uso
Proponer Fechas

## Descripción del caso de uso
El DM indica una o más fechas y horarios candidatos para una sesión planificada. El sistema los registra como propuestas y los muestra a los jugadores para que voten. Mientras no se confirme una fecha, el DM puede agregar nuevas propuestas o quitar las existentes.

## Precondición
- El usuario está autenticado y es DM de la campaña.
- La sesión está planificada y no tiene fecha confirmada.

## Postcondición
- La sesión tiene registradas las propuestas indicadas, visibles para los jugadores.

## Actores primarios
DM

## Actores secundarios
Jugador (ve las propuestas).

## Eventos disparadores del caso de uso
El DM necesita acordar con el grupo cuándo se juega la sesión.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-004-001 Gestionar Sesiones de Campaña | Al planificar la fecha |
| extend | CU-004-009 Votar Fechas | Lo realiza el Jugador sobre cada propuesta |

Requisitos relacionados: RF-030, RD-005, RD-006.

## Escenario principal de éxito
1. **DM:** abre la planificación de fechas de la sesión y pulsa "Agregar fecha".
2. **Sistema:** muestra el selector de fecha y hora.
3. **DM:** elige una o más fechas y horarios candidatos.
4. **Sistema:** registra las propuestas y las muestra a los jugadores.

## Caminos alternativos
- **Paso 3 — quitar propuesta:** el DM pulsa "Quitar" sobre una propuesta; el sistema la elimina junto con sus votos.
- **Paso 3 — fecha ya confirmada:** el sistema no permite agregar ni quitar propuestas.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Criterios de aceptación
- **Dado** una sesión planificada sin fecha confirmada, **cuando** el DM agrega dos fechas, **entonces** los jugadores ven ambas propuestas.
- **Dado** una propuesta con votos, **cuando** el DM la quita, **entonces** desaparece junto con sus votos.
- **Dado** una sesión con fecha confirmada, **cuando** el DM intenta agregar una propuesta, **entonces** el sistema la rechaza.
- **Dado** un usuario que no es DM, **cuando** intenta proponer fechas, **entonces** el sistema rechaza la operación.
