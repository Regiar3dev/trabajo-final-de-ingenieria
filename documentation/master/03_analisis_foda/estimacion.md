# Estimación – 3. Análisis FODA

## Idea preliminar
### 3.1 Cuadro FODA  

![3.1 Cuadro FODA](<../../assets/3.1 Cuadro FODA.png>)

 

### 3.2 Análisis de las Fortalezas, Oportunidades, Debilidades y Amenazas  

Fortalezas (interno / positivo) 

Conocimiento directo del dominio TTRPG: El equipo emprendedor juega activamente juegos de rol de mesa, lo que reduce el riesgo de construir funcionalidades desalineadas con las necesidades reales de DMs y jugadores. 

Prototipo funcional ya validado: Ya existen funcionalidades básicas implementadas (campañas, sesiones, personajes, autenticación) y feedback directo de usuarios de prueba, lo que reduce el riesgo técnico y de mercado frente a un proyecto puramente conceptual. 

Diferenciación clara frente a los VTT tradicionales: A diferencia de Roll20 o Foundry (enfocados en virtualizar toda la partida), el proyecto se posiciona como complemento de la partida presencial, evitando competir de frente contra jugadores consolidados. 

Estructura de costos baja y escalable: Al ser un modelo SaaS cloud, la inversión inicial se concentra en desarrollo y hosting, sin necesidad de infraestructura física, lo que permite crecer de forma gradual. 

Comunidad como generadora de contenido: El marketplace C2C permite que los propios usuarios (creadores) generen parte del catálogo, reduciendo la dependencia total del equipo fundador para escalar la oferta. 

Oportunidades (externo / positivo) 

Crecimiento del hobby TTRPG: Impulsado por Baldur's Gate 3, la película de D&D y contenido streaming (Critical Role, Dimension 20), hay una ola de nuevos jugadores entrando al nicho. 

Segmento desatendido: Los competidores principales (Roll20, Foundry) apuntan a virtualización completa; nadie domina específicamente la gestión de campañas presenciales y la organización de partidas físicas. 

Madurez de infraestructura cloud y adopción móvil: Facilita construir y escalar el producto con costos relativamente bajos y sin fricción de acceso para el usuario. 

Potencial de IA aplicada a asistencia narrativa: Podría convertirse en un diferenciador futuro (resúmenes de campaña, asistencia al DM) que hoy ningún competidor directo explota completamente. 

Escalabilidad internacional: Al ser un producto 100% digital, puede expandirse a otros mercados de habla hispana o internacionales sin inversión en infraestructura física. 

Debilidades (interno / negativo) 

Marca desconocida: Sin trayectoria ni reconocimiento frente a competidores establecidos como Roll20 o D&D Beyond, lo que dificulta la captación inicial de usuarios. 

Recursos financieros y equipo reducidos: Al ser un equipo de dos personas, la capacidad de desarrollo, soporte y marketing simultáneos es limitada frente a competidores con equipos más grandes. 

Dependencia del crecimiento de la comunidad: El valor del marketplace y el efecto de red dependen de alcanzar una masa crítica de usuarios y creadores; hasta entonces el catálogo de contenido es limitado. 

Necesidad de mantenimiento tecnológico constante: Con un equipo chico, sostener la estabilidad, seguridad y evolución continua de la plataforma representa una carga de trabajo permanente. 

Amenazas (externo / negativo) 

Competidores consolidados: Roll20, Foundry VTT, D&D Beyond y World Anvil ya cuentan con base de usuarios, marca reconocida y recursos muy superiores. 

Baja disposición a pagar dentro del hobby: Parte de la comunidad está acostumbrada a herramientas gratuitas o caseras (WhatsApp, papel), lo que puede dificultar la conversión a planes premium. 

Contexto económico argentino: La inflación y la volatilidad cambiaria pueden reducir el gasto discrecional en entretenimiento del público local, principal mercado de lanzamiento. 

Cambios regulatorios: Modificaciones en normativas de protección de datos, comercio electrónico o propiedad intelectual (especialmente relevante por el contenido generado por usuarios) pueden impactar el modelo de negocio. 

Dependencia de plataformas externas: La distribución depende de tiendas de aplicaciones (App Store/Google Play) y redes sociales/Discord para visibilidad, factores fuera del control del proyecto. 

### 3.3 Conclusión: Atractivo de la Industria, Fortalezas del Negocio.  

El sector de herramientas digitales para TTRPG presenta un atractivo de industria moderado-alto: el mercado se encuentra en expansión sostenida, impulsado por la exposición mediática del hobby y la incorporación de nuevos jugadores, mientras que las barreras de entrada tecnológicas son relativamente bajas gracias a la madurez de la infraestructura cloud. Sin embargo, la industria ya cuenta con actores consolidados (Roll20, Foundry VTT, D&D Beyond, World Anvil), lo que eleva la intensidad competitiva en los segmentos que ellos ya dominan. 

Frente a este escenario, las fortalezas del negocio —conocimiento directo del dominio, prototipo validado, estructura de costos escalable y un posicionamiento diferenciado en un segmento desatendido (gestión de campañas presenciales)— permiten evitar la confrontación directa con los líderes del mercado. En lugar de competir por el mismo espacio que Roll20 o Foundry, DnD Manager compite por un espacio adyacente y actualmente sin un jugador dominante. 

En conjunto, esto posiciona al proyecto en un cuadrante favorable: una industria en crecimiento donde el negocio cuenta con fortalezas relevantes para capturar una porción específica del mercado, aunque condicionado por debilidades de recursos y marca que requerirán una estrategia de crecimiento gradual antes de intentar escalar de forma agresiva. 

### 3.4 ¿Quiénes son los potenciales usuarios? 

Se identifican tres perfiles de usuario relacionados con la plataforma, cada uno con un rol distinto dentro del modelo de negocio: 

Dungeon Masters (DMs): usuario principal y con mayor involucramiento, responsable de administrar campañas, sesiones y contenido. Es quien enfrenta la mayor carga administrativa y, por lo tanto, el principal beneficiario de la propuesta de valor. 

Jugadores: usuarios secundarios que participan de las campañas creadas por un DM, consultando información de sus personajes y colaborando en la organización de las partidas. 

Creadores de contenido: usuarios que participan del marketplace ofreciendo campañas, mapas y recursos narrativos, constituyendo tanto oferta de contenido como una fuente adicional de ingresos para la plataforma.

## Ajustes acordados en la redacción (Fase 1)
- 3.1: el cuadro FODA se redibuja en LaTeX (TikZ, vectorial) por baja resolución del PNG (600×436); `assets/3.1 Cuadro FODA.png` queda sin uso.
- 3.2: cada variable referencia el análisis del cap. 2 (según la pauta de la guía). Se unifica "hobby" → "pasatiempo".
- 3.4 ¿Quiénes son los potenciales usuarios? **se elimina del cap. 3** (duplica 4.3). Verificar al llegar al cap. 4 que 4.3 cubra DMs, jugadores y creadores de contenido.

- 3.2: la fortaleza de costos se redacta con servidor propio inicial y escalado a la nube (alineado con cap. 5, 8 y 9).

## Estado
- [x] Idea estimada
- [x] Texto redactado
- [ ] Revisado
