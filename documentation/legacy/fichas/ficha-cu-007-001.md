# CU-007-001 — Generar Diálogo de NPC

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 0.1 | Regiardo, Manuel | Versión inicial | 2026-11-16 |

## Objetivo
Permitir al DM obtener, durante una sesión en curso, un diálogo para un NPC no planificado a partir de pocos datos, sin frenar la partida y sin que una falla del servicio de IA afecte al resto de la aplicación.

## Identificación del caso de uso
CU-007-001

## Nombre del caso de uso
Generar Diálogo de NPC

## Descripción del caso de uso
Durante una sesión en curso, el DM indica la raza y la clase del NPC que habla, algunos rasgos de su estado y una idea aproximada de lo que debe decir. El sistema envía esos datos, junto con el contexto de la campaña, a un servicio de generación de diálogo, que arma el contexto completo (mundo, emociones, rasgos de habla) y devuelve el texto. El DM lo lee y decide: regenerarlo, descartarlo o guardarlo como entrada general de la bitácora de la sesión. El diálogo no se guarda automáticamente. Si el servicio no responde, el sistema lo informa y el DM sigue usando la aplicación.

## Precondición
- El usuario está autenticado y es DM de la campaña.
- La sesión está en curso (`ongoing`).

## Postcondición
- El DM tiene el diálogo generado en pantalla, o un aviso de que el servicio no está disponible.
- Si el DM lo guardó, existe una entrada general nueva en la bitácora de la sesión; en caso contrario, no se persiste nada.

## Actores primarios
DM

## Actores secundarios
Servicio de Generación de Diálogo (IA), servicio externo propio.

## Eventos disparadores del caso de uso
El DM necesita diálogo para un NPC no planificado durante la sesión.

## Extensiones y condiciones
| Relación               | Caso de uso                                       | Condición                          |
| ---------------------- | ------------------------------------------------- | ---------------------------------- |
| extend (de CU-004-001) | Gestionar Sesiones de Campaña                     | Requiere sesión en curso           |
| include                | CU-007-002 Definir Parámetros del NPC             | Siempre, antes de generar          |
| include                | CU-007-003 Construir Prompt (Blackboard)          | Lo realiza el servicio externo     |
| include                | CU-007-004 Solicitar Generación al Servicio de IA | Siempre                            |
| extend                 | CU-007-005 Guardar Diálogo en Bitácora General    | Solo si el DM lo decide            |
| extend                 | CU-007-006 Regenerar Diálogo                      | Si el resultado no conforma al DM  |
| extend                 | CU-007-007 Consultar Historial de Diálogos        | Lista los diálogos guardados       |
| extend (de CU-007-004) | CU-007-008 Manejar Falla del Servicio de IA       | Si el servicio no responde o falla |

Requisitos relacionados: RF-048 a RF-052, RD-015, RS-002, RS-008, RNF-006, RNF-001, RNF-002 (ver HU-12 a HU-14).

## Escenario principal de éxito
1. **DM:** solicita generar un diálogo de NPC.
2. **Sistema:** muestra el formulario de parámetros.
3. **DM:** ingresa la raza y la clase del NPC, los rasgos de estado y una idea aproximada del diálogo.
4. **Sistema:** valida los datos y que la sesión esté en curso, y muestra que la generación está en proceso.
5. **Sistema:** muestra el diálogo generado.
6. **DM:** lee el diálogo y elige guardarlo en la bitácora.
7. **Sistema:** guarda el diálogo como entrada general de la bitácora de la sesión y lo confirma.

## Caminos alternativos
- **Paso 4 — datos incompletos:** el sistema indica los campos faltantes y no solicita la generación.
- **Paso 4 — sesión no en curso:** el sistema informa que la sesión debe estar en curso y no genera el diálogo.
- **Paso 5 — el servicio de IA no responde o falla:** el sistema informa que la generación no está disponible; el DM puede reintentar y el resto de la aplicación sigue funcionando.
- **Paso 6 — regenerar:** el DM pide otro diálogo; el sistema genera uno nuevo con los mismos parámetros y descarta el anterior.
- **Paso 6 — descartar:** el DM no guarda el diálogo; el sistema no persiste nada.
- **Paso 6 — cambiar parámetros:** el DM vuelve al formulario, modifica los datos y solicita una nueva generación.
- **Después del paso 7 — historial:** el DM abre el historial y el sistema lista los diálogos guardados en la bitácora general de la sesión.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Prototipo de la interfaz de usuario
Pantallas: Formulario de parámetros (raza, clase, rasgos de estado, idea); Resultado (texto generado y botones Guardar, Regenerar, Descartar); Historial de diálogos; mensaje de servicio no disponible.

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-007-001.puml`
- Robustez: `../diagrams/robustness-cu-007-001.puml`
- Secuencia: `../diagrams/sequence-cu-007-001.puml`
- Clases: `../diagrams/class-cu-007-001.puml`
