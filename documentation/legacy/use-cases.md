# Casos de Uso — DnDManager

## 1. Actores

| Actor | Descripción |
|---|---|
| **Usuario No Autenticado** | Visitante que aún no inició sesión; solo accede a login/registro. |
| **Jugador (Player)** | Usuario autenticado que participa en campañas creando y gestionando sus personajes. |
| **Dungeon Master (DM)** | Usuario autenticado que crea y administra una campaña, sus sesiones y enemigos. |
| **Sistema DnD5e API** | Actor externo (servicio de terceros) que provee catálogos de reglas del juego. |
| **Servicio de Generación de Diálogo (IA)** | Actor externo (microservicio propio, Pipes & Filters + Blackboard) que genera diálogo de NPC a partir de un contexto dado. |

> Nota: DM y Player no son roles globales excluyentes de un usuario, sino roles **por campaña**: un mismo usuario puede ser DM de una campaña y Player de otra.
>
> El mecanismo concreto de autenticación (proveedor, tokens, sesiones) es una **decisión de arquitectura pendiente de definir** y no se detalla en este documento; solo se describe el comportamiento funcional esperado (registro/login por credenciales).

## 2. Organización de los Casos de Uso

Los casos de uso se agrupan en **Casos de Uso Núcleo (Core)**, uno por área funcional, que representan la meta principal del actor. Cada Core UC se apoya en casos de uso más específicos mediante relaciones `<<include>>` (siempre necesarios para cumplir el objetivo) y `<<extend>>` (comportamiento opcional/condicional).

Cada grupo tiene su propio diagrama en `diagrams/`, y los grupos con casos de uso tanto de DM como de Player se separan además en dos diagramas (`-dm` / `-player`) para presentaciones enfocadas en un solo rol:

| Grupo | Core Use Case | Diagrama(s) |
|---|---|---|
| Cuenta de Usuario | UC-A0 Gestionar Cuenta de Usuario | [`diagrams/uc-account.puml`](./diagrams/uc-account.puml) (compartido) |
| Campañas | UC-B0 Administrar Campañas | [`diagrams/uc-campaign-management-dm.puml`](./diagrams/uc-campaign-management-dm.puml) · [`diagrams/uc-campaign-management-player.puml`](./diagrams/uc-campaign-management-player.puml) |
| Personajes | UC-C0 Gestionar Personajes de Usuario | [`diagrams/uc-character-management-dm.puml`](./diagrams/uc-character-management-dm.puml) · [`diagrams/uc-character-management-player.puml`](./diagrams/uc-character-management-player.puml) |
| Sesiones de Juego | UC-D0 Gestionar Sesiones de Campaña | [`diagrams/uc-session-management-dm.puml`](./diagrams/uc-session-management-dm.puml) · [`diagrams/uc-session-management-player.puml`](./diagrams/uc-session-management-player.puml) |
| Enemigos (TBD) | UC-E0 Gestionar Enemigos de Campaña | [`diagrams/uc-enemy-management-dm.puml`](./diagrams/uc-enemy-management-dm.puml) (solo DM) |
| RuleSets | UC-F0 Personalizar RuleSet de Campaña | [`diagrams/uc-ruleset-management-dm.puml`](./diagrams/uc-ruleset-management-dm.puml) (solo DM) |
| Diálogo de NPC (IA) | UC-G0 Generar Diálogo de NPC | [`diagrams/uc-npc-dialogue-dm.puml`](./diagrams/uc-npc-dialogue-dm.puml) (solo DM) |

---

## 3. Grupo A — Cuenta de Usuario

### UC-A0 (Core): Gestionar Cuenta de Usuario
- **Actor primario**: Usuario No Autenticado / Usuario Autenticado
- **Descripción**: Representa la meta general de un usuario de administrar su identidad dentro del sistema.
- **Incluye**: UC-A1 (Registrarse), UC-A2 (Iniciar Sesión)
- **Extendido por**: UC-A3 (Cerrar Sesión — TBD), UC-A4 (Recuperar contraseña — TBD)

### UC-A1: Registrar Usuario
- **Precondición**: El email no está registrado previamente.
- **Flujo principal**:
  1. El usuario completa email, password y nombre en el formulario de registro.
  2. El sistema valida que el email no esté en uso.
  3. El sistema crea la cuenta y el perfil de usuario asociado.
  4. El sistema confirma el registro exitoso.
