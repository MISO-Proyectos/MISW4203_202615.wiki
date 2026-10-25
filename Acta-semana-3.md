# Acta de reunión de equipo – Semana 3

Oct 19, 2026

Se cerró el Inception con la retrospectiva y la coevaluación, se planeó el Sprint 1 (HU01 y HU02) y se definieron la estrategia de pruebas, el diseño de la arquitectura y la forma de usar GitFlow.

## 1. Datos de la reunión

| Campo | Detalle |
|---|---|
| Reunión | N.º 3 – Semana 3 (Sprint 1, primera semana) |
| Fecha | Lunes 19 de octubre de 2026 |
| Hora | 18:00 – 19:30 (la reunión se alargó 30 minutos) |
| Medio | Zoom |

| Integrante | Correo | Asistió |
|---|---|---|
| Sebastián Guerrero Ríos | s.guerrero3@uniandes.edu.co | Sí |
| Javier Felipe Ramírez Páez | jf.ramirezp12@uniandes.edu.co | Sí |
| Fredy Alberto Varón Guzman | f.varon@uniandes.edu.co | Sí |
| Eduard Alonso Villamil Avellaneda | e.villamila@uniandes.edu.co | Sí |

## 2. Objetivo y agenda

Objetivo: cerrar el Inception con la retrospectiva y la coevaluación, y planear la primera semana del Sprint 1 para llegar a la entrega del 25 de octubre con el repositorio, la wiki y el código inicial de la HU01.

1. Verificación de asistencia y revisión de los compromisos de la reunión anterior.
2. Retrospectiva del Inception con la estrella de mar y comentarios sobre la coevaluación.
3. Planeación del Sprint 1: alcance, tareas de cada semana y carga por integrante.
4. Estrategia de pruebas (manuales y automáticas con Espresso) y diseño de la arquitectura (MVVM).
5. Repositorio: GitFlow, README, etiquetas, tablero, APK y release.
6. Compromisos de la semana 3.

## 3. Decisiones tomadas

Las decisiones se tomaron por consenso, de acuerdo con el contrato de equipo.

| Tema | Decisión |
|---|---|
| Retrospectiva del Inception | Se hizo con la estrella de mar: cada uno escribió una nota en cada categoría (comenzar, hacer más, seguir haciendo, hacer menos y dejar de hacer). Las notas y las seis acciones de mejora quedaron en la página Retrospectiva Inception de la wiki. |
| Coevaluación | Antes de la reunión cada uno diligenció el formulario anónimo de coevaluación (tres compañeros y su autoevaluación). Como es anónimo, no se registran resultados por persona. En la reunión se comentaron observaciones generales: trabajamos bien en equipo y con las herramientas, pero dejamos mucho trabajo para el final y a veces tardamos más de 8 horas en responder. Esas observaciones están en la wiki. El reporte de la universidad se revisa el 26 de octubre. |
| Alcance del Sprint 1 | Se mantienen HU01 y HU02 (8 puntos y 10 issues). En la semana 3 (hasta el 25 de octubre) queda lista la HU01 en código, la wiki con el diseño y la estrategia de pruebas, GitFlow, el README y el tablero. En la semana 4 (hasta el 1 de noviembre) quedan la HU02, las pruebas, los reportes de defectos, el APK y el release. Se crean tres issues adicionales en el milestone Sprint 1: diseño de la arquitectura (Fredy, 3 h), estrategia de pruebas (Eduard, 3 h) y README con release y APK (Javier, 4 h). |
| Carga del sprint | Con esos issues, la carga del Sprint 1 es de 53 horas: Fredy 15, Javier 13, Sebastián 13 y Eduard 12 (la de Sebastián incluye 1 hora para organizar etiquetas y responsables en el tablero). Quien prueba una historia no es quien hizo su pantalla: en la HU01, Sebastián hace la pantalla y Eduard la prueba. |
| Estrategia de pruebas | Se prueba durante todo el sprint y no solo al final. Habrá pruebas manuales de punta a punta (casos escritos y una sesión de exploración) y pruebas automáticas con Espresso contra el backend real, con mínimo tres escenarios automáticos por historia. Los defectos se reportan como issues con la etiqueta bug y los resultados se publican en la wiki. Responsable: Eduard. |
| Diseño de la arquitectura | La app usa MVVM junto con Repository y Service Adapter. La pantalla (Fragment) pide los datos al ViewModel, este los pide al Repository y el Repository los consigue con el Service Adapter, que es la clase que llama a la API REST y convierte la respuesta en los objetos de la app. Se documenta en la wiki con diagramas de clases, paquetes y componentes, y se actualiza en cada sprint. Responsable: Fredy. |
| Versión mínima de Android | Uniandes probará la app desde Android Lollipop (API 21). El proyecto estaba configurado desde la API 24, así que se baja a 21 y se prueba en un emulador con Android 5.1 y en uno reciente. Responsable: Fredy (HU01-T1). |
| GitFlow y repositorio | Se crean las ramas main (versiones entregadas) y develop (integración) a partir del proyecto base que ya está en feature/HU01-base-proyecto. Cada tarea se hace en una rama feature/HUxx-Tn-descripcion y se integra a develop con un pull request, revisado por un compañero y con squash and merge. Se deja de subir la carpeta .idea porque son configuraciones propias de cada computador. Al cerrar el sprint se publica el release v1.0.0 en main con el APK. |
| Tablero y etiquetas | Además de las etiquetas que ya existen, se crean etiquetas por historia (HU01 a HU08), por sprint, pruebas y arquitectura. Todos los issues deben tener responsable y milestone, y cada uno mueve su tarjeta cuando cambia el estado de la tarea. |
| Backend de pruebas | Cada uno corre el backend en su computador (puerto 3000); desde el emulador se accede con 10.0.2.2. Eduard prepara un script que carga álbumes de prueba para que las pruebas den siempre el mismo resultado. |

