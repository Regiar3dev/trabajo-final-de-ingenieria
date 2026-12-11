# CU-004-002 — Crear Sesión

## Objetivo
Registrar una nueva sesión dentro de la campaña, en estado planificada, y dejarla lista para acordar su fecha.

## Identificación del caso de uso
CU-004-002

## Nombre del caso de uso
Crear Sesión

## Descripción del caso de uso
El DM completa el título, la descripción y el número de la sesión. El sistema la crea en estado "planificada", sin fecha de inicio, y la agrega a la lista de sesiones de la campaña. Si existe una sesión inmediatamente anterior, ofrece trasladar sus notas a la nueva.

## Precondición
- El usuario está autenticado y es DM de la campaña.

## Postcondición
- La sesión existe en estado "planificada" y sin fecha de inicio.
- Si el DM aceptó el traslado, las notas elegidas se agregaron a la sesión nueva.

## Actores primarios
DM

## Actores secundarios
Ninguno.

## Eventos disparadores del caso de uso
El DM decide sumar una sesión a su campaña.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-004-001 Gestionar Sesiones de Campaña | Siempre al planificar una sesión nueva |
| extend | CU-008-003 Transferir Notas a Otra Sesión | Existe una sesión anterior y el DM acepta el traslado |

Requisitos relacionados: RF-022, RF-027, RD-004, RD-009, RD-010.

## Escenario principal de éxito
1. **DM:** pulsa "Nueva sesión" en la lista de sesiones.
2. **Sistema:** muestra el formulario de creación.
3. **DM:** ingresa título, descripción y número de sesión, y pulsa "Crear sesión".
4. **Sistema:** crea la sesión en estado "planificada", sin fecha de inicio, y la muestra en la lista.

## Caminos alternativos
- **Paso 3 — datos incompletos:** el sistema indica los campos faltantes y no crea la sesión.
- **Paso 3 — cancelar:** el DM pulsa "Cancelar"; el sistema vuelve a la lista sin crear nada.
- **Paso 4 — existe una sesión anterior:** el sistema ofrece trasladar sus notas; si el DM acepta, se ejecuta CU-008-003, y si pulsa "Omitir", la sesión queda sin notas copiadas.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Criterios de aceptación
- **Dado** un DM de la campaña, **cuando** completa título y número y pulsa "Crear sesión", **entonces** la sesión aparece en la lista como "planificada" y sin fecha de inicio.
- **Dado** que falta el título, **cuando** el DM pulsa "Crear sesión", **entonces** el sistema no crea la sesión e indica el campo faltante.
- **Dado** una sesión anterior con notas, **cuando** el DM elige trasladar las notas públicas, **entonces** la sesión nueva recibe solo ese texto al final de sus notas públicas.
- **Dado** un usuario que no es DM, **cuando** intenta crear una sesión, **entonces** el sistema rechaza la operación.
