# CU-002-001 — Administrar Campañas

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 1.0 | Regiardo, Manuel | Versión inicial | 2026-11-17 |
| 1.1 | Regiardo, Manuel | Casos de uso incluidos, trazabilidad del prototipo y criterios de aceptación | 2026-12-11 |

## Objetivo
Permitir al DM crear y administrar sus campañas: armar el grupo de jugadores, mantener los datos de la campaña y controlar quién puede entrar.

## Identificación del caso de uso
CU-002-001

## Nombre del caso de uso
Administrar Campañas

## Descripción del caso de uso
El usuario autenticado crea una campaña, elige su sistema de reglas base y pasa a ser su DM. El sistema genera un código de invitación único que el DM comparte con su grupo; los jugadores se unen con ese código. El DM consulta el detalle completo de la campaña, edita su nombre y descripción, regenera el código de invitación cuando quiere cerrar el acceso al anterior, remueve jugadores y, si lo desea, elimina la campaña. Los jugadores ven una vista reducida de la campaña, sin datos exclusivos del DM.

## Precondición
- El usuario está autenticado.
- Para editar, eliminar, gestionar el código o remover jugadores, el usuario es DM de la campaña.

## Postcondición
- La campaña existe con sus datos actualizados, su código de invitación vigente y su lista de jugadores, o bien fue eliminada junto con sus datos dependientes.

## Actores primarios
DM

## Actores secundarios
Jugador (se une, consulta y abandona la campaña).

## Eventos disparadores del caso de uso
El usuario quiere iniciar una campaña nueva o administrar una existente.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| include | CU-002-002 Crear Campaña | Al iniciar una campaña (incluye CU-006-002 Asignar Sistema de Reglas Base) |
| include | CU-002-003 Consultar Campañas y Detalle | Siempre que se revisa una campaña |
| extend | CU-002-004 Editar Campaña | El DM cambia nombre o descripción |
| extend | CU-002-005 Eliminar Campaña | El DM decide eliminarla |
| extend | CU-002-006 Gestionar Código de Invitación | El DM consulta o regenera el código |
| extend | CU-002-007 Remover Jugador de la Campaña | El DM saca a un jugador |
| extend | CU-002-008 Unirse a una Campaña | Lo realiza el Jugador con un código válido |
| extend | CU-002-009 Abandonar una Campaña | Lo realiza el Jugador |

Reglas: cada campaña tiene un único DM, su creador, que no puede removerse a sí mismo; el código de invitación es único.
Requisitos relacionados: RF-006 a RF-016, RD-001 a RD-003, RNF-001, RNF-002, RNF-004 (ver HU-01, HU-02, HU-04).

## Escenario principal de éxito
1. **DM:** pulsa "Nueva Campaña" en la lista de sus campañas.
2. **Sistema:** muestra el formulario de creación de campaña.
3. **DM:** ingresa nombre y descripción, elige el "RuleSet" (sistema de reglas) y pulsa "Crear Campaña".
4. **Sistema:** crea la campaña, designa al usuario como DM, asigna el sistema de reglas base y muestra el detalle con el código de invitación.
5. **DM:** comparte el código con sus jugadores.
6. **Jugador:** ingresa el código de invitación.
7. **Sistema:** agrega al jugador a la campaña.
8. **DM:** selecciona una campaña de la lista.
9. **Sistema:** muestra el detalle completo: datos, sistema de reglas, jugadores, código de invitación, personajes y sesiones de la campaña.
10. **DM:** pulsa "Editar", modifica el nombre o la descripción y pulsa "Guardar".
11. **Sistema:** guarda los cambios y los muestra.

## Caminos alternativos
- **Paso 3 — datos incompletos:** el sistema indica los campos faltantes y no crea la campaña.
- **Paso 1 — menú lateral:** el DM pulsa "Nueva Campaña" en el menú lateral y el sistema muestra el mismo formulario. Las demás opciones del menú (Home, Campañas, Personajes, Unirse a Campaña y Cerrar Sesión) abren otros casos de uso y no forman parte de este.
- **Paso 3 — cancelar:** el DM pulsa "Cancelar" y vuelve a la lista sin crear nada.
- **Paso 6 — código inválido:** el sistema informa que el código no existe y no agrega al jugador.
- **Paso 6 — el jugador ya pertenece a la campaña:** el sistema informa que ya forma parte.
- **Paso 2 — sin campañas como jugador:** el sistema muestra el mensaje "No tenés campañas como Jugador" en esa sección.
- **Paso 8 — eliminar desde la lista:** el DM pulsa el ícono de papelera de una campaña y el sistema muestra la confirmación de eliminación (ver Eliminar campaña).
- **Paso 9 — volver:** el DM pulsa "Volver" y regresa a la lista de campañas.
- **Paso 9 — consulta de un Jugador:** el sistema muestra una vista reducida, sin datos exclusivos del DM.
- **Paso 10 — cancelar:** el DM pulsa "Cancelar" y el sistema descarta los cambios.
- **Regenerar código:** el DM pulsa el ícono de regenerar junto al código; el sistema invalida el código anterior, muestra el nuevo y conserva a los jugadores ya unidos.
- **Remover jugador:** el DM pulsa el ícono de papelera de un jugador y confirma con "Remover jugador"; el sistema lo saca de la campaña. Si el DM intenta removerse a sí mismo, el sistema lo rechaza.
- **Abandonar:** un Jugador abandona la campaña y el sistema lo saca de la lista.
- **Eliminar campaña:** el DM pulsa "Eliminar" (o el ícono de papelera de la lista) y confirma con "Eliminar campaña"; el sistema elimina la campaña con sus sesiones, personajes, RuleSet y bitácoras. Con "Cancelar" no se elimina nada.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza editar, eliminar, regenerar el código o remover jugadores.

