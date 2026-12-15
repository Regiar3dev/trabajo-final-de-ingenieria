# Casos de Uso — DnDManager

## 1. Actores

| Actor                                      | Descripción                                                                                                                |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| **Usuario No Autenticado**                 | Visitante que aún no inició sesión; solo accede a login/registro.                                                          |
| **Jugador (Player)**                       | Usuario autenticado que participa en campañas creando y gestionando sus personajes.                                        |
| **Dungeon Master (DM)**                    | Usuario autenticado que crea y administra una campaña, sus sesiones y enemigos.                                            |
| **Sistema DnD5e API**                      | Actor externo (servicio de terceros) que provee catálogos de reglas del juego.                                             |
| **Servicio de Generación de Diálogo (IA)** | Actor externo (microservicio propio, Pipes & Filters + Blackboard) que genera diálogo de NPC a partir de un contexto dado. |

> Nota: DM y Player no son roles globales excluyentes de un usuario, sino roles **por campaña**: un mismo usuario puede ser DM de una campaña y Player de otra.
>
> La autenticación es propia y se basa en **JWT** (ver `architecture.md`); este documento solo describe el comportamiento funcional esperado (registro/login por credenciales).

## 2. Organización de los Casos de Uso

Los casos de uso se agrupan en **Casos de Uso Núcleo (Core)**, uno por área funcional, que representan la meta principal del actor. Cada Core UC se apoya en casos de uso más específicos mediante relaciones `<<include>>` (siempre necesarios para cumplir el objetivo) y `<<extend>>` (comportamiento opcional/condicional).

Cada grupo tiene su propio diagrama en `diagrams/`, y los grupos con casos de uso tanto de DM como de Player se separan además en dos diagramas (`-dm` / `-player`) para presentaciones enfocadas en un solo rol:

| Grupo               | Core Use Case                         | Diagrama(s)                                                                                                                                                                                 |
| ------------------- | ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cuenta de Usuario   | CU-001-001 Gestionar Cuenta de Usuario     | [`diagrams/uc-account.puml`](./diagrams/uc-account.puml) (compartido)                                                                                                                       |
| Campañas            | CU-002-001 Administrar Campañas            | [`diagrams/uc-campaign-management-dm.puml`](./diagrams/uc-campaign-management-dm.puml) · [`diagrams/uc-campaign-management-player.puml`](./diagrams/uc-campaign-management-player.puml)     |
| Personajes          | CU-003-001 Gestionar Personajes de Usuario | [`diagrams/uc-character-management-dm.puml`](./diagrams/uc-character-management-dm.puml) · [`diagrams/uc-character-management-player.puml`](./diagrams/uc-character-management-player.puml) |
| Sesiones de Juego (incluye Planificación) | CU-004-001 Gestionar Sesiones de Campaña | [`diagrams/uc-session-management-dm.puml`](./diagrams/uc-session-management-dm.puml) · [`diagrams/uc-session-management-player.puml`](./diagrams/uc-session-management-player.puml)         |
| Notas de Sesión (apoyo) | CU-008-001 Gestionar Notas de Sesión | [`diagrams/uc-notes-dm.puml`](./diagrams/uc-notes-dm.puml) · [`diagrams/uc-notes-player.puml`](./diagrams/uc-notes-player.puml) |
| Enemigos (TBD)      | CU-009-001 Gestionar Enemigos de Campaña   | [`diagrams/uc-enemy-management-dm.puml`](./diagrams/uc-enemy-management-dm.puml) (solo DM)                                                                                                  |
| RuleSets            | CU-006-001 Personalizar RuleSet de Campaña | [`diagrams/uc-ruleset-management-dm.puml`](./diagrams/uc-ruleset-management-dm.puml) (solo DM)                                                                                              |
| Diálogo de NPC (IA) | CU-007-001 Generar Diálogo de NPC          | [`diagrams/uc-npc-dialogue-dm.puml`](./diagrams/uc-npc-dialogue-dm.puml) (solo DM)                                                                                                          |

---

## 3. Grupo A — Cuenta de Usuario

