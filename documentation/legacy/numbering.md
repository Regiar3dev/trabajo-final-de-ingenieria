# Numeración de Casos de Uso — DnDManager (CU-CCC-XXX)

> Formato: `CU-CCC-XXX`, donde **CCC** es el número de componente (módulo) y **XXX** el número de caso de uso dentro del componente. El caso de uso núcleo de cada componente es siempre `001`.
> Los IDs antiguos (UC-B0, UC-D6, etc.) fueron reemplazados en toda la documentación; la columna "ID anterior" es la tabla de equivalencias.
> **Nuevo** = caso de uso agregado en esta ronda de diseño. Los casos **nuevos** todavía no están desarrollados en `use-cases.md` ni en los diagramas; se incorporarán al redactar sus especificaciones. **Jugador** = documentado por el compañero, numerado aquí solo para evitar colisiones.

## Componentes

| CCC | Componente | Grupo anterior | Responsable |
|---|---|---|---|
| 001 | Cuenta | A | Compartido |
| 002 | Campañas | B | DM |
| 003 | Personajes | C | Jugador |
| 004 | Sesiones (con Planificación) | D, I | DM |
| 005 | Eventos y Bitácora | D6, D7 | DM |
| 006 | RuleSets | F | DM |
| 007 | Diálogo de NPC | G | DM |
| 008 | Notas | H | DM |
| 009 | Enemigos | E | Diferido |

## 001 — Cuenta (compartido)
| CU | Nombre | ID anterior |
|---|---|---|
| CU-001-001 | Gestionar Cuenta de Usuario (núcleo) | UC-A0 |
| CU-001-002 | Registrar Usuario | UC-A1 |
| CU-001-003 | Iniciar Sesión | UC-A2 |
| CU-001-004 | Cerrar Sesión (TBD) | UC-A3 |
| CU-001-005 | Recuperar Contraseña (TBD) | UC-A4 |

## 002 — Campañas
| CU | Nombre | ID anterior |
|---|---|---|
| CU-002-001 | Administrar Campañas (núcleo) | UC-B0 |
| CU-002-002 | Crear Campaña (incluye CU-006-002) | UC-B1 |
| CU-002-003 | Consultar Campañas y Detalle | UC-B5 |
| CU-002-004 | Editar Campaña | UC-B4 (parte) |
| CU-002-005 | Eliminar Campaña | UC-B4 (parte) — **nuevo** (separado de Editar) |
| CU-002-006 | Gestionar Código de Invitación | **nuevo** |
| CU-002-007 | Remover Jugador de la Campaña | **nuevo** |
| CU-002-008 | Unirse a una Campaña (Jugador) | UC-B2 |
| CU-002-009 | Abandonar una Campaña (Jugador) | UC-B3 |

## 003 — Personajes (Jugador; numeración provisoria)
| CU | Nombre | ID anterior |
|---|---|---|
| CU-003-001 | Gestionar Personajes de Usuario (núcleo) | UC-C0 |
| CU-003-002 | Crear Personaje | UC-C1 |
| CU-003-003 | Editar Personaje | UC-C2 |
| CU-003-004 | Eliminar Personaje | UC-C3 |
| CU-003-005 | Consultar Personajes | UC-C4 |
| CU-003-006 | Consultar Catálogo D&D5e | UC-C5 |

## 004 — Sesiones (con Planificación)
| CU | Nombre | ID anterior |
|---|---|---|
| CU-004-001 | Gestionar Sesiones de Campaña (núcleo; absorbe Planificar Sesiones) | UC-D0 + UC-I0 |
| CU-004-002 | Crear Sesión | UC-D1 |
| CU-004-003 | Consultar Sesiones y Detalle | UC-D5 |
| CU-004-004 | Gestionar Ciclo de Vida de la Sesión | UC-D3 |
| CU-004-005 | Proponer Fechas | UC-I1 |
| CU-004-006 | Consultar Propuestas y Resultados | UC-I3 |
| CU-004-007 | Confirmar Fecha | UC-I4 |
| CU-004-008 | Reprogramar Sesión | UC-I5 |
| CU-004-009 | Votar Fechas (Jugador) | UC-I2 |
| CU-004-010 | Unirse / Abandonar Sesión (Jugador) | UC-D2 |

