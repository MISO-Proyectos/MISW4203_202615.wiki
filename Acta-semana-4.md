# Acta de reunión de equipo – Semana 4

Oct 26, 2026

Se revisó el avance de la primera semana del Sprint 1 (base del proyecto, diseño arquitectónico y primera versión de la estrategia de pruebas), se recordó el reparto de las tareas de las historias HU01 y HU02 y se acordó el plan de cierre: desarrollo terminado el viernes 30 de octubre, pruebas el sábado 31 y refinamiento y entrega el domingo 1 de noviembre.

Documento original: [Acta de reunión – Semana 4 (Word)](https://uniandes-my.sharepoint.com/:w:/g/personal/e_villamila_uniandes_edu_co/IQBRXLEbR56hRaE1lYuioivqAfar_TOa-K05lYnrVpKtsRc?e=yqxGDs)

## 1. Datos de la reunión

| Campo | Detalle |
|---|---|
| Reunión | N.º 4 – Semana 4 (Sprint 1, segunda semana) |
| Fecha | Lunes 26 de octubre de 2026 |
| Hora | 18:00 – 19:00 |
| Medio | Zoom |

| Integrante | Correo | Asistió |
|---|---|---|
| Sebastián Guerrero Ríos | s.guerrero3@uniandes.edu.co | Sí |
| Javier Felipe Ramírez Páez | jf.ramirezp12@uniandes.edu.co | Sí |
| Fredy Alberto Varón Guzman | f.varon@uniandes.edu.co | Sí |
| Eduard Alonso Villamil Avellaneda | e.villamila@uniandes.edu.co | Sí |

## 2. Objetivo y agenda

Objetivo: revisar lo trabajado en la primera semana del Sprint 1, aclarar el alcance de las tareas de la segunda semana y fijar el plan de cierre para llegar a la entrega del 1 de noviembre con la HU01 y la HU02 implementadas, probadas y documentadas.

1. Estado de los compromisos de la reunión anterior.
2. Revisión del avance de la semana 3: base del proyecto, diseño arquitectónico en la wiki y primera versión de la estrategia de pruebas.
3. Aprendizajes de la semana: estudio del material del curso y de las herramientas necesarias para abordar el desarrollo.
4. Distribución de las tareas de la HU01 y la HU02 (sub-issues del tablero de GitHub) y resolución de dudas sobre el alcance.
5. Fechas de cierre: desarrollo, pruebas y entrega.
6. Compromisos de la semana 4.

## 3. Decisiones tomadas

Las decisiones se tomaron por consenso, de acuerdo con el contrato de equipo.

| Tema | Decisión |
|---|---|
| Revisión del avance | Se revisó lo trabajado en la semana 3: la base del proyecto Android, el diseño arquitectónico (MVVM con Repository y Service Adapter) y la primera versión de la estrategia de pruebas, ya documentados en la wiki. La semana estuvo enfocada en entender, revisar, construir y documentar la arquitectura. |
| Aprendizaje del equipo | Además del trabajo sobre el repositorio y la wiki, cada integrante estudió el material de la semana para contar con los conocimientos, las herramientas y las habilidades necesarias para abordar el desarrollo de forma directa. |
| Alcance de la semana 4 | Se mantienen la HU01 (catálogo de álbumes) y la HU02 (detalle de un álbum). Sus tareas están creadas como sub-issues en el tablero de GitHub (#10 a #17) y cada una tiene un responsable. Se recordó el alcance de cada tarea y se resolvieron las inquietudes de los integrantes. |
| Reparto de tareas | Fredy: HU01-T1 (#10) y HU02-T2 (#16). Javier: HU01-T2 (#11) y HU01-T3 (#12). Sebastián: HU01-T4 (#13) y HU02-T3 (#17). Eduard: HU01-T5 (#14) y HU02-T1 (#15). Es el reparto de la planeación del Sprint 1 publicada en la wiki. |
| Fechas de cierre | Viernes 30 de octubre: desarrollo terminado. Sábado 31 de octubre: ejecución de las pruebas. Domingo 1 de noviembre: refinar detalles, orquestar la integración final y hacer la entrega. |
| Integración de cambios | Se mantiene lo acordado en la semana 3: GitFlow con ramas feature/HUxx-Tn, integración en develop mediante pull request revisado por otra persona del equipo. |
| Productos de la entrega | Código de la app con la HU01 y la HU02, escenarios de prueba con Espresso, resultados y defectos registrados como issues, wiki actualizada (diseño y estrategia de pruebas), APK en el repositorio y release v1.0.0 sobre la rama principal. |

Estado de los compromisos de la reunión anterior (según el repositorio y la wiki al 26 de octubre):

| Compromiso | Responsable | Estado |
|---|---|---|
| Crear las ramas main y develop, proteger develop, dejar de versionar .idea y bajar minSdk a 21 (HU01-T1) | Fredy | Parcial. La base del proyecto está en el repositorio desde el 15 de octubre; quedan por cerrar la protección de develop, .idea y minSdk dentro de la HU01-T1. |
| Publicar el acta de la semana 3 y la retrospectiva con las anotaciones de coevaluación | Eduard | Cumplido. Publicadas en la wiki el 24 de octubre. |
| Diseño arquitectónico en la wiki: diagramas de clases, paquetes y componentes | Fredy | Cumplido. Publicado en la wiki el 25 de octubre. |
| Estrategia de pruebas en la wiki e inventario de pruebas | Eduard | Cumplido. Publicadas en la wiki el 25 de octubre. |
| Navegación principal y estilos (HU01-T2) y capa de datos del catálogo (HU01-T3) | Javier | Parcial. Código subido a ramas feature el 25 de octubre; falta integrarlo en develop por pull request. |
| Etiquetas, responsables y estado de los issues en el tablero | Sebastián | En curso. Issues asignados a los integrantes; se siguen ajustando etiquetas y estados. |
| Pantalla del catálogo con estados de carga, vacío y error (HU01-T4) | Sebastián | Pendiente. Se retoma en la semana 4. |
| Casos manuales y escenarios Espresso de la HU01 (HU01-T5) | Eduard | Pendiente. Se ejecuta en la semana 4 junto con las pruebas de la HU02. |
| README con las instrucciones para construir la app | Javier | Pendiente. Se hace al cierre, cuando el código esté integrado. |

## 4. Compromisos

| Compromiso | Responsable | Fecha límite |
|---|---|---|
| Configuración base del proyecto (HU01-T1, #10): arquitectura, dependencias y conexión con el backend | Fredy | Viernes 30 de octubre de 2026 |
| Navegación principal y estilos (HU01-T2, #11) y capa de datos del catálogo (HU01-T3, #12), integradas por pull request | Javier | Viernes 30 de octubre de 2026 |
| Pantalla del catálogo con estados de carga, vacío y error (HU01-T4, #13) | Sebastián | Viernes 30 de octubre de 2026 |
| Capa de datos del detalle de un álbum (HU02-T1, #15) | Eduard | Viernes 30 de octubre de 2026 |
| Pantalla de detalle del álbum y navegación desde el catálogo (HU02-T2, #16) | Fredy | Viernes 30 de octubre de 2026 |
| Casos manuales y escenarios Espresso de la HU01 (HU01-T5, #14) | Eduard | Sábado 31 de octubre de 2026 |
| Pruebas de la HU02 (HU02-T3, #17) con escenarios Espresso | Sebastián | Sábado 31 de octubre de 2026 |
| Ejecutar las pruebas en emuladores con Android Lollipop y reciente, y registrar los defectos como issues | Todos | Sábado 31 de octubre de 2026 |
| README, APK y release v1.0.0 sobre la rama principal | Javier | Domingo 1 de noviembre de 2026 |
| Wiki al día (diseño con la HU02 y resultados de pruebas) y tablero actualizado | Todos | Domingo 1 de noviembre de 2026 |

## 5. Seguimiento y evidencias

Seguimiento: el avance se sigue por el tablero de GitHub y el canal de comunicación del equipo hasta la entrega del domingo 1 de noviembre de 2026.

Evidencias anexas:

1. [Diseño arquitectónico](Diseno-Arquitectonico) y [Estrategia de pruebas](Estrategia-de-Pruebas) (wiki del repositorio).
2. [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1) y [milestone Sprint 1](https://github.com/MISO-Proyectos/MISW4203_202615/milestones) con los issues #1 a #17.
3. [Acta de la semana 3](Acta-semana-3) y [Retrospectiva Inception](Retrospectiva-Inception).

Revisión: el acta se comparte con los cuatro integrantes para su aprobación.

Nota sobre este registro: esta acta se elaboró el 1 de noviembre de 2026, a partir de lo recordado por los integrantes sobre la sesión del 26 de octubre y del historial del repositorio y la wiki, porque durante la reunión no se tomaron notas ni se grabó la sesión.