### CU-001-001 (Core): Gestionar Cuenta de Usuario
- **Actor primario**: Usuario No Autenticado / Usuario Autenticado
- **Descripción**: Representa la meta general de un usuario de administrar su identidad dentro del sistema.
- **Incluye**: CU-001-002 (Registrarse), CU-001-003 (Iniciar Sesión)
- **Extendido por**: CU-001-004 (Cerrar Sesión — TBD), CU-001-005 (Recuperar contraseña — TBD)

### CU-001-002: Registrar Usuario
- **Precondición**: El email no está registrado previamente.
- **Flujo principal**:
  1. El usuario completa email, password y nombre en el formulario de registro.
  2. El sistema valida que el email no esté en uso.
  3. El sistema crea la cuenta y el perfil de usuario asociado.
  4. El sistema confirma el registro exitoso.
- **Flujo alterno**: Si el email ya existe, se devuelve un error y no se crea la cuenta.

### CU-001-003: Iniciar Sesión
- **Precondición**: El usuario posee credenciales válidas.
- **Flujo principal**:
  1. El usuario ingresa sus credenciales.
  2. El sistema valida las credenciales.
  3. El sistema establece la sesión del usuario y responde con sus datos de perfil.

### CU-001-004 (TBD): Cerrar Sesión
- Finaliza la sesión activa del usuario e invalida sus credenciales de acceso vigentes.

### CU-001-005 (TBD): Recuperar Contraseña
- Permite a un usuario restablecer su contraseña ante el olvido de la misma.

---

## 4. Grupo B — Gestión de Campañas

### CU-002-001 (Core): Administrar Campañas
> Ficha completa (formato de la guía) en [`fichas/ficha-cu-002-001.md`](./fichas/ficha-cu-002-001.md). Diagramas: `uc-cu-002-001`, `robustness-cu-002-001`, `sequence-cu-002-001`, `class-cu-002-001` en `diagrams/`.

- **Actor primario**: Jugador / DM
- **Descripción**: Meta general de un usuario de crear, consultar y gestionar el ciclo de vida de sus campañas.
- **Incluye**: CU-002-002 (Crear Campaña), CU-002-003 (Consultar Campañas)
- **Extendido por**: CU-002-008 (Unirse a Campaña), CU-002-009 (Abandonar Campaña), CU-002-004 (Editar/Eliminar Campaña)
- **Requiere**: CU-001-003 (estar autenticado)

### CU-002-002: Crear Campaña
- **Actor primario**: Usuario autenticado (pasa a ser DM de la campaña creada)
- **Flujo principal**:
  1. El usuario completa nombre y descripción de la nueva campaña.
  2. El sistema genera un código de invitación único.
  3. El sistema persiste la campaña con el usuario como DM.
  4. El sistema retorna la campaña creada.

### CU-002-008: Unirse a una Campaña (extiende CU-002-001)
- **Actor primario**: Jugador
- **Precondición**: El jugador posee un código de invitación válido.
- **Flujo principal**:
  1. El jugador ingresa el código de invitación.
  2. El sistema valida el código y agrega al usuario como jugador de la campaña.
- **Flujo alterno**: Código inválido o inexistente → error.

### CU-002-009: Abandonar una Campaña (extiende CU-002-001)
- **Actor primario**: Jugador (rol `Player` en la campaña)
- **Flujo principal**: El jugador solicita abandonar la campaña; el sistema lo remueve de la lista de jugadores.

### CU-002-004: Editar / Eliminar Campaña (extiende CU-002-001)
- **Actor primario**: DM (rol `DM` en la campaña)
- **Flujo principal**: El DM actualiza nombre/descripción o elimina la campaña por completo.

### CU-002-003: Consultar Campañas y Detalle (incluido por CU-002-001)
- **Actor primario**: Jugador o DM
- **Flujo principal**:
  1. El usuario solicita sus campañas o el detalle de una en particular.
  2. El sistema determina su rol en esa campaña y devuelve una vista acorde (el DM ve el detalle completo; el jugador, una vista reducida sin datos sensibles del DM).

---

## 5. Grupo C — Gestión de Personajes

### CU-003-001 (Core): Gestionar Personajes de Usuario
- **Actor primario**: Jugador
- **Descripción**: Meta general del jugador de administrar sus fichas de personaje dentro de una campaña.
- **Incluye**: CU-003-002 (Crear Personaje), CU-003-005 (Consultar Personajes)
- **Extendido por**: CU-003-003 (Editar Personaje), CU-003-004 (Eliminar Personaje)
- **Requiere**: Ser miembro (`Player`) de la campaña correspondiente

