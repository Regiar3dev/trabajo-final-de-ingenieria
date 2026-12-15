# CU-005-001 — Gestionar Eventos de Sesión

> Ficha en el formato de la guía (10.5.3). Los requisitos citados corresponden a `requirements.md`.

## Historial de revisión de la especificación
| Versión | Responsable | Descripción de la revisión | Fecha |
|---|---|---|---|
| 1.0 | Regiardo, Manuel | Versión inicial | 2026-11-17 |
| 1.1 | Regiardo, Manuel | Casos de uso incluidos, trazabilidad del prototipo y criterios de aceptación | 2026-12-11 |

## Objetivo
Permitir al DM registrar durante la partida los hechos mecánicos que afectan a los personajes (daño, curación, experiencia, botín), de modo que el grupo los vea al instante y quede un historial consultable de lo ocurrido.

## Identificación del caso de uso
CU-005-001

## Nombre del caso de uso
Gestionar Eventos de Sesión

## Descripción del caso de uso
Con la sesión en curso, el DM registra un evento sobre un personaje, sobre varios o sobre todo el grupo: daño, curación, experiencia, botín o un suceso personalizado. El sistema aplica el efecto sobre los personajes, guarda el evento y lo difunde en tiempo real a los jugadores conectados, que ven su ficha actualizada sin recargar la página. Cada evento deja además una entrada automática en la bitácora de la sesión, que el DM puede completar con entradas de combate o generales. Todos los miembros de la campaña pueden consultar el historial de eventos y la bitácora. Un cliente que pierde la conexión recupera el estado al reconectarse.

## Precondición
- El usuario está autenticado y es DM de la campaña.
- La sesión está en curso.

## Postcondición
- El evento queda registrado y sus efectos aplicados a los personajes destinatarios.
- Existe una entrada de acción en la bitácora de la sesión.
- Los jugadores conectados recibieron el evento.

## Actores primarios
DM

## Actores secundarios
Jugador (recibe los eventos en tiempo real y consulta el historial y la bitácora).

## Eventos disparadores del caso de uso
Ocurre en la partida un hecho que afecta a uno o más personajes.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| include | CU-005-002 Difundir Evento en Tiempo Real | Siempre, al registrar el evento |
| include | CU-005-003 Registrar Entrada de Acción en Bitácora | Siempre, al registrar el evento |
| extend | CU-005-004 Registrar Evento de Daño | El evento reduce los puntos de vida |
| extend | CU-005-005 Registrar Evento de Curación | El evento aumenta los puntos de vida |
| extend | CU-005-006 Registrar Evento de XP | El evento suma experiencia |
| extend | CU-005-007 Registrar Evento de Loot | El evento entrega ítems al personaje |
| extend | CU-005-008 Registrar Evento Personalizado | El evento solo deja constancia en el historial |
| extend | CU-005-009 Consultar Historial de Eventos | Lo realiza el DM o un Jugador |
| extend | CU-005-010 Reconstruir Estado tras Reconexión | Un cliente se reconecta |
| extend | CU-005-011 Gestionar Bitácora de Sesión | El DM registra entradas de combate o generales (incluye registrar entrada de combate, registrar entrada general y consultar bitácora) |

Reglas: los puntos de vida del personaje se mantienen entre 0 y su máximo; un evento de loot con algún ítem baneado por el RuleSet de la campaña se rechaza; todos los miembros de la campaña ven todos los eventos de la sesión.
Requisitos relacionados: RF-035 a RF-041, RD-011, RD-012, RD-017 a RD-020, RNF-007, RS-004, RNF-001, RNF-002 (ver HU-10, HU-11).

## Escenario principal de éxito
1. **DM:** pulsa "Registrar evento" desde la sesión en curso.
2. **Sistema:** muestra el formulario del evento.
3. **DM:** elige el tipo de evento "daño", el personaje afectado, ingresa el valor 12 y pulsa "Registrar evento".
4. **Sistema:** valida que la sesión esté en curso, aplica el daño al personaje y registra el evento.
5. **Sistema:** confirma al DM que el evento fue registrado.
6. **Jugador:** ve su ficha de personaje actualizada al instante, sin recargar.
7. **DM:** abre el historial de la sesión.
8. **Sistema:** muestra los eventos y las entradas de la bitácora en orden cronológico, incluida la entrada del daño recién registrado.

