# Modelo de Dominio — DnDManager

Entidades principales (modeladas como tablas relacionales en **SQL Server**):

- **User**: identidad de la aplicación. Gestiona sus propias credenciales (email + password); el mecanismo concreto de autenticación se definirá como decisión de arquitectura.
- **Campaign**: agrega un DM (`dm_user_id`), una lista de jugadores (tabla `CampaignPlayer`), personajes y sesiones. Posee un código de invitación único.
- **CampaignPlayer**: tabla intermedia que resuelve la relación muchos-a-muchos entre `User` y `Campaign` para los jugadores de una campaña.
- **Character**: ficha de personaje jugable, perteneciente a un `owner_user_id` dentro de una `Campaign`.
- **CharacterSkill**: tabla intermedia clave-valor para las habilidades de un personaje.
- **Session**: instancia de juego dentro de una campaña, con estado (`planned`, `ongoing`, `paused`, `completed`), participantes y eventos.
- **SessionParticipant**: tabla intermedia entre `User` y `Session` para los jugadores participantes.
- **SessionEvent**: suceso ocurrido durante una sesión (daño, curación, XP, loot, custom) que afecta a uno o más personajes.
- **SessionEventCharacter**: tabla intermedia entre `SessionEvent` y `Character` (un evento puede afectar a varios personajes).
- **Enemy**: criatura/NPC gestionado por el DM, asociado a una campaña.
- **RuleSystem**: sistema de reglas base ("manual"), p. ej. "D&D 5e" o, a futuro, "Pathfinder 2e". Abstrae el origen del catálogo (hoy: integración con la API DnD5e).
- **CampaignRuleSet**: instancia del `RuleSystem` activa para una campaña puntual (relación 1:1 con `Campaign`), que actúa como capa de personalización del DM.
- **RuleOverride**: personalización concreta dentro de un `CampaignRuleSet` (banear un arma/hechizo, modificar una estadística de un item), aplicada mediante el patrón Decorator (ver [`design-patterns.md`](./design-patterns.md)).
- **SessionLog**: entrada de bitácora de una sesión (`type`: `combat` | `general` | `action`) que registra la narrativa/historia de lo sucedido en orden cronológico. Las entradas `combat`/`general` son redactadas manualmente por el DM; las entradas `action` se generan **automáticamente** cada vez que se registra un `SessionEvent` (vía `source_event_id`), de modo que la bitácora conserva un registro completo y ordenado de todo lo ocurrido en la sesión (acciones mecánicas, narrativa de combate, narrativa general y diálogos de NPC guardados).
- **SessionLogCharacter**: tabla intermedia entre `SessionLog` y `Character` (una entrada de bitácora puede referenciar a varios personajes involucrados).

Ver el diagrama entidad-relación completo en [`diagrams/er-diagram.puml`](./diagrams/er-diagram.puml).

## Relaciones clave

- `User (1) --- (N) Campaign` como DM (`Campaign.dm_user_id`)
- `User (N) --- (N) Campaign` como jugador, vía `CampaignPlayer`
- `Campaign (1) --- (N) Character`
- `Campaign (1) --- (N) Session`
- `Campaign (1) --- (N) Enemy`
- `Campaign (1) --- (1) CampaignRuleSet`
- `RuleSystem (1) --- (N) CampaignRuleSet`
- `CampaignRuleSet (1) --- (N) RuleOverride`
- `Session (1) --- (N) SessionEvent`
- `Session (1) --- (N) SessionLog`
- `SessionEvent (1) --- (0..N) SessionLog` (un `SessionEvent` origina, como máximo, una entrada `SessionLog` de tipo `action`, vía `source_event_id`)
- `SessionEvent (N) --- (N) Character`, vía `SessionEventCharacter`
- `SessionLog (N) --- (N) Character`, vía `SessionLogCharacter`
- `Character (N) --- (1) User` (owner)

## Notas

- Todas las claves foráneas remiten a claves primarias `id` (`INT`) de tipo entero auto-incremental, propio de un modelo relacional en SQL Server.
- Las relaciones muchos-a-muchos (jugadores de campaña, participantes de sesión, personajes afectados por un evento o referenciados en una bitácora) se resuelven mediante tablas intermedias en lugar de arreglos embebidos, a diferencia del modelo documental previamente considerado.
- El acceso/aplicación de `RuleOverride` sobre el `RuleSystem` base es responsabilidad de la capa de negocio (Strategy + Decorator), no una relación de datos adicional: los overrides se leen y se aplican en tiempo de ejecución sobre las respuestas del proveedor de reglas correspondiente.
- La generación de diálogo de NPC (ver `use-cases.md`, Grupo G) es una operación **no persistida por defecto**: el DM decide manualmente si desea guardar el resultado como una entrada de `SessionLog` (`type = general`).
- Registrar un `SessionEvent` (UC-D6) **sí** genera automáticamente una entrada `SessionLog` (`type = action`): a diferencia del diálogo de NPC, este registro no requiere decisión manual del DM, ya que forma parte del historial cronológico obligatorio de la sesión. La difusión en tiempo real vía WebSocket es un mecanismo de entrega adicional, no la fuente de verdad (ver `architecture.md`, sección 3).
