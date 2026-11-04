# Estimación – 9. Factibilidades

## Idea preliminar
### 9 Factibilidades 

### 9.1 Técnica 

La factibilidad técnica del proyecto se califica como Alta. 

Arquitectura y Tecnología: El desarrollo de la plataforma se apoya en tecnologías maduras, estables y probadas en el mercado, abarcando frameworks web y mobile, bases de datos y sincronización en tiempo real mediante WebSockets. 

La arquitectura se basará en un setup físico propio (on-premise), lo que garantiza un control absoluto sobre el hardware, los datos y los costos operativos fijos, exigiendo una planificación escalonada de los recursos de red y almacenamiento para acompañar el crecimiento de la base de usuarios. El escalado a servicios en la nube queda como consideración futura, según la cantidad de usuarios. Complementariamente, el proyecto integrará un proveedor externo de Inteligencia Artificial, el cual se utilizará tanto para optimizar el ciclo de desarrollo como para potenciar la ejecución de las herramientas de IA integradas en el software, delegando la carga de este procesamiento complejo a servicios especializados sin saturar la infraestructura física local. 

Desafíos Técnicos: La integración con la API de Dungeons & Dragons 5.ª edición y la incorporación de servicios de asistencia por inteligencia artificial representan desafíos de complejidad moderada, los cuales son completamente viables mediante la asignación de personal especializado en ingeniería de software. El acortamiento del horizonte temporal a 36 meses no altera la estabilidad ni la viabilidad de la infraestructura tecnológica seleccionada. 

### 9.2 Comercial (Media-Alta) 

La factibilidad comercial y económica se califica como Alta (bajo el modelo financiero ajustado a 3 años). 

    Inversión y Costos: La inversión inicial requerida es significativamente baja (-$27.610,00), encontrándose enfocada en la adquisición de infraestructura tecnológica de segunda mano, registros legales y un capital de trabajo optimizado. 

    Viabilidad a 3 Años: A partir del modelo financiero reformulado —que contempla una aceleración en la adopción de usuarios, un esquema de precios de suscripción híbrido y progresivo ($30, $40 y $50 anuales) y una política de austeridad operativa inicial mediante la reinversión parcial del sueldo emprendedor—, el proyecto demuestra plena rentabilidad en el plazo estipulado. 

    Indicadores Financieros: La evaluación económica arroja un Valor Actual Neto (VAN) positivo de $7.454,50, una Tasa Interna de Retorno (TIR) del 18,48% (superando holgadamente la tasa de descuento / WACC exigida del 9,00%) y el recupero total de la inversión inicial (Periodo de Repago) al finalizar el Año 3. El modelo Freemium B2C combinado con el marketplace C2C garantiza una sólida tracción comercial y un alto potencial de monetización frente a la competencia. 

### 9.3 Administrativa (Alta) 

La factibilidad administrativa se califica como Alta. 

Metodología y Gestión: La organización y el seguimiento de las tareas del equipo se estructuran mediante metodologías ágiles (Scrum y Kanban a través de herramientas como JIRA), complementadas con flujos de integración y despliegue continuo (CI/CD). 

Estructura de Recursos Humanos: El plantel está compuesto por perfiles eficientes y enfocados (Project Manager, desarrolladores full stack, diseñadores UX/UI y QA), lo que asegura una ejecución ordenada de las etapas del proyecto. 

Control Operativo: El presupuesto de egresos demuestra que los costos fijos administrativos son altamente previsibles (cargas sociales, licencias IT, seguros). Asimismo, el control estricto del capital de trabajo (working capital) de $14.400 anuales garantiza la liquidez necesaria durante los años críticos de lanzamiento, evitando desvíos administrativos. 

### 9.4 Legal (Media) 

La factibilidad legal se califica como Media / Alta. 

Marco Normativo General: La plataforma operará en estricta conformidad con las leyes nacionales de comercio electrónico, protección de datos personales y regímenes tributarios vigentes aplicables a los servicios digitales en Argentina y la región. 

Propiedad Intelectual y Reglas: El aspecto legal más sensible del proyecto —la utilización de las mecánicas de Dungeons & Dragons— se resuelve lícitamente operando bajo el amparo de la Open Gaming License (OGL) y el Systems Reference Document (SRD 5.1) de Wizards of the Coast, utilizando exclusivamente los datos y recursos permitidos por la normativa abierta. 

Aspectos Contractuales: Se contemplarán términos y condiciones claros para los usuarios finales (B2C) así como acuerdos de comisiones y políticas de publicación para los creadores de contenido independientes dentro del marketplace integrado (C2C). 

## Ajustes acordados en la redacción (Fase 1)
- Calificaciones unificadas: Técnica Alta; Comercial Media-Alta (modelo sensible a la cantidad de suscriptores); Administrativa Alta; Legal Media-Alta.
- 9.1: se detallan hardware (servidor propio y notebooks usadas, USD 3.360), software y telecomunicaciones; medidas de continuidad **propuestas por el asistente** (UPS, respaldos externos, monitoreo, migración a la nube) – a validar con la configuración real del servidor; personal y capacitación; desafío principal = desarrollo simultáneo de web y móvil en el año 1 (mitigado con el lanzamiento escalonado). Se quita "bases de datos alojadas en la nube".
- 9.2: alineado con el cap. 8 (VAN 15.394,02; TIR 31,41%; repago ~mes 26; antes de impuestos; equilibrio 763/1.370/2.151 suscriptores). Se eliminan precios $30/40/50, VAN 7.454,50 / TIR 18,48% y la "reinversión parcial del sueldo". Se explicita la sensibilidad y se elimina "sólida tracción". Mercado dimensionado de forma cualitativa (a completar con la encuesta de 6.4.4).
- 9.3: se eliminan PM/QA/diseñadores (no existen en el cap. 7); se alinea con fundadores + contador y asesor legal externos + profesional de administración en la etapa 2.
- 9.4: S.A.S. (Ley 27.349); normas Ley 25.326, 11.723, 22.362, 24.240 y tributarias; **SRD 5.1 bajo CC-BY-4.0** con atribución (OGL 1.0a como alternativa; verificado en fuentes oficiales de Wizards, ene. 2023); riesgo de marca (la sigla "DnD" en el nombre; revisar con el asesor legal); datos personales y proveedor externo de IA; Régimen de Economía del Conocimiento (Ley 27.506 y modif.) como beneficio a evaluar, no incluido en los flujos.
- Pendiente: anexar copias de las normas citadas (anexo); incluir la leyenda de atribución del SRD 5.1 donde corresponda (p. ej., en la aplicación y los términos y condiciones).

## Estado
- [x] Idea estimada
- [x] Texto redactado
- [ ] Revisado
