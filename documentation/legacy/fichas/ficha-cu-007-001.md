# CU-007-001 — Generar Diálogo de NPC

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 1.0 | Regiardo, Manuel | Versión inicial | 2026-11-17 |
| 1.1 | Regiardo, Manuel | Casos de uso incluidos, trazabilidad del prototipo y criterios de aceptación | 2026-12-11 |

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
- La sesión está en curso.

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
| Relación | Caso de uso | Condición |
|---|---|---|
| extend (de CU-004-001) | Gestionar Sesiones de Campaña | Requiere sesión en curso |
| include | CU-007-002 Definir Parámetros del NPC | Siempre, antes de generar |
| include | CU-007-003 Construir Prompt (Blackboard) | Lo realiza el servicio externo |
| include | CU-007-004 Solicitar Generación al Servicio de IA | Siempre |
| extend | CU-007-005 Guardar Diálogo en Bitácora General | Solo si el DM lo decide |
| extend | CU-007-006 Regenerar Diálogo | Si el resultado no conforma al DM |
| extend | CU-007-007 Consultar Historial de Diálogos | Lista los diálogos guardados |
| extend (de CU-007-004) | CU-007-008 Manejar Falla del Servicio de IA | Si el servicio no responde o falla |

Requisitos relacionados: RF-048 a RF-052, RD-015, RS-002, RS-008, RNF-006, RNF-001, RNF-002 (ver HU-12 a HU-14).

## Escenario principal de éxito
1. **DM:** pulsa "Generar diálogo de NPC" desde la sesión en curso.
2. **Sistema:** muestra el formulario de parámetros del NPC.
3. **DM:** elige la raza y la clase del NPC, los rasgos de estado, escribe una idea aproximada del diálogo y pulsa "Generar diálogo".
4. **Sistema:** valida los datos y que la sesión esté en curso, y muestra que la generación está en proceso.
5. **Sistema:** muestra el diálogo generado.
6. **DM:** pulsa "Guardar en bitácora".
7. **Sistema:** guarda el diálogo como entrada general de la bitácora de la sesión y lo confirma.

## Caminos alternativos
- **Paso 3 — cancelar:** el DM pulsa "Cancelar"; el sistema cierra el formulario sin generar nada.
- **Paso 4 — datos incompletos:** el sistema indica los campos faltantes y no solicita la generación.
- **Paso 4 — sesión no en curso:** el sistema informa que la sesión debe estar en curso y no genera el diálogo.
- **Paso 5 — el servicio de IA no responde o falla:** el sistema muestra "Servicio no disponible"; el DM puede pulsar "Reintentar" y el resto de la aplicación sigue funcionando.
- **Paso 6 — regenerar:** el DM pulsa "Regenerar"; el sistema genera un diálogo nuevo con los mismos parámetros y descarta el anterior.
- **Paso 6 — cambiar parámetros:** el DM pulsa "Cambiar parámetros", vuelve al formulario, modifica los datos y solicita una nueva generación.
- **Paso 6 — descartar:** el DM pulsa "Descartar"; el sistema no persiste nada.
- **Después del paso 7 — historial:** el DM abre el historial de diálogos y el sistema lista los diálogos guardados en la bitácora general de la sesión.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Criterios de aceptación
- **Dado** una sesión en curso, **cuando** el DM completa raza, clase e idea y pulsa "Generar diálogo", **entonces** ve un texto de diálogo generado.
- **Dado** una sesión que no está en curso, **cuando** el DM solicita un diálogo, **entonces** el sistema lo rechaza e informa el motivo.
- **Dado** que el servicio de IA no responde, **cuando** el DM solicita un diálogo, **entonces** ve el aviso "Servicio no disponible" y puede seguir usando la aplicación.
- **Dado** un diálogo generado, **cuando** el DM pulsa "Descartar", **entonces** no queda ninguna entrada en la bitácora.
- **Dado** un diálogo generado, **cuando** el DM pulsa "Guardar en bitácora", **entonces** existe una entrada general nueva con ese texto.
- **Dado** un usuario que no es DM, **cuando** intenta generar un diálogo, **entonces** el sistema rechaza la operación.

## Prototipo de la interfaz de usuario
Pantallas: P1 Generar diálogo (formulario); P2 Diálogo generado (con los estados "generando" y "servicio no disponible"); P3 Historial de diálogos. Cada elemento del prototipo se vincula con su frontera del diagrama de robustez y con su paso de la especificación.

El prototipo es una especificación de la interfaz y no el producto final: muestra qué datos y controles tiene cada pantalla, no su aspecto definitivo.

| N.º | Pantalla | Elemento | Frontera en el diagrama de robustez | Paso de la especificación |
|---|---|---|---|---|
| 1 | P1 Generar diálogo | Botón "Generar diálogo de NPC" (en la sesión) | Formulario Parámetros del NPC | Paso 1 |
| 2 | P1 Generar diálogo | Selectores de raza y clase | Formulario Parámetros del NPC | Paso 3 |
| 3 | P1 Generar diálogo | Rasgos de estado | Formulario Parámetros del NPC | Paso 3 |
| 4 | P1 Generar diálogo | Campo "Idea del diálogo" | Formulario Parámetros del NPC | Paso 3 |
| 5 | P1 Generar diálogo | Botón "Generar diálogo" | Formulario Parámetros del NPC | Paso 3 |
| 6 | P1 Generar diálogo | Botón "Cancelar" | Formulario Parámetros del NPC | Alternativo, paso 3 |
| 1 | P2 Diálogo generado | Indicador "Generando…" | Pantalla Diálogo Generado | Paso 4 |
| 2 | P2 Diálogo generado | Texto del diálogo | Pantalla Diálogo Generado | Paso 5 |
| 3 | P2 Diálogo generado | Botón "Guardar en bitácora" | Pantalla Diálogo Generado | Paso 6 |
| 4 | P2 Diálogo generado | Botón "Regenerar" | Pantalla Diálogo Generado | Alternativo, paso 6 |
| 5 | P2 Diálogo generado | Botón "Cambiar parámetros" | Pantalla Diálogo Generado | Alternativo, paso 6 |
| 6 | P2 Diálogo generado | Botón "Descartar" | Pantalla Diálogo Generado | Alternativo, paso 6 |
| 7 | P2 Diálogo generado | Aviso "Servicio no disponible" y botón "Reintentar" | Mensaje de Error del Servicio | Alternativo, paso 5 |
| 1 | P3 Historial de diálogos | Lista de diálogos guardados | Pantalla Historial de Diálogos | Alternativo, después del paso 7 |

## Casos de uso incluidos
CU-007-002, CU-007-003, CU-007-004

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-007-001.puml`
- Robustez: `../diagrams/robustness-cu-007-001.puml`
- Secuencia: `../diagrams/sequence-cu-007-001.puml`
- Clases: `../diagrams/class-cu-007-001.puml`
