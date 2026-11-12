# Acta de reunión de equipo – Semana 6

Nov 9, 2026

En la reunión revisamos los pendientes de la semana anterior del Sprint 2 (la documentación en la wiki de las historias de usuario HU03, HU04 y HU06) y aprobamos la propuesta de distribución de las actividades de manejo de recursos que pide la entrega: micro-optimizaciones, hilos y corrutinas, reducción del consumo de memoria y perfilamiento. Como el equipo solo cuenta con dos celulares Android, se llevó a la clase del 11 de noviembre la consulta sobre si el perfilamiento debe hacerse con dispositivos físicos, y el docente respondió que sí es posible hacerlo con dispositivos virtuales o emuladores.

Documento original: [Acta de reunión – Semana 6 (Word)](https://uniandes-my.sharepoint.com/:w:/g/personal/e_villamila_uniandes_edu_co/IQDLjMNsifk7QbvWgI3VyYqMAS4txbTqcNqsqRlKEV4oPDU?e=rJPTKx)

## 1. Datos de la reunión

| Campo | Detalle |
|---|---|
| Reunión | N.º 6 – Semana 6 (Sprint 2, segunda semana) |
| Fecha | Lunes 9 de noviembre de 2026 |
| Hora | Desde las 18:00 |
| Medio | Zoom |

| Integrante | Correo | Asistió |
|---|---|---|
| Sebastián Guerrero Ríos | s.guerrero3@uniandes.edu.co | Sí |
| Javier Felipe Ramírez Páez | jf.ramirezp12@uniandes.edu.co | Sí |
| Fredy Alberto Varón Guzman | f.varon@uniandes.edu.co | Sí |
| Eduard Alonso Villamil Avellaneda | e.villamila@uniandes.edu.co | Sí |

## 2. Objetivo y agenda

Objetivo: revisar los pendientes de la semana anterior del Sprint 2 y aprobar cómo se reparten las actividades de manejo de recursos de esta segunda semana.

1. Pendientes de la semana 6: documentación en la wiki de las HU03, HU04 y HU06.
2. Propuesta de distribución de las actividades de manejo de recursos (issues #61 a #67).
3. Dispositivos físicos para el perfilamiento.
4. Emulador con API 22.
5. Compromisos de la semana 6.

## 3. Decisiones tomadas

Las decisiones se tomaron por consenso, de acuerdo con el contrato de equipo.

| Tema | Decisión |
|---|---|
| Pendientes de la semana 6 | Quedan pendientes dos cosas: la documentación en la wiki de todo lo relacionado con las HU03, HU04 y HU06, donde la única historia ya completamente documentada es la HU05, y la implementación de los puntos adicionales que pide el entregable (micro-optimizaciones, hilos y corrutinas, reducción del consumo de memoria y perfilamiento de las historias de usuario). Fredy, Felipe y Sebastián se comprometieron a documentar lo relacionado con sus historias. |
| Distribución de las nuevas actividades | Se presentó una propuesta de distribución con siete issues en el tablero (#61 a #67) y fue aprobada. El detalle está en la tabla de distribución que aparece más abajo. |
| Criterio de la distribución | Las actividades se reparten por tipo de trabajo y no por historia, porque Lint, ANR, memoria y perfilamiento se hacen igual en las seis historias; cuatro tareas distintas por historia habrían repetido contenido y generado conflictos entre ramas. Las micro-optimizaciones las hace el autor de cada historia, que conoce su código. El perfilamiento se reparte por celular, según quién tiene cada dispositivo, para que las tres mediciones corran en paralelo. |
| Un solo dueño del refactor | Felipe es el único responsable del refactor común y los hilos (#62), porque toca los repositorios de todas las historias y con varios dueños habría conflictos de merge. Los demás integrantes integran sus cambios después. |
| Carga por integrante | Felipe: el refactor (#62) y su historia en #63. Eduard: su celular D1, su historia en #63, y la regresión y el release (#67), que coordina. Fredy: su celular D2 y su historia en #63. Sebastián: la carga más alta, con su celular D3, su historia en #63 y además HU01 y HU02. |
| Fechas | La fecha límite de los siete issues es el domingo 15 de noviembre de 2026, escrita en el texto de cada issue. No se pusieron fechas intermedias, por si hay imprevistos, y el alcance no se redujo. El milestone Sprint 2 también vence el 15 de noviembre. |
| Orden recomendado | No está impuesto, pero conviene integrar primero el #62, porque cambia los repositorios sobre los que se optimiza y se mide. Los datos «antes» del perfilamiento pueden tomarse desde ya con la versión v1.0.0 para HU01 y HU02. |
| Dispositivos físicos para el perfilamiento | El equipo solo cuenta con dos dispositivos Android. Para definir el alcance de este ítem se decidió llevar la consulta a la clase del 11 de noviembre, y aclarar si el perfilamiento exige dispositivos físicos o si es viable hacerlo con emuladores o con Firebase. Respuesta del docente en esa clase: sí es posible realizar el perfilamiento con dispositivos virtuales o emuladores. |
| Emulador con API 22 | Fredy ha tenido dificultades para construir un emulador con API 22. Eduard le explicó que, al parecer, hay que hacer el proceso por comandos de consola y no solo con la interfaz de Android Studio. Fredy lo revisa y, si no lo logra, pide apoyo a Eduard. |

Distribución aprobada de las actividades de manejo de recursos:

| Issue | Alcance | Responsable | Estado |
|---|---|---|---|
| #61 Manejo de recursos (issue padre) | Agrupa los otros seis issues. | Sin asignar | Abierto, 0 de 6 |
| #62 Refactor común e hilos | Excepción y safeCall compartidos, caché con forceRefresh, Dispatchers inyectables, conversión de datos en Dispatchers.Default, StrictMode y revisión de ANR en todas las pantallas. | Felipe (@jframirezp) | TO-DO |
| #63 Micro-optimizaciones y memoria | Lint (y SonarQube si se decide), Glide, recursos, fugas con LeakCanary y R8, con una lista por historia. | Los cuatro asignados en GitHub. Por historia: HU03 Sebastián, HU04 Fredy, HU05 Eduard, HU06 Felipe, y HU01 y HU02 Sebastián. | TO-DO |
| #64 Perfilamiento en D1 | Las seis historias con el guion PERF-00 a PERF-09. | Eduard | TO-DO |
| #65 Perfilamiento en D2 | Igual que #64. | Fredy | TO-DO |
| #66 Perfilamiento en D3 | Igual que #64. | Sebastián | TO-DO |
| #67 Regresión, wiki y release | Regresión de HU01 y HU02, Espresso de HU03 a HU06, wiki completa, README, APK y v2.0.0. | Eduard | TO-DO |

Estado de los compromisos de la reunión anterior ([Acta W5](Acta-semana-5)):

| Compromiso | Responsable | Estado |
|---|---|---|
| Diligenciar la autoevaluación y la coevaluación (3 de noviembre) | Todos | Cumplido. |
| Planeación de la retrospectiva de la iteración 1: formato, pasos y herramienta | Eduard | Cumplido. |
| Retrospectiva de la iteración 1 (5 de noviembre, 17:30) | Todos | Cumplido. |
| Subir a la wiki la estructura de documentación sin diligenciar | Eduard | Cumplido. |
| Control de avances e impedimentos (7 de noviembre) | Todos | Cumplido. |
| Planeación de las actividades de la semana 7 y su reparto (9 de noviembre) | Todos | Cumplido en esta reunión. |
| HU05 (listado de coleccionistas): código, pull request y documentación | Eduard | Cumplido. Es la única historia completamente documentada en la wiki. |
| HU03 (listado de artistas): código y pull request | Sebastián | Parcial. Código y pull request terminados; falta la documentación en la wiki. |
| HU04 (detalle de un artista): código y pull request | Fredy | Parcial. Código y pull request terminados; falta la documentación en la wiki. |
| HU06 (detalle de un coleccionista): código y pull request | Felipe | Parcial. Código y pull request terminados; falta la documentación en la wiki. |
| Revisar, aprobar y hacer el merge de los pull requests de las historias hacia develop | Todos | Cumplido. |

## 4. Compromisos

| Compromiso | Responsable | Fecha límite |
|---|---|---|
| Documentar en la wiki lo relacionado con la HU03 | Sebastián | Domingo 15 de noviembre de 2026 |
| Documentar en la wiki lo relacionado con la HU04 | Fredy | Domingo 15 de noviembre de 2026 |
| Documentar en la wiki lo relacionado con la HU06 | Felipe | Domingo 15 de noviembre de 2026 |
| Refactor común e hilos (#62) | Felipe | Domingo 15 de noviembre de 2026 |
| Micro-optimizaciones y memoria (#63): HU06 | Felipe | Domingo 15 de noviembre de 2026 |
| Micro-optimizaciones y memoria (#63): HU03, HU01 y HU02 | Sebastián | Domingo 15 de noviembre de 2026 |
| Micro-optimizaciones y memoria (#63): HU04 | Fredy | Domingo 15 de noviembre de 2026 |
| Micro-optimizaciones y memoria (#63): HU05 | Eduard | Domingo 15 de noviembre de 2026 |
| Perfilamiento en D1 (#64) | Eduard | Domingo 15 de noviembre de 2026 |
| Perfilamiento en D2 (#65) | Fredy | Domingo 15 de noviembre de 2026 |
| Perfilamiento en D3 (#66) | Sebastián | Domingo 15 de noviembre de 2026 |
| Regresión, wiki completa, README, APK y release v2.0.0 (#67) | Eduard | Domingo 15 de noviembre de 2026 |
| Llevar a la clase la consulta sobre dispositivos físicos, emuladores o Firebase para el perfilamiento | Equipo | Miércoles 11 de noviembre de 2026 |
| Revisar la creación del emulador con API 22 y pedir apoyo a Eduard si no se logra | Fredy (apoyo de Eduard) | Sin fecha definida en la reunión |
| Publicar esta acta | Eduard | Miércoles 11 de noviembre de 2026 |

## 5. Seguimiento y evidencias

Seguimiento: hasta la fecha límite del domingo 15 de noviembre de 2026 revisamos el avance de los issues #61 a #67 en el tablero de GitHub y, como el docente confirmó en la clase del 11 de noviembre que el perfilamiento puede hacerse con emuladores, lo planeamos con dispositivos virtuales cuando no haya un celular físico disponible.

Evidencias:

1. [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1) y milestone Sprint 2 con los issues #61 a #67.
2. [Sprint 2](Sprint-2), [Micro-optimizaciones](Micro-optimizaciones) y [Perfilamiento](Perfilamiento) (wiki de la iteración 2).
3. [Acta de la semana 5](Acta-semana-5).

Los cuatro integrantes deben revisar y aprobar esta acta.
