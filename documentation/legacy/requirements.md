# Requisitos del Sistema — DnDManager

## 1. Descripción General

DnDManager es una aplicación web que permite a grupos de jugadores de rol de mesa gestionar campañas, sesiones de juego y personajes. Aunque el catálogo de reglas soportado hoy es **D&D 5e**, el sistema está pensado para admitir a futuro otros sistemas de juego de rol de mesa (Pathfinder u otros) mediante un modelo de **RuleSet** desacoplado del motor. Un usuario puede actuar como **Dungeon Master (DM)** de una campaña o como **Jugador (Player)** dentro de ella.

## 2. Requisitos Funcionales

### 2.1 Autenticación y Usuarios
- RF-01: El sistema debe permitir el registro de un usuario nuevo (email, password, displayName), persistiendo su cuenta de forma propia (sin depender de un proveedor de identidad externo).
- RF-02: El sistema debe permitir el login de un usuario mediante validación de credenciales (email + password) contra los datos persistidos.
- RF-03: El sistema debe soportar roles de usuario a nivel global (`user`, `admin`) — *(pendiente de uso completo, actualmente reservado para futura administración)*.
- RF-04 (TBD): El sistema debe permitir cerrar sesión (logout) y refrescar/invalidar credenciales de acceso.

> El mecanismo concreto de autenticación (esquema de tokens, hashing, expiración de sesión, etc.) es una decisión de arquitectura pendiente de definir; no se prescribe ningún proveedor o librería específica en este documento.

### 2.2 Gestión de Campañas
- RF-05: Un usuario autenticado puede crear una campaña, convirtiéndose automáticamente en su DM.
- RF-06: El sistema debe generar un código de invitación único (`inviteCode`) por campaña.
- RF-07: Un usuario puede unirse a una campaña existente ingresando el código de invitación, pasando a formar parte de `players`.
- RF-08: Un jugador puede abandonar una campaña de la que forma parte.
- RF-09: El DM puede actualizar los datos de su campaña (nombre, descripción).
- RF-10: El DM puede eliminar su campaña.
- RF-11: Un usuario puede listar las campañas en las que participa (como DM o como Player).
- RF-12: El sistema debe devolver el detalle de una campaña filtrando información sensible (p. ej. notas del DM) según el rol del solicitante (DM ve todo, Player ve una vista reducida).

### 2.3 Gestión de Personajes
- RF-13: Un jugador (con rol `Player` en la campaña) puede crear un personaje asociado a una campaña, incluyendo raza, clase, nivel, estadísticas (STR/DEX/CON/INT/WIS/CHA), HP, AC, habilidades, equipo y trasfondo.
- RF-14: Un usuario puede consultar el detalle de un personaje y la lista de personajes propios.
- RF-15: Un usuario puede actualizar o eliminar sus propios personajes.
- RF-16: El sistema debe permitir listar todos los personajes de una campaña (visible para sus miembros).
- RF-17 (integración externa): El sistema debe integrarse con la API pública **DnD5e** para obtener catálogos de razas, clases, estadísticas base, traits, habilidades, items y descripciones al momento de crear un personaje.

### 2.4 Gestión de Sesiones de Juego
- RF-18: El DM puede crear sesiones de juego dentro de una campaña (título, descripción, fecha de inicio/fin, número de sesión).
- RF-19: Un jugador puede unirse o abandonar una sesión de juego como participante.
- RF-20: El DM puede controlar el ciclo de vida de una sesión: iniciar (`start`), pausar (`pause`) y finalizar (`end`), transicionando entre los estados `planned → ongoing → paused/completed`.
- RF-21: El DM puede agregar notas a una sesión, diferenciando notas privadas (`notesDM`) de notas visibles para jugadores (`notesPlayers`).
- RF-22: El sistema debe ocultar las notas del DM (`notesDM`) al serializar sesiones para jugadores.
- RF-23: Un usuario puede consultar el listado de sesiones de una campaña y el detalle de una sesión puntual.
- RF-24: El DM debe poder registrar eventos durante una sesión (daño, curación, XP, loot, eventos personalizados) que afectan a uno o varios personajes (`SessionEvent`).
- RF-24a: Al registrar un `SessionEvent`, el sistema debe difundirlo en tiempo real (WebSocket, canal por sesión) a los jugadores conectados, de modo que vean la ficha de su personaje actualizarse sin recargar la página.
- RF-24b: El sistema debe permitir registrar entradas de **bitácora de sesión** (`SessionLog`), diferenciando entradas de tipo `combat`, `general` y `action`, opcionalmente asociadas a uno o más personajes, para mantener un historial narrativo y cronológico de lo sucedido.
- RF-24c: Cualquier miembro de la campaña debe poder consultar la bitácora completa (combate + general + acción) de una sesión, ordenada cronológicamente.
- RF-24d: Cada `SessionEvent` registrado debe generar automáticamente una entrada de bitácora (`SessionLog`, `type = action`), sin requerir una acción manual adicional del DM, para que la bitácora refleje el orden completo de lo ocurrido.

