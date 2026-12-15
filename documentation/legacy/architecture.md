# Arquitectura — DnDManager

Este documento resume las decisiones de arquitectura ya acordadas. Los detalles de despliegue (hosting, CI/CD, contenedores, etc.) quedan pendientes y se agregarán cuando se definan.

## 1. Vista General — 3 Capas Cliente-Servidor

```
Cliente (Frontend)  →  Servidor (Backend)  →  Base de Datos (SQL Server)
```

Diagrama: [`diagrams/component-architecture.puml`](./diagrams/component-architecture.puml)

Además del backend principal, existe un **servicio externo independiente** para la generación de diálogo de NPC (ver sección 4), contactado por el backend pero desplegado y evolucionado por separado.

## 2. Frontend — Arquitectura MVC

| Capa | Responsabilidad | Implementación |
|---|---|---|
| **View** | Presentación pura; renderiza el estado recibido. | `pages/`, `components/` (React) |
| **Controller** | Procesa eventos de entrada del usuario (submits, clicks, navegación) y los traduce en acciones sobre el Model. | Hooks y manejadores de eventos dentro de páginas/componentes |
| **Model** | Estado de la aplicación y acceso a datos remotos. | `redux/` (store, slices) + `api/` (cliente HTTP hacia el backend) |

El flujo es unidireccional: **View → Controller → Model → View** (el Model notifica cambios de estado que la View vuelve a renderizar), consistente con el diagrama general de arquitectura.

## 3. Backend — Sistema Estratificado Modularizado

El backend sigue una **arquitectura estratificada (Stratified Systems)**, organizada en **módulos por dominio** (`auth`, `campaign`, `character`, `session`, `enemy`, `ruleset`, `npc-dialogue`, `event` y `session-log`). Cada módulo replica las mismas 4 capas:

```
Routes → Controller → Service → Repository
```

| Capa | Responsabilidad |
|---|---|
| **Routes** | Define los endpoints HTTP del módulo y aplica middleware (autenticación, autorización por rol de campaña, validación de esquema). |
| **Controller** | Adapta la request/response HTTP; delega la lógica al Service. Sin lógica de negocio. |
| **Service** | Lógica de negocio y de dominio (p. ej. generación de `inviteCode`, aplicación de `RuleOverride` vía Strategy + Decorator, orquestación de llamadas a servicios externos). |
| **Repository** | Encapsula el acceso a la persistencia (SQL Server). Desacopla la lógica de negocio del motor y la tecnología de persistencia concretos, y facilita testear los `Service` con un Repository simulado (mock/stub). |

Middleware transversal (`auth`, `userContext`, `campaignRole`, `validation`) se aplica a nivel de `Routes` antes de llegar al `Controller`.

### Entrega en tiempo real — WebSocket Gateway (módulo `session`)

El módulo `session` incorpora, junto a las 4 capas estándar, un **WebSocket Gateway** (canal `session:{id}`). No es una capa adicional del stack Routes→Controller→Service→Repository, sino un mecanismo de **entrega** paralelo al ciclo HTTP request/response:

- El `Service` de sesión, tras persistir un `SessionEvent` (y su reflejo automático en `SessionLog`, ver CU-005-001), emite el evento por WebSocket a los clientes conectados al canal de esa sesión.
- Los jugadores afectados ven su ficha de personaje actualizarse sin recargar la página.
- **SQL Server sigue siendo la única fuente de verdad.** El WebSocket es puramente de entrega en tiempo real: si un cliente se desconecta y reconecta, reconstruye el estado consultando la bitácora (CU-005-011) y la ficha del personaje vía REST, no depende de haber recibido el mensaje de socket.

Diagramas: [`diagrams/component-architecture.puml`](./diagrams/component-architecture.puml) (componente `WebSocket Gateway`), [`diagrams/sequence-session-event.puml`](./diagrams/sequence-session-event.puml).

## 4. Servicio de Generación de Diálogo de NPC — Pipes & Filters + Blackboard

Decisión de **arquitectura**: el servicio se implementa como un **servicio externo independiente**, no como un módulo más del backend estratificado.

### Problema

- El DM necesita, en medio de una sesión, generar diálogo genérico para un NPC no planificado, sin bloquear el resto del sistema ante la latencia o eventuales fallos del proveedor de IA.
- Armar un buen prompt requiere combinar información heterogénea y de distintas fuentes (tono/ambientación de la campaña, ficha del NPC, contexto de la escena, reglas activas) antes de poder invocar al modelo de lenguaje.
- El servicio tiene un ciclo de evolución y de escalado propio (agregar/quitar filtros, cambiar de proveedor de IA) y no debe acoplar la disponibilidad del backend principal a la latencia de un proveedor externo.

### Solución

