# Requisitos del Sistema — DnDManager

> Los requisitos se organizan en cinco categorías: Funcionales (RF), No Funcionales (RNF), de Dominio (RD), de Sistema e Interfaces (RS) y de Entorno (RE). Todos los requisitos de la versión anterior se conservan. Los marcados **(nuevo)** surgieron del diseño de los casos de uso; **(TBD)** son requisitos aún sin implementar.
> Los IDs se renumeran por categoría; la sección 8 contiene la tabla de equivalencias con los IDs anteriores.

## 1. Descripción General

DnDManager es una aplicación web que permite a grupos de jugadores de rol de mesa gestionar campañas, sesiones de juego y personajes. Aunque el catálogo de reglas soportado hoy es **D&D 5e**, el sistema está pensado para admitir a futuro otros sistemas de juego de rol de mesa (Pathfinder u otros) mediante un modelo de **RuleSet** desacoplado del motor. Un usuario puede actuar como **Dungeon Master (DM)** de una campaña o como **Jugador (Player)** dentro de ella.

## 2. Requisitos Funcionales (RF)

### 2.1 Cuenta de usuario
- RF-001: Registrar un usuario nuevo (email, password, displayName) con cuenta propia, sin proveedor de identidad externo. Criterio de aceptación: Dado un email no registrado, cuando se envía el registro con email, contraseña y nombre, entonces se crea la cuenta; con un email ya registrado se rechaza.
- RF-002: Iniciar sesión mediante email y password. Criterio de aceptación: Dadas credenciales válidas, cuando el usuario inicia sesión, entonces obtiene acceso; con credenciales inválidas se rechaza el ingreso.
- RF-003: Roles globales de usuario (`user`, `admin`). Reservado para tareas de administración del sistema. Criterio de aceptación: Todo usuario tiene un rol global (user o admin) almacenado en su cuenta.
- RF-004: Cerrar sesión e invalidar credenciales de acceso. Criterio de aceptación: Dada una sesión activa, cuando el usuario cierra sesión, entonces su credencial deja de ser aceptada.
- RF-005: Recuperar contraseña. Criterio de aceptación: Dado un usuario registrado, cuando solicita recuperar su contraseña, entonces puede establecer una nueva y volver a ingresar con ella.

### 2.2 Campañas
- RF-006: Un usuario autenticado crea una campaña y pasa a ser su DM. Criterio de aceptación: Dado un usuario autenticado, cuando crea una campaña, entonces queda registrado como su DM.
- RF-007: El sistema genera un código de invitación único por campaña. Criterio de aceptación: Dadas dos campañas, entonces sus códigos de invitación son distintos.
- RF-008: Un usuario se une a una campaña ingresando el código de invitación. Criterio de aceptación: Dado un código de invitación válido, cuando un usuario lo ingresa, entonces pasa a ser jugador de la campaña; con un código inexistente se rechaza.
- RF-009: Un jugador abandona una campaña de la que forma parte. Criterio de aceptación: Dado un jugador de la campaña, cuando la abandona, entonces deja de figurar entre sus jugadores.
- RF-010: El DM edita el nombre y la descripción de su campaña. Criterio de aceptación: Dado el DM de una campaña, cuando modifica nombre o descripción, entonces los cambios se reflejan en el detalle.
- RF-011: El DM elimina su campaña. Criterio de aceptación: Dado el DM de una campaña, cuando la elimina, entonces la campaña y sus datos dependientes dejan de existir.
- RF-012: Un usuario lista las campañas en las que participa (como DM o Player). Criterio de aceptación: Dado un usuario con campañas como DM y como jugador, cuando las lista, entonces ve todas ellas con su rol.
- RF-013: El detalle de una campaña se devuelve filtrado según el rol del solicitante (el DM ve todo; el Player, una vista reducida). Criterio de aceptación: Dado el detalle de una campaña, cuando lo consulta un jugador, entonces recibe una vista reducida sin datos exclusivos del DM.
- RF-014: El DM consulta y regenera el código de invitación de su campaña. Criterio de aceptación: Dado el DM, cuando regenera el código de invitación, entonces el código anterior deja de funcionar y los jugadores ya unidos no se ven afectados.
- RF-015: El DM remueve a un jugador de su campaña. Criterio de aceptación: Dado un jugador de la campaña, cuando el DM lo remueve, entonces deja de pertenecer a ella; el DM no puede removerse a sí mismo.
- RF-016: Al crear la campaña se asigna un sistema de reglas base (RuleSystem). Criterio de aceptación: Dada la creación de una campaña, entonces queda asociada a un sistema de reglas base sin overrides.