- **Flujo alterno**: Si el email ya existe, se devuelve un error y no se crea la cuenta.

### UC-A2: Iniciar Sesión
- **Precondición**: El usuario posee credenciales válidas.
- **Flujo principal**:
  1. El usuario ingresa sus credenciales.
  2. El sistema valida las credenciales.
  3. El sistema establece la sesión del usuario y responde con sus datos de perfil.

### UC-A3 (TBD): Cerrar Sesión
- Finaliza la sesión activa del usuario e invalida sus credenciales de acceso vigentes.

### UC-A4 (TBD): Recuperar Contraseña
- Permite a un usuario restablecer su contraseña ante el olvido de la misma.

---

## 4. Grupo B — Gestión de Campañas

### UC-B0 (Core): Administrar Campañas
- **Actor primario**: Jugador / DM
- **Descripción**: Meta general de un usuario de crear, consultar y gestionar el ciclo de vida de sus campañas.
- **Incluye**: UC-B1 (Crear Campaña), UC-B5 (Consultar Campañas)
- **Extendido por**: UC-B2 (Unirse a Campaña), UC-B3 (Abandonar Campaña), UC-B4 (Editar/Eliminar Campaña)
- **Requiere**: UC-A2 (estar autenticado)

### UC-B1: Crear Campaña
- **Actor primario**: Usuario autenticado (pasa a ser DM de la campaña creada)
- **Flujo principal**:
  1. El usuario completa nombre y descripción de la nueva campaña.
  2. El sistema genera un código de invitación único.
  3. El sistema persiste la campaña con el usuario como DM.
  4. El sistema retorna la campaña creada.

### UC-B2: Unirse a una Campaña (extiende UC-B0)
- **Actor primario**: Jugador
- **Precondición**: El jugador posee un código de invitación válido.
- **Flujo principal**:
  1. El jugador ingresa el código de invitación.
  2. El sistema valida el código y agrega al usuario como jugador de la campaña.
- **Flujo alterno**: Código inválido o inexistente → error.

### UC-B3: Abandonar una Campaña (extiende UC-B0)
- **Actor primario**: Jugador (rol `Player` en la campaña)
- **Flujo principal**: El jugador solicita abandonar la campaña; el sistema lo remueve de la lista de jugadores.

### UC-B4: Editar / Eliminar Campaña (extiende UC-B0)
- **Actor primario**: DM (rol `DM` en la campaña)
- **Flujo principal**: El DM actualiza nombre/descripción o elimina la campaña por completo.

### UC-B5: Consultar Campañas y Detalle (incluido por UC-B0)
- **Actor primario**: Jugador o DM
- **Flujo principal**:
  1. El usuario solicita sus campañas o el detalle de una en particular.
  2. El sistema determina su rol en esa campaña y devuelve una vista acorde (el DM ve el detalle completo; el jugador, una vista reducida sin datos sensibles del DM).

---

## 5. Grupo C — Gestión de Personajes

### UC-C0 (Core): Gestionar Personajes de Usuario
- **Actor primario**: Jugador
- **Descripción**: Meta general del jugador de administrar sus fichas de personaje dentro de una campaña.
- **Incluye**: UC-C1 (Crear Personaje), UC-C4 (Consultar Personajes)
- **Extendido por**: UC-C2 (Editar Personaje), UC-C3 (Eliminar Personaje)
- **Requiere**: Ser miembro (`Player`) de la campaña correspondiente

### UC-C1: Crear Personaje
- **Actor primario**: Jugador (rol `Player` en la campaña)
- **Incluye**: UC-C5 (Consultar Catálogo D&D5e)
- **Flujo principal**:
  1. El jugador inicia la creación de un personaje dentro de una campaña.
  2. El sistema consulta la **API DnD5e** para poblar opciones de raza, clase, estadísticas base, traits, habilidades e items.
  3. El jugador completa el formulario (nombre, raza, clase, nivel, stats, equipo, trasfondo).
  4. El sistema valida los datos y persiste el personaje asociado a la campaña y al jugador.

### UC-C2: Editar Personaje (extiende UC-C0)
- **Actor primario**: Jugador (dueño del personaje)
- **Flujo principal**: El jugador modifica los datos de su personaje (stats, equipo, notas, etc.).

### UC-C3: Eliminar Personaje (extiende UC-C0)
- **Actor primario**: Jugador (dueño del personaje)
- **Flujo principal**: El jugador elimina definitivamente un personaje propio.

