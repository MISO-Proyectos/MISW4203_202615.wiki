# Acta de reunión de equipo – Semana 5

Nov 2, 2026

En la reunión revisamos las actividades de la segunda iteración (Sprint 2, semanas 6 y 7) y repartimos las historias de usuario HU03 a HU06, una por integrante. Definimos que la autoevaluación y la coevaluación se hacen a más tardar el 3 de noviembre, que la retrospectiva de la iteración 1 es el jueves 5 de noviembre a las 17:30, que las cuatro historias se terminan en la primera semana del sprint (semana 6) y que el sábado 7 de noviembre hacemos un control de avances e impedimentos.

Documento original: [Acta de reunión – Semana 5 (Word)](https://uniandes-my.sharepoint.com/:w:/g/personal/e_villamila_uniandes_edu_co/IQCg_u3YPV3-QYGS5Z9EWs5KAYQO4XXjUvcKu2TyyANFig8?e=lNrDDK)

## 1. Datos de la reunión

| Campo | Detalle |
|---|---|
| Reunión | N.º 5 – Semana 5 (planeación del Sprint 2) |
| Fecha | Lunes 2 de noviembre de 2026 |
| Hora | Desde las 18:00 |
| Medio | Zoom |

| Integrante | Correo | Asistió |
|---|---|---|
| Sebastián Guerrero Ríos | s.guerrero3@uniandes.edu.co | Sí |
| Javier Felipe Ramírez Páez | jf.ramirezp12@uniandes.edu.co | Sí |
| Fredy Alberto Varón Guzman | f.varon@uniandes.edu.co | Sí |
| Eduard Alonso Villamil Avellaneda | e.villamila@uniandes.edu.co | Sí |

## 2. Objetivo y agenda

Objetivo: revisar las actividades de la segunda iteración, repartir las historias de usuario HU03 a HU06 y definir las fechas de la autoevaluación y coevaluación, la retrospectiva, el desarrollo de la semana 6 y el seguimiento del sprint.

1. Actividades de la iteración 2 (semanas 6 y 7) y lo que se espera de la entrega.
2. Autoevaluación y coevaluación.
3. Retrospectiva de la iteración 1.
4. Reparto de las historias de usuario HU03 a HU06 y alcance de las semanas 6 y 7.
5. Metodología de trabajo (ramas feature y pull requests) y documentación en la wiki.
6. Control de avances e impedimentos.
7. Compromisos de la semana 5.

## 3. Decisiones tomadas

Las decisiones se tomaron por consenso, de acuerdo con el contrato de equipo.

| Tema | Decisión |
|---|---|
| Actividades de la iteración 2 | Revisamos lo que pide la iteración: la retrospectiva de la iteración 1 (gráfica de velocidad y texto sobre el comportamiento del equipo frente a lo planeado), la coevaluación, la planeación del Sprint 2 con su estrategia de pruebas (probar las funcionalidades nuevas, asegurar que no se dañan las existentes y perfilar el desempeño en diferentes dispositivos físicos), el diseño arquitectónico y la implementación de las historias de usuario, todo documentado en la wiki de la iteración 2. |
| Autoevaluación y coevaluación | Cada integrante la diligencia a más tardar el martes 3 de noviembre de 2026 (la reunión fue el lunes 2 de noviembre sobre las 18:00), antes de la retrospectiva. |
| Retrospectiva de la iteración 1 | Los resultados quedan en la página [Retrospectiva Sprint 1](Retrospectiva-Sprint-1). Se hace el jueves 5 de noviembre de 2026 a las 17:30, que es la fecha máxima acordada (la ventana era entre el 4 y el 5 de noviembre, según las agendas del equipo y las clases de la maestría). Eduard prepara la planeación de la retrospectiva: el formato, los pasos y la herramienta, para hacerla de forma ágil y organizada. |
| Alcance del Sprint 2 | Las historias de usuario son HU03 a HU06 y cada integrante trabaja una: HU03, consultar el listado de artistas (Sebastián); HU04, consultar la información detallada de un artista (Fredy); HU05, consultar el listado de coleccionistas (Eduard); y HU06, consultar la información detallada de un coleccionista (Felipe). Es el reparto que está en la planeación de la semana 5. Seguimos con los 12 puntos que quedaron en el Inception (3 por historia). A diferencia del Sprint 1, donde las tareas de una historia se repartieron entre varias personas, ahora cada quien se encarga de su historia completa (datos, pantalla y pruebas) para depender menos de los demás y no dejar la integración para el último día. |
| Revisión cruzada de pruebas | Quedamos en mantener la regla de que las pruebas de una historia las revisa alguien distinto a quien hizo la pantalla, para no probar nuestro propio trabajo. Quién revisa cada historia se anota en la página [Sprint 2](Sprint-2). |
| Semana 6 | Las cuatro historias (desarrollo, implementación, pruebas y todo el alcance dentro de la iteración) se terminan durante la primera semana del sprint y se entregan en la primera entrega de la semana 6. |
| Semana 7 | Se dedica a lo que pide la entrega sobre manejo de recursos: micro-optimizaciones (Lint de Android u otras herramientas como SonarQube), hilos y corrutinas para evitar errores de aplicación no responde (ANR), reducir el consumo de memoria y perfilar las historias de usuario en por lo menos tres dispositivos físicos. Cómo se distribuyen estas actividades se decide en la planeación de la reunión del lunes 9 de noviembre de 2026, con lo que se aprenda en las semanas 6 y 7 del curso. |
| Cómo integramos | Cada integrante trabaja su historia en una rama feature. Al terminar, solicita la integración con un pull request hacia develop, como está en la metodología, y otro integrante del equipo lo revisa, lo aprueba y hace el merge. Quedamos en usar *squash and merge* y en que nadie integre su propio pull request, porque en el Sprint 1 algunos pull requests se integraron con commit de merge y uno lo integró quien lo escribió. |
| Dispositivos para el perfilamiento | La entrega pide perfilar en por lo menos tres celulares físicos. Cada integrante revisa qué celular tiene disponible, buscando que sean de gamas y versiones de Android distintas. Qué celulares se usan y quién perfila cada historia se define en la reunión del 9 de noviembre. Para correr la app en un celular físico hay que compilarla con la IP del computador que tiene el backend, como dice el README. |
| Herramientas de análisis estático | Android Lint es la herramienta base. Si usamos SonarQube también se decide en la reunión del 9 de noviembre. |
| Wiki | Eduard sube a la wiki la estructura de documentación sin diligenciar, basada en cómo se documentó la iteración anterior, con los espacios listos para que cada integrante documente el desarrollo y la implementación de su historia. Así el trabajo en la wiki es más rápido y eficiente. Cada quien edita su sección y no reescribe la de otro sin avisarle. |
| Control de avances e impedimentos | El sábado 7 de noviembre de 2026 hacemos un espacio de seguimiento para ver dependencias, inconvenientes y dificultades, y poder reaccionar a tiempo ante los problemas que aparezcan en las actividades del Sprint 2. |

Estado de los compromisos de la reunión anterior ([Acta W4](Acta-semana-4)), según el repositorio y la wiki en la revisión del 1 de noviembre:

| Compromiso | Responsable | Estado |
|---|---|---|
| Configuración base del proyecto (HU01-T1): arquitectura, dependencias y conexión con el backend | Fredy | Cumplido. Está integrado en develop. |
| Navegación y estilos (HU01-T2) y capa de datos del catálogo (HU01-T3), integradas con pull request | Javier | Cumplido. Los pull requests están integrados en develop. |
| Pantalla del catálogo con estados de carga, vacío y error (HU01-T4) | Sebastián | Cumplido. Está integrada en develop. |
| Capa de datos y pantalla del detalle de un álbum (HU02-T1 y HU02-T2) | Eduard y Fredy | Cumplido, pero con cambio de responsable: las hizo Sebastián. Hay que ajustar las tablas de la wiki. |
| Casos manuales y escenarios Espresso de la HU01 y la HU02 | Eduard y Sebastián | Cumplido. Quedaron 9 escenarios de la HU01 y 7 de la HU02, y las pruebas las ejecutó Fredy. |
| Correr las pruebas en un emulador con Android Lollipop y en uno reciente | Todos | Cumplido. Las 17 pruebas pasan en Android 5.1 (API 22) y en Android 17 (API 37). |
| README, APK y release v1.0.0 en la rama principal | Javier | Cumplido el 1 de noviembre de 2026, dentro de la entrega de la iteración 1. |
| Wiki al día (diseño con la HU02 y resultados de las pruebas) y tablero actualizado | Todos | Parcial. Faltaban subir los resultados de la HU02 y la retrospectiva. |

## 4. Compromisos

| Compromiso | Responsable | Fecha límite |
|---|---|---|
| Diligenciar la autoevaluación y la coevaluación | Todos | Martes 3 de noviembre de 2026 |
| Planeación de la retrospectiva de la iteración 1: formato, pasos y herramienta | Eduard | Antes de la retrospectiva (jueves 5 de noviembre de 2026, 17:30) |
| Retrospectiva de la iteración 1 | Todos | Jueves 5 de noviembre de 2026, 17:30 |
| Subir a la wiki la estructura de documentación sin diligenciar | Eduard | Jueves 5 de noviembre de 2026 |
| Planeación del Sprint 2 en la wiki e issues de las tres iteraciones en el tablero, cada uno con responsable | Eduard | Miércoles 4 de noviembre de 2026 |
| Control de avances e impedimentos | Todos | Sábado 7 de noviembre de 2026 |
| Planeación de las actividades de la semana 7 (manejo de recursos) y su reparto | Todos | Lunes 9 de noviembre de 2026 |
| HU03 (listado de artistas): desarrollo, implementación y pruebas en rama feature y pull request hacia develop | Sebastián | Semana 6 (primera entrega del Sprint 2) |
| HU04 (detalle de un artista): desarrollo, implementación y pruebas en rama feature y pull request hacia develop | Fredy | Semana 6 (primera entrega del Sprint 2) |
| HU05 (listado de coleccionistas): desarrollo, implementación y pruebas en rama feature y pull request hacia develop | Eduard | Semana 6 (primera entrega del Sprint 2) |
| HU06 (detalle de un coleccionista): desarrollo, implementación y pruebas en rama feature y pull request hacia develop | Felipe | Semana 6 (primera entrega del Sprint 2) |
| Revisar, aprobar y hacer el merge de los pull requests de las historias hacia develop | Todos (un integrante distinto al autor) | Semana 6 (primera entrega del Sprint 2) |
| Documentar en la wiki el desarrollo y la implementación de la historia propia | Todos | Semana 6 (primera entrega del Sprint 2) |
| Publicar esta acta | Eduard | Domingo 8 de noviembre de 2026 |

## 5. Seguimiento y evidencias

Seguimiento: el sábado 7 de noviembre de 2026 hacemos el control de avances e impedimentos, y el lunes 9 de noviembre de 2026 la reunión de planeación de la semana 7.

Evidencias:

1. Planeación de la semana 5: distribución de las historias de usuario HU03 a HU06, autoevaluación y coevaluación y retrospectiva (archivo Planeación Semana 5).
2. [Sprint 2](Sprint-2) y [Retrospectiva Sprint 1](Retrospectiva-Sprint-1).
3. [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1) y milestone Sprint 2.
4. [Acta de la semana 4](Acta-semana-4).

Los cuatro integrantes deben revisar y aprobar esta acta.
