# CU-005-002 — Difundir Evento en Tiempo Real

## Objetivo
Hacer que los jugadores conectados vean el cambio sobre su personaje en el momento en que el DM registra un evento.

## Identificación del caso de uso
CU-005-002

## Nombre del caso de uso
Difundir Evento en Tiempo Real

## Descripción del caso de uso
Una vez guardado el evento, el sistema lo envía por el canal de la sesión a los jugadores conectados, cuyos clientes actualizan la ficha del personaje afectado sin recargar la página. La entrega en tiempo real no es la fuente de verdad: lo que cuenta es lo que está guardado.

## Precondición
- El evento fue registrado y guardado.

## Postcondición
- Los jugadores conectados a la sesión recibieron el evento.

## Actores primarios
Sistema

## Actores secundarios
Jugador (recibe el evento).

## Eventos disparadores del caso de uso
El sistema termina de guardar un evento de sesión.

## Extensiones y condiciones
| Relación | Caso de uso | Condición |
|---|---|---|
| incluido por | CU-005-001 Gestionar Eventos de Sesión | Siempre, al registrar el evento |
| extend | CU-005-010 Reconstruir Estado tras Reconexión | El jugador no estaba conectado |

Esta función no tiene interfaz propia del DM; el jugador la percibe como la actualización de su ficha.
Requisitos relacionados: RF-036, RNF-007, RS-004.

## Escenario principal de éxito
1. **Sistema:** guarda el evento.
2. **Sistema:** envía el evento por el canal de la sesión.
3. **Jugador:** su cliente recibe el evento y actualiza la ficha del personaje afectado.

## Caminos alternativos
- **Paso 2 — no hay jugadores conectados:** el sistema no envía nada; el estado queda guardado.
- **Paso 3 — un cliente no recibe el evento:** al reconectarse, recupera el estado por consulta (CU-005-010).
- **Cliente que no pertenece a la campaña:** el sistema no admite su conexión al canal de la sesión.

## Criterios de aceptación
- **Dado** un jugador conectado a la sesión, **cuando** el DM registra un evento sobre su personaje, **entonces** su ficha se actualiza sin recargar la página.
- **Dado** un jugador desconectado, **cuando** se registra un evento, **entonces** al reconectarse encuentra el estado actualizado consultando.
- **Dado** un usuario que no pertenece a la campaña, **cuando** intenta conectarse al canal de la sesión, **entonces** el sistema lo rechaza.