### 2.3 Personajes
- RF-017: Un jugador crea un personaje en una campaña (raza, clase, nivel, estadísticas, HP, AC, habilidades, equipo, trasfondo). Criterio de aceptación: Dado un jugador de la campaña, cuando completa los datos obligatorios del personaje, entonces el personaje queda creado en esa campaña.
- RF-018: Un usuario consulta el detalle de un personaje y la lista de sus personajes. Criterio de aceptación: Dado un personaje propio, cuando el usuario lo consulta, entonces ve su detalle y lo encuentra en la lista de sus personajes.
- RF-019: Un usuario actualiza o elimina sus propios personajes. Criterio de aceptación: Dado un personaje propio, cuando el usuario lo edita o lo elimina, entonces el cambio se refleja; sobre un personaje ajeno la operación se rechaza.
- RF-020: Los miembros de una campaña listan todos los personajes de la campaña. Criterio de aceptación: Dado un miembro de la campaña, cuando lista los personajes, entonces ve los de todos los jugadores.
- RF-021: Al crear o editar un personaje, el sistema ofrece el catálogo de razas, clases, estadísticas, traits, habilidades e ítems. Criterio de aceptación: Dada la creación de un personaje, entonces el formulario ofrece las razas, clases, habilidades e ítems del catálogo vigente.

### 2.4 Sesiones
- RF-022: El DM crea sesiones en una campaña (título y descripción; el número lo asigna el sistema). La fecha de inicio es opcional al crear. Criterio de aceptación: Dado el DM, cuando crea una sesión con título, entonces queda en estado planificada y sin fecha de inicio.
- RF-023: Un jugador se une o abandona una sesión como participante. Criterio de aceptación: Dado un jugador de la campaña, cuando se une a una sesión o la abandona, entonces la lista de participantes se actualiza.
- RF-024: El DM inicia, reanuda, pausa y finaliza una sesión (`planned → ongoing → paused/completed`). Criterio de aceptación: Dada una sesión planificada, cuando el DM la inicia, la pausa, la reanuda y la finaliza, entonces el estado sigue la secuencia permitida.
- RF-025: Al iniciar o reanudar, el sistema compara el día de la acción con `start_date`: mismo día, no modifica la fecha; día distinto, prevalece el momento real de inicio. Criterio de aceptación: Dada una sesión con fecha de inicio, cuando se inicia el mismo día, entonces la fecha no cambia; si se inicia otro día, la fecha pasa a ser el momento real.
- RF-026: El DM edita las notas de la sesión (privadas y públicas). Criterio de aceptación: Dada una sesión, cuando el DM edita sus notas privadas o públicas, entonces el texto queda guardado.
- RF-027: El DM transfiere las notas (privadas, públicas o ambas) a otra sesión de la misma campaña; el sistema ofrece trasladar las de la sesión inmediatamente anterior al crear una sesión nueva. Criterio de aceptación: Dadas dos sesiones de la misma campaña, cuando el DM traslada las notas elegidas, entonces se agregan al final de las de la sesión destino y la origen no cambia.
- RF-028: El sistema oculta las notas privadas a los jugadores. Criterio de aceptación: Dada una sesión con notas privadas, cuando la consulta un jugador, entonces no recibe las notas privadas.
- RF-029: Un usuario consulta el listado de sesiones de una campaña y el detalle de una sesión. Criterio de aceptación: Dada una campaña con sesiones, cuando un miembro las consulta, entonces ve cada una con su título, número, fecha y estado.
- RF-030: El DM propone fechas para una sesión y quita propuestas mientras no haya una fecha confirmada. Criterio de aceptación: Dada una sesión sin fecha confirmada, cuando el DM agrega o quita propuestas, entonces la lista de propuestas refleja el cambio.
- RF-031: Cada jugador vota sí, no o tal vez en cada fecha propuesta y puede cambiar su voto hasta la confirmación. Criterio de aceptación: Dada una propuesta sin fecha confirmada, cuando un jugador vota y luego cambia su voto, entonces solo cuenta el último.
- RF-032: Los miembros ven los votos individuales y los totales por fecha; el sistema sugiere una fecha. Criterio de aceptación: Dadas propuestas con votos, cuando un miembro las consulta, entonces ve el voto de cada jugador, los totales y la fecha sugerida.
- RF-033: El DM confirma una fecha propuesta, que se guarda como fecha de inicio de la sesión. Criterio de aceptación: Dadas propuestas de fecha, cuando el DM confirma una, entonces esa pasa a ser la fecha de inicio de la sesión.
- RF-034: El DM reprograma una sesión `planned` o `paused` fijando una nueva fecha de inicio. Criterio de aceptación: Dada una sesión planificada o pausada, cuando el DM la reprograma, entonces la fecha cambia sin reabrir la votación ni modificar el estado.

