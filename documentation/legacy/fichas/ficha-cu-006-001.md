# CU-006-001 — Personalizar RuleSet de Campaña

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 1.0 | Regiardo, Manuel | Versión inicial | 2026-11-17 |
| 1.1 | Regiardo, Manuel | Casos de uso incluidos, trazabilidad del prototipo y criterios de aceptación | 2026-12-11 |

## Objetivo
Permitir al DM adaptar las reglas de su campaña (por ejemplo, prohibir la magia o cambiar los valores de un arma) sin alterar el catálogo base ni las demás campañas.

## Identificación del caso de uso
CU-006-001

## Nombre del caso de uso
Personalizar RuleSet de Campaña

## Descripción del caso de uso
Cada campaña usa un sistema de reglas base (por ejemplo, D&D 5e), elegido al crearla. Sobre esa base, el DM puede consultar las reglas que rigen en su campaña, modificar las estadísticas de un ítem o hechizo, banear un arma, un hechizo o una categoría entera (por ejemplo, la magia) y quitar una personalización cuando ya no la quiera. Las personalizaciones rigen solo en esa campaña y se aplican al crear personajes y repartir botín. El sistema está preparado para incorporar otros sistemas de reglas sin modificar los existentes.

## Precondición
- El usuario está autenticado y es DM de la campaña.
- La campaña tiene un sistema de reglas base asignado.

## Postcondición
- El RuleSet de la campaña refleja los overrides vigentes: las reglas base con las personalizaciones aplicadas.
- El catálogo base y las demás campañas no se modificaron.

## Actores primarios
DM

## Actores secundarios
API DnD5e (sistema de reglas externo que provee el catálogo base).

## Eventos disparadores del caso de uso
El DM quiere ver o cambiar las reglas que rigen en su campaña.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| include | CU-006-002 Asignar Sistema de Reglas Base | Al crear la campaña (incluido también por CU-002-002) |
| include | CU-006-003 Consultar RuleSet Efectivo | Siempre que se revisan las reglas |
| extend | CU-006-004 Modificar Estadística de Ítem / Hechizo | El DM define nuevos valores para un ítem |
| extend | CU-006-005 Banear Arma / Hechizo / Categoría | El DM marca algo como no disponible |
| extend | CU-006-006 Quitar Override | El DM revierte una personalización |

Reglas: existe un único override por objetivo en cada campaña; el ítem a personalizar debe existir en el catálogo base.
Requisitos relacionados: RF-016, RF-043 a RF-047, RD-013, RD-014, RNF-010, RS-001, RS-007, RNF-001, RNF-002 (ver HU-02, HU-03).

## Escenario principal de éxito
1. **DM:** abre el RuleSet de su campaña.
2. **Sistema:** muestra las reglas vigentes: el catálogo base con los overrides ya aplicados.
3. **DM:** busca un ítem en el catálogo y pulsa "Modificar".
4. **Sistema:** muestra el formulario con las estadísticas actuales del ítem.
5. **DM:** ingresa los nuevos valores y pulsa "Guardar".
6. **Sistema:** confirma que el ítem existe y registra la modificación.
7. **DM:** pulsa "Banear" sobre un arma, un hechizo o una categoría.
8. **Sistema:** pide confirmar el baneo.
9. **DM:** pulsa "Banear" en la confirmación.
10. **Sistema:** registra el baneo.
11. **DM:** consulta nuevamente el RuleSet.
12. **Sistema:** muestra las reglas con las modificaciones y los baneos vigentes.

## Caminos alternativos
- **Paso 3 — catálogo no disponible:** el sistema informa el problema y muestra solo los overrides de la campaña; no se pueden validar ítems nuevos hasta que el catálogo responda.
- **Paso 5 — cancelar:** el DM pulsa "Cancelar" y el sistema descarta los cambios.
- **Paso 6 — ítem inexistente:** el sistema informa que el ítem no existe en el catálogo y no registra la modificación.
- **Paso 6 — ya existe un override para ese ítem:** el sistema reemplaza el anterior por el nuevo.
- **Paso 7 — banear una categoría:** el DM elige una categoría (por ejemplo, magia); el sistema la marca como no disponible para toda la campaña.
- **Paso 9 — cancelar:** el DM pulsa "Cancelar" y el sistema no registra el baneo.
- **Quitar un override:** el DM pulsa "Quitar override" sobre una regla personalizada; el sistema la elimina y vuelve a regir la regla base.
- **Efecto sobre personajes y botín:** un ítem baneado se rechaza al crear o editar personajes y al repartir botín.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Criterios de aceptación
- **Dado** un ítem del catálogo, **cuando** el DM modifica una estadística y guarda, **entonces** las consultas de esa campaña devuelven el valor modificado y las de otras campañas no.
- **Dado** un ítem que no existe en el catálogo, **cuando** el DM intenta modificarlo, **entonces** el sistema rechaza el cambio.
- **Dado** una categoría baneada, **cuando** se consulta un ítem de esa categoría, **entonces** figura como no disponible en la campaña.
- **Dado** un ítem baneado, **cuando** se lo incluye en un personaje o en un botín, **entonces** el sistema lo rechaza.
- **Dado** un override, **cuando** el DM pulsa "Quitar override", **entonces** vuelve a regir la regla base.
- **Dado** un usuario que no es DM, **cuando** intenta crear un override, **entonces** el sistema rechaza la operación.

## Prototipo de la interfaz de usuario
Pantallas: P1 RuleSet de la campaña; P2 Modificar estadísticas (diálogo); P3 Confirmar baneo (diálogo). Cada elemento del prototipo se vincula con su frontera del diagrama de robustez y con su paso de la especificación.

El prototipo es una especificación de la interfaz y no el producto final: muestra qué datos y controles tiene cada pantalla, no su aspecto definitivo.

| N.º | Pantalla | Elemento | Frontera en el diagrama de robustez | Paso de la especificación |
|---|---|---|---|---|
| 1 | P1 RuleSet de la campaña | Lista de reglas con la marca de override | Pantalla RuleSet de Campaña | Paso 2 |
| 2 | P1 RuleSet de la campaña | Campo "Buscar en el catálogo" y filtro por tipo | Pantalla RuleSet de Campaña | Paso 3 |
| 3 | P1 RuleSet de la campaña | Botón "Modificar" | Pantalla RuleSet de Campaña | Paso 3 |
| 4 | P1 RuleSet de la campaña | Botón "Banear" | Pantalla RuleSet de Campaña | Paso 7 |
| 5 | P1 RuleSet de la campaña | Botón "Quitar override" | Pantalla RuleSet de Campaña | Alternativo, Quitar un override |
| 1 | P2 Modificar estadísticas | Estadísticas actuales y campos de valores nuevos | Diálogo Modificar Estadística | Pasos 4 y 5 |
| 2 | P2 Modificar estadísticas | Botones "Guardar" y "Cancelar" | Diálogo Modificar Estadística | Paso 5; alternativo, paso 5 |
| 1 | P3 Confirmar baneo | Texto con el elemento o la categoría a banear | Diálogo Confirmar Baneo | Paso 8 |
| 2 | P3 Confirmar baneo | Botones "Banear" y "Cancelar" | Diálogo Confirmar Baneo | Paso 9; alternativo, paso 9 |

## Casos de uso incluidos
CU-006-002, CU-006-003

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-006-001.puml`
- Robustez: `../diagrams/robustness-cu-006-001.puml`
- Secuencia: `../diagrams/sequence-cu-006-001.puml`
- Clases: `../diagrams/class-cu-006-001.puml`
