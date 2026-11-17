# Índice de Casos de Uso — DnDManager

Formato `CU-CCC-XXX` (CCC: componente, XXX: caso de uso). El caso de uso núcleo de cada componente es `001`. La tabla de equivalencias con los IDs anteriores está en [`numbering.md`](./numbering.md). El número de página se agrega en el documento final.

**Tipo**: Núcleo · Incluido (`<<include>>` del núcleo) · Extiende (`<<extend>>`) · Apoyo (caso de uso de soporte, no núcleo).

## 001 — Cuenta
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-001-001 | Gestionar Cuenta de Usuario | Núcleo | Usuario | RF-001, RF-002 |
| CU-001-002 | Registrar Usuario | Incluido | Usuario no autenticado | RF-001, RNF-005 |
| CU-001-003 | Iniciar Sesión | Incluido | Usuario no autenticado | RF-002, RS-005, RNF-005 |
| CU-001-004 | Cerrar Sesión | Extiende | Usuario | RF-004 |
| CU-001-005 | Recuperar Contraseña | Extiende | Usuario | RF-005 |

## 002 — Campañas
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-002-001 | Administrar Campañas | Núcleo | DM | RF-006, RF-012, RF-013 |
| CU-002-002 | Crear Campaña | Incluido | DM | RF-006, RF-007, RF-016, RD-002, RD-003 |
| CU-002-003 | Consultar Campañas y Detalle | Incluido | DM / Jugador | RF-012, RF-013, RNF-004 |
| CU-002-004 | Editar Campaña | Extiende | DM | RF-010 |
| CU-002-005 | Eliminar Campaña | Extiende | DM | RF-011 |
| CU-002-006 | Gestionar Código de Invitación | Extiende | DM | RF-014, RD-003 |
| CU-002-007 | Remover Jugador de la Campaña | Extiende | DM | RF-015 |
| CU-002-008 | Unirse a una Campaña | Extiende | Jugador | RF-008 |
| CU-002-009 | Abandonar una Campaña | Extiende | Jugador | RF-009 |

## 003 — Personajes
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-003-001 | Gestionar Personajes de Usuario | Núcleo | Jugador | RF-017, RF-018 |
| CU-003-002 | Crear Personaje | Incluido | Jugador | RF-017, RF-021, RD-016, RS-001 |
| CU-003-003 | Editar Personaje | Extiende | Jugador | RF-019 |
| CU-003-004 | Eliminar Personaje | Extiende | Jugador | RF-019 |
| CU-003-005 | Consultar Personajes | Incluido | Jugador / DM | RF-018, RF-020 |
| CU-003-006 | Consultar Catálogo D&D5e | Incluido | Sistema | RF-021, RS-001 |

## 004 — Sesiones (con Planificación)
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-004-001 | Gestionar Sesiones de Campaña | Núcleo | DM | RF-022, RF-029 |
| CU-004-002 | Crear Sesión | Incluido | DM | RF-022, RF-027 |
| CU-004-003 | Consultar Sesiones y Detalle | Incluido | DM / Jugador | RF-029, RF-028, RNF-004 |
| CU-004-004 | Gestionar Ciclo de Vida de la Sesión | Extiende | DM | RF-024, RF-025, RD-004, RNF-012 |
| CU-004-005 | Proponer Fechas | Incluido | DM | RF-030 |
| CU-004-006 | Consultar Propuestas y Resultados | Incluido | DM / Jugador | RF-032, RD-007 |
| CU-004-007 | Confirmar Fecha | Incluido | DM | RF-033, RD-005 |
| CU-004-008 | Reprogramar Sesión | Extiende | DM | RF-034, RD-008 |
| CU-004-009 | Votar Fechas | Extiende | Jugador | RF-031, RD-006 |
| CU-004-010 | Unirse / Abandonar Sesión | Extiende | Jugador | RF-023 |