### 2.5 Eventos y bitácora
- RF-035: El DM registra eventos de sesión (daño, curación, XP, loot, personalizado) sobre uno, varios o todos los personajes de la campaña. Criterio de aceptación: Dada una sesión en curso, cuando el DM registra un evento sobre uno, varios o todos los personajes, entonces el efecto se aplica a cada destinatario.
- RF-036: Al registrar un evento, el sistema lo difunde en tiempo real a los jugadores conectados a la sesión. Criterio de aceptación: Dado un evento registrado, entonces los jugadores conectados a la sesión lo reciben sin recargar la página.
- RF-037: El DM redacta entradas de bitácora de tipo `combat` y `general`, opcionalmente asociadas a personajes. Criterio de aceptación: Dada una sesión, cuando el DM redacta una entrada de combate o general, entonces queda en la bitácora.
- RF-038: Los miembros de la campaña consultan la bitácora completa de una sesión en orden cronológico. Criterio de aceptación: Dada una sesión, cuando un miembro consulta la bitácora, entonces ve todas las entradas en orden cronológico.
- RF-039: Cada evento registrado genera automáticamente una entrada de bitácora de tipo `action`. Criterio de aceptación: Dado un evento registrado, entonces existe una entrada de acción en la bitácora vinculada a él.
- RF-040: Los miembros de la campaña consultan el historial de eventos de una sesión. Criterio de aceptación: Dada una sesión con eventos, cuando un miembro consulta el historial, entonces ve todos los eventos en orden cronológico.
- RF-041: Un cliente que se reconecta reconstruye el estado de la sesión consultando bitácora, eventos y fichas. Criterio de aceptación: Dado un cliente que perdió la conexión, cuando se reconecta, entonces recupera el mismo estado consultando la bitácora, los eventos y las fichas.

### 2.6 Enemigos
- RF-042: El DM gestiona enemigos de la campaña (nombre, tipo, challenge rating, HP, AC, atributos, resistencias, acciones, loot). Criterio de aceptación: Dado el DM, cuando crea un enemigo con sus datos, entonces queda en el catálogo de la campaña y solo el DM puede consultarlo.