## Criterios de aceptación
- **Dado** un usuario autenticado, **cuando** completa nombre y sistema de reglas y pulsa "Crear Campaña", **entonces** la campaña existe, el usuario es su DM y tiene un código de invitación.
- **Dado** una campaña con un código vigente, **cuando** un usuario ingresa ese código, **entonces** pasa a ser jugador de la campaña.
- **Dado** que el DM regenera el código, **cuando** un usuario ingresa el código anterior, **entonces** el sistema lo rechaza y los jugadores ya unidos siguen en la campaña.
- **Dado** el DM de una campaña, **cuando** intenta removerse a sí mismo, **entonces** el sistema lo rechaza.
- **Dado** una campaña eliminada, **cuando** se consultan sus sesiones o personajes, **entonces** ya no existen.
- **Dado** un usuario que no es DM, **cuando** intenta editar o eliminar la campaña, **entonces** el sistema rechaza la operación.

## Prototipo de la interfaz de usuario
Pantallas: P1 Mis campañas; P2 Crear campaña; P3 Detalle de campaña; P4 Editar campaña (diálogo); P5 Confirmar eliminación (diálogo); P6 Confirmar remoción de jugador (diálogo). Cada elemento del prototipo se vincula con su frontera del diagrama de robustez y con su paso de la especificación.

El prototipo es una especificación de la interfaz y no el producto final: muestra qué datos y controles tiene cada pantalla, no su aspecto definitivo.

| N.º | Pantalla | Elemento | Frontera en el diagrama de robustez | Paso de la especificación |
|---|---|---|---|---|
| 1 | P1 Mis campañas | Menú lateral (Home, Campañas, Nueva Campaña, Personajes, Unirse a Campaña, Cerrar Sesión) | Menú Lateral | Alternativo, paso 1; las demás opciones abren otros casos de uso |
| 2 | P1 Mis campañas | Secciones "Campañas como DM" y "Campañas como Jugador" con sus tarjetas (nombre, descripción, jugadores y sesiones) | Lista de Mis Campañas | CU-002-003, pasos 1 y 2 |
| 3 | P1 Mis campañas | Mensaje "No tenés campañas como Jugador" | Lista de Mis Campañas | Alternativo, paso 2 |
| 4 | P1 Mis campañas | Botón "Nueva Campaña" | Lista de Mis Campañas | Paso 1 |
| 5 | P1 Mis campañas | Tarjeta de campaña (selección) | Lista de Mis Campañas | Paso 8 |
| 6 | P1 Mis campañas | Ícono de papelera de la tarjeta | Lista de Mis Campañas | Alternativo, paso 8 |
| 1 | P2 Crear campaña | Campos "Nombre" y "Descripción" | Formulario Crear Campaña | Paso 3 |
| 2 | P2 Crear campaña | Selector "RuleSet" (sistema de reglas) | Formulario Crear Campaña | Paso 3 |
| 3 | P2 Crear campaña | Botón "Crear Campaña" | Formulario Crear Campaña | Paso 3 |
| 4 | P2 Crear campaña | Botón "Cancelar" | Formulario Crear Campaña | Alternativo, paso 3 |
| 1 | P3 Detalle de campaña | Botón "Volver" | Detalle de Campaña | Alternativo, paso 9 |
| 2 | P3 Detalle de campaña | Nombre, descripción y sistema de reglas | Detalle de Campaña | Paso 9 |
| 3 | P3 Detalle de campaña | Código de invitación e ícono de regenerar | Panel de Código de Invitación | Paso 4; alternativo, Regenerar código |
| 4 | P3 Detalle de campaña | Botón "Editar" | Detalle de Campaña | Paso 10 |
| 5 | P3 Detalle de campaña | Botón "Eliminar" | Detalle de Campaña | Alternativo, Eliminar campaña |
| 6 | P3 Detalle de campaña | Lista de jugadores con el ícono de papelera de cada uno | Lista de Jugadores | Alternativo, Remover jugador |
| 7 | P3 Detalle de campaña | Panel "Personajes" | Panel de Personajes | Paso 9 |
| 8 | P3 Detalle de campaña | Panel "Sesiones" | Panel de Sesiones | Paso 9 |
| 1 | P4 Editar campaña | Campos "Nombre" y "Descripción" | Formulario Editar Campaña | Paso 10 |
| 2 | P4 Editar campaña | Botones "Guardar" y "Cancelar" | Formulario Editar Campaña | Paso 10; alternativo, paso 10 |
| 1 | P5 Confirmar eliminación | Mensaje de confirmación | Confirmar Eliminación | Alternativo, Eliminar campaña |
| 2 | P5 Confirmar eliminación | Botones "Eliminar campaña" y "Cancelar" | Confirmar Eliminación | Alternativo, Eliminar campaña |
| 1 | P6 Confirmar remoción | Mensaje de confirmación con el nombre del jugador | Confirmar Remoción | Alternativo, Remover jugador |
| 2 | P6 Confirmar remoción | Botones "Remover jugador" y "Cancelar" | Confirmar Remoción | Alternativo, Remover jugador |

## Casos de uso incluidos
CU-002-002, CU-002-003

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-002-001.puml`
- Robustez: `../diagrams/robustness-cu-002-001.puml`
- Secuencia: `../diagrams/sequence-cu-002-001.puml`
- Clases: `../diagrams/class-cu-002-001.puml`
