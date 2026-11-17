# Requisitos del Sistema — DnDManager

> Los requisitos se organizan en cinco categorías: Funcionales (RF), No Funcionales (RNF), de Dominio (RD), de Sistema e Interfaces (RS) y de Entorno (RE). Todos los requisitos de la versión anterior se conservan. Los marcados **(nuevo)** surgieron del diseño de los casos de uso; **(TBD)** son requisitos aún sin implementar.
> Los IDs se renumeran por categoría; la sección 8 contiene la tabla de equivalencias con los IDs anteriores.

## 1. Descripción General

DnDManager es una aplicación web que permite a grupos de jugadores de rol de mesa gestionar campañas, sesiones de juego y personajes. Aunque el catálogo de reglas soportado hoy es **D&D 5e**, el sistema está pensado para admitir a futuro otros sistemas de juego de rol de mesa (Pathfinder u otros) mediante un modelo de **RuleSet** desacoplado del motor. Un usuario puede actuar como **Dungeon Master (DM)** de una campaña o como **Jugador (Player)** dentro de ella.

## 2. Requisitos Funcionales (RF)

### 2.1 Cuenta de usuario
- RF-001: Registrar un usuario nuevo (email, password, displayName) con cuenta propia, sin proveedor de identidad externo.
- RF-002: Iniciar sesión mediante email y password.
- RF-003: Roles globales de usuario (`user`, `admin`). Reservado para tareas de administración del sistema.
- RF-004: Cerrar sesión e invalidar credenciales de acceso.
- RF-005: Recuperar contraseña.

### 2.2 Campañas
- RF-006: Un usuario autenticado crea una campaña y pasa a ser su DM.
- RF-007: El sistema genera un código de invitación único por campaña.
- RF-008: Un usuario se une a una campaña ingresando el código de invitación.
- RF-009: Un jugador abandona una campaña de la que forma parte.
- RF-010: El DM edita el nombre y la descripción de su campaña.
- RF-011: El DM elimina su campaña.
- RF-012: Un usuario lista las campañas en las que participa (como DM o Player).
- RF-013: El detalle de una campaña se devuelve filtrado según el rol del solicitante (el DM ve todo; el Player, una vista reducida).
- RF-014: El DM consulta y regenera el código de invitación de su campaña.
- RF-015: El DM remueve a un jugador de su campaña.
- RF-016: Al crear la campaña se asigna un sistema de reglas base (RuleSystem).

### 2.3 Personajes
- RF-017: Un jugador crea un personaje en una campaña (raza, clase, nivel, estadísticas, HP, AC, habilidades, equipo, trasfondo).
- RF-018: Un usuario consulta el detalle de un personaje y la lista de sus personajes.
- RF-019: Un usuario actualiza o elimina sus propios personajes.
- RF-020: Los miembros de una campaña listan todos los personajes de la campaña.
- RF-021: Al crear o editar un personaje, el sistema ofrece el catálogo de razas, clases, estadísticas, traits, habilidades e ítems.

### 2.4 Sesiones
- RF-022: El DM crea sesiones en una campaña (título, descripción, número de sesión). La fecha de inicio es opcional al crear.
- RF-023: Un jugador se une o abandona una sesión como participante.
- RF-024: El DM inicia, reanuda, pausa y finaliza una sesión (`planned → ongoing → paused/completed`).
- RF-025: Al iniciar o reanudar, el sistema compara el día de la acción con `start_date`: mismo día, no modifica la fecha; día distinto, prevalece el momento real de inicio.
- RF-026: El DM edita las notas de la sesión (privadas y públicas).
- RF-027: El DM transfiere las notas (privadas, públicas o ambas) a otra sesión de la misma campaña; el sistema ofrece trasladar las de la sesión inmediatamente anterior al crear una sesión nueva.
- RF-028: El sistema oculta las notas privadas a los jugadores.
- RF-029: Un usuario consulta el listado de sesiones de una campaña y el detalle de una sesión.
- RF-030: El DM propone fechas para una sesión y quita propuestas mientras no haya una fecha confirmada.
- RF-031: Cada jugador vota sí, no o tal vez en cada fecha propuesta y puede cambiar su voto hasta la confirmación.
- RF-032: Los miembros ven los votos individuales y los totales por fecha; el sistema sugiere una fecha.
- RF-033: El DM confirma una fecha propuesta, que se guarda como fecha de inicio de la sesión.
- RF-034: El DM reprograma una sesión `planned` o `paused` fijando una nueva fecha de inicio.