### 2.7 RuleSets
- RF-043: El DM modifica estadísticas de un ítem o hechizo dentro de su campaña (`modify_stat`). Criterio de aceptación: Dado un ítem del catálogo, cuando el DM modifica una estadística, entonces las consultas de esa campaña devuelven el valor modificado.
- RF-044: El DM banea un arma, hechizo o categoría (p. ej. magia) dentro de su campaña (`ban`). Criterio de aceptación: Dado un arma, hechizo o categoría, cuando el DM la banea, entonces queda no disponible en la campaña.
- RF-045: El DM consulta el RuleSet efectivo de su campaña (reglas base más overrides). Criterio de aceptación: Dada una campaña con overrides, cuando el DM consulta el RuleSet, entonces ve las reglas base con los overrides aplicados.
- RF-046: El DM quita un override existente. Criterio de aceptación: Dado un override existente, cuando el DM lo quita, entonces vuelve a regir la regla base.
- RF-047: Los overrides rigen solo en la campaña donde se definieron. Criterio de aceptación: Dado un override de una campaña, entonces otras campañas con el mismo sistema de reglas no lo ven.

### 2.8 Diálogo de NPC
- RF-048: Durante una sesión en curso, el DM define los parámetros del NPC (raza, clase, rasgos de estado) y una idea del diálogo, y solicita su generación. Criterio de aceptación: Dada una sesión en curso, cuando el DM completa raza, clase e idea y solicita el diálogo, entonces obtiene un texto generado.
- RF-049: El DM regenera o descarta el diálogo generado. Criterio de aceptación: Dado un diálogo generado, cuando el DM lo regenera, entonces recibe uno nuevo; si lo descarta, no se guarda nada.
- RF-050: El DM decide si guarda el diálogo como entrada de bitácora general; no se guarda automáticamente. Criterio de aceptación: Dado un diálogo generado, entonces no hay entrada de bitácora hasta que el DM lo guarda, y al guardarlo existe una entrada general con ese texto.
- RF-051: El DM consulta el historial de diálogos guardados. Criterio de aceptación: Dados diálogos guardados, cuando el DM abre el historial, entonces los ve listados.
- RF-052: Si el servicio de IA no está disponible, el sistema informa el error al DM y el resto de la aplicación sigue operando. Criterio de aceptación: Dado que el servicio de IA no responde, cuando el DM solicita un diálogo, entonces ve un aviso de error y el resto de la aplicación sigue operando.

### 2.9 Interfaz de usuario
- RF-053: Las rutas privadas exigen sesión activa y redirigen a `/login` si no la hay. Criterio de aceptación: Dado un usuario sin sesión activa, cuando abre una ruta privada, entonces es redirigido al inicio de sesión.
- RF-054: La aplicación ofrece páginas para login, registro, home, campañas, personajes, sesiones, bitácora y generación de diálogo de NPC. Criterio de aceptación: Dada la aplicación web, entonces existen las páginas de login, registro, home, campañas, personajes, sesiones, bitácora y generación de diálogo.

## 3. Requisitos No Funcionales (RNF)