## 005 — Eventos y Bitácora
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-005-001 | Gestionar Eventos de Sesión | Núcleo | DM | RF-035, RD-011, RD-017 |
| CU-005-002 | Difundir Evento en Tiempo Real | Incluido | Sistema | RF-036, RNF-007, RS-004 |
| CU-005-003 | Registrar Entrada de Acción en Bitácora | Incluido | Sistema | RF-039, RD-012 |
| CU-005-004 | Registrar Evento de Daño | Extiende | DM | RF-035, RD-011, RD-017, RD-018 |
| CU-005-005 | Registrar Evento de Curación | Extiende | DM | RF-035, RD-011, RD-017, RD-018 |
| CU-005-006 | Registrar Evento de XP | Extiende | DM | RF-035, RD-011, RD-017 |
| CU-005-007 | Registrar Evento de Loot | Extiende | DM | RF-035, RD-011, RD-017, RD-019 |
| CU-005-008 | Registrar Evento Personalizado | Extiende | DM | RF-035, RD-011, RD-017 |
| CU-005-009 | Consultar Historial de Eventos | Extiende | DM / Jugador | RF-040, RD-020 |
| CU-005-010 | Reconstruir Estado tras Reconexión | Extiende | Jugador / DM | RF-041, RNF-007 |
| CU-005-011 | Gestionar Bitácora de Sesión | Extiende | DM | RF-037, RF-038, RD-012 |
| CU-005-012 | Registrar Entrada de Combate | Incluido | DM | RF-037 |
| CU-005-013 | Registrar Entrada General | Incluido | DM | RF-037 |
| CU-005-014 | Consultar Bitácora | Incluido | DM / Jugador | RF-038 |

## 006 — RuleSets
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-006-001 | Personalizar RuleSet de Campaña | Núcleo | DM | RF-043, RF-044, RF-047, RD-013, RD-014, RNF-010, RS-007 |
| CU-006-002 | Asignar Sistema de Reglas Base | Incluido | DM | RF-016, RD-013 |
| CU-006-003 | Consultar RuleSet Efectivo | Incluido | DM | RF-045 |
| CU-006-004 | Modificar Estadística de Ítem / Hechizo | Extiende | DM | RF-043, RD-014 |
| CU-006-005 | Banear Arma / Hechizo | Extiende | DM | RF-044, RD-014 |
| CU-006-006 | Quitar Override | Extiende | DM | RF-046 |

## 007 — Diálogo de NPC
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-007-001 | Generar Diálogo de NPC | Núcleo | DM | RF-048, RD-015, RS-002, RNF-006 |
| CU-007-002 | Definir Parámetros del NPC | Incluido | DM | RF-048 |
| CU-007-003 | Construir Prompt (Blackboard) | Incluido | Servicio de IA | RS-008 |
| CU-007-004 | Solicitar Generación al Servicio de IA | Incluido | Servicio de IA | RS-002, RS-008 |
| CU-007-005 | Guardar Diálogo en Bitácora General | Extiende | DM | RF-050 |
| CU-007-006 | Regenerar Diálogo | Extiende | DM | RF-049 |
| CU-007-007 | Consultar Historial de Diálogos | Extiende | DM | RF-051 |
| CU-007-008 | Manejar Falla del Servicio de IA | Extiende | Sistema | RF-052, RNF-006 |

## 008 — Notas
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-008-001 | Gestionar Notas de Sesión | Apoyo | DM | RF-026, RD-009 |
| CU-008-002 | Editar Notas de Sesión | Incluido | DM | RF-026 |
| CU-008-003 | Transferir Notas a Otra Sesión | Extiende | DM | RF-027, RD-010 |
| CU-008-004 | Consultar Notas de Sesión | Incluido | DM / Jugador | RF-028, RNF-004 |

## 009 — Enemigos
| Código | Nombre | Tipo | Actor primario | Requisitos |
|---|---|---|---|---|
| CU-009-001 | Gestionar Enemigos de Campaña | Núcleo | DM | RF-042 |
| CU-009-002 a CU-009-005 | Crear, Editar, Eliminar y Consultar Enemigos | Incluido / Extiende | DM | RF-042 |


## Trazabilidad requisito → casos de uso

Los requisitos **globales** se aplican a todos los casos de uso y no se repiten fila por fila: RNF-001 (autenticación; no aplica a registro e inicio de sesión), RNF-002 (autorización por rol de campaña), RNF-003 (validación de datos), RNF-008, RNF-009, RNF-011, RF-053, RF-054, RD-001, RS-003, RS-006, RS-009, RS-010 y RE-001 a RE-005.