### CU-003-002: Crear Personaje
- **Actor primario**: Jugador (rol `Player` en la campaña)
- **Incluye**: CU-003-006 (Consultar Catálogo D&D5e)
- **Flujo principal**:
  1. El jugador inicia la creación de un personaje dentro de una campaña.
  2. El sistema consulta la **API DnD5e** para poblar opciones de raza, clase, estadísticas base, traits, habilidades e items.
  3. El jugador completa el formulario (nombre, raza, clase, nivel, stats, equipo, trasfondo).
  4. El sistema valida los datos y persiste el personaje asociado a la campaña y al jugador.

### CU-003-003: Editar Personaje (extiende CU-003-001)
- **Actor primario**: Jugador (dueño del personaje)
- **Flujo principal**: El jugador modifica los datos de su personaje (stats, equipo, notas, etc.).

### CU-003-004: Eliminar Personaje (extiende CU-003-001)
- **Actor primario**: Jugador (dueño del personaje)
- **Flujo principal**: El jugador elimina definitivamente un personaje propio.

### CU-003-005: Consultar Personajes (incluido por CU-003-001)
- **Actor primario**: Jugador o DM
- **Flujo principal**: El usuario consulta sus propios personajes, el detalle de uno puntual, o el listado de personajes de una campaña (visible para todos sus miembros).

### CU-003-006: Consultar Catálogo D&D5e (incluido por CU-003-002)
- **Actor primario**: Sistema (en representación del Jugador)
- **Flujo principal**: El sistema obtiene desde la API DnD5e las razas, clases, estadísticas, traits, habilidades e items disponibles para la creación/edición de un personaje.

---

## 6. Grupo D — Gestión de Sesiones de Juego

### CU-004-001 (Core): Gestionar Sesiones de Campaña
> Ficha completa (formato de la guía) en [`fichas/ficha-cu-004-001.md`](./fichas/ficha-cu-004-001.md). Diagramas: `uc-cu-004-001`, `robustness-cu-004-001`, `sequence-cu-004-001`, `class-cu-004-001` en `diagrams/`.

- **Actor primario**: DM (con participación de Jugadores)
- **Descripción**: Meta general del DM de planificar (incluyendo acordar la fecha con el grupo) y conducir las sesiones de juego de su campaña.
- **Incluye**: CU-004-002 (Crear Sesión), CU-004-003 (Consultar Sesiones), CU-004-005 (Proponer Fechas), CU-004-006 (Consultar Propuestas y Resultados), CU-004-007 (Confirmar Fecha)
- **Extendido por**: CU-004-010 (Unirse/Abandonar Sesión), CU-004-004 (Gestionar Ciclo de Vida de Sesión), CU-004-008 (Reprogramar Sesión), CU-004-009 (Votar Fechas — Jugador), CU-008-001 (Gestionar Notas de Sesión), CU-005-001 (Gestionar Eventos de Sesión), CU-005-011 (Gestionar Bitácora de Sesión)
- **Requiere**: Ser DM de la campaña (para crear/administrar) o Jugador miembro (para unirse/consultar)

### CU-004-002: Crear Sesión
- **Actor primario**: DM
- **Flujo principal**: El DM define título y descripción; el sistema asigna el número siguiente de la campaña y persiste la sesión en estado `planned`.
- **Fecha de inicio**: es **opcional** al crear; se completa cuando el DM confirma una fecha (CU-004-007) o la reprograma (CU-004-008).
- **Variante**: al crear la sesión, el sistema ofrece trasladar las notas de la sesión inmediatamente anterior de la campaña (CU-008-003).

### CU-004-010: Unirse / Abandonar Sesión (extiende CU-004-001)
- **Actor primario**: Jugador (participante de la campaña)
- **Flujo principal**: El jugador se une o abandona una sesión puntual, actualizando la lista de participantes.