- El servicio se estructura como **Pipes & Filters**: una secuencia de filtros independientes conectados por "pipes", donde la salida de un filtro es la entrada del siguiente (recibir solicitud y contexto, construir el prompt, invocar el modelo de IA, formatear y validar la respuesta).
- El filtro de construcción del prompt se resuelve internamente con una arquitectura **Blackboard**: múltiples "fuentes de conocimiento" (contexto de campaña, perfil del NPC, tono narrativo, reglas activas de la campaña) escriben sus aportes sobre una pizarra compartida; un controlador decide cuándo la información acumulada es suficiente para ensamblar el prompt final.
- El filtro que invoca al modelo oculta al proveedor de IA concreto detrás de una **Facade** (patrón de diseño; ver [`design-patterns.md`](./design-patterns.md), sección 2).
- El backend lo consume desde el módulo `npc-dialogue` (capa `Service`) como un cliente HTTP, análogo a la integración con la API DnD5e: le envía el contexto necesario y recibe el texto generado, sin conocer los detalles internos del pipeline.
- La persistencia del resultado es **opcional y manual**: el DM decide si el diálogo amerita guardarse como una entrada de `SessionLog` (`type = general`); no ocurre automáticamente.

### Por qué esta arquitectura

- **Pipes & Filters** permite evolucionar el pipeline (agregar un filtro de moderación, cachear resultados, cambiar de proveedor de IA) sin afectar al resto de los filtros, y facilita el despliegue y escalado independientes respecto del backend principal.
- **Blackboard** es apropiado porque construir el prompt no es un pipeline lineal simple: distintas fuentes de contexto (campaña, NPC, reglas, escena) contribuyen de forma no necesariamente secuencial y con prioridades variables; el Blackboard modela ese ensamblado colaborativo antes de "cerrar" el prompt.

Diagramas: [`diagrams/component-npc-dialogue-service.puml`](./diagrams/component-npc-dialogue-service.puml), [`diagrams/sequence-npc-dialogue-generation.puml`](./diagrams/sequence-npc-dialogue-generation.puml), [`diagrams/uc-npc-dialogue-dm.puml`](./diagrams/uc-npc-dialogue-dm.puml).

## 5. Patrones de Diseño Aplicados

Ver [`design-patterns.md`](./design-patterns.md) para el detalle de:
- **Strategy + Decorator + Factory** — personalización de RuleSet por campaña.
- **Facade** — selección de proveedor de IA dentro del servicio de diálogo.

## 6. Pendiente de Definición

- Estrategia de despliegue e infraestructura (contenedores, orquestación, entornos).
- Detalles de la autenticación propia (algoritmo de hashing, expiración y renovación de tokens, cierre de sesión, recuperación de contraseña).

## 7. Decisiones Tomadas

- **Autenticación**: propia, basada en **JWT** (registro y login con email + password persistidos en SQL Server). No se depende de un proveedor de identidad externo.
- **Persistencia**: **SQL Server** con **Prisma** como ORM y sistema de migraciones; el acceso a datos queda encapsulado en la capa `Repository` de cada módulo.
- **Servicio de diálogo de NPC**: servicio externo contactado por **HTTP/JSON** desde el módulo `npc-dialogue`.
- **Tiempo real**: **WebSocket** (canal `session:{id}`) como mecanismo de entrega.

## 8. Nodos y Tecnologías de Despliegue

Los nodos del sistema y las tecnologías de cada uno se corresponden con los requisitos de entorno RE-001 a RE-005.

| Nodo | Tecnología | Función |
|---|---|---|
| Cliente web (DM) | Navegador web; aplicación React | Interfaz del Director de Juego (RE-004). |
| Cliente móvil (Jugadores) | Aplicación móvil | Interfaz de los jugadores (RE-004). |
| Cloudflare | Proveedor de DNS | Resuelve el dominio del despliegue (RE-002). |
| Proxy inverso | NGINX | Recibe las conexiones del dominio y las reenvía al backend, incluidas las cabeceras de actualización a WebSocket (RE-002). |
| Backend | Contenedor LXC sobre Proxmox VE; artefacto construido con Dockerfile y Makefile | Aplicación estratificada y modularizada, con el WebSocket Gateway del módulo de sesión (RE-001). |
| Base de datos | SQL Server en un contenedor LXC sobre Proxmox VE; al menos 2 GB de memoria | Única fuente de verdad del sistema (RE-001, RE-003). |
| Servicio de diálogo de NPC | Servicio externo independiente; HTTP/JSON | Genera el texto del diálogo para el backend (sección 4). |

El despliegue de demostración se realiza en un servidor propio con Proxmox VE. La configuración se entrega por variables de entorno y no se versionan secretos (RE-005).