### UC-C4: Consultar Personajes (incluido por UC-C0)
- **Actor primario**: Jugador o DM
- **Flujo principal**: El usuario consulta sus propios personajes, el detalle de uno puntual, o el listado de personajes de una campaña (visible para todos sus miembros).

### UC-C5: Consultar Catálogo D&D5e (incluido por UC-C1)
- **Actor primario**: Sistema (en representación del Jugador)
- **Flujo principal**: El sistema obtiene desde la API DnD5e las razas, clases, estadísticas, traits, habilidades e items disponibles para la creación/edición de un personaje.

---

## 6. Grupo D — Gestión de Sesiones de Juego

### UC-D0 (Core): Gestionar Sesiones de Campaña
- **Actor primario**: DM (con participación de Jugadores)
- **Descripción**: Meta general del DM de planificar y conducir las sesiones de juego de su campaña.
- **Incluye**: UC-D1 (Crear Sesión), UC-D5 (Consultar Sesiones)
- **Extendido por**: UC-D2 (Unirse/Abandonar Sesión), UC-D3 (Gestionar Ciclo de Vida de Sesión), UC-D4 (Agregar Notas a Sesión)
- **Requiere**: Ser DM de la campaña (para crear/administrar) o Jugador miembro (para unirse/consultar)

### UC-D1: Crear Sesión
- **Actor primario**: DM
- **Flujo principal**: El DM define título, descripción, número de sesión y fecha de inicio; el sistema persiste la sesión en estado `planned`.

### UC-D2: Unirse / Abandonar Sesión (extiende UC-D0)
- **Actor primario**: Jugador (participante de la campaña)
- **Flujo principal**: El jugador se une o abandona una sesión puntual, actualizando la lista de participantes.

### UC-D3: Gestionar Ciclo de Vida de la Sesión (extiende UC-D0)
- **Actor primario**: DM
- **Flujo principal**: El DM inicia (`planned → ongoing`), pausa (`ongoing → paused`) y finaliza (`→ completed`) la sesión.
- **Nota**: Este caso de uso se ampliará a futuro para incorporar variantes como *Reprogramar Sesión* y *Confirmación de Asistencia* (ver sección 8).

### UC-D4: Agregar Notas a Sesión (extiende UC-D0)
- **Actor primario**: DM
- **Flujo principal**: El DM registra notas privadas (solo DM) o notas visibles para los jugadores.

### UC-D5: Consultar Sesiones y Detalle (incluido por UC-D0)
- **Actor primario**: Jugador o DM
- **Flujo principal**: Se consulta el listado de sesiones de una campaña o el detalle de una sesión, filtrando las notas del DM si el solicitante es un jugador.

### UC-D6: Registrar Evento de Sesión (Core, extiende UC-D0)
- **Actor primario**: DM
- **Actor secundario**: Jugador (receptor en tiempo real)
- **Descripción**: El DM registra un evento mecánico (`damage`, `healing`, `xp`, `loot`, `custom`) durante una sesión activa, afectando a uno o varios personajes. El evento (a) se persiste como `SessionEvent` (el cambio de estado en sí: valor numérico, payload), (b) se propaga en tiempo real a todos los jugadores conectados a la sesión vía WebSocket para que vean la actualización de sus personajes al instante, y (c) queda registrado automáticamente en la bitácora de sesión (`SessionLog`, `type = "action"`) para preservar el orden cronológico de lo ocurrido, junto a las entradas de combate/generales y los diálogos de NPC guardados.
- **Incluye**: Difundir Evento en Tiempo Real, Registrar Entrada de Acción en Bitácora
- **Flujo principal**:
  1. El DM registra un evento sobre uno o más personajes (p. ej. "Thoren recibe 12 de daño").
  2. El sistema persiste el `SessionEvent` (y sus referencias en `SessionEventCharacter`).
  3. El sistema emite el evento por WebSocket al canal de la sesión; los clientes de los jugadores afectados actualizan la ficha del personaje sin recargar.
  4. El sistema crea automáticamente una entrada de `SessionLog` (`type = "action"`) describiendo el evento, para que quede en el historial junto con el resto de la bitácora.