### CU-004-004: Gestionar Ciclo de Vida de la Sesión (extiende CU-004-001)
- **Actor primario**: DM
- **Flujo principal**: El DM inicia o reanuda (`planned/paused → ongoing`), pausa (`ongoing → paused`) y finaliza (`→ completed`) la sesión.
- **Regla de fecha al iniciar o reanudar**: el sistema compara el **día** de la acción con `Session.start_date`. Si es el mismo día, no modifica la fecha. Si difiere, prevalece el momento real de inicio y `start_date` se actualiza. La comparación usa la zona horaria del servidor; las fechas se almacenan en UTC y los clientes las convierten a la zona del usuario para mostrarlas.
- **Nota**: *Reprogramar Sesión* se cubre en CU-004-008; *Confirmación de Asistencia* queda como evolución futura (ver sección 11).

### CU-004-005: Proponer Fechas (incluido por CU-004-001)
- **Actor primario**: DM
- **Precondición**: La sesión existe, está en estado `planned` y no tiene fecha confirmada.
- **Flujo principal**:
  1. El DM indica una o más fechas y horarios candidatos para la sesión.
  2. El sistema persiste cada fecha como una propuesta (`SessionDateProposal`) asociada a la sesión.
- **Flujo alterno**: Mientras la fecha no esté confirmada, el DM puede agregar nuevas propuestas o quitar propuestas existentes (sus votos se eliminan con ella). Una vez confirmada una fecha, las propuestas ya no se modifican.

### CU-004-009: Votar Fechas (extiende CU-004-001)
- **Actor primario**: Jugador (miembro de la campaña)
- **Precondición**: Existen propuestas y la fecha aún no fue confirmada.
- **Flujo principal**:
  1. El jugador responde **sí**, **no** o **tal vez** para cada fecha propuesta.
  2. El sistema registra (o actualiza) el voto del jugador para cada propuesta (`SessionDateVote`).
- **Regla**: un jugador tiene un único voto por propuesta y puede cambiarlo mientras la fecha no esté confirmada. No hay fecha límite de votación.

### CU-004-006: Consultar Propuestas y Resultados (incluido por CU-004-001)
- **Actor primario**: DM o Jugador
- **Flujo principal**:
  1. El usuario solicita las propuestas de una sesión.
  2. El sistema devuelve cada fecha con el voto individual de cada jugador y el conteo (sí / no / tal vez).
  3. El sistema indica la **fecha sugerida**: la de mayor cantidad de votos "sí"; ante empate, la de menor cantidad de votos "no". Si persiste el empate, no se sugiere una única fecha y el DM decide.
- **Regla**: la sugerencia es solo orientativa. Todos los miembros de la campaña ven el voto individual de cada jugador, para coordinar el encuentro entre todos.

### CU-004-007: Confirmar Fecha (incluido por CU-004-001)
- **Actor primario**: DM
- **Flujo principal**:
  1. El DM elige una de las fechas propuestas (sugerida o no).
  2. El sistema guarda esa fecha como fecha de inicio de la sesión (`Session.start_date`).
  3. Las propuestas dejan de admitir nuevos votos.
- **Nota**: los jugadores no reciben notificaciones; ven la fecha actualizada al consultar la sesión.

### CU-004-008: Reprogramar Sesión (extiende CU-004-001)
- **Actor primario**: DM
- **Precondición**: La sesión está en estado `planned` o `paused`. El caso `paused` cubre sesiones que se extendieron más de lo previsto y deben continuarse en un próximo encuentro.
- **Flujo principal**: El DM fija directamente una nueva fecha de inicio; el sistema actualiza `Session.start_date`. No se reabre la votación y el estado no cambia: una sesión `paused` reprogramada sigue `paused` hasta que el grupo se reúna y el DM la reanude (CU-004-004).

### CU-004-003: Consultar Sesiones y Detalle (incluido por CU-004-001)
- **Actor primario**: Jugador o DM
- **Flujo principal**: Se consulta el listado de sesiones de una campaña o el detalle de una sesión, filtrando las notas privadas si el solicitante es un jugador.

