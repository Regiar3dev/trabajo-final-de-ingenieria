# CU-007-004 — Solicitar Generación al Servicio de IA

## Objetivo
Obtener el texto del diálogo a partir del prompt ya construido, ocultando qué proveedor de IA se utiliza.

## Identificación del caso de uso
CU-007-004

## Nombre del caso de uso
Solicitar Generación al Servicio de IA

## Descripción del caso de uso
Con el prompt ya armado, el servicio invoca al proveedor de IA activo a través de una interfaz única, recibe el texto generado, lo valida y lo formatea, y lo devuelve al backend. El backend no conoce qué proveedor respondió.

## Precondición
- Existe un prompt completo.

## Postcondición
- El backend recibe el texto del diálogo, o un aviso de que la generación no está disponible.

## Actores primarios
Servicio de Generación de Diálogo

## Actores secundarios
Proveedor de IA.

## Eventos disparadores del caso de uso
El servicio dispone del prompt ya construido.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-007-001 Generar Diálogo de NPC | Siempre |
| extend | CU-007-008 Manejar Falla del Servicio de IA | El proveedor no responde o falla |

Requisitos relacionados: RS-002, RS-008, RNF-006.

## Escenario principal de éxito
1. **Servicio:** envía el prompt al proveedor de IA activo.
2. **Proveedor de IA:** devuelve el texto generado.
3. **Servicio:** valida y da formato al texto.
4. **Servicio:** devuelve el diálogo al backend.

## Caminos alternativos
- **Paso 2 — el proveedor no responde o falla:** el servicio informa la falla al backend, que la maneja según CU-007-008.
- **Paso 3 — respuesta inválida:** el servicio la descarta e informa la falla al backend.

## Criterios de aceptación
- **Dado** un prompt completo y un proveedor disponible, **cuando** el servicio solicita la generación, **entonces** el backend recibe un texto de diálogo.
- **Dado** que el proveedor no responde dentro del tiempo de espera, **cuando** el servicio solicita la generación, **entonces** el backend recibe un aviso de falla en lugar del texto.
- **Dado** que cambia el proveedor activo, **cuando** el servicio solicita la generación, **entonces** el backend no necesita ninguna modificación.
