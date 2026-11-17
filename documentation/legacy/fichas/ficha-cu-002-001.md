# CU-002-001 — Administrar Campañas

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 0.1 | Regiardo, Manuel | Versión inicial | 2026-11-16 |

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
1. **Usuario:** solicita crear una campaña e ingresa nombre, descripción y sistema de reglas.
2. **Sistema:** crea la campaña, lo designa DM y muestra el código de invitación.
3. **DM:** comparte el código con sus jugadores.
4. **Jugador:** ingresa el código de invitación.
5. **Sistema:** agrega al jugador a la campaña y la muestra en su lista.
6. **DM:** abre la campaña.
7. **Sistema:** muestra el detalle completo: datos, jugadores y código de invitación.
8. **DM:** modifica el nombre o la descripción.
9. **Sistema:** guarda los cambios y los muestra.

## Caminos alternativos
- **Paso 1 — datos incompletos:** el sistema indica los campos faltantes y no crea la campaña.
- **Paso 4 — código inválido:** el sistema informa que el código no existe y no agrega al jugador.
- **Paso 4 — el jugador ya pertenece a la campaña:** el sistema informa que ya forma parte.
- **Paso 7 — consulta de un Jugador:** el sistema muestra una vista reducida, sin datos exclusivos del DM.
- **Regenerar código:** el DM solicita un código nuevo; el sistema invalida el anterior, muestra el nuevo y conserva a los jugadores ya unidos.
- **Remover jugador:** el DM elige a un jugador; el sistema lo saca de la campaña. Si el DM intenta removerse a sí mismo, el sistema lo rechaza.
- **Abandonar:** un Jugador abandona la campaña y el sistema lo saca de la lista.
- **Eliminar campaña:** el DM confirma la eliminación; el sistema elimina la campaña con sus sesiones, personajes, RuleSet y bitácoras.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza editar, eliminar, regenerar el código o remover jugadores.

## Prototipo de la interfaz de usuario
Pantallas: Mis campañas (lista con rol); Crear campaña (nombre, descripción, sistema de reglas); Detalle de campaña (datos, jugadores, código de invitación con botón Regenerar, acciones Editar y Eliminar); Unirse con código.

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-002-001.puml`
- Robustez: `../diagrams/robustness-cu-002-001.puml`
- Secuencia: `../diagrams/sequence-cu-002-001.puml`
- Clases: `../diagrams/class-cu-002-001.puml`