### CU-005-001 (Core): Gestionar Eventos de Sesión (extiende CU-004-001)
> Ficha completa (formato de la guía) en [`fichas/ficha-cu-005-001.md`](./fichas/ficha-cu-005-001.md). Diagramas: `uc-cu-005-001`, `robustness-cu-005-001`, `sequence-cu-005-001`, `class-cu-005-001` en `diagrams/`.
- **Actor primario**: DM
- **Actor secundario**: Jugador (receptor en tiempo real)
- **Descripción**: El DM registra un evento mecánico (`damage`, `healing`, `xp`, `loot`, `custom`) durante una sesión en curso, afectando a uno o varios personajes (o a todo el grupo). El evento (a) se persiste como `SessionEvent` (el cambio de estado en sí: valor numérico, payload), (b) se propaga en tiempo real a todos los jugadores conectados a la sesión vía WebSocket para que vean la actualización de sus personajes al instante, y (c) queda registrado automáticamente en la bitácora de sesión (`SessionLog`, `type = "action"`) para preservar el orden cronológico de lo ocurrido, junto a las entradas de combate/generales y los diálogos de NPC guardados.
- **Incluye**: CU-005-002 (Difundir Evento en Tiempo Real), CU-005-003 (Registrar Entrada de Acción en Bitácora)
- **Extendido por**: CU-005-004 (Daño), CU-005-005 (Curación), CU-005-006 (XP), CU-005-007 (Loot), CU-005-008 (Personalizado), CU-005-009 (Consultar Historial de Eventos), CU-005-010 (Reconstruir Estado tras Reconexión)
- **Destinatarios**: el evento puede dirigirse a un jugador (su personaje), a varios o a **todo el grupo** de la campaña.
- **Flujo principal**:
  1. El DM registra un evento sobre uno o más personajes (p. ej. "Thoren recibe 12 de daño").
  2. El sistema persiste el `SessionEvent` (y sus referencias en `SessionEventCharacter`).
  3. El sistema emite el evento por WebSocket al canal de la sesión; los clientes de los jugadores afectados actualizan la ficha del personaje sin recargar.
  4. El sistema crea automáticamente una entrada de `SessionLog` (`type = "action"`) describiendo el evento, para que quede en el historial junto con el resto de la bitácora.
- **Nota de diseño**: WebSocket es únicamente el canal de **entrega en tiempo real**; no es la fuente de verdad. La fuente de verdad son `SessionEvent` (cambio mecánico) y `SessionLog` (historial narrativo/cronológico) en SQL Server. Si un cliente se desconecta, al reconectar puede reconstruir el estado consultando la bitácora (CU-005-011) y las fichas de personaje, no depende de haber recibido el mensaje de socket.

### CU-005-002: Difundir Evento en Tiempo Real (incluido por CU-005-001)
- **Actor primario**: Sistema
- **Flujo principal**: Tras persistir el evento, el sistema lo emite por WebSocket al canal de la sesión; los clientes de los jugadores conectados actualizan la ficha del personaje afectado sin recargar.

### CU-005-003: Registrar Entrada de Acción en Bitácora (incluido por CU-005-001)
- **Actor primario**: Sistema
- **Flujo principal**: El sistema crea automáticamente una entrada de `SessionLog` (`type = "action"`) que describe el evento y la enlaza a él (`source_event_id`).

### Variantes de evento (extienden CU-005-001)
Cada variante comparte el flujo de CU-005-001 y agrega el efecto propio de su tipo (`SessionEvent.type`) sobre el/los personajes destinatarios.

| CU | Tipo | Efecto sobre el personaje |
|---|---|---|
| CU-005-004 Registrar Evento de Daño | `damage` | Reduce sus puntos de vida actuales en el valor indicado. |
| CU-005-005 Registrar Evento de Curación | `healing` | Aumenta sus puntos de vida actuales en el valor indicado. |
| CU-005-006 Registrar Evento de XP | `xp` | Suma la experiencia indicada. |
| CU-005-007 Registrar Evento de Loot | `loot` | Agrega los ítems indicados (en `payload`) a su equipo. |
| CU-005-008 Registrar Evento Personalizado | `custom` | No modifica estadísticas; deja constancia descriptiva en el historial. |

- **Reglas**: los eventos solo se registran con la sesión en curso; los puntos de vida se mantienen entre 0 y el máximo del personaje; un evento de loot con algún ítem baneado por el RuleSet de la campaña se rechaza.

### CU-005-009: Consultar Historial de Eventos (extiende CU-005-001)
- **Actor primario**: DM o Jugador
- **Flujo principal**: El usuario solicita los eventos registrados en una sesión; el sistema los devuelve en orden cronológico con tipo, valor y personajes afectados.
- **Regla**: todos los miembros de la campaña ven todos los eventos de la sesión.