- RNF-001 (Seguridad): Toda ruta protegida valida la credencial del usuario y resuelve el usuario de contexto antes de continuar. Aplica a todos los casos de uso salvo registro e inicio de sesión. Criterio de aceptación: Dada una solicitud a una ruta protegida sin credencial válida, entonces el sistema la rechaza antes de ejecutar la operación.
- RNF-002 (Autorización): Las operaciones sobre campañas y sesiones se validan según el rol del usuario en esa campaña (DM o Player), independientemente de su rol global. Aplica a todos los casos de uso de campañas, sesiones, eventos, RuleSets y diálogo de NPC. Criterio de aceptación: Dado un usuario que no es DM de la campaña, cuando intenta una operación reservada al DM, entonces el sistema la rechaza.
- RNF-003 (Validación): Todo payload de entrada se valida contra un esquema antes de llegar al controlador. Criterio de aceptación: Dado un payload que no cumple su esquema, entonces el sistema lo rechaza indicando los campos inválidos y no ejecuta la operación.
- RNF-004 (Confidencialidad por rol): El filtrado de datos por rol se realiza en el servidor; un Player nunca recibe datos exclusivos del DM. Criterio de aceptación: Dada cualquier respuesta enviada a un jugador, entonces no contiene datos exclusivos del DM.
- RNF-005 (Seguridad de credenciales): Las contraseñas se almacenan con hash, nunca en texto plano. Criterio de aceptación: Dada la base de datos, entonces ninguna contraseña figura en texto plano.
- RNF-006 (Resiliencia): La caída o latencia de un servicio externo (API DnD5e, servicio de IA) no bloquea al resto del sistema; se espera manejo de errores y tiempos de espera. Criterio de aceptación: Dado un servicio externo caído o lento, cuando se lo invoca, entonces la solicitud termina con error controlado dentro del tiempo de espera y el resto del sistema responde.
- RNF-007 (Consistencia en tiempo real): La difusión por WebSocket es solo un canal de entrega; SQL Server es la única fuente de verdad. Criterio de aceptación: Dado un evento difundido por WebSocket, entonces su efecto ya está persistido en la base de datos y un cliente puede obtenerlo por consulta.
- RNF-008 (Mantenibilidad): Todo el código está tipado con TypeScript. Criterio de aceptación: El código fuente compila con TypeScript sin errores de tipos.
- RNF-009 (Escalabilidad modular): El diseño modular permite agregar módulos sin afectar a los existentes. Criterio de aceptación: Dado un módulo nuevo, cuando se agrega, entonces los módulos existentes no requieren modificaciones.
- RNF-010 (Extensibilidad de reglas): Agregar un sistema de reglas nuevo no requiere modificar los existentes. Criterio de aceptación: Dado un sistema de reglas nuevo, cuando se agrega su proveedor, entonces los proveedores existentes no se modifican.
- RNF-011 (Usabilidad): Estilos consistentes y layout común para todas las vistas autenticadas. Criterio de aceptación: Dadas dos vistas autenticadas cualesquiera, entonces comparten el mismo diseño de página y estilos.
- RNF-012 (Fechas): Las fechas se almacenan en UTC; la comparación de días usa la zona horaria del servidor y los clientes convierten a la zona del usuario. Criterio de aceptación: Dada una fecha guardada, entonces está en UTC y el cliente la muestra en la zona horaria del usuario.

## 4. Requisitos de Dominio (RD)

