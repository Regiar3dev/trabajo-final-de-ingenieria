# DnDManager — Documentación

Este directorio centraliza la documentación funcional y técnica de la WebApp **DnDManager**, compuesta por:

- **DnDManager-backend**: API REST (Node.js + Express + TypeScript)
- **dnd_front**: SPA (React + Redux Toolkit + React Router + TailwindCSS)

Persistencia: **SQL Server** (relacional). Arquitectura general: 3 capas Cliente-Servidor, MVC en el frontend y Sistema Estratificado modularizado en el backend, más un servicio externo (Pipes & Filters + Blackboard) para generación de diálogo de NPC. Ver [`architecture.md`](./architecture.md) y [`design-patterns.md`](./design-patterns.md).

## Contenido

| Archivo | Descripción |
|---|---|
| [`requirements.md`](./requirements.md) | Requisitos funcionales y no funcionales del sistema |
| [`use-cases.md`](./use-cases.md) | Actores y casos de uso agrupados en Core Use Cases con relaciones include/extend |
| [`domain-model.md`](./domain-model.md) | Modelo de dominio / entidades principales (relacional) |
| [`architecture.md`](./architecture.md) | Arquitectura general: 3 capas, MVC (frontend), Sistema Estratificado modularizado (backend), servicio externo de diálogo de NPC |
| [`design-patterns.md`](./design-patterns.md) | Strategy + Decorator (RuleSet), Pipes & Filters + Blackboard (diálogo de NPC) y Facade (proveedor de IA) — incluye tabla comparativa canónica |

## Diagramas de Casos de Uso (uno por grupo funcional, separados por rol DM/Player)

| Diagrama | Grupo |
|---|---|
| `diagrams/uc-account.puml` | Cuenta de Usuario (compartido, previo a autenticación) |
| `diagrams/uc-campaign-management-dm.puml` | Gestión de Campañas — DM |
| `diagrams/uc-campaign-management-player.puml` | Gestión de Campañas — Player |
| `diagrams/uc-character-management-dm.puml` | Gestión de Personajes — DM (consulta) |
| `diagrams/uc-character-management-player.puml` | Gestión de Personajes — Player |
| `diagrams/uc-session-management-dm.puml` | Gestión de Sesiones de Juego — DM (incluye Eventos UC-D6 y Bitácora UC-D7) |
| `diagrams/uc-session-management-player.puml` | Gestión de Sesiones de Juego — Player |
| `diagrams/uc-enemy-management-dm.puml` | Gestión de Enemigos — DM (pendiente de implementación) |
| `diagrams/uc-ruleset-management-dm.puml` | Gestión de RuleSets de Campaña — DM |
| `diagrams/uc-npc-dialogue-dm.puml` | Generación de Diálogo de NPC (IA) — DM |

## Otros Diagramas UML

| Diagrama | Descripción |
|---|---|
| `diagrams/er-diagram.puml` | Diagrama Entidad-Relación (SQL Server) |
| `diagrams/class-ruleset-patterns.puml` | Clases: Strategy + Decorator para RuleSet |
| `diagrams/class-ai-provider-facade.puml` | Clases: Facade para selección de proveedor de IA |
| `diagrams/component-architecture.puml` | Arquitectura general (3 capas, MVC, Sistema Estratificado modularizado) |
| `diagrams/component-npc-dialogue-service.puml` | Servicio externo de diálogo de NPC (Pipes & Filters + Blackboard) |
| `diagrams/sequence-auth.puml` | Secuencia: Registro y Login |
| `diagrams/sequence-campaign.puml` | Secuencia: Crear y unirse a una campaña |
| `diagrams/sequence-session-lifecycle.puml` | Secuencia: Ciclo de vida de una sesión de juego |
| `diagrams/sequence-character-creation.puml` | Secuencia: Creación de personaje |
| `diagrams/sequence-ruleset-override.puml` | Secuencia: Consulta de ítem con RuleSet personalizado |
| `diagrams/sequence-npc-dialogue-generation.puml` | Secuencia: Generación de diálogo de NPC + guardado manual opcional |
| `diagrams/sequence-session-logs.puml` | Secuencia: Registrar y consultar bitácora de sesión (entradas manuales combat/general) |
| `diagrams/sequence-session-event.puml` | Secuencia: Registrar evento de sesión (UC-D6) — persistencia, difusión en tiempo real vía WebSocket y registro automático en bitácora (`type=action`) |

> Los diagramas de secuencia se irán ampliando a futuro (p. ej. reprogramación de sesión, confirmación de asistencia) conforme se definan esos casos de uso — ver sección 10 de `use-cases.md`.

## Cómo visualizar los diagramas

Los diagramas están escritos en [PlantUML](https://plantuml.com/). Para renderizarlos:

1. **VSCode**: instalar la extensión "PlantUML" y abrir el archivo `.puml` (usar `Alt+D` para previsualizar).
2. **CLI**: `plantuml diagrams/*.puml` (requiere Java + Graphviz, o el `.jar` de PlantUML).
3. **Online**: pegar el contenido en https://www.plantuml.com/plantuml/uml/

## Estado

Este documento vive junto al código y debe actualizarse a medida que evolucionan los requisitos y el modelo de dominio. Los módulos marcados como `TBD` (p. ej. gestión de enemigos, eventos de sesión) están reflejados como casos de uso pendientes en sus respectivos grupos. Las decisiones de arquitectura de detalle pendientes (autenticación, despliegue, ORM) se listan en `architecture.md`.