### CU-005-010: Reconstruir Estado tras Reconexión (extiende CU-005-001)
- **Actor primario**: Jugador o DM (cliente que se reconecta)
- **Flujo principal**:
  1. El cliente pierde la conexión WebSocket y luego se reconecta al canal de la sesión.
  2. El cliente consulta por REST la bitácora, el historial de eventos y las fichas de personaje.
  3. El sistema devuelve el estado persistido y el cliente actualiza su vista.
- **Regla**: SQL Server es la única fuente de verdad; el cliente no depende de haber recibido los mensajes de socket.

### CU-005-011: Gestionar Bitácora de Sesión (extiende CU-004-001)
- **Actor primario**: DM (registra entradas de combate/general) / Sistema (registra entradas de acción, CU-005-001) / Jugador y DM (consultan)
- **Descripción**: Permite llevar un historial narrativo y cronológico de lo sucedido en la sesión: entradas de combate y generales redactadas por el DM, entradas de acción generadas automáticamente por CU-005-001, y (opcionalmente) diálogos de NPC guardados desde CU-007-001. `SessionLog` es el registro unificado de "qué pasó y en qué orden"; `SessionEvent` sigue existiendo por separado como el registro puramente mecánico (para cálculos de stats), no narrativo.
- **Incluye**: Registrar Entrada de Combate, Registrar Entrada General, Consultar Bitácora
- **Tipos de entrada (`SessionLog.type`)**: `combat` (narrado por el DM), `general` (narrado por el DM o diálogo de NPC guardado), `action` (generado automáticamente por CU-005-001 al registrarse un `SessionEvent`).
- **Flujo principal**:
  1. El DM redacta una entrada de bitácora (`type`: `combat` o `general`), opcionalmente asociándola a uno o más personajes.
  2. El sistema persiste la entrada (`SessionLog`) con marca de tiempo.
  3. Cualquier miembro de la campaña puede consultar el historial completo de la sesión (combate + general + acción), ordenado cronológicamente.
- **Relación con CU-005-001**: cada `SessionEvent` registrado genera automáticamente una entrada `SessionLog` de tipo `action` (no requiere acción manual del DM).
- **Relación con CU-007-001**: un diálogo de NPC generado mediante IA (Grupo G) puede guardarse manualmente como una entrada de bitácora general, a decisión del DM (no ocurre automáticamente).

---

## 7. Grupo E — Gestión de Enemigos (Pendiente de Implementación)

### CU-009-001 (Core, TBD): Gestionar Enemigos de Campaña
- **Actor primario**: DM
- **Descripción**: Meta general del DM de mantener un catálogo de enemigos/criaturas propio de su campaña para su uso en sesiones de combate.
- **Incluye (TBD)**: CU-009-002 (Crear Enemigo), CU-009-005 (Consultar Enemigos)
- **Extendido por (TBD)**: CU-009-003 (Editar Enemigo), CU-009-004 (Eliminar Enemigo)
- **Estado**: Modelo de datos (`Enemy`) definido; rutas y controlador pendientes de implementación.

---

## 8. Grupo F — Gestión de RuleSets de Campaña

### CU-006-001 (Core): Personalizar RuleSet de Campaña
> Ficha completa (formato de la guía) en [`fichas/ficha-cu-006-001.md`](./fichas/ficha-cu-006-001.md). Diagramas: `uc-cu-006-001`, `robustness-cu-006-001`, `sequence-cu-006-001`, `class-cu-006-001` en `diagrams/`.

- **Actor primario**: DM
- **Descripción**: Meta general del DM de adaptar el sistema de reglas de su campaña a sus necesidades narrativas, sin afectar a otras campañas ni al catálogo base.
- **Incluye**: CU-006-002 (Asignar Sistema de Reglas Base)
- **Extendido por**: CU-006-004 (Modificar Estadística de Item/Hechizo), CU-006-005 (Banear Arma/Hechizo)
- **Implementación**: Strategy (proveedor por sistema de reglas: `DnD5eRuleSetProvider`, futuros `PathfinderRuleSetProvider`, etc.) + Decorator (`CampaignRuleSetDecorator`, capa de overrides por campaña). Ver [`design-patterns.md`](./design-patterns.md).

