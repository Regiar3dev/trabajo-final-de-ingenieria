# Patrones de Diseño — DnDManager

Este documento describe los patrones de diseño adoptados para resolver requisitos específicos del dominio, junto con su justificación y los diagramas asociados.

> Pipes & Filters y Blackboard (servicio de generación de diálogo de NPC) son decisiones de **arquitectura**, no patrones de diseño; se documentan en [`architecture.md`](./architecture.md), sección 4.

## 1. Strategy — Asignación de RuleSets

### Problema

- El sistema debe soportar múltiples sistemas de reglas de juego de mesa (D&D 5e hoy, potencialmente Pathfinder u otros a futuro), sin que agregar un sistema nuevo requiera modificar el código existente.

### Solución

- **Strategy** (`IRuleSetProvider`): cada sistema de reglas (D&D 5e, Pathfinder, ...) implementa una interfaz común para resolver items, hechizos, armas y monstruos. Agregar un sistema nuevo implica únicamente escribir una nueva clase concreta (`DnD5eRuleSetProvider`, `PathfinderRuleSetProvider`), respetando el principio Open/Closed.
- Una **Factory** (`RuleSetProviderFactory`) resuelve qué Strategy concreta instanciar según el `RuleSystem` asignado a la campaña (`CampaignRuleSet.rule_system_id`).

### Diagramas

- Clases: [`diagrams/class-ruleset-patterns.puml`](./diagrams/class-ruleset-patterns.puml)
- Secuencia de uso: [`diagrams/sequence-ruleset-override.puml`](./diagrams/sequence-ruleset-override.puml)

### Por qué Strategy y no Template Method

- **Template Method** no aplica: no hay un algoritmo con pasos fijos y "huecos" a redefinir por subclases; lo que varía es el *origen de los datos* (sistema de reglas) y una *capa opcional de reemplazo* (personalización), que es exactamente el par Strategy/Decorator.

### Comparación canónica

| Título                       | Contenido                                                                                                                                                                                                                                                                                                                                                                     |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nombre de Implementación** | Asignación de RuleSets                                                                                                                                                                                                                                                                                                                                                        |
| **Patrón**                   | Strategy                                                                                                                                                                                                                                                                                                                                                                      |
| **Cambios previstos**        | Se sabe de antemano que se agregarán nuevos sistemas de reglas (Pathfinder, etc.) sin tocar código existente (Open/Closed).                                                                                                                                                                                                                                                   |
| **Funcionalidad**            | Cada sistema de reglas resuelve items/hechizos/armas/monstruos con lógica propia (p. ej. distinta API o catálogo fuente).                                                                                                                                                                                                                                                     |
| **Restricciones de Diseño**  | El llamador (`CampaignRuleSetDecorator`) debe poder tratar cualquier sistema de reglas de forma intercambiable y uniforme en tiempo de ejecución, seleccionado dinámicamente por campaña (`CampaignRuleSet.rule_system_id`).                                                                                                                                                  |
| **Dónde**                    | *`Strategy`* **es** *`IRuleSetProvider`* <br> *`ConcreteStrategyA`* **es** *`DnD5eRuleSetProvider`* <br> *`ConcreteStrategyB (futuro)`* **es** *`PathfinderRuleSetProvider`* <br> *`Context`* **es** *`CampaignRuleSetDecorator`* (mantiene la referencia `wrapped: IRuleSetProvider`) <br> *`Selección de Strategy`* **es** *`RuleSetProviderFactory.createFor(ruleSystem)`* |
| **Diagrama**                 | [`diagrams/class-ruleset-patterns.puml`](./diagrams/class-ruleset-patterns.puml)                                                                                                                                                                                                                                                                                              |
| **Comentarios**              | Ver sección 1 de este documento y [`diagrams/sequence-ruleset-override.puml`](./diagrams/sequence-ruleset-override.puml). Clave: el Strategy resuelve el catálogo **base** (sin overrides); la personalización por campaña es responsabilidad exclusiva del Decorator (tabla siguiente), nunca del Strategy.                                                                  |