## Caminos alternativos
- **Paso 3 — varios personajes o todo el grupo:** el DM elige a más de un personaje o "Todo el grupo"; el sistema aplica el evento a cada uno.
- **Paso 3 — otros tipos de evento:** curación, experiencia, botín o personalizado; el sistema aplica el efecto propio de cada tipo. En el botín el DM elige los ítems; el evento personalizado no modifica estadísticas y solo deja constancia con su descripción.
- **Paso 3 — cancelar:** el DM pulsa "Cancelar"; el sistema cierra el formulario sin registrar nada.
- **Paso 4 — la sesión no está en curso:** el sistema rechaza el evento e informa que la sesión debe estar en curso.
- **Paso 4 — el daño supera los puntos de vida:** el sistema deja los puntos de vida del personaje en 0.
- **Paso 4 — la curación supera el máximo:** el sistema deja los puntos de vida en el máximo del personaje.
- **Paso 4 — loot con un ítem baneado:** el sistema rechaza el evento e informa qué ítem está baneado en la campaña.
- **Paso 6 — el jugador no está conectado:** no recibe el evento en vivo; al reconectarse, el cliente consulta la bitácora, el historial y su ficha y recupera el estado.
- **Paso 8 — filtrar:** el DM elige un tipo en el filtro del historial y el sistema muestra solo esos eventos.
- **Bitácora manual:** el DM pulsa "Nueva entrada", elige combate o general, escribe el mensaje, opcionalmente elige personajes y pulsa "Guardar"; con "Cancelar" no se agrega nada.
- **Usuario sin permiso:** si el usuario no es DM de la campaña, el sistema rechaza el registro de eventos y de entradas de bitácora; la consulta del historial y de la bitácora está permitida a todos los miembros.

## Criterios de aceptación
- **Dado** una sesión en curso, **cuando** el DM registra 12 de daño sobre un personaje, **entonces** sus puntos de vida se reducen en 12 y los jugadores conectados ven el cambio.
- **Dado** un personaje con 5 puntos de vida, **cuando** recibe 12 de daño, **entonces** sus puntos de vida quedan en 0.
- **Dado** un personaje con la vida casi completa, **cuando** recibe una curación que supera el máximo, **entonces** sus puntos de vida quedan en el máximo.
- **Dado** una sesión que no está en curso, **cuando** el DM intenta registrar un evento, **entonces** el sistema lo rechaza.
- **Dado** un evento de loot con un ítem baneado, **cuando** el DM lo registra, **entonces** el sistema lo rechaza y el personaje no cambia.
- **Dado** un evento registrado, **cuando** un jugador abre el historial, **entonces** lo ve junto con una entrada de acción en la bitácora.
- **Dado** un usuario que no es DM, **cuando** intenta registrar un evento, **entonces** el sistema rechaza la operación.

## Prototipo de la interfaz de usuario
Pantallas: P1 Registrar evento (formulario); P2 Historial de la sesión; P3 Nueva entrada de bitácora (diálogo). Cada elemento del prototipo se vincula con su frontera del diagrama de robustez y con su paso de la especificación.

El prototipo es una especificación de la interfaz y no el producto final: muestra qué datos y controles tiene cada pantalla, no su aspecto definitivo.

| N.º | Pantalla | Elemento | Frontera en el diagrama de robustez | Paso de la especificación |
|---|---|---|---|---|
| 1 | P1 Registrar evento | Botón "Registrar evento" (en la sesión en curso) | Formulario Registrar Evento | Paso 1 |
| 2 | P1 Registrar evento | Selector de tipo de evento | Formulario Registrar Evento | Paso 3 |
| 3 | P1 Registrar evento | Campo de valor | Formulario Registrar Evento | Paso 3 |
| 4 | P1 Registrar evento | Selector de personajes o "Todo el grupo" | Formulario Registrar Evento | Paso 3 |
| 5 | P1 Registrar evento | Selector de ítems (botín) y campo de descripción (personalizado) | Formulario Registrar Evento | Alternativo, paso 3 |
| 6 | P1 Registrar evento | Botón "Registrar evento" | Formulario Registrar Evento | Paso 3 |
| 7 | P1 Registrar evento | Botón "Cancelar" | Formulario Registrar Evento | Alternativo, paso 3 |
| 8 | P1 Registrar evento | Mensaje de rechazo | Mensaje de Rechazo | Alternativo, paso 4 |
| 1 | P2 Historial de la sesión | Lista de eventos y entradas de bitácora | Pantalla Historial de Eventos | Pasos 7 y 8 |
| 2 | P2 Historial de la sesión | Filtro por tipo | Pantalla Historial de Eventos | Alternativo, paso 8 |
| 3 | P2 Historial de la sesión | Botón "Nueva entrada" | Pantalla Bitácora de Sesión | Alternativo, Bitácora manual |
| 1 | P3 Nueva entrada de bitácora | Selector combate o general, mensaje y personajes | Diálogo Nueva Entrada | Alternativo, Bitácora manual |
| 2 | P3 Nueva entrada de bitácora | Botones "Guardar" y "Cancelar" | Diálogo Nueva Entrada | Alternativo, Bitácora manual |

## Casos de uso incluidos
CU-005-002, CU-005-003

## Diagramas asociados
- Casos de uso: `../diagrams/uc-cu-005-001.puml`
- Robustez: `../diagrams/robustness-cu-005-001.puml`
- Secuencia: `../diagrams/sequence-cu-005-001.puml`
- Clases: `../diagrams/class-cu-005-001.puml`