### 2.5 Gestión de Enemigos
- RF-25 (TBD): El DM debe poder crear y gestionar enemigos/criaturas asociados a una campaña (nombre, tipo, challenge rating, HP, AC, atributos, habilidades, resistencias, inmunidades, acciones y loot). Modelo `Enemy` definido; endpoints y controlador pendientes de implementación.

### 2.6 Gestión de RuleSets
- RF-29: Toda campaña debe tener asignado un **RuleSystem** (sistema de reglas base, p. ej. "D&D 5e"), definido al momento de crearla.
- RF-30: El DM debe poder personalizar el RuleSet de su campaña, mediante **RuleOverride**, para:
  - Modificar una o más estadísticas de un ítem/hechizo (`modify_stat`).
  - Banear un arma o hechizo, impidiendo su uso dentro de la campaña (`ban`).
- RF-31: Las personalizaciones (`RuleOverride`) deben aplicarse únicamente dentro de la campaña donde fueron definidas, sin afectar el catálogo base ni otras campañas.
- RF-32: El sistema debe soportar agregar nuevos sistemas de reglas (más allá de D&D 5e) sin requerir cambios en el código de los sistemas ya soportados (ver `design-patterns.md`, Strategy).

### 2.7 Generación de Diálogo de NPC (IA)
- RF-33: El DM debe poder generar diálogo genérico para un NPC no planificado, durante una sesión activa, indicando datos básicos del NPC (nombre, tipo/rol, tono deseado).
- RF-34: El sistema debe delegar la generación del diálogo en un servicio externo especializado (arquitectura Pipes & Filters con un filtro de construcción de prompt basado en Blackboard), sin bloquear al resto del backend ante latencia o fallos de dicho servicio.
- RF-35: El resultado generado **no se persiste automáticamente**; el DM debe decidir explícitamente si desea guardarlo como una entrada de bitácora general (`SessionLog`, `type = general`).

### 2.8 Frontend / Experiencia de Usuario
- RF-26: La aplicación debe proteger rutas privadas (campañas, personajes, sesiones) exigiendo sesión activa (`PrivateRoute`), redirigiendo a `/login` si no la hay.
- RF-27: La aplicación debe ofrecer páginas dedicadas para: login, registro, home, listado/detalle/alta/unión de campañas, listado de personajes por campaña, alta/edición/detalle de personajes, alta/detalle de sesiones, bitácora de sesión y generación de diálogo de NPC.
- RF-28: El estado de autenticación debe manejarse de forma global mediante Redux Toolkit (`authSlice`).

## 3. Requisitos No Funcionales