- **Nota de diseño**: WebSocket es únicamente el canal de **entrega en tiempo real**; no es la fuente de verdad. La fuente de verdad son `SessionEvent` (cambio mecánico) y `SessionLog` (historial narrativo/cronológico) en SQL Server. Si un cliente se desconecta, al reconectar puede reconstruir el estado consultando la bitácora (UC-D7) y las fichas de personaje, no depende de haber recibido el mensaje de socket.

### UC-D7: Gestionar Bitácora de Sesión (extiende UC-D0)
- **Actor primario**: DM (registra entradas de combate/general) / Sistema (registra entradas de acción, UC-D6) / Jugador y DM (consultan)
- **Descripción**: Permite llevar un historial narrativo y cronológico de lo sucedido en la sesión: entradas de combate y generales redactadas por el DM, entradas de acción generadas automáticamente por UC-D6, y (opcionalmente) diálogos de NPC guardados desde UC-G0. `SessionLog` es el registro unificado de "qué pasó y en qué orden"; `SessionEvent` sigue existiendo por separado como el registro puramente mecánico (para cálculos de stats), no narrativo.
- **Incluye**: Registrar Entrada de Combate, Registrar Entrada General, Consultar Bitácora
- **Tipos de entrada (`SessionLog.type`)**: `combat` (narrado por el DM), `general` (narrado por el DM o diálogo de NPC guardado), `action` (generado automáticamente por UC-D6 al registrarse un `SessionEvent`).
- **Flujo principal**:
  1. El DM redacta una entrada de bitácora (`type`: `combat` o `general`), opcionalmente asociándola a uno o más personajes.
  2. El sistema persiste la entrada (`SessionLog`) con marca de tiempo.
  3. Cualquier miembro de la campaña puede consultar el historial completo de la sesión (combate + general + acción), ordenado cronológicamente.
- **Relación con UC-D6**: cada `SessionEvent` registrado genera automáticamente una entrada `SessionLog` de tipo `action` (no requiere acción manual del DM).
- **Relación con UC-G0**: un diálogo de NPC generado mediante IA (Grupo G) puede guardarse manualmente como una entrada de bitácora general, a decisión del DM (no ocurre automáticamente).

---

## 7. Grupo E — Gestión de Enemigos (Pendiente de Implementación)

### UC-E0 (Core, TBD): Gestionar Enemigos de Campaña
- **Actor primario**: DM
- **Descripción**: Meta general del DM de mantener un catálogo de enemigos/criaturas propio de su campaña para su uso en sesiones de combate.
- **Incluye (TBD)**: UC-E1 (Crear Enemigo), UC-E4 (Consultar Enemigos)
- **Extendido por (TBD)**: UC-E2 (Editar Enemigo), UC-E3 (Eliminar Enemigo)
- **Estado**: Modelo de datos (`Enemy`) definido; rutas y controlador pendientes de implementación.

---

## 8. Grupo F — Gestión de RuleSets de Campaña

### UC-F0 (Core): Personalizar RuleSet de Campaña
- **Actor primario**: DM
- **Descripción**: Meta general del DM de adaptar el sistema de reglas de su campaña a sus necesidades narrativas, sin afectar a otras campañas ni al catálogo base.
- **Incluye**: UC-F1 (Asignar Sistema de Reglas Base)
- **Extendido por**: UC-F2 (Modificar Estadística de Item/Hechizo), UC-F3 (Banear Arma/Hechizo)
- **Implementación**: Strategy (proveedor por sistema de reglas: `DnD5eRuleSetProvider`, futuros `PathfinderRuleSetProvider`, etc.) + Decorator (`CampaignRuleSetDecorator`, capa de overrides por campaña). Ver [`design-patterns.md`](./design-patterns.md).

### UC-F1: Asignar Sistema de Reglas Base
- **Actor primario**: DM (usualmente ocurre como parte de UC-B1 Crear Campaña)
- **Flujo principal**: Al crear la campaña, el DM selecciona el `RuleSystem` base (p. ej. "D&D 5e"); el sistema crea el `CampaignRuleSet` asociado, sin overrides iniciales.

### UC-F2: Modificar Estadística de Item / Hechizo (extiende UC-F0)
- **Actor primario**: DM
- **Flujo principal**: El DM selecciona un ítem/hechizo del catálogo base y define nuevos valores para uno o más de sus atributos; el sistema crea un `RuleOverride` de tipo `modify_stat` que se aplicará a partir de ese momento dentro de la campaña.

