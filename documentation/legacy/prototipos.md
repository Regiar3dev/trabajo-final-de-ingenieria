# Guía de dibujo de los prototipos (casos de uso núcleo del DM)

Regla: cada pantalla, diálogo, formulario y botón del dibujo debe tener (a) una frontera en el diagrama de robustez y (b) un paso en la especificación. Las tablas de trazabilidad de cada ficha (`fichas/ficha-cu-XXX-001.md`, sección "Prototipo de la interfaz de usuario") son la lista exacta de lo que hay que dibujar.

## Cómo dibujar
- Una hoja por pantalla o diálogo (P1, P2, ...), en orientación horizontal si es posible.
- Usar **exactamente** el texto de los botones y campos que figura en la tabla de trazabilidad.
- Numerar cada elemento con una llamada: usar el número de la columna **N.º** de la tabla de trazabilidad de la ficha (la numeración vuelve a empezar en 1 en cada pantalla). Escribir, al pie o al margen, el nombre del elemento.
- Dibujar también los estados que la especificación menciona (por ejemplo "Generando…" y "Servicio no disponible").

## Dónde guardar las imágenes
Carpeta: `documentation/assets/regiardo_manuel/prototipos/` (en el repositorio de la tesis).
Nombre: `cu-<código>-P<n>.png` (también se aceptan `.jpg` y `.pdf`). El generador las incluye solo, en orden, dentro de "Prototipo de la interfaz de usuario" de cada caso de uso.

## CU-004-001 Gestionar Sesiones de Campaña (6 dibujos)
| Archivo | Pantalla | Qué dibujar |
|---|---|---|
| `cu-004-001-P1` | Lista de sesiones | Lista con título, número, fecha y estado de cada sesión; botón "Nueva sesión". |
| `cu-004-001-P2` | Crear sesión | Campos título, descripción y número; botones "Crear sesión" y "Cancelar". |
| `cu-004-001-P3` | Trasladar notas (diálogo) | Casillas "Notas privadas" y "Notas públicas"; botones "Trasladar" y "Omitir". |
| `cu-004-001-P4` | Planificar fechas | Lista de propuestas con el voto de cada jugador y los totales; indicador de fecha sugerida; botones "Agregar fecha" (con selector de fecha y hora), "Quitar" y "Confirmar fecha". |
| `cu-004-001-P5` | Detalle de sesión | Estado, fecha de inicio y notas; botones "Iniciar sesión", "Pausar", "Reanudar", "Finalizar sesión" y "Reprogramar". |
| `cu-004-001-P6` | Reprogramar sesión (diálogo) | Selector de nueva fecha y hora; botones "Guardar" y "Cancelar". |

## CU-007-001 Generar Diálogo de NPC (3 dibujos)
| Archivo | Pantalla | Qué dibujar |
|---|---|---|
| `cu-007-001-P1` | Generar diálogo | Botón "Generar diálogo de NPC" (en la sesión); selectores de raza y clase; rasgos de estado; campo "Idea del diálogo"; botones "Generar diálogo" y "Cancelar". |
| `cu-007-001-P2` | Diálogo generado | Tres estados: "Generando…"; texto del diálogo con los botones "Guardar en bitácora", "Regenerar", "Cambiar parámetros" y "Descartar"; aviso "Servicio no disponible" con el botón "Reintentar". |
| `cu-007-001-P3` | Historial de diálogos | Lista de los diálogos guardados. |

## Después del examen: Campañas, RuleSets y Eventos (12 dibujos)
Salen en el TFI y no en el Seminario. Las tablas de trazabilidad de sus fichas ya están escritas.

| Archivo | Pantalla | Qué dibujar |
|---|---|---|
| `cu-002-001-P1` | Mis campañas | Lista de campañas con su rol; botón "Crear campaña". |
| `cu-002-001-P2` | Crear campaña | Nombre, descripción y selector de sistema de reglas; botones "Crear campaña" y "Cancelar". |
| `cu-002-001-P3` | Detalle de campaña | Datos de la campaña; código de invitación con "Regenerar"; lista de jugadores con "Remover"; botones "Editar" y "Eliminar". |
| `cu-002-001-P4` | Editar campaña (diálogo) | Nombre y descripción; botones "Guardar" y "Cancelar". |
| `cu-002-001-P5` | Confirmar eliminación (diálogo) | Botones "Eliminar campaña" y "Cancelar". |
| `cu-002-001-P6` | Confirmar remoción (diálogo) | Botones "Remover jugador" y "Cancelar". |
| `cu-006-001-P1` | RuleSet de la campaña | Lista de reglas con la marca de override; "Buscar en el catálogo" y filtro por tipo; botones "Modificar", "Banear" y "Quitar override". |
| `cu-006-001-P2` | Modificar estadísticas (diálogo) | Estadísticas actuales y campos de valores nuevos; botones "Guardar" y "Cancelar". |
| `cu-006-001-P3` | Confirmar baneo (diálogo) | Elemento o categoría a banear; botones "Banear" y "Cancelar". |
| `cu-005-001-P1` | Registrar evento | Tipo, valor, personajes o "Todo el grupo", ítems (botín) y descripción (personalizado); botones "Registrar evento" y "Cancelar"; mensaje de rechazo. |
| `cu-005-001-P2` | Historial de la sesión | Lista de eventos y entradas de bitácora en orden; filtro por tipo; botón "Nueva entrada". |
| `cu-005-001-P3` | Nueva entrada de bitácora (diálogo) | Combate o general, mensaje y personajes; botones "Guardar" y "Cancelar". |
