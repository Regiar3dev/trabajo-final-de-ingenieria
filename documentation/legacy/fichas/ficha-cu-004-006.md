# CU-004-006 — Consultar Propuestas y Resultados

## Objetivo
Permitir al grupo ver quién puede en cada fecha propuesta y cuál es la fecha sugerida.

## Identificación del caso de uso
CU-004-006

## Nombre del caso de uso
Consultar Propuestas y Resultados

## Descripción del caso de uso
El usuario consulta las propuestas de fecha de una sesión. El sistema muestra, para cada fecha, el voto individual de cada jugador y los totales, e indica la fecha sugerida: la que tiene más votos "sí" y, ante empate, la de menos votos "no". La sugerencia es orientativa; la decisión es del DM.

## Precondición
- El usuario está autenticado y es miembro de la campaña.
- La sesión tiene al menos una propuesta de fecha.

## Postcondición
- El usuario ve las propuestas, los votos y la fecha sugerida, si existe.

## Actores primarios
DM, Jugador

## Actores secundarios
Ninguno.

## Eventos disparadores del caso de uso
El usuario quiere conocer el estado de la votación.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-004-001 Gestionar Sesiones de Campaña | Antes de confirmar la fecha |

Requisitos relacionados: RF-032, RD-006, RD-007.

## Escenario principal de éxito
1. **Usuario:** abre la planificación de fechas de la sesión.
2. **Sistema:** muestra cada propuesta con el voto de cada jugador (sí, no o tal vez) y los totales por respuesta.
3. **Sistema:** indica la fecha sugerida.

## Caminos alternativos
- **Paso 3 — empate persistente:** si tras el desempate por menos votos "no" sigue habiendo empate, el sistema no sugiere ninguna fecha y el DM decide libremente.
- **Sin votos todavía:** el sistema muestra las propuestas sin votos y no sugiere ninguna fecha.
- **Usuario que no pertenece a la campaña:** el sistema rechaza la consulta.

## Criterios de aceptación
- **Dado** tres propuestas con distinta cantidad de votos "sí", **cuando** se consultan los resultados, **entonces** se sugiere la de más votos "sí".
- **Dado** dos propuestas con igual cantidad de votos "sí", **cuando** se consultan los resultados, **entonces** se sugiere la que tiene menos votos "no".
- **Dado** dos propuestas empatadas en votos "sí" y "no", **cuando** se consultan los resultados, **entonces** no se sugiere ninguna.
- **Dado** cualquier miembro de la campaña, **cuando** consulta los resultados, **entonces** ve el voto individual de cada jugador.
