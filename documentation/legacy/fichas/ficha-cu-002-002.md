# CU-002-002 — Crear Campaña

## Objetivo
Dar de alta una campaña nueva, con su DM, su sistema de reglas base y su código de invitación.

## Identificación del caso de uso
CU-002-002

## Nombre del caso de uso
Crear Campaña

## Descripción del caso de uso
El usuario autenticado ingresa el nombre y la descripción de la campaña y elige el sistema de reglas base. El sistema la crea, designa al usuario como DM, genera un código de invitación único y le asigna el sistema de reglas elegido, sin personalizaciones.

## Precondición
- El usuario está autenticado.

## Postcondición
- La campaña existe, el usuario es su DM, tiene un código de invitación único y un sistema de reglas base sin personalizaciones.

## Actores primarios
DM (el usuario que crea la campaña)

## Actores secundarios
Ninguno.

## Eventos disparadores del caso de uso
El usuario quiere iniciar una campaña nueva.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-002-001 Administrar Campañas | Al iniciar una campaña |
| include | CU-006-002 Asignar Sistema de Reglas Base | Siempre, al crear la campaña |

Requisitos relacionados: RF-006, RF-007, RF-016, RD-002, RD-003.

## Escenario principal de éxito
1. **Usuario:** pulsa "Nueva Campaña".
2. **Sistema:** muestra el formulario con nombre, descripción y los sistemas de reglas disponibles.
3. **Usuario:** ingresa nombre y descripción, elige el "RuleSet" (sistema de reglas) y pulsa "Crear Campaña".
4. **Sistema:** crea la campaña, designa al usuario como DM y genera su código de invitación.
5. **Sistema:** asigna el sistema de reglas elegido y muestra el detalle de la campaña con el código.

## Caminos alternativos
- **Paso 3 — datos incompletos:** el sistema indica los campos faltantes y no crea la campaña.
- **Paso 3 — cancelar:** el usuario pulsa "Cancelar"; el sistema vuelve a la lista de campañas sin crear nada.

## Criterios de aceptación
- **Dado** un usuario autenticado, **cuando** completa nombre y sistema de reglas y pulsa "Crear Campaña", **entonces** la campaña existe y el usuario es su DM.
- **Dado** dos campañas creadas, **entonces** sus códigos de invitación son distintos.
- **Dado** una campaña recién creada, **entonces** su sistema de reglas es el elegido y no tiene personalizaciones.
- **Dado** que falta el nombre, **cuando** el usuario pulsa "Crear Campaña", **entonces** el sistema no la crea e indica el campo faltante.