---

## 2. Decorator — Personalización de RuleSet por Campaña

### Problema

- Dentro de una campaña puntual, el DM debe poder personalizar ese sistema base: banear armas/hechizos o modificar estadísticas de un item, sin alterar el catálogo compartido por el resto de las campañas.

### Solución

- **Decorator** (`CampaignRuleSetDecorator`): envuelve al Strategy base seleccionado por la campaña. Ante cada consulta, revisa primero si existe un `RuleOverride` aplicable (ban / modify_stat); si lo hay, lo aplica (o corta la respuesta indicando que el ítem está baneado); si no, delega transparentemente en el proveedor base envuelto.

### Diagramas

- Clases: [`diagrams/class-ruleset-patterns.puml`](./diagrams/class-ruleset-patterns.puml)
- Secuencia de uso: [`diagrams/sequence-ruleset-override.puml`](./diagrams/sequence-ruleset-override.puml)

### Por qué Decorator y no Chain of Responsibility

- **Chain of Responsibility** para los overrides fue considerado, pero un ítem solo tiene, como máximo, un override relevante por campaña (ban *o* modify_stat) — no hay una cadena de handlers que se pasen la solicitud entre sí, sino una única consulta indexada por `target_key`. Decorator expresa mejor la idea de "capa que envuelve y opcionalmente reemplaza el comportamiento base".

### Comparación canónica

| Título | Contenido |
|---|---|
| **Nombre de Implementación** | Personalización de RuleSet por Campaña |
| **Patrón** | Decorator |
| **Cambios previstos** | El conjunto de tipos de override (`ban`, `modify_stat`, y otros a futuro como `modify_cost`) puede crecer sin alterar los proveedores base ni el resto del sistema. |
| **Funcionalidad** | Un DM puede banear o modificar estadísticas de items/hechizos solo dentro de su campaña, sin afectar el catálogo compartido por otras campañas que usan el mismo `RuleSystem`. |
| **Restricciones de Diseño** | La personalización debe ser **opcional y componible** sobre cualquier Strategy base, sin que el Strategy sepa que está siendo envuelto (principio de responsabilidad única). |
| **Dónde** | *`Component`* **es** *`IRuleSetProvider`* (misma interfaz común que Strategy) <br> *`ConcreteComponent`* **es** *`DnD5eRuleSetProvider`* / *`PathfinderRuleSetProvider`* <br> *`Decorator`* **es** *`CampaignRuleSetDecorator`* (atributo `wrapped: IRuleSetProvider`, agrega `overrides: RuleOverride[]`) |
| **Diagrama** | [`diagrams/class-ruleset-patterns.puml`](./diagrams/class-ruleset-patterns.puml) |
| **Comentarios** | Ver sección 2 de este documento. Clave: se descartó **Chain of Responsibility** porque no hay una cadena de handlers — cada consulta tiene, como máximo, **un** override aplicable (búsqueda indexada por `target_key`), lo cual encaja mejor con "envolver y opcionalmente reemplazar" (Decorator) que con "pasar la solicitud por una cadena". |

---

## 3. Facade — Selección de Proveedor de IA

### Problema

- El filtro "Invocar Modelo de IA" del pipeline del servicio de diálogo (ver la sección de arquitectura) necesita comunicarse con un proveedor de IA concreto (OpenAI, un modelo auto-hospedado, u otro a futuro), cada uno con su propio esquema de autenticación, formato de request/response, límites de tokens y manejo de errores.
- No queremos que el resto del pipeline (ni el backend principal) conozca esos detalles, ni que cambiar de proveedor implique tocar código disperso por varios puntos del sistema.

### Solución

