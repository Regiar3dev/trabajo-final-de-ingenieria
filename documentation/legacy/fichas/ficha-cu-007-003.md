# CU-007-003 — Construir Prompt (Blackboard)

## Objetivo
Armar un prompt completo a partir de información de distintas fuentes antes de consultar al modelo de IA.

## Identificación del caso de uso
CU-007-003

## Nombre del caso de uso
Construir Prompt (Blackboard)

## Descripción del caso de uso
El servicio de diálogo recibe los parámetros del NPC y el contexto de la campaña. Varias fuentes de conocimiento (tono de la campaña, datos del NPC, escena de la sesión y reglas activas) aportan su información a una pizarra compartida. Un controlador decide cuándo la información reunida alcanza y ensambla el prompt final.

## Precondición
- El servicio recibió una solicitud con los parámetros del NPC y el contexto de la campaña.

## Postcondición
- Existe un prompt completo listo para enviarse al modelo de IA.

## Actores primarios
Servicio de Generación de Diálogo

## Actores secundarios
Ninguno.

## Eventos disparadores del caso de uso
El servicio recibe una solicitud de generación.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-007-001 Generar Diálogo de NPC | Lo realiza el servicio externo |

Requisitos relacionados: RS-002, RS-008.

## Escenario principal de éxito
1. **Servicio:** recibe los parámetros del NPC y el contexto de la campaña.
2. **Servicio:** cada fuente de conocimiento aporta su información a la pizarra compartida.
3. **Servicio:** el controlador verifica que la información reunida alcance y ensambla el prompt.
4. **Servicio:** entrega el prompt para la siguiente etapa.

## Caminos alternativos
- **Paso 2 — una fuente no aporta información:** el controlador ensambla el prompt con la información de las fuentes restantes.
- **Paso 3 — información insuficiente:** el controlador solicita más aportes a las fuentes antes de ensamblar el prompt.

## Criterios de aceptación
- **Dado** los parámetros de un NPC y el contexto de la campaña, **cuando** el servicio construye el prompt, **entonces** el prompt incluye los datos del NPC, el tono de la campaña y la escena de la sesión.
- **Dado** que una fuente no aporta información, **cuando** el servicio construye el prompt, **entonces** igualmente entrega un prompt con las demás fuentes.
