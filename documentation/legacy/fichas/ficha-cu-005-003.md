# CU-005-003 — Registrar Entrada de Acción en Bitácora

## Objetivo
Dejar en la bitácora un registro automático de cada evento, para conservar el orden de lo ocurrido.

## Identificación del caso de uso
CU-005-003

## Nombre del caso de uso
Registrar Entrada de Acción en Bitácora

## Descripción del caso de uso
Cada vez que se registra un evento, el sistema agrega a la bitácora de la sesión una entrada de tipo "acción" que describe el evento y queda vinculada a él, sin que el DM tenga que hacer nada más.

## Precondición
- El evento fue registrado.

## Postcondición
- La bitácora de la sesión tiene una entrada de acción vinculada al evento.

## Actores primarios
Sistema

## Actores secundarios
Ninguno.

## Eventos disparadores del caso de uso
El sistema registra un evento de sesión.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-005-001 Gestionar Eventos de Sesión | Siempre, al registrar el evento |
| extend | CU-005-011 Gestionar Bitácora de Sesión | El DM agrega entradas de combate o generales |

Esta función no tiene interfaz propia; sus resultados se ven en el historial de la sesión.
Requisitos relacionados: RF-039, RD-012.

## Escenario principal de éxito
1. **Sistema:** registra el evento.
2. **Sistema:** crea una entrada de acción que describe el evento y lo referencia.
3. **Sistema:** la agrega a la bitácora de la sesión en orden cronológico.

## Caminos alternativos
- **Evento sobre varios personajes:** la entrada de acción menciona a todos los personajes afectados.
- **Evento rechazado:** si el evento no se registra, no se crea ninguna entrada.

## Criterios de aceptación
- **Dado** un evento registrado, **cuando** se consulta la bitácora, **entonces** existe una entrada de acción vinculada a ese evento.
- **Dado** un evento rechazado por una regla, **cuando** se consulta la bitácora, **entonces** no hay entrada de acción para él.
- **Dado** dos eventos registrados en orden, **cuando** se consulta la bitácora, **entonces** sus entradas figuran en el mismo orden.