### 2.5 Eventos y bitácora
- RF-035: El DM registra eventos de sesión (daño, curación, XP, loot, personalizado) sobre uno, varios o todos los personajes de la campaña.
- RF-036: Al registrar un evento, el sistema lo difunde en tiempo real a los jugadores conectados a la sesión.
- RF-037: El DM redacta entradas de bitácora de tipo `combat` y `general`, opcionalmente asociadas a personajes.
- RF-038: Los miembros de la campaña consultan la bitácora completa de una sesión en orden cronológico.
- RF-039: Cada evento registrado genera automáticamente una entrada de bitácora de tipo `action`.
- RF-040: Los miembros de la campaña consultan el historial de eventos de una sesión.
- RF-041: Un cliente que se reconecta reconstruye el estado de la sesión consultando bitácora, eventos y fichas.

### 2.6 Enemigos
- RF-042: El DM gestiona enemigos de la campaña (nombre, tipo, challenge rating, HP, AC, atributos, resistencias, acciones, loot).

### 2.7 RuleSets
- RF-043: El DM modifica estadísticas de un ítem o hechizo dentro de su campaña (`modify_stat`).
- RF-044: El DM banea un arma, hechizo o categoría (p. ej. magia) dentro de su campaña (`ban`).
- RF-045: El DM consulta el RuleSet efectivo de su campaña (reglas base más overrides).
- RF-046: El DM quita un override existente.
- RF-047: Los overrides rigen solo en la campaña donde se definieron.

### 2.8 Diálogo de NPC
- RF-048: Durante una sesión en curso, el DM define los parámetros del NPC (raza, clase, rasgos de estado) y una idea del diálogo, y solicita su generación.
- RF-049: El DM regenera o descarta el diálogo generado.
- RF-050: El DM decide si guarda el diálogo como entrada de bitácora general; no se guarda automáticamente.
- RF-051: El DM consulta el historial de diálogos guardados.
- RF-052: Si el servicio de IA no está disponible, el sistema informa el error al DM y el resto de la aplicación sigue operando.

### 2.9 Interfaz de usuario
- RF-053: Las rutas privadas exigen sesión activa y redirigen a `/login` si no la hay.
- RF-054: La aplicación ofrece páginas para login, registro, home, campañas, personajes, sesiones, bitácora y generación de diálogo de NPC.

## 3. Requisitos No Funcionales (RNF)

- RNF-001 (Seguridad): Toda ruta protegida valida la credencial del usuario y resuelve el usuario de contexto antes de continuar. Aplica a todos los casos de uso salvo registro e inicio de sesión.
- RNF-002 (Autorización): Las operaciones sobre campañas y sesiones se validan según el rol del usuario en esa campaña (DM o Player), independientemente de su rol global. Aplica a todos los casos de uso de campañas, sesiones, eventos, RuleSets y diálogo de NPC.
- RNF-003 (Validación): Todo payload de entrada se valida contra un esquema antes de llegar al controlador.
- RNF-004 (Confidencialidad por rol): El filtrado de datos por rol se realiza en el servidor; un Player nunca recibe datos exclusivos del DM.
- RNF-005 (Seguridad de credenciales): Las contraseñas se almacenan con hash, nunca en texto plano.
- RNF-006 (Resiliencia): La caída o latencia de un servicio externo (API DnD5e, servicio de IA) no bloquea al resto del sistema; se espera manejo de errores y tiempos de espera.
- RNF-007 (Consistencia en tiempo real): La difusión por WebSocket es solo un canal de entrega; SQL Server es la única fuente de verdad.
- RNF-008 (Mantenibilidad): Todo el código está tipado con TypeScript.
- RNF-009 (Escalabilidad modular): El diseño modular permite agregar módulos sin afectar a los existentes.
- RNF-010 (Extensibilidad de reglas): Agregar un sistema de reglas nuevo no requiere modificar los existentes.
- RNF-011 (Usabilidad): Estilos consistentes y layout común para todas las vistas autenticadas.
- RNF-012 (Fechas): Las fechas se almacenan en UTC; la comparación de días usa la zona horaria del servidor y los clientes convierten a la zona del usuario.

## 4. Requisitos de Dominio (RD)

