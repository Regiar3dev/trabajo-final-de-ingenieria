# CU-007-002 — Definir Parámetros del NPC

## Objetivo
Reunir los datos mínimos que el servicio necesita para generar el diálogo de un NPC.

## Identificación del caso de uso
CU-007-002

## Nombre del caso de uso
Definir Parámetros del NPC

## Descripción del caso de uso
El DM elige la raza y la clase del NPC que habla, indica algunos rasgos de su estado y escribe una idea aproximada de lo que debe decir. El sistema valida que los datos estén completos y que la sesión esté en curso antes de solicitar la generación.

## Precondición
- El usuario está autenticado y es DM de la campaña.
- La sesión está en curso.

## Postcondición
- Los parámetros del NPC quedan validados y listos para solicitar la generación.

## Actores primarios
DM

## Actores secundarios
Ninguno.

## Eventos disparadores del caso de uso
El DM necesita diálogo para un NPC no planificado.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-007-001 Generar Diálogo de NPC | Siempre, antes de generar |

Requisitos relacionados: RF-048, RD-015.

## Escenario principal de éxito
1. **DM:** abre el formulario de parámetros del NPC.
2. **Sistema:** muestra las opciones de raza y clase, los rasgos de estado y el campo para la idea del diálogo.
3. **DM:** elige raza y clase, indica los rasgos de estado, escribe la idea y pulsa "Generar diálogo".
4. **Sistema:** valida los datos y habilita la generación.

## Caminos alternativos
- **Paso 4 — datos incompletos:** el sistema indica los campos faltantes y no continúa.
- **Paso 4 — sesión no en curso:** el sistema informa que la sesión debe estar en curso y no continúa.
- **Paso 3 — cancelar:** el DM pulsa "Cancelar"; el sistema cierra el formulario.

## Criterios de aceptación
- **Dado** un formulario con raza, clase e idea completos, **cuando** el DM pulsa "Generar diálogo", **entonces** el sistema acepta los parámetros.
- **Dado** un formulario sin la idea del diálogo, **cuando** el DM pulsa "Generar diálogo", **entonces** el sistema indica el campo faltante.
- **Dado** una sesión que no está en curso, **cuando** el DM intenta generar, **entonces** el sistema lo rechaza e informa el motivo.