### CU-006-002: Asignar Sistema de Reglas Base
- **Actor primario**: DM (usualmente ocurre como parte de CU-002-002 Crear Campaña)
- **Flujo principal**: Al crear la campaña, el DM selecciona el `RuleSystem` base (p. ej. "D&D 5e"); el sistema crea el `CampaignRuleSet` asociado, sin overrides iniciales.

### CU-006-004: Modificar Estadística de Item / Hechizo (extiende CU-006-001)
- **Actor primario**: DM
- **Flujo principal**: El DM selecciona un ítem/hechizo del catálogo base y define nuevos valores para uno o más de sus atributos; el sistema crea un `RuleOverride` de tipo `modify_stat` que se aplicará a partir de ese momento dentro de la campaña.

### CU-006-005: Banear Arma / Hechizo (extiende CU-006-001)
- **Actor primario**: DM
- **Flujo principal**: El DM marca un arma o hechizo como no disponible en su campaña; el sistema crea un `RuleOverride` de tipo `ban`. Los intentos de uso/creación de personajes con ese ítem deben ser rechazados o advertidos.

---

## 9. Grupo G — Generación de Diálogo de NPC (IA)

### CU-007-001 (Core): Generar Diálogo de NPC
> Ficha completa (formato de la guía) en [`fichas/ficha-cu-007-001.md`](./fichas/ficha-cu-007-001.md). Diagramas: `uc-cu-007-001`, `robustness-cu-007-001`, `sequence-cu-007-001`, `class-cu-007-001` en `diagrams/`.

- **Actor primario**: DM
- **Descripción**: Permite al DM generar diálogo genérico para un NPC no planificado durante una sesión activa, apoyándose en un servicio externo de IA.
- **Extiende**: CU-004-001 (Gestionar Sesiones de Campaña) — requiere una sesión activa
- **Incluye**: CU-007-003 (Construir Prompt — Blackboard), CU-007-004 (Solicitar Generación al Servicio de IA)
- **Extendido por**: CU-007-005 (Guardar Diálogo en Bitácora General — acción manual, no automática)
- **Flujo principal**:
  1. El DM indica datos básicos del NPC (nombre, tipo/rol, tono deseado).
  2. El sistema envía el contexto de campaña/sesión/NPC al Servicio de Generación de Diálogo (arquitectura Pipes & Filters, con un filtro de construcción de prompt basado en Blackboard).
  3. El servicio devuelve el texto de diálogo generado.
  4. El sistema muestra el diálogo al DM.
- **Flujo alterno**: El DM decide guardar el resultado como entrada de bitácora general (CU-005-011 / CU-007-005) o descartarlo.
- **Implementación**: Ver [`design-patterns.md`](./design-patterns.md) y [`diagrams/component-npc-dialogue-service.puml`](./diagrams/component-npc-dialogue-service.puml).

### CU-007-003: Construir Prompt (Blackboard) (incluido por CU-007-001)
- **Actor primario**: Sistema (Servicio de Generación de Diálogo)
- **Descripción**: Múltiples fuentes de conocimiento (perfil/tono de campaña, datos del NPC, escena/sesión activa, RuleSet activo) aportan información sobre una pizarra compartida hasta ensamblar un prompt completo para el modelo de IA.

### CU-007-004: Solicitar Generación al Servicio de IA (incluido por CU-007-001)
- **Actor primario**: Sistema (Servicio de Generación de Diálogo)
- **Descripción**: Con el prompt ya construido, se invoca al proveedor de IA (LLM) y se recibe, valida y formatea la respuesta antes de devolverla al backend principal.

### CU-007-005: Guardar Diálogo en Bitácora General (extiende CU-007-001)
- **Actor primario**: DM
- **Descripción**: El DM decide manualmente persistir el diálogo generado como una entrada de `SessionLog` (`type = general`), para conservarlo en el historial de la sesión.

---

## 10. Grupo H — Notas de Sesión (caso de uso de apoyo)