- RD-001: Los roles DM y Player son **por campaña**; un mismo usuario puede ser DM de una campaña y Player de otra.
- RD-002: Cada campaña tiene exactamente un DM, su creador.
- RD-003: El código de invitación es único por campaña.
- RD-004: Una sesión tiene estado `planned`, `ongoing`, `paused` o `completed`; transiciona `planned → ongoing → paused ↔ ongoing → completed`.
- RD-005: La fecha de inicio de una sesión es opcional hasta que el DM confirma una fecha; la fecha confirmada es `start_date` (no existe otro indicador de confirmación).
- RD-006: Un jugador tiene un único voto por propuesta (sí, no o tal vez) y puede cambiarlo hasta que se confirme la fecha; no hay fecha límite.
- RD-007: La fecha sugerida es la de más votos "sí"; ante empate, la de menos votos "no"; si persiste, no se sugiere ninguna. La sugerencia es orientativa y el DM decide.
- RD-008: Reprogramar no reabre la votación ni cambia el estado; una sesión `paused` reprogramada sigue `paused` hasta que el grupo se reúna y el DM la reanude.
- RD-009: Las notas de sesión son dos campos de texto plano; las privadas son solo del DM y las públicas son visibles para los jugadores.
- RD-010: Transferir notas es una copia por agregado entre sesiones de la misma campaña, sin vínculo ni sincronización posterior.
- RD-011: Los tipos de evento son `damage`, `healing`, `xp`, `loot` y `custom`.
- RD-012: Cada evento genera una entrada de bitácora `action`; los tipos de bitácora son `combat`, `general` y `action`.
- RD-013: Cada campaña tiene un único RuleSet, basado en un RuleSystem.
- RD-014: Un override es de tipo `ban` o `modify_stat`, apunta a un ítem, hechizo, arma o categoría del catálogo base y es propio de la campaña.
- RD-015: Un diálogo de NPC solo puede generarse en una sesión en curso y no se persiste salvo que el DM lo guarde como entrada general.
- RD-016: Un personaje pertenece a una única campaña y a un único dueño; su nivel va de 1 a 20.
- RD-017: Los eventos de sesión solo pueden registrarse mientras la sesión está en curso.
- RD-018: Al aplicar eventos de daño y de curación, los puntos de vida del personaje se mantienen entre 0 y su máximo.
- RD-019: Un evento de loot se rechaza si alguno de sus ítems está baneado en el RuleSet de la campaña.
- RD-020: Todos los miembros de la campaña pueden ver todos los eventos de una sesión.

## 5. Requisitos de Sistema e Interfaces (RS)

- RS-001: Integración con la API pública DnD5e para obtener los catálogos del juego, con caché.
- RS-002: El diálogo de NPC lo genera un servicio externo independiente, consumido por HTTP/JSON desde el módulo `npc-dialogue`.
- RS-003: Persistencia relacional en SQL Server, con Prisma como ORM y migraciones, y tablas intermedias para relaciones muchos-a-muchos.
- RS-004: Canal de tiempo real por WebSocket (Socket.IO), un canal por sesión; el cliente envía su JWT en el handshake y el servidor verifica credencial y pertenencia a la campaña.
- RS-005: Autenticación propia con JWT.
- RS-006: Arquitectura de 3 capas cliente-servidor; backend estratificado y modular (`Routes → Controller → Service → Repository`); frontend MVC.
- RS-007: Los RuleSets se implementan con Strategy (un proveedor por sistema), Decorator (overrides por campaña) y Factory (selección del proveedor).
- RS-008: El servicio de diálogo es una decisión de arquitectura: un pipeline Pipes & Filters con una arquitectura Blackboard en la construcción del prompt (ver `architecture.md`, sección 4). El proveedor de IA se oculta tras una Facade (patrón de diseño).
- RS-009: Frontend como SPA con React, Redux Toolkit (estado de autenticación global), react-router y TailwindCSS.
- RS-010: Backend en Node.js, TypeScript y Express.

## 6. Requisitos de Entorno (RE)

- RE-001: El backend y la base de datos se ejecutan en contenedores LXC sobre Proxmox VE; el artefacto de despliegue se construye con Dockerfile y Makefile.
- RE-002: El despliegue de demostración corre en un servidor propio (Proxmox VE) con NGINX como proxy inverso, que debe reenviar las cabeceras de actualización a WebSocket, y Cloudflare como proveedor de DNS.
- RE-003: SQL Server requiere al menos 2 GB de RAM.
- RE-004: Clientes: navegador web para el DM y aplicación móvil para los jugadores.
- RE-005: La configuración se entrega por variables de entorno; no se versionan secretos.

## 7. Historias de usuario