Seguimiento de acuerdos:

1. **Puntualidad:** los cuatro integrantes se conectaron a tiempo.
2. **Entregas internas:** los productos del Inception se entregaron antes de la fecha oficial.
3. **Comunicación oportuna:** hubo respuestas de más de 8 horas; se incluyó en las acciones de mejora.
4. **Carga equilibrada:** las tareas de la semana 3 quedaron repartidas de forma similar entre los cuatro.

Estado de los compromisos de la reunión anterior:

| Compromiso | Responsable | Estado |
|---|---|---|
| Verificar que los issues del tablero coincidan con el backlog | Sebastián | Cumplido. 36 issues (8 historias y 28 tareas) y 3 milestones coinciden con la wiki. |
| Revisar los comentarios del equipo Uniandes | Todos | Cumplido. Sin ajustes pendientes. |
| Verificar los enlaces del prototipo en Figma y la tabla de pantallas | Eduard | Cumplido. Enlaces y tabla verificados. |
| Crear main y develop y avanzar HU01-T1 | Fredy | Parcial. Base del proyecto subida en feature/HU01-base-proyecto (15 de octubre); main y develop se crean esta semana. |
| Publicar las actas de las semanas 1 y 2 en la wiki | Felipe | Cumplido. Publicadas el 18 de octubre. |

## 4. Compromisos

| Compromiso | Responsable | Fecha límite |
|---|---|---|
| Crear las ramas main y develop, impedir subidas directas a develop, dejar de subir la carpeta .idea y bajar minSdk a 21 (HU01-T1, #10) | Fredy | Sábado 24 de octubre de 2026 |
| Publicar el acta de la semana 3 y la retrospectiva (con los comentarios de coevaluación) en la wiki | Eduard | Sábado 24 de octubre de 2026 |
| Diseño de la arquitectura en la wiki: diagramas de clases, paquetes y componentes | Fredy | Sábado 24 de octubre de 2026 |
| Estrategia de pruebas en la wiki, inventario de pruebas y script de datos del backend | Eduard | Sábado 24 de octubre de 2026 |
| Navegación principal y estilos (HU01-T2, #11) y capa de datos del catálogo (HU01-T3, #12) | Javier | Sábado 24 de octubre de 2026 |
| Etiquetas, responsables y estado de los issues en el tablero | Sebastián | Sábado 24 de octubre de 2026 |
| Pantalla del catálogo con estados de carga, vacío y error (HU01-T4, #13) | Sebastián | Domingo 25 de octubre de 2026 (12:00 m.) |
| Casos manuales y escenarios Espresso de la HU01 (HU01-T5, #14) | Eduard | Domingo 25 de octubre de 2026 (12:00 m.) |
| README con las instrucciones para construir la app y revisión final del repositorio | Javier | Domingo 25 de octubre de 2026 |

## 5. Próxima reunión y evidencias

Próxima sesión fija: lunes 26 de octubre de 2026, de 18:00 a 19:00 (semana 4 del Sprint 1: revisión de lo entregado y plan de cierre), con los cuatro integrantes.

Evidencias anexas:

1. [Retrospectiva Inception](Retrospectiva-Inception): estrella de mar, notas por integrante, coevaluación y acciones de mejora.
2. [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1) y [milestone Sprint 1](https://github.com/MISO-Proyectos/MISW4203_202615/milestones) con los issues #1 a #17 y las tareas de soporte.

Aprobación: los cuatro integrantes revisaron y aprobaron esta acta.