### CU-008-001: Gestionar Notas de Sesión (extiende CU-004-001)
- **Actor primario**: DM
- **Actor secundario**: Jugador (solo consulta las notas públicas)
- **Descripción**: El DM mantiene, por sesión, recordatorios breves en dos campos de texto plano: notas **privadas** (solo DM, `notes_dm`) y notas **públicas** (visibles para los jugadores, `notes_players`), y puede trasladarlas a otras sesiones de la campaña para tenerlas presentes en la toma de decisiones.
- **Incluye**: CU-008-002 (Editar Notas), CU-008-004 (Consultar Notas)
- **Extendido por**: CU-008-003 (Transferir Notas a Otra Sesión)
- **Requiere**: CU-001-003 (estar autenticado) y ser DM de la campaña (para editar/transferir)

### CU-008-002: Editar Notas de Sesión (incluido por CU-008-001)
- **Actor primario**: DM
- **Flujo principal**:
  1. El DM escribe o modifica el texto de las notas privadas y/o públicas de una sesión.
  2. El sistema persiste el contenido en la sesión, reemplazando el valor anterior del campo.
- **Regla**: el contenido es texto plano. Los jugadores nunca pueden editar notas.

### CU-008-003: Transferir Notas a Otra Sesión (extiende CU-008-001)
- **Actor primario**: DM
- **Precondición**: La sesión origen y la sesión destino pertenecen a la misma campaña.
- **Flujo principal**:
  1. El DM elige la sesión origen, la sesión destino y qué campo(s) copiar: privadas, públicas o ambas.
  2. El sistema **agrega** (append) el texto del campo origen al final del campo correspondiente de la sesión destino.
  3. El DM puede luego modificar o ampliar el texto copiado en la sesión destino.
- **Regla**: la transferencia es una copia simple; no queda vínculo ni sincronización entre ambas sesiones.
- **Variante**: al crear una nueva sesión (CU-004-002), el sistema ofrece trasladar las notas de la sesión **inmediatamente anterior** de la campaña (por `session_number`); el DM elige qué campo(s) trasladar y, al aceptar, se ejecuta este mismo caso de uso.

### CU-008-004: Consultar Notas de Sesión (incluido por CU-008-001)
- **Actor primario**: DM o Jugador
- **Flujo principal**: El usuario solicita el detalle de una sesión; el sistema devuelve ambos campos (DM) o solo las notas públicas (Jugador).
- **Regla**: el filtrado se realiza en el servidor; un Jugador nunca recibe las notas privadas.

---

## 11. Relaciones entre Grupos y Evolución Futura

- La numeración `CU-CCC-XXX` y la tabla de equivalencias con los IDs anteriores se documentan en [`numbering.md`](./numbering.md).
- Todos los Core Use Cases (CU-002-001, CU-003-001, CU-004-001, CU-009-001, CU-006-001, CU-007-001) **requieren** CU-001-003 (estar autenticado) como precondición transversal.
- CU-003-002 (Crear Personaje) **incluye** CU-003-006 (Consultar Catálogo D&D5e), único punto de integración directa con el catálogo del sistema de reglas externo (sin pasar por la capa de personalización).
- CU-006-001 (Personalizar RuleSet) se relaciona con CU-002-002 (Crear Campaña): toda campaña nueva incluye la asignación de un `RuleSystem` base (CU-006-002) antes de poder personalizarlo.
- CU-007-001 (Generar Diálogo de NPC) **extiende** CU-004-001 (Gestionar Sesiones de Campaña): solo tiene sentido dentro de una sesión activa, y su resultado puede opcionalmente enlazarse a CU-005-011 (Bitácora de Sesión) mediante CU-007-005, sin que ese enlace sea automático.
- CU-004-004 (Ciclo de Vida de Sesión) quedará sujeto a revisión futura para incorporar:
  - *Confirmación de Asistencia* (los jugadores confirman/rechazan su participación antes del inicio). *Reprogramar Sesión* ya está cubierto por CU-004-008.
  - *Gestionar Eventos de Sesión* (CU-005-001), una vez definida su interacción con el ciclo de vida.
- Las decisiones de arquitectura ya acordadas (3 capas Cliente-Servidor, MVC en frontend, sistema estratificado modularizado en backend, servicio externo Pipes & Filters + Blackboard) se documentan en [`architecture.md`](./architecture.md). El resto de los detalles de despliegue se documentarán a medida que se definan.