UC-D4 (Agregar Notas a Sesión) queda absorbido por CU-008-xxx. UC-I0 se fusiona en CU-004-001.

## 005 — Eventos y Bitácora
| CU | Nombre | ID anterior |
|---|---|---|
| CU-005-001 | Gestionar Eventos de Sesión (núcleo) | UC-D6 |
| CU-005-002 | Difundir Evento en Tiempo Real | UC-D6 (include) |
| CU-005-003 | Registrar Entrada de Acción en Bitácora | UC-D6 (include) |
| CU-005-004 | Registrar Evento de Daño | **nuevo** (confirmado) |
| CU-005-005 | Registrar Evento de Curación | **nuevo** (confirmado) |
| CU-005-006 | Registrar Evento de XP | **nuevo** (confirmado) |
| CU-005-007 | Registrar Evento de Loot | **nuevo** (confirmado) |
| CU-005-008 | Registrar Evento Personalizado | **nuevo** (confirmado) |
| CU-005-009 | Consultar Historial de Eventos | **nuevo** (confirmado) |
| CU-005-010 | Reconstruir Estado tras Reconexión | **nuevo** (confirmado) |
| CU-005-011 | Gestionar Bitácora de Sesión | UC-D7 |
| CU-005-012 | Registrar Entrada de Combate | UC-D7a |
| CU-005-013 | Registrar Entrada General | UC-D7b |
| CU-005-014 | Consultar Bitácora | UC-D7c |

## 006 — RuleSets
| CU | Nombre | ID anterior |
|---|---|---|
| CU-006-001 | Personalizar RuleSet de Campaña (núcleo) | UC-F0 |
| CU-006-002 | Asignar Sistema de Reglas Base (incluido por CU-002-002) | UC-F1 |
| CU-006-003 | Consultar RuleSet Efectivo | **nuevo** |
| CU-006-004 | Modificar Estadística de Ítem / Hechizo | UC-F2 |
| CU-006-005 | Banear Arma / Hechizo | UC-F3 |
| CU-006-006 | Quitar Override | **nuevo** |

## 007 — Diálogo de NPC
| CU | Nombre | ID anterior |
|---|---|---|
| CU-007-001 | Generar Diálogo de NPC (núcleo) | UC-G0 |
| CU-007-002 | Definir Parámetros del NPC | **nuevo** |
| CU-007-003 | Construir Prompt (Blackboard) | UC-G1 |
| CU-007-004 | Solicitar Generación al Servicio de IA | UC-G2 |
| CU-007-005 | Guardar Diálogo en Bitácora General | UC-G3 |
| CU-007-006 | Regenerar Diálogo | **nuevo** |
| CU-007-007 | Consultar Historial de Diálogos | **nuevo** |
| CU-007-008 | Manejar Falla del Servicio de IA | **nuevo** |

## 008 — Notas
| CU | Nombre | ID anterior |
|---|---|---|
| CU-008-001 | Gestionar Notas de Sesión (de apoyo, no núcleo) | UC-H0 (borrador) |
| CU-008-002 | Editar Notas de Sesión | UC-H1 |
| CU-008-003 | Transferir Notas a Otra Sesión | UC-H2 |
| CU-008-004 | Consultar Notas de Sesión | UC-H3 |

## 009 — Enemigos (diferido)
UC-E0 a UC-E4 pasan a CU-009-001 a CU-009-005 si se retoman.

## Puntos pendientes
- La numeración de los componentes 001 y 003 debe acordarse con el compañero (Jugador).
- Al renumerar, los borradores de Notas y Planificación (`uc-notes*.puml`, `uc-scheduling*.puml`, `sequence-*.puml`, `er-scheduling.puml`) deben actualizarse a los nuevos IDs.