### UC-F3: Banear Arma / Hechizo (extiende UC-F0)
- **Actor primario**: DM
- **Flujo principal**: El DM marca un arma o hechizo como no disponible en su campaña; el sistema crea un `RuleOverride` de tipo `ban`. Los intentos de uso/creación de personajes con ese ítem deben ser rechazados o advertidos.

---

## 9. Grupo G — Generación de Diálogo de NPC (IA)

### UC-G0 (Core): Generar Diálogo de NPC
- **Actor primario**: DM
- **Descripción**: Permite al DM generar diálogo genérico para un NPC no planificado durante una sesión activa, apoyándose en un servicio externo de IA.
- **Extiende**: UC-D0 (Gestionar Sesiones de Campaña) — requiere una sesión activa
- **Incluye**: UC-G1 (Construir Prompt — Blackboard), UC-G2 (Solicitar Generación al Servicio de IA)
- **Extendido por**: UC-G3 (Guardar Diálogo en Bitácora General — acción manual, no automática)
- **Flujo principal**:
  1. El DM indica datos básicos del NPC (nombre, tipo/rol, tono deseado).
  2. El sistema envía el contexto de campaña/sesión/NPC al Servicio de Generación de Diálogo (arquitectura Pipes & Filters, con un filtro de construcción de prompt basado en Blackboard).
  3. El servicio devuelve el texto de diálogo generado.
  4. El sistema muestra el diálogo al DM.
- **Flujo alterno**: El DM decide guardar el resultado como entrada de bitácora general (UC-D7 / UC-G3) o descartarlo.
- **Implementación**: Ver [`design-patterns.md`](./design-patterns.md) y [`diagrams/component-npc-dialogue-service.puml`](./diagrams/component-npc-dialogue-service.puml).

### UC-G1: Construir Prompt (Blackboard) (incluido por UC-G0)
- **Actor primario**: Sistema (Servicio de Generación de Diálogo)
- **Descripción**: Múltiples fuentes de conocimiento (perfil/tono de campaña, datos del NPC, escena/sesión activa, RuleSet activo) aportan información sobre una pizarra compartida hasta ensamblar un prompt completo para el modelo de IA.

### UC-G2: Solicitar Generación al Servicio de IA (incluido por UC-G0)
- **Actor primario**: Sistema (Servicio de Generación de Diálogo)
- **Descripción**: Con el prompt ya construido, se invoca al proveedor de IA (LLM) y se recibe, valida y formatea la respuesta antes de devolverla al backend principal.

### UC-G3: Guardar Diálogo en Bitácora General (extiende UC-G0)
- **Actor primario**: DM
- **Descripción**: El DM decide manualmente persistir el diálogo generado como una entrada de `SessionLog` (`type = general`), para conservarlo en el historial de la sesión.

---

## 10. Relaciones entre Grupos y Evolución Futura

- Todos los Core Use Cases (UC-B0, UC-C0, UC-D0, UC-E0, UC-F0, UC-G0) **requieren** UC-A2 (estar autenticado) como precondición transversal.
- UC-C1 (Crear Personaje) **incluye** UC-C5 (Consultar Catálogo D&D5e), único punto de integración directa con el catálogo del sistema de reglas externo (sin pasar por la capa de personalización).
- UC-F0 (Personalizar RuleSet) se relaciona con UC-B1 (Crear Campaña): toda campaña nueva incluye la asignación de un `RuleSystem` base (UC-F1) antes de poder personalizarlo.
- UC-G0 (Generar Diálogo de NPC) **extiende** UC-D0 (Gestionar Sesiones de Campaña): solo tiene sentido dentro de una sesión activa, y su resultado puede opcionalmente enlazarse a UC-D7 (Bitácora de Sesión) mediante UC-G3, sin que ese enlace sea automático.
- UC-D3 (Ciclo de Vida de Sesión) quedará sujeto a revisión futura para incorporar:
  - *Reprogramar Sesión* (cambio de fecha con posible renotificación a participantes).
  - *Confirmación de Asistencia* (los jugadores confirman/rechazan su participación antes del inicio).
  - *Registrar Evento de Sesión* (UC-D6), una vez definida su interacción con el ciclo de vida.
- Las decisiones de arquitectura ya acordadas (3 capas Cliente-Servidor, MVC en frontend, sistema estratificado modularizado en backend, servicio externo Pipes & Filters + Blackboard) se documentan en [`architecture.md`](./architecture.md). El resto de los detalles de despliegue se documentarán a medida que se definan.
