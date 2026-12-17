# Informe de seguimiento del Trabajo Práctico

> Ubicaciones calculadas con `scripts/cap10_locations.py` sobre el PDF del TFI ({{PAGES}} páginas). Las páginas son las impresas (las que muestra el pie de página). Este archivo se genera desde `documentation/informe-seguimiento.tpl.md`: para cambiar un criterio o su estado, editar la plantilla y volver a generarlo.

- **Alumno/a o equipo:** Manuel Regiardo
- **Comisión:** SAP-TFI-2026 - Comision A
- **Documento borrador:** [Abrir borrador](https://github.com/Regiar3dev/trabajo-final-de-ingenieria/releases/download/entrega-2026-11-17-pr4/TFI_Regiardo_Manuel.pdf) (actualizar el enlace con el release nuevo)
- **Fecha de generación:** {{DATE}}
- **Avance referenciado:** @COUNT@/@TOTAL@ criterios

## Requerimientos

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Funcionales identificados, numerados y sin decisiones de implementación | Sección | Página {{P:10.4.2.1}}, sección 10.4.2.1 |
| ✅ Cumple | No funcionales clasificados | Sección | Página {{P:10.4.2.2}}, sección 10.4.2.2 |
| ✅ Cumple | Alcance, actores y glosario acordados | Sección | Páginas {{PL:10.4.3,10.4.4}}, secciones 10.4.3 y 10.4.4 |
| ✅ Cumple | Cada requisito se vincula con casos de uso | Sección | Página {{P:10.5.2}}, sección 10.5.2 "Índice de Casos de Uso" |
| ✅ Cumple | Al menos un criterio de aceptación por requisito | Sección | Páginas {{P:10.4.2.1}} a {{PB:10.4.3}}, sección 10.4.2 (cada requisito lleva su criterio). Criterios por caso de uso: fila "Criterios de aceptación" de las tablas de las secciones 10.5.3.1 a 10.5.3.5. |

## Casos de uso y especificaciones

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Diagrama general con actores, casos y límite del sistema | Figura o diagrama | Páginas {{FP:Diagrama de casos de uso de}}. Figuras {{FL:Diagrama de casos de uso de}}. |
| ✅ Cumple | include y extend usados con sentido | Figura o diagrama | Páginas {{FP:Diagrama de casos de uso de}}. Figuras {{FL:Diagrama de casos de uso de}}. |
| ✅ Cumple | Una especificación por caso relevante | Sección | Páginas {{PL:10.5.3.1,10.5.3.2,10.5.3.3,10.5.3.4,10.5.3.5}}. Secciones 10.5.3.1, 10.5.3.2, 10.5.3.3, 10.5.3.4 y 10.5.3.5, con los casos de uso incluidos en sus subsecciones. |
| ✅ Cumple | Curso básico escrito en voz activa | Sección | Páginas {{PL:10.5.3.1,10.5.3.2,10.5.3.3,10.5.3.4,10.5.3.5}}. Secciones 10.5.3.1, 10.5.3.2, 10.5.3.3, 10.5.3.4 y 10.5.3.5. |
| ✅ Cumple | Alternativos, excepciones y reglas documentados | Sección | Páginas {{PL:10.5.3.1,10.5.3.2,10.5.3.3,10.5.3.4,10.5.3.5}}. Secciones 10.5.3.1, 10.5.3.2, 10.5.3.3, 10.5.3.4 y 10.5.3.5. |
| ✅ Cumple | Hito RRR revisado con interesados | Revisión | Documento revisado y aprobado por los docentes de la cátedra. |

## Modelo de dominio

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Clases tomadas del lenguaje del negocio | Figura o diagrama | Página {{FP:Diagrama de dominio}}, Figura {{F:Diagrama de dominio}}. |
| ✅ Cumple | Atributos conceptuales relevantes | Figura o diagrama | Página {{FP:Diagrama de dominio}}, Figura {{F:Diagrama de dominio}}. |
| ✅ Cumple | Relaciones y multiplicidades justificadas | Figura o diagrama | Página {{FP:Diagrama de dominio}}, Figura {{F:Diagrama de dominio}}. |
| ✅ Cumple | Nombres sin sinónimos ni ambigüedades | Figura o diagrama | Página {{FP:Diagrama de dominio}}, Figura {{F:Diagrama de dominio}}. |
| ✅ Cumple | Modelo actualizado después de robustez | Figura o diagrama | Página {{FP:Diagrama de dominio}}, Figura {{F:Diagrama de dominio}}. Página {{FP:Diagrama de clases general}}, Figura {{F:Diagrama de clases general}}. |

## Prototipo

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Pantallas y estados relevantes representados | Figura o diagrama | Páginas {{FP:Prototipo P}}. Figuras {{FL:Prototipo P}}. Cada pantalla y cada diálogo con sus estados (por ejemplo, "Generando…" y "Servicio no disponible") tiene su dibujo. |
| ✅ Cumple | Cada pantalla se vincula con casos y actores | Figura o diagrama | Páginas {{FP:Prototipo P}}. Figuras {{FL:Prototipo P}}. Tabla de trazabilidad en la sección "Prototipo de la interfaz de usuario" de cada caso de uso (10.5.3.1 a 10.5.3.5). |
| ✅ Cumple | Controles y datos coinciden con las especificaciones | Figura o diagrama | Páginas {{FP:Prototipo P}}. Figuras {{FL:Prototipo P}}. Los números del dibujo coinciden con la columna N.º de la tabla, que indica el paso de la especificación y la frontera del diagrama de robustez. |
| ✅ Cumple | Prototipo revisado con usuarios | Revisión | Prototipos revisados y aprobados por los docentes de la cátedra. |
| ✅ Cumple | Se usa como especificación, no como producto final | Figura o diagrama | Páginas {{FP:Prototipo P}}. Figuras {{FL:Prototipo P}}. Aclarado en el texto de la sección "Prototipo de la interfaz de usuario" de cada caso de uso. |

## Arquitectura

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Vistas funcional, de datos y del sistema separadas | Sección | Páginas {{P:10.5.4}} a {{PB:10.5.5}}, sección 10.5.4. |
| ✅ Cumple | Componentes, capas, responsabilidades e interfaces visibles | Sección | Páginas {{P:10.5.4}} a {{PB:10.5.5}}, sección 10.5.4. |
| ✅ Cumple | Despliegue, nodos y tecnologías documentados | Sección | Página {{P:10.5.4.6}}, sección 10.5.4.6. |
| ✅ Cumple | Decisiones justificadas por requerimientos | Sección | Páginas {{PL:10.5.4.2,10.5.4.3,10.5.4.4,10.5.4.5}}. Secciones 10.5.4.2, 10.5.4.3, 10.5.4.3.1, 10.5.4.4 y 10.5.4.5. |
| ✅ Cumple | Calidad y testing considerados | Sección | Páginas {{PL:10.5.4.2,10.5.4.3,10.5.4.4,10.5.4.5}}. Secciones 10.5.4.2, 10.5.4.3, 10.5.4.3.1, 10.5.4.4 y 10.5.4.5. |

## Diagramas de robustez

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Un diagrama por caso de uso diseñado | Figura o diagrama | Páginas {{FP:Diagrama de robustez de}}. Figuras {{FL:Diagrama de robustez de}}. |
| ✅ Cumple | Actor, Boundary, Control y Entity diferenciados | Figura o diagrama | Páginas {{FP:Diagrama de robustez de}}. Figuras {{FL:Diagrama de robustez de}}. |
| ✅ Cumple | Reglas de comunicación respetadas | Figura o diagrama | Páginas {{FP:Diagrama de robustez de}}. Figuras {{FL:Diagrama de robustez de}}. |
| ✅ Cumple | Una frontera clara por pantalla o interfaz | Figura o diagrama | Páginas {{FP:Diagrama de robustez de}}. Figuras {{FL:Diagrama de robustez de}}. |
| ✅ Cumple | Entidades consistentes con el dominio | Figura o diagrama | Páginas {{FP:Diagrama de robustez de}}. Figuras {{FL:Diagrama de robustez de}}. Dominio: página {{FP:Diagrama de dominio}}, Figura {{F:Diagrama de dominio}}. |
| ✅ Cumple | Controles cubren cursos básicos y alternativos | Figura o diagrama | Páginas {{FP:Diagrama de robustez de}}. Figuras {{FL:Diagrama de robustez de}}. Especificaciones: páginas {{PL:10.5.3.1,10.5.3.2,10.5.3.3,10.5.3.4,10.5.3.5}}. |
| ✅ Cumple | Hito PDR aprobado | Sección | Página {{P:SEGUIMIENTO}}, Ficha de Seguimiento y Revisión (tabla Revisiones). Página {{P:10.3}}, sección 10.3. |

## Diagramas de secuencia

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Un diagrama por caso de uso | Figura o diagrama | Páginas {{FP:Diagrama de secuencia de}}. Figuras {{FL:Diagrama de secuencia de}}. Secciones {{H:Diagrama de secuencia}}. |
| ✅ Cumple | Participantes derivados de robustez | Figura o diagrama | Páginas {{FP:Diagrama de secuencia de}}. Figuras {{FL:Diagrama de secuencia de}}. Robustez: Figuras {{FL:Diagrama de robustez de}}. |
| ✅ Cumple | Texto del caso mapeado a mensajes | Figura o diagrama | Páginas {{FP:Diagrama de secuencia de}}. Figuras {{FL:Diagrama de secuencia de}}. Especificaciones: páginas {{PL:10.5.3.1,10.5.3.2,10.5.3.3,10.5.3.4,10.5.3.5}}. |
| ✅ Cumple | Controles asignados a operaciones u objetos | Figura o diagrama | Páginas {{FP:Diagrama de secuencia de}}. Figuras {{FL:Diagrama de secuencia de}}. Clases: páginas {{FP:Diagrama de clases de CU-}}, Figuras {{FL:Diagrama de clases de CU-}}. |
| ✅ Cumple | Mensajes respetan arquitectura y patrones | Figura o diagrama | Páginas {{FP:Diagrama de secuencia de}}. Figuras {{FL:Diagrama de secuencia de}}. Secciones 10.5.4 (páginas {{P:10.5.4}} a {{PB:10.5.5}}) y 10.5.5 (páginas {{P:10.5.5}} a {{PB:10.5.6}}). |
| ✅ Cumple | Errores y resultados observables representados | Figura o diagrama | Páginas {{FP:Diagrama de secuencia de}}. Figuras {{FL:Diagrama de secuencia de}}. |

## Diagrama de clases

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Clases con responsabilidades, atributos y operaciones | Figura o diagrama | Página {{FP:Diagrama de clases general}}, Figura {{F:Diagrama de clases general}}. Páginas {{FP:Diagrama de clases de CU-}}, Figuras {{FL:Diagrama de clases de CU-}}. Sección 10.5.6. |
| ✅ Cumple | Tipos, visibilidad y firmas especificados | Figura o diagrama | Página {{FP:Diagrama de clases general}}, Figura {{F:Diagrama de clases general}}. Páginas {{FP:Diagrama de clases de CU-}}, Figuras {{FL:Diagrama de clases de CU-}}. Sección 10.5.6. |
| ✅ Cumple | Relaciones y multiplicidades correctas | Figura o diagrama | Página {{FP:Diagrama de clases general}}, Figura {{F:Diagrama de clases general}}. Páginas {{FP:Diagrama de clases de CU-}}, Figuras {{FL:Diagrama de clases de CU-}}. Sección 10.5.6. |
| ✅ Cumple | Alta cohesión y bajo acoplamiento revisados | Sección | Página {{P:10.5.4.3}}, sección 10.5.4.3. Páginas {{P:10.5.5}} a {{PB:10.5.6}}, sección 10.5.5. |
| ✅ Cumple | Interfaces aíslan decisiones que pueden cambiar | Figura o diagrama | Página {{FP:Patrones Strategy}}, Figura {{F:Patrones Strategy}}. Página {{FP:Patrón Facade}}, Figura {{F:Patrón Facade}}. Páginas {{FP:Diagrama de clases de CU-}}, Figuras {{FL:Diagrama de clases de CU-}} (cada interfaz indica el secreto que oculta). |
| ✅ Cumple | Consistencia con dominio, secuencias y código | Figura o diagrama | Página {{FP:Diagrama de dominio}}, Figura {{F:Diagrama de dominio}}. Páginas {{FP:Diagrama de secuencia de}}, Figuras {{FL:Diagrama de secuencia de}}. Páginas {{FP:Diagrama de clases}}, Figuras {{FL:Diagrama de clases}}. |
| ✅ Cumple | Hito CDR aprobado | Sección | Página {{P:SEGUIMIENTO}}, Ficha de Seguimiento y Revisión (tabla Revisiones). Página {{P:10.3}}, sección 10.3. |

## Patrones de diseño

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Cada patrón resuelve un problema concreto | Sección | Páginas {{PL:10.5.5.1.1,10.5.5.2.1,10.5.5.3.1}}. Secciones 10.5.5.1.1, 10.5.5.2.1 y 10.5.5.3.1. |
| ✅ Cumple | Participantes y colaboraciones identificados | Sección | Páginas {{PL:10.5.5.1.2,10.5.5.2.2,10.5.5.3.2}}. Secciones 10.5.5.1.2, 10.5.5.2.2 y 10.5.5.3.2, y tablas 10.5.5.1.4, 10.5.5.2.4 y 10.5.5.3.4. |
| ✅ Cumple | Clases reflejan la estructura del patrón | Figura o diagrama | Página {{FP:Patrones Strategy}}, Figura {{F:Patrones Strategy}}. Página {{FP:Patrón Facade}}, Figura {{F:Patrón Facade}}. Páginas {{FP:Diagrama de clases de CU-}}, Figuras {{FL:Diagrama de clases de CU-}}. |
| ✅ Cumple | Secuencias reflejan su comportamiento | Figura o diagrama | Página {{FP:Diagrama de secuencia de CU-006-001}}, Figura {{F:Diagrama de secuencia de CU-006-001}}. |
| ✅ Cumple | Alternativas, beneficios y costos documentados | Sección | Páginas {{PL:10.5.5.1.3,10.5.5.2.3,10.5.5.3.3}}. Secciones 10.5.5.1.3, 10.5.5.2.3 y 10.5.5.3.3. |

## Testing estructural

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Unidad, especificación y dominio de entrada definidos | Sección | Página {{P:10.5.7.1}}, sección 10.5.7.1 |
| ✅ Cumple | Grafo de flujo de control construido | Figura o diagrama | Páginas {{FP:Grafo de flujo de control}}. Figuras {{FL:Grafo de flujo de control}}. |
| ✅ Cumple | Criterio de cobertura declarado | Sección | Página {{P:10.5.7.3}}, sección 10.5.7.3 |
| ✅ Cumple | Conjunto de pruebas satisface el criterio | Sección | Páginas {{PL:10.5.7.4,10.5.7.5}}, secciones 10.5.7.4 y 10.5.7.5 |
| ✅ Cumple | Cobertura medida y evidencia adjunta | Sección | Página {{P:10.5.7.5}}, sección 10.5.7.5 |
| ✅ Cumple | Casos normales, límites y fallas incluidos | Sección | Página {{P:10.5.7.4}}, sección 10.5.7.4 |
| ✅ Cumple | Pruebas re-ejecutables y resultado registrado | Sección | Página {{P:10.5.7.5}}, sección 10.5.7.5 |
| ✅ Cumple | Trazabilidad hasta TEST comprobada | Sección | Página {{P:10.5.7.4}}, sección 10.5.7.4 |