- RD-001: Los roles DM y Player son **por campaña**; un mismo usuario puede ser DM de una campaña y Player de otra. Criterio de aceptación: Dado un usuario que es DM de una campaña, entonces puede ser jugador en otra con los permisos propios de cada rol.
- RD-002: Cada campaña tiene exactamente un DM, su creador. Criterio de aceptación: Dada cualquier campaña, entonces tiene exactamente un DM, su creador.
- RD-003: El código de invitación es único por campaña. Criterio de aceptación: Dadas dos campañas, entonces no comparten código de invitación.
- RD-004: Una sesión tiene estado `planned`, `ongoing`, `paused` o `completed`; transiciona `planned → ongoing → paused ↔ ongoing → completed`. Criterio de aceptación: Dada una sesión, entonces su estado solo transiciona por las secuencias permitidas y se rechaza cualquier otra.
- RD-005: La fecha de inicio de una sesión es opcional hasta que el DM confirma una fecha; la fecha confirmada es `start_date` (no existe otro indicador de confirmación). Criterio de aceptación: Dada una sesión sin fecha confirmada, entonces su fecha de inicio está vacía.
- RD-006: Un jugador tiene un único voto por propuesta (sí, no o tal vez) y puede cambiarlo hasta que se confirme la fecha; no hay fecha límite. Criterio de aceptación: Dado un jugador y una propuesta, entonces existe como máximo un voto suyo, que puede cambiar hasta la confirmación.
- RD-007: La fecha sugerida es la de más votos "sí"; ante empate, la de menos votos "no"; si persiste, no se sugiere ninguna. La sugerencia es orientativa y el DM decide. Criterio de aceptación: Dadas propuestas empatadas en votos "sí", entonces se sugiere la de menos votos "no"; si persiste el empate, no se sugiere ninguna.
- RD-008: Reprogramar no reabre la votación ni cambia el estado; una sesión `paused` reprogramada sigue `paused` hasta que el grupo se reúna y el DM la reanude. Criterio de aceptación: Dada una sesión pausada reprogramada, entonces sigue pausada hasta que el DM la reanuda.
- RD-009: Las notas de sesión son dos campos de texto plano; las privadas son solo del DM y las públicas son visibles para los jugadores. Criterio de aceptación: Dada una sesión, entonces sus notas privadas solo son visibles para el DM y las públicas para todos los miembros.
- RD-010: Transferir notas es una copia por agregado entre sesiones de la misma campaña, sin vínculo ni sincronización posterior. Criterio de aceptación: Dadas dos sesiones de campañas distintas, entonces el traslado de notas se rechaza; dentro de la misma campaña la copia no deja vínculo.
- RD-011: Los tipos de evento son `damage`, `healing`, `xp`, `loot` y `custom`. Criterio de aceptación: Dado un evento, entonces su tipo es uno de los cinco definidos y cualquier otro se rechaza.
- RD-012: Cada evento genera una entrada de bitácora `action`; los tipos de bitácora son `combat`, `general` y `action`. Criterio de aceptación: Dada la bitácora, entonces sus entradas son de tipo combate, general o acción, y cada evento genera una de acción.
- RD-013: Cada campaña tiene un único RuleSet, basado en un RuleSystem. Criterio de aceptación: Dada una campaña, entonces tiene un único RuleSet basado en un sistema de reglas.
- RD-014: Un override es de tipo `ban` o `modify_stat`, apunta a un ítem, hechizo, arma o categoría del catálogo base y es propio de la campaña. Criterio de aceptación: Dado un override, entonces es de tipo baneo o modificación, apunta a un elemento del catálogo base y solo rige en su campaña.
- RD-015: Un diálogo de NPC solo puede generarse en una sesión en curso y no se persiste salvo que el DM lo guarde como entrada general. Criterio de aceptación: Dada una sesión que no está en curso, cuando se solicita un diálogo, entonces se rechaza; el diálogo generado no se persiste salvo que se guarde.
- RD-016: Un personaje pertenece a una única campaña y a un único dueño; su nivel va de 1 a 20. Criterio de aceptación: Dado un personaje, entonces pertenece a una sola campaña y a un solo dueño, y su nivel está entre 1 y 20.
- RD-017: Los eventos de sesión solo pueden registrarse mientras la sesión está en curso. Criterio de aceptación: Dada una sesión que no está en curso, cuando se intenta registrar un evento, entonces se rechaza.
- RD-018: Al aplicar eventos de daño y de curación, los puntos de vida del personaje se mantienen entre 0 y su máximo. Criterio de aceptación: Dado un personaje, cuando recibe daño que supera sus puntos de vida o curación que supera su máximo, entonces quedan en 0 o en el máximo.
- RD-019: Un evento de loot se rechaza si alguno de sus ítems está baneado en el RuleSet de la campaña. Criterio de aceptación: Dado un evento de loot con un ítem baneado, entonces el sistema lo rechaza y no modifica al personaje.
- RD-020: Todos los miembros de la campaña pueden ver todos los eventos de una sesión. Criterio de aceptación: Dada una sesión con eventos, entonces todos los miembros de la campaña ven todos los eventos.

## 5. Requisitos de Sistema e Interfaces (RS)