- **Facade** (`AiProviderFacade`): expone una única operación simple (`generateCompletion(prompt, options)`) al filtro que la consume, ocultando toda la complejidad de los subsistemas concretos (`OpenAiClient`, `LocalLlmClient`, ...).
- El Facade resuelve internamente, a partir de una configuración externa (`AiProviderConfig.activeProvider`), a cuál cliente concreto delegar la llamada. Agregar un nuevo proveedor implica escribir un nuevo cliente que implemente `ILlmClient`, sin modificar el Facade ni el filtro que lo invoca.
- A diferencia del par Strategy + Decorator (secciones 1 y 2), aquí **no** hay necesidad de una interfaz de estrategia expuesta al llamador ni de una capa de "override": el objetivo es únicamente **simplificar y desacoplar** el acceso a un subsistema externo complejo y cambiante, que es exactamente el propósito de Facade.

### Diagramas

- Clases: [`diagrams/class-ai-provider-facade.puml`](./diagrams/class-ai-provider-facade.puml)
- Contexto dentro del pipeline: [`diagrams/component-npc-dialogue-service.puml`](./diagrams/component-npc-dialogue-service.puml) (Facade ubicado dentro del filtro "Invocar Modelo de IA")

### Por qué Facade y no Strategy

- Se consideró reutilizar Strategy (como en RuleSet) para el proveedor de IA, ya que ambos casos "seleccionan una implementación concreta según configuración". La diferencia clave es que en RuleSet el llamador (`CampaignRuleSetDecorator`) necesita tratar a la Strategy como **intercambiable en tiempo de ejecución por campaña** y además envolverla con una capa de personalización (Decorator) — hay variabilidad de negocio real que el llamador debe modelar. En cambio, el llamador del proveedor de IA (el filtro "Invocar Modelo de IA") no necesita saber que existen múltiples proveedores ni razonar sobre cuál usar: solo quiere "un texto a partir de un prompt". Facade es más simple y ajustado quirúrgicamente a ese caso: **una interfaz mínima que oculta subsistemas heterogéneos**, sin exponer la variabilidad como parte del contrato.

### Comparación canónica

| Título | Contenido |
|---|---|
| **Nombre de Implementación** | Selección de Proveedor de IA |
| **Patrón** | Facade |
| **Cambios previstos** | El proveedor de IA (OpenAI, modelo local auto-hospedado, u otro) puede cambiarse por configuración o evolucionar sin que el pipeline que lo invoca se entere. |
| **Funcionalidad** | Cada proveedor tiene su propio esquema de autenticación, formato de request/response y manejo de límites/errores — el llamador solo necesita "generar texto a partir de un prompt". |
| **Restricciones de Diseño** | El filtro "Invocar Modelo de IA" del pipeline (Pipes & Filters) no debe conocer subsistemas externos heterogéneos; a diferencia de RuleSet, aquí el llamador **no necesita razonar sobre cuál proveedor está activo**, solo consumir una interfaz mínima y estable. |
| **Dónde** | *`Facade`* **es** *`AiProviderFacade`* (método `generateCompletion(prompt, options)`) <br> *`Subsistemas complejos`* **son** *`OpenAiClient`*, *`LocalLlmClient`* (futuro), ambos detrás de `ILlmClient` <br> *`Configuración de selección`* **es** *`AiProviderConfig.activeProvider`* |
| **Diagrama** | [`diagrams/class-ai-provider-facade.puml`](./diagrams/class-ai-provider-facade.puml) |
| **Comentarios** | Ver sección 3 de este documento y [`diagrams/component-npc-dialogue-service.puml`](./diagrams/component-npc-dialogue-service.puml) (Facade ubicado dentro del filtro "Invocar Modelo de IA" del pipeline Pipes & Filters + Blackboard). Clave: **no se usó Strategy** aquí porque el llamador no necesita tratar la variabilidad como parte de su contrato — solo desea ocultar la complejidad de un subsistema externo, que es el propósito específico de Facade. |
