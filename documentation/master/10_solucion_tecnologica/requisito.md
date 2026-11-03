# 10. Aspectos Descriptivos de la Solución Tecnológica

Es la "carpeta técnica": debe presentarse como cuerpo separado del Plan de Negocios.

## Subpuntos requeridos
- 10.1 Carátula
  - Descripción: datos descriptivos del proyecto junto a los datos personales y académicos del alumno.
- 10.2 Índice
- 10.3 Historial de revisión
  - Descripción: cuadro con versión, responsable, descripción de la revisión y fecha.
- 10.4 Documento visión
  - 10.4.1 Propuesta de valor del proyecto para la empresa
    - Descripción: detalla el sentido que verá el beneficiario de la solución; relaciona las metas del cliente con los objetivos a alcanzar. Puede expresarse numéricamente, referenciando aspectos del negocio.
  - 10.4.2 Especificación de requerimientos
    - Descripción: lista de requerimientos que el cliente necesita, con detalles importantes como historias de usuario, datos necesarios y obligatorios, etc.
  - 10.4.3 Alcance del desarrollo
    - Descripción: coloca una frontera alrededor de la solución, describiendo el rango de características y funciones y por qué será aceptada por los usuarios. Fuera de alcance: todo lo que no se incluye.
  - 10.4.4 Definiciones, acrónimos y abreviaciones
    - Descripción: conceptos y palabras propias importantes en el dominio de la solución (no términos técnicos de programación, sino del contexto de la solución).
  - 10.4.5 Descripción del entorno del sistema
    - Descripción: características de la plataforma del lado del cliente y del servidor.
    - Requisitos de entorno: necesidades del sistema respecto de plataforma, políticas de backup, seguridad, etc.
- 10.5 Descripción global del producto
  - 10.5.1 Mapa de navegación
    - Descripción: diagrama de la navegabilidad y las páginas web de la solución con su relación jerárquica.
  - 10.5.2 Índice de casos de uso
    - Descripción: listado numerado con formato sugerido CU-CCC-XXX (CCC = número de componente, XXX = número de caso de uso), con nombre y página. Ej.: CU-001-001 Generar Factura.
  - 10.5.3 Casos de uso y su especificación (todos los CU en formato de ficha, junto a las interfaces que interactúan con ellos)
    - Historial de revisión de la especificación: cuadro de versión, responsable, descripción de la revisión y fecha.
    - Objetivo: los aspectos esperados.
    - Identificación: el ID del caso de uso.
    - Nombre del caso de uso.
    - Descripción: breve, máximo 10 renglones, refleja la visión del usuario y se relaciona con la historia de usuario del relevamiento; puede incluir objetivos y metas.
    - Precondición: condiciones que deben cumplirse para iniciar el CU.
    - Postcondición: condiciones que deben cumplirse para finalizar el CU.
    - Actores primarios: actores principales del CU.
    - Actores secundarios: actores que no participan directamente pero en algún momento son necesarios o se solicita su participación.
    - Evento disparador: el evento que da comienzo al proceso.
    - Extensiones y condiciones: observaciones o especificaciones a aclarar, expresadas en los puntos anteriores.
    - Escenario principal de éxito ("camino feliz"): enumera acciones de los actores y respuestas del sistema (evitar sumar a la respuesta los hechos internos, salvo que mejore el entendimiento). Ej.: 1. Usuario: ingresa el apellido; 2. Sistema: informa que el apellido ya existe.
    - Caminos alternativos: reacciones cuando un evento del escenario principal no sigue lo esperado (dato diferente o error); cada uno dispara un nuevo escenario que describe cómo interactúan usuario y sistema. Ej.: "Para el paso 2: el usuario selecciona IVA responsable no inscripto en vez de consumidor final: 1. el sistema solicita el CUIT; 2. el usuario ingresa el CUIT".
    - Prototipo de interfaz de usuario: datos que se mostrarán en el formulario; redactado o gráfico, para evaluar los puntos de usabilidad.
  - 10.5.4 Diagrama de secuencia
    - Descripción: diagrama de secuencia del caso de uso.
  - 10.5.5 Diagrama de paquetes
    - Descripción: muestra cómo se divide el sistema en agrupaciones lógicas y sus dependencias.
  - 10.5.6 Diagrama de componentes
    - Descripción: todos los componentes que participan en la solución (incluye componentes de terceros), para ver el alcance en un solo gráfico; modela los aspectos físicos del sistema.
  - 10.5.7 Diagrama de clases de toda la solución
    - Descripción: para una evaluación completa, incluir el diagrama de clases de toda la solución.
  - 10.5.8 Diagrama entidad-relación
    - Descripción: DER de la solución tecnológica, incluyendo el diccionario de datos del DER.
  - 10.5.9 Diagrama de despliegue
    - Descripción: de ser necesario, incluir el diagrama de despliegue de la solución.
  - 10.5.10 Especificación de casos de prueba
    - Descripción: especificación de casos de uso de prueba (mismo formato que la especificación de caso de uso).

## Material fuente
- `documentation/legacy/` (requirements, use-cases, architecture, domain-model, diagrams `.puml`)
- Proyectos backend y frontend (rutas por definir).
