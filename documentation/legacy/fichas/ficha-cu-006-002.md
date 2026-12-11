# CU-006-002 — Asignar Sistema de Reglas Base

## Objetivo
Dejar a la campaña vinculada al sistema de reglas que sus personajes y reglas van a respetar.

## Identificación del caso de uso
CU-006-002

## Nombre del caso de uso
Asignar Sistema de Reglas Base

## Descripción del caso de uso
Al crear una campaña, el DM elige el sistema de reglas base entre los disponibles (hoy, D&D 5e). El sistema crea el RuleSet de la campaña asociado a ese sistema, sin personalizaciones.

## Precondición
- El usuario está autenticado y está creando una campaña.

## Postcondición
- La campaña tiene un RuleSet asociado al sistema de reglas elegido y sin overrides.

## Actores primarios
DM

## Actores secundarios
API DnD5e (provee el catálogo del sistema de reglas).

## Eventos disparadores del caso de uso
El DM crea una campaña nueva.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-006-001 Personalizar RuleSet de Campaña | Al crear la campaña |
| incluido por | CU-002-002 Crear Campaña | Siempre, al crear la campaña |

Requisitos relacionados: RF-016, RD-013.

## Escenario principal de éxito
1. **DM:** abre la creación de campaña.
2. **Sistema:** muestra el selector con los sistemas de reglas disponibles.
3. **DM:** elige un sistema de reglas.
4. **Sistema:** asocia la campaña al sistema elegido, sin personalizaciones.

## Caminos alternativos
- **Paso 3 — no elige ninguno:** el sistema indica que debe elegir un sistema de reglas y no crea la campaña.
- **Paso 4 — catálogo externo no disponible:** el sistema asocia la campaña al sistema elegido y consulta el catálogo cuando esté disponible.

## Criterios de aceptación
- **Dado** una campaña nueva, **cuando** el DM elige D&D 5e, **entonces** su RuleSet queda asociado a ese sistema y sin overrides.
- **Dado** que el DM no elige un sistema de reglas, **cuando** intenta crear la campaña, **entonces** el sistema lo rechaza.
- **Dado** dos campañas con el mismo sistema de reglas, **entonces** cada una tiene su propio RuleSet.
