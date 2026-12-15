# CU-006-003 — Consultar RuleSet Efectivo

## Objetivo
Mostrar al DM las reglas que rigen realmente en su campaña: las del sistema base con sus personalizaciones.

## Identificación del caso de uso
CU-006-003

## Nombre del caso de uso
Consultar RuleSet Efectivo

## Descripción del caso de uso
El DM abre el RuleSet de su campaña. El sistema obtiene el catálogo del sistema de reglas base, le aplica los baneos y las modificaciones de la campaña y muestra el resultado, marcando las reglas personalizadas. El DM puede buscar y filtrar por tipo.

## Precondición
- El usuario está autenticado y es DM de la campaña.

## Postcondición
- El DM ve las reglas vigentes con sus overrides aplicados.

## Actores primarios
DM

## Actores secundarios
API DnD5e (provee el catálogo base).

## Eventos disparadores del caso de uso
El DM quiere revisar las reglas de su campaña.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-006-001 Personalizar RuleSet de Campaña | Siempre que se revisan las reglas |
| extend | CU-006-004 Modificar Estadística de Ítem / Hechizo | El DM actúa desde la lista |
| extend | CU-006-005 Banear Arma / Hechizo / Categoría | El DM actúa desde la lista |
| extend | CU-006-006 Quitar Override | El DM actúa desde la lista |

Requisitos relacionados: RF-045, RS-001, RS-007.

## Escenario principal de éxito
1. **DM:** abre el RuleSet de su campaña.
2. **Sistema:** obtiene el catálogo base y le aplica los overrides de la campaña.
3. **Sistema:** muestra las reglas, marcando las personalizadas.
4. **DM:** escribe en "Buscar en el catálogo" o filtra por tipo.
5. **Sistema:** muestra las reglas que coinciden.

## Caminos alternativos
- **Paso 2 — catálogo no disponible:** el sistema informa el problema y muestra solo los overrides de la campaña.
- **Paso 5 — sin coincidencias:** el sistema informa que no hay reglas que coincidan.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza la consulta.

## Criterios de aceptación
- **Dado** una campaña con un arma baneada y un ítem modificado, **cuando** el DM abre el RuleSet, **entonces** el arma figura como no disponible y el ítem muestra su valor modificado.
- **Dado** el RuleSet de otra campaña con el mismo sistema de reglas, **entonces** no muestra esos overrides.
- **Dado** que el catálogo externo no responde, **cuando** el DM abre el RuleSet, **entonces** ve los overrides de la campaña y un aviso.