| ID    | Historia                                                                                                                           | Requisitos                             |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| HU-01 | Como **DM** quiero crear una campaña y compartir un código para que mis jugadores se unan sin cargar sus datos a mano.             | RF-006, RF-007, RF-008, RF-014         |
| HU-02 | Como **DM** quiero elegir el sistema de reglas de mi campaña para que los personajes se creen con el juego que usamos.             | RF-016, RF-021                         |
| HU-03 | Como **DM** quiero desactivar ítems o cambiar sus valores (p. ej. sin magia) para adaptar las reglas a mi mesa.                    | RF-043, RF-044, RF-045, RF-046, RF-047 |
| HU-04 | Como **DM** quiero remover a un jugador o eliminar la campaña para mantener ordenado mi grupo.                                     | RF-011, RF-015                         |
| HU-05 | Como **DM** quiero proponer fechas y ver quién puede cada una para coordinar el próximo encuentro del grupo.                       | RF-030, RF-032, RF-033                 |
| HU-06 | Como **Jugador** quiero votar las fechas propuestas y ver las respuestas de los demás para que nos pongamos de acuerdo.            | RF-031, RF-032                         |
| HU-07 | Como **DM** quiero reprogramar una sesión cuando el grupo no puede o la sesión se extendió para continuar en el próximo encuentro. | RF-034, RF-024, RF-025                 |
| HU-08 | Como **DM** quiero iniciar, pausar y terminar una sesión para llevar el estado de la partida.                                      | RF-024                                 |
| HU-09 | Como **DM** quiero escribir notas privadas y públicas y llevarlas a la sesión siguiente para recordar lo que importa.              | RF-026, RF-027, RF-028                 |
| HU-10 | Como **DM** quiero registrar eventos (daño, XP, loot) y que los jugadores los vean al instante para no frenar la partida.          | RF-035, RF-036, RF-039                 |
| HU-11 | Como **Jugador** quiero ver el historial de lo ocurrido para retomar la historia si me reconecto.                                  | RF-038, RF-040, RF-041                 |
| HU-12 | Como **DM** quiero generar el diálogo de un NPC improvisado indicando su raza, clase y una idea para no frenar la sesión.          | RF-048, RF-049                         |
| HU-13 | Como **DM** quiero guardar los diálogos que me gustaron y consultarlos luego para reutilizarlos.                                   | RF-050, RF-051                         |
| HU-14 | Como **DM** quiero que, si la IA falla, el resto de la sesión siga funcionando.                                                    | RF-052, RNF-006                        |
| HU-15 | Como **Jugador** quiero crear mi personaje dentro de las reglas de la campaña.                                                     | RF-017, RF-021, RF-047                 |

## 8. Tabla de equivalencias (ID anterior → ID nuevo)

| Anterior | Nuevo | Anterior | Nuevo | Anterior | Nuevo |
|---|---|---|---|---|---|
| RF-01 | RF-001 | RF-18 | RF-022 | RF-30 | RF-043, RF-044 |
| RF-02 | RF-002 | RF-19 | RF-023 | RF-31 | RF-047 |
| RF-03 | RF-003 | RF-20 | RF-024 | RF-32 | RNF-010 |
| RF-04 | RF-004 | RF-20a | RF-025, RNF-012 | RF-33 | RF-048 |
| RF-05 | RF-006 | RF-21 | RF-026 | RF-34 | RS-002, RNF-006 |
| RF-06 | RF-007 | RF-21a | RF-027 | RF-35 | RF-050, RD-015 |
| RF-07 | RF-008 | RF-22 | RF-028, RNF-004 | RF-26 | RF-053 |
| RF-08 | RF-009 | RF-23 | RF-029 | RF-27 | RF-054 |
| RF-09 | RF-010 | RF-23a | RF-030 | RF-28 | RS-009 |
| RF-10 | RF-011 | RF-23b | RF-031 | RNF-01 | RNF-001 |
| RF-11 | RF-012 | RF-23c | RF-032 | RNF-02 | RNF-002 |
| RF-12 | RF-013 | RF-23d | RF-033 | RNF-03 | RNF-003 |
| RF-13 | RF-017 | RF-23e | RF-034 | RNF-04 | RS-003 |
| RF-14 | RF-018 | RF-24 | RF-035 | RNF-05 | RS-006 |
| RF-15 | RF-019 | RF-24a | RF-036 | RNF-05b | RS-007 |
| RF-16 | RF-020 | RF-24b | RF-037 | RNF-05c | RS-008 |
| RF-17 | RS-001, RF-021 | RF-24c | RF-038 | RNF-05d | RNF-007, RS-004 |
| RF-25 | RF-042 | RF-24d | RF-039 | RNF-06 | RS-009 |
| RF-29 | RF-016, RD-013 | | | RNF-07 | RNF-008 |
| | | | | RNF-08 | RNF-009 |
| | | | | RNF-09 | RNF-006 |
| | | | | RNF-10 | RNF-011, RS-009 |

La sección "Restricciones" anterior se distribuyó en RS-001, RS-002, RS-003 y RS-005. Los requisitos **nuevos** (RF-005, RF-014, RF-015, RF-040, RF-041, RF-045, RF-046, RF-049, RF-051, RF-052, RNF-005, RNF-012, todos los RD salvo los derivados, y RE-001 a RE-005) surgieron de los casos de uso y de las decisiones de arquitectura de esta etapa.

## 9. Glosario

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
| **Propuesta de fecha (DateProposal)** | Fecha y horario candidatos que el DM propone para una sesión. |
| **Voto de fecha (DateVote)** | Respuesta de un jugador (sí / no / tal vez) a una propuesta de fecha. |
| **Notas de sesión** | Dos campos de texto plano por sesión: privadas (solo DM) y públicas (visibles para jugadores). |