- RS-001: Integración con la API pública DnD5e para obtener los catálogos del juego, con caché. Criterio de aceptación: Dada una consulta al catálogo, entonces se obtiene de la API DnD5e y una segunda consulta idéntica se responde desde la caché.
- RS-002: El diálogo de NPC lo genera un servicio externo independiente, consumido por HTTP/JSON desde el módulo `npc-dialogue`. Criterio de aceptación: El backend obtiene el diálogo mediante una solicitud HTTP/JSON al servicio externo, sin conocer su implementación.
- RS-003: Persistencia relacional en SQL Server, con Prisma como ORM y migraciones, y tablas intermedias para relaciones muchos-a-muchos. Criterio de aceptación: Los datos persisten en SQL Server mediante Prisma, con migraciones aplicables a una base vacía.
- RS-004: Canal de tiempo real por WebSocket (Socket.IO), un canal por sesión; el cliente envía su JWT en el handshake y el servidor verifica credencial y pertenencia a la campaña. Criterio de aceptación: Dado un cliente sin credencial válida o que no pertenece a la campaña, cuando intenta conectarse al canal de una sesión, entonces la conexión se rechaza.
- RS-005: Autenticación propia con JWT. Criterio de aceptación: Dadas credenciales válidas, entonces el sistema emite un JWT que las rutas protegidas aceptan hasta su vencimiento.
- RS-006: Arquitectura de 3 capas cliente-servidor; backend estratificado y modular (`Routes → Controller → Service → Repository`); frontend MVC. Criterio de aceptación: Cada módulo del backend se organiza en rutas, controlador, servicio y repositorio, y ninguna capa accede a otra saltándose la intermedia.
- RS-007: Los RuleSets se implementan con Strategy (un proveedor por sistema), Decorator (overrides por campaña) y Factory (selección del proveedor). Criterio de aceptación: Dado un RuleSet, entonces las consultas pasan por la Factory, el Decorator y el proveedor de su sistema de reglas.
- RS-008: El servicio de diálogo es una decisión de arquitectura: un pipeline Pipes & Filters con una arquitectura Blackboard en la construcción del prompt (ver `architecture.md`, sección 4). El proveedor de IA se oculta tras una Facade (patrón de diseño). Criterio de aceptación: El servicio de diálogo ejecuta sus etapas en secuencia, y el proveedor de IA puede cambiarse sin modificar las demás etapas.
- RS-009: Frontend como SPA con React, Redux Toolkit (estado de autenticación global), react-router y TailwindCSS. Criterio de aceptación: La aplicación web se construye como SPA con React y mantiene el estado de autenticación de forma global.
- RS-010: Backend en Node.js, TypeScript y Express. Criterio de aceptación: El backend se ejecuta sobre Node.js con TypeScript y Express.

## 6. Requisitos de Entorno (RE)

- RE-001: El backend y la base de datos se ejecutan en contenedores LXC sobre Proxmox VE; el artefacto de despliegue se construye con Dockerfile y Makefile. Criterio de aceptación: Dado el artefacto construido con el Dockerfile y el Makefile, entonces se despliega y ejecuta en un contenedor LXC de Proxmox VE.
- RE-002: El despliegue de demostración corre en un servidor propio (Proxmox VE) con NGINX como proxy inverso, que debe reenviar las cabeceras de actualización a WebSocket, y Cloudflare como proveedor de DNS. Criterio de aceptación: Dado el despliegue publicado, entonces se accede por el dominio de Cloudflare a través de NGINX y las conexiones WebSocket funcionan.
- RE-003: SQL Server requiere al menos 2 GB de RAM. Criterio de aceptación: Dado un servidor con menos de 2 GB de RAM libres, entonces SQL Server no se considera un entorno válido.
- RE-004: Clientes: navegador web para el DM y aplicación móvil para los jugadores. Criterio de aceptación: Dado el DM, entonces accede desde un navegador web; dado un jugador, desde la aplicación móvil.
- RE-005: La configuración se entrega por variables de entorno; no se versionan secretos. Criterio de aceptación: Dado el repositorio, entonces no contiene contraseñas ni claves, y toda la configuración se lee de variables de entorno.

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
