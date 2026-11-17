# CU-006-001 — Personalizar RuleSet de Campaña

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 0.1 | Regiardo, Manuel | Versión inicial | 2026-11-16 |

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
| Relación | Caso de uso                                        | Condición                                             |
| -------- | -------------------------------------------------- | ----------------------------------------------------- |
| include  | CU-006-002 Asignar Sistema de Reglas Base          | Al crear la campaña (incluido también por CU-002-002) |
| include  | CU-006-003 Consultar RuleSet Efectivo              | Siempre que se revisan las reglas                     |
| extend   | CU-006-004 Modificar Estadística de Ítem / Hechizo | El DM define nuevos valores para un ítem              |
| extend   | CU-006-005 Banear Arma / Hechizo / Categoría       | El DM marca algo como no disponible                   |
| extend   | CU-006-006 Quitar Override                         | El DM revierte una personalización                    |

Reglas: existe un único override por objetivo en cada campaña; el ítem a personalizar debe existir en el catálogo base.
Requisitos relacionados: RF-016, RF-043 a RF-047, RD-013, RD-014, RNF-010, RS-001, RS-007, RNF-001, RNF-002 (ver HU-02, HU-03).

## Escenario principal de éxito
1. **DM:** abre el RuleSet de su campaña.
2. **Sistema:** muestra las reglas vigentes: el catálogo base con los overrides ya aplicados.
3. **DM:** elige un ítem del catálogo y define nuevos valores para sus estadísticas.
4. **Sistema:** confirma que el ítem existe y registra la modificación.
5. **DM:** marca un arma, un hechizo o una categoría como no disponible.
6. **Sistema:** registra el baneo.
7. **DM:** consulta nuevamente el RuleSet.
8. **Sistema:** muestra las reglas con las modificaciones y los baneos vigentes.

## Caminos alternativos
- **Paso 3 — ítem inexistente:** el sistema informa que el ítem no existe en el catálogo y no registra la modificación.
- **Paso 3 — ya existe un override para ese ítem:** el sistema reemplaza el anterior por el nuevo.
- **Paso 5 — banear una categoría:** el DM elige una categoría (por ejemplo, magia); el sistema la marca como no disponible para toda la campaña.
- **Quitar un override:** el DM elige un override y lo quita; el sistema devuelve la regla base.
- **Catálogo externo no disponible:** el sistema informa el problema y muestra solo los overrides de la campaña; no se pueden validar ítems nuevos hasta que el catálogo responda.
- **Efecto sobre personajes:** un ítem baneado se rechaza al crear o editar personajes y al repartir botín.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la operación.

## Prototipo de la interfaz de usuario
Pantallas: RuleSet de la campaña (lista de reglas con marca de override, filtro por tipo); buscador del catálogo; formulario de modificación de estadísticas; acciones Banear y Quitar override.

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-006-001.puml`
- Robustez: `../diagrams/robustness-cu-006-001.puml`
- Secuencia: `../diagrams/sequence-cu-006-001.puml`
- Clases: `../diagrams/class-cu-006-001.puml`