- RNF-01 (Seguridad): Toda ruta protegida del backend debe validar la sesión/credencial del usuario (`auth.middleware`) y resolver el usuario de contexto (`userContext.middleware`) antes de continuar. El mecanismo concreto de autenticación queda sujeto a una decisión de arquitectura pendiente.
- RNF-02 (Autorización): El acceso a operaciones sobre campañas/sesiones debe validarse según el rol del usuario en esa campaña puntual (`DM` o `Player`) mediante `campaignRole.middleware`, independientemente del rol global.
- RNF-03 (Validación): Los payloads de entrada deben validarse contra esquemas definidos (`*.schema.ts`) mediante middleware de validación antes de llegar al controlador.
- RNF-04 (Persistencia): Los datos deben persistirse en una base de datos relacional (**SQL Server**), con relaciones por clave foránea entre Usuarios, Campañas, Sesiones, Personajes, Enemigos, Eventos, RuleSets y Bitácoras, incluyendo tablas intermedias para relaciones muchos-a-muchos (p. ej. jugadores de una campaña, participantes de una sesión, personajes referenciados en una bitácora).
- RNF-05 (Arquitectura): El sistema sigue una arquitectura general de **3 capas Cliente-Servidor** (Frontend → Backend → Base de Datos). El backend implementa un **Sistema Estratificado modularizado** (`Routes → Controller → Service → Repository`) organizado por módulos de dominio (`auth`, `campaign`, `character`, `session`, `enemy`, `ruleset`, `npc-dialogue`, y a futuro `event`/`session-log`). El frontend implementa **MVC** (View: páginas/componentes; Controller: hooks/manejadores de eventos; Model: Redux store + cliente API). Ver [`architecture.md`](./architecture.md).
- RNF-05b (Diseño): La personalización de RuleSet por campaña debe implementarse combinando **Strategy** (un proveedor de reglas por sistema de juego) y **Decorator** (capa de overrides por campaña que envuelve al proveedor base), de forma que agregar un nuevo sistema de reglas no requiera modificar los ya existentes. Ver [`design-patterns.md`](./design-patterns.md).
- RNF-05c (Diseño): La generación de diálogo de NPC debe implementarse como un servicio externo con arquitectura **Pipes & Filters**, resolviendo la construcción del prompt mediante el patrón **Blackboard**. Ver [`design-patterns.md`](./design-patterns.md).
- RNF-05d (Tiempo Real): La difusión de eventos de sesión (`SessionEvent`) a los jugadores conectados debe realizarse vía **WebSocket** (canal por sesión), como mecanismo de entrega adicional al ciclo REST; SQL Server permanece como única fuente de verdad, de modo que un cliente pueda reconstruir el estado vía REST/bitácora ante una desconexión.
- RNF-06 (Frontend): El frontend debe ser una SPA basada en componentes reutilizables, con manejo de estado global centralizado (Redux) y ruteo declarativo (`react-router-dom`).
- RNF-07 (Mantenibilidad): El código debe estar tipado íntegramente con TypeScript tanto en frontend como en backend.
- RNF-08 (Escalabilidad): El diseño modular por dominio debe permitir agregar nuevos módulos (p. ej. `enemy`, `event`, `ruleset`, `npc-dialogue`) sin afectar a los existentes.
- RNF-09 (Interoperabilidad): La integración con servicios externos (API DnD5e, Servicio de Generación de Diálogo) no debe bloquear la disponibilidad del sistema ante caídas o alta latencia de dichos servicios (manejo de errores/fallback esperado).
- RNF-10 (Usabilidad): Estilos consistentes mediante TailwindCSS y layout común (`AppLayout`) para todas las vistas autenticadas.

## 4. Restricciones

- El sistema depende de servicios de terceros: **DnD5e API** (catálogo de reglas del juego) y, a futuro, un **Servicio de Generación de Diálogo (IA)** propio, desplegado por separado.
- La base de datos utilizada es **SQL Server** (relacional).
- Las decisiones de despliegue, mecanismo concreto de autenticación y ORM/driver de acceso a SQL Server se discutirán y documentarán en una etapa posterior (ver `architecture.md`, sección "Pendiente de Definición").

## 5. Glosario

| Término | Definición |
|---|---|
| **Campaña (Campaign)** | Partida de rol de largo plazo gestionada por un DM, con jugadores, personajes y sesiones asociadas. |
| **DM (Dungeon Master)** | Usuario que dirige la campaña; rol con permisos elevados dentro de esa campaña. |
| **Player** | Usuario miembro de una campaña que participa con uno o más personajes. |
| **Sesión (Session)** | Instancia de juego dentro de una campaña, con estado propio y notas. |
| **Personaje (Character)** | Ficha de personaje jugable perteneciente a un jugador dentro de una campaña. |
| **Enemigo (Enemy)** | Criatura/NPC antagonista gestionado por el DM dentro de una campaña. |
| **Evento (Event / SessionEvent)** | Registro de un suceso mecánico dentro de una sesión (daño, curación, XP, loot, custom) que afecta a personajes. |
| **RuleSystem** | Sistema de reglas base de un juego de rol de mesa (p. ej. "D&D 5e"), independiente de cualquier campaña. |
| **CampaignRuleSet** | Instancia de un `RuleSystem` asociada a una campaña puntual, capaz de contener personalizaciones del DM. |
| **RuleOverride** | Personalización concreta (ban o modificación de estadística) aplicada sobre un `CampaignRuleSet`. |
| **Bitácora de Sesión (SessionLog)** | Entrada de historial narrativo y cronológico de una sesión (`combat`, `general` o `action`); las entradas `action` se generan automáticamente al registrar un `SessionEvent`. |
| **Diálogo de NPC** | Texto de diálogo generado para un NPC no planificado, mediante un servicio externo de IA. |
