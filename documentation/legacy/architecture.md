# Arquitectura — DnDManager

Este documento resume las decisiones de arquitectura ya acordadas. Los detalles de despliegue (hosting, CI/CD, contenedores, etc.) quedan pendientes y se agregarán cuando se definan.

## 1. Vista General — 3 Capas Cliente-Servidor

```
Cliente (Frontend)  →  Servidor (Backend)  →  Base de Datos (SQL Server)
```

Diagrama: [`diagrams/component-architecture.puml`](./diagrams/component-architecture.puml)

Además del backend principal, existe un **servicio externo independiente** para la generación de diálogo de NPC (ver sección 4), contactado por el backend pero desplegado y evolucionado por separado.

## 2. Frontend — Arquitectura MVC

| Capa | Responsabilidad | Mapeo en el código actual |
|---|---|---|
| **View** | Presentación pura; renderiza el estado recibido. | `pages/`, `components/` (React) |
| **Controller** | Procesa eventos de entrada del usuario (submits, clicks, navegación) y los traduce en acciones sobre el Model. | Hooks y manejadores de eventos dentro de páginas/componentes |
| **Model** | Estado de la aplicación y acceso a datos remotos. | `redux/` (store, slices) + `api/` (cliente HTTP hacia el backend) |

El flujo es unidireccional: **View → Controller → Model → View** (el Model notifica cambios de estado que la View vuelve a renderizar), consistente con el diagrama general de arquitectura.

## 3. Backend — Sistema Estratificado Modularizado

El backend sigue una **arquitectura estratificada (Stratified Systems)**, organizada en **módulos por dominio** (`auth`, `campaign`, `character`, `session`, `enemy`, `ruleset`, `npc-dialogue`, y a futuro `event`/`session-log`). Cada módulo replica las mismas 4 capas:

```
Routes → Controller → Service → Repository
```

| Capa | Responsabilidad |
|---|---|
| **Routes** | Define los endpoints HTTP del módulo y aplica middleware (autenticación, autorización por rol de campaña, validación de esquema). |
| **Controller** | Adapta la request/response HTTP; delega la lógica al Service. Sin lógica de negocio. |
| **Service** | Lógica de negocio y de dominio (p. ej. generación de `inviteCode`, aplicación de `RuleOverride` vía Strategy + Decorator, orquestación de llamadas a servicios externos). |
| **Repository** | Encapsula el acceso a la persistencia (SQL Server). Es una capa **nueva respecto al código actual**, donde los `Service` acceden directamente a los modelos de Mongoose; introducirla desacopla la lógica de negocio del motor/tecnología de persistencia concreta y facilita testear los `Service` con un Repository simulado (mock/stub). |

Middleware transversal (`auth`, `userContext`, `campaignRole`, `validation`) se mantiene igual que en el diseño actual, aplicado a nivel de `Routes` antes de llegar al `Controller`.

### Entrega en tiempo real — WebSocket Gateway (módulo `session`)

El módulo `session` incorpora, junto a las 4 capas estándar, un **WebSocket Gateway** (canal `session:{id}`). No es una capa adicional del stack Routes→Controller→Service→Repository, sino un mecanismo de **entrega** paralelo al ciclo HTTP request/response:

- El `Service` de sesión, tras persistir un `SessionEvent` (y su reflejo automático en `SessionLog`, ver UC-D6), emite el evento por WebSocket a los clientes conectados al canal de esa sesión.
- Los jugadores afectados ven su ficha de personaje actualizarse sin recargar la página.
- **SQL Server sigue siendo la única fuente de verdad.** El WebSocket es puramente de entrega en tiempo real: si un cliente se desconecta y reconecta, reconstruye el estado consultando la bitácora (UC-D7) y la ficha del personaje vía REST, no depende de haber recibido el mensaje de socket.

Diagramas: [`diagrams/component-architecture.puml`](./diagrams/component-architecture.puml) (componente `WebSocket Gateway`), [`diagrams/sequence-session-event.puml`](./diagrams/sequence-session-event.puml).

## 4. Servicio de Generación de Diálogo de NPC — Pipes & Filters + Blackboard

Implementado como **servicio externo**, no como un módulo más del backend estratificado, dado que:
- Tiene un ciclo de evolución y de escalado propio (agregar/quitar filtros, cambiar de proveedor de IA).
- No debe acoplar la disponibilidad del backend principal a la latencia de un proveedor de IA externo.

Su estructura interna es **Pipes & Filters**, con el filtro de construcción de prompt resuelto mediante **Blackboard**. El backend lo consume desde el módulo `npc-dialogue` (capa `Service`) como un cliente HTTP más, análogo a la integración existente con la API DnD5e.

Diagramas: [`diagrams/component-npc-dialogue-service.puml`](./diagrams/component-npc-dialogue-service.puml), [`diagrams/sequence-npc-dialogue-generation.puml`](./diagrams/sequence-npc-dialogue-generation.puml).

## 5. Patrones de Diseño Aplicados

Ver [`design-patterns.md`](./design-patterns.md) para el detalle de:
- **Strategy + Decorator** — personalización de RuleSet por campaña.
- **Pipes & Filters + Blackboard** — generación de diálogo de NPC.

## 6. Pendiente de Definición

- Mecanismo concreto de autenticación (sesiones, tokens, proveedor).
- Estrategia de despliegue e infraestructura (contenedores, orquestación, entornos).
- ORM/driver concreto para SQL Server y convenciones de migraciones.