| Requisito | Casos de uso que lo cubren |
|---|---|
| RF-001 | CU-001-001, CU-001-002 |
| RF-002 | CU-001-001, CU-001-003 |
| RF-003 | — |
| RF-004 | CU-001-004 |
| RF-005 | CU-001-005 |
| RF-006 | CU-002-001, CU-002-002 |
| RF-007 | CU-002-002 |
| RF-008 | CU-002-008 |
| RF-009 | CU-002-009 |
| RF-010 | CU-002-004 |
| RF-011 | CU-002-005 |
| RF-012 | CU-002-001, CU-002-003 |
| RF-013 | CU-002-001, CU-002-003 |
| RF-014 | CU-002-006 |
| RF-015 | CU-002-007 |
| RF-016 | CU-002-002, CU-006-002 |
| RF-017 | CU-003-001, CU-003-002 |
| RF-018 | CU-003-001, CU-003-005 |
| RF-019 | CU-003-003, CU-003-004 |
| RF-020 | CU-003-005 |
| RF-021 | CU-003-002, CU-003-006 |
| RF-022 | CU-004-001, CU-004-002 |
| RF-023 | CU-004-010 |
| RF-024 | CU-004-004 |
| RF-025 | CU-004-004 |
| RF-026 | CU-008-001, CU-008-002 |
| RF-027 | CU-004-002, CU-008-003 |
| RF-028 | CU-004-003, CU-008-004 |
| RF-029 | CU-004-001, CU-004-003 |
| RF-030 | CU-004-005 |
| RF-031 | CU-004-009 |
| RF-032 | CU-004-006 |
| RF-033 | CU-004-007 |
| RF-034 | CU-004-008 |
| RF-035 | CU-005-001, CU-005-004, CU-005-005, CU-005-006, CU-005-007, CU-005-008 |
| RF-036 | CU-005-002 |
| RF-037 | CU-005-011, CU-005-012, CU-005-013 |
| RF-038 | CU-005-011, CU-005-014 |
| RF-039 | CU-005-003 |
| RF-040 | CU-005-009 |
| RF-041 | CU-005-010 |
| RF-042 | CU-009-001, CU-009-002 a 009-005 |
| RF-043 | CU-006-001, CU-006-004 |
| RF-044 | CU-006-001, CU-006-005 |
| RF-045 | CU-006-003 |
| RF-046 | CU-006-006 |
| RF-047 | CU-006-001 |
| RF-048 | CU-007-001, CU-007-002 |
| RF-049 | CU-007-006 |
| RF-050 | CU-007-005 |
| RF-051 | CU-007-007 |
| RF-052 | CU-007-008 |
| RNF-004 | CU-002-003, CU-004-003, CU-008-004 |
| RNF-005 | CU-001-002, CU-001-003 |
| RNF-006 | CU-007-001, CU-007-008 |
| RNF-007 | CU-005-002, CU-005-010 |
| RNF-010 | CU-006-001 |
| RNF-012 | CU-004-004 |
| RD-002 | CU-002-002 |
| RD-003 | CU-002-002, CU-002-006 |
| RD-004 | CU-004-004 |
| RD-005 | CU-004-007 |
| RD-006 | CU-004-009 |
| RD-007 | CU-004-006 |
| RD-008 | CU-004-008 |
| RD-009 | CU-008-001 |
| RD-010 | CU-008-003 |
| RD-011 | CU-005-001, CU-005-004, CU-005-005, CU-005-006, CU-005-007, CU-005-008 |
| RD-012 | CU-005-003, CU-005-011 |
| RD-013 | CU-006-001, CU-006-002 |
| RD-014 | CU-006-001, CU-006-004, CU-006-005 |
| RD-015 | CU-007-001 |
| RD-016 | CU-003-002 |
| RD-017 | CU-005-001, CU-005-004, CU-005-005, CU-005-006, CU-005-007, CU-005-008 |
| RD-018 | CU-005-004, CU-005-005 |
| RD-019 | CU-005-007 |
| RD-020 | CU-005-009 |
| RS-001 | CU-003-002, CU-003-006 |
| RS-002 | CU-007-001, CU-007-004 |
| RS-004 | CU-005-002 |
| RS-005 | CU-001-003 |
| RS-007 | CU-006-001 |
| RS-008 | CU-007-003, CU-007-004 |
