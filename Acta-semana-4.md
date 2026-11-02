# Acta de reunión de equipo – Semana 4

Oct 26, 2026

En la reunión revisamos lo que se hizo en la primera semana del Sprint 1 (la base del proyecto, el diseño de la arquitectura y la primera versión de la estrategia de pruebas), repartimos de nuevo las tareas de la HU01 y la HU02 y definimos que el desarrollo termina el viernes 30 de octubre, las pruebas se hacen el sábado 31 y el domingo 1 de noviembre se ajustan detalles y se entrega.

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

Objetivo: revisar lo que hicimos en la primera semana del Sprint 1, aclarar el alcance de las tareas de la segunda semana y definir cómo vamos a cerrar para la entrega del 1 de noviembre.

1. Compromisos de la reunión anterior.
2. Avance de la semana 3: base del proyecto, diseño de la arquitectura en la wiki y primera versión de la estrategia de pruebas.
3. Lo que estudiamos en la semana para poder desarrollar.
4. Reparto de las tareas de la HU01 y la HU02 (los sub-issues del tablero) y dudas sobre el alcance.
5. Fechas de cierre: desarrollo, pruebas y entrega.
6. Compromisos de la semana 4.

## 3. Decisiones tomadas

Las decisiones se tomaron por consenso, de acuerdo con el contrato de equipo.

| Tema | Decisión |
|---|---|
| Avance de la semana 3 | Revisamos la base del proyecto Android, el diseño de la arquitectura (MVVM con Repository y Service Adapter) y la primera versión de la estrategia de pruebas, que ya están en la wiki. La semana estuvo enfocada en entender, revisar, construir y documentar la arquitectura. |
| Estudio del equipo | Además del repositorio y la wiki, cada uno estudió el material de la semana para tener los conocimientos y las herramientas que se necesitan para empezar a desarrollar. |
| Alcance | Seguimos con la HU01 (catálogo de álbumes) y la HU02 (detalle de un álbum). Las tareas están como sub-issues en el tablero de GitHub (#10 a #17) y cada una tiene un responsable. Recordamos de qué trata cada tarea y resolvimos las dudas. |
| Reparto de tareas | Fredy: HU01-T1 (#10) y HU02-T2 (#16). Javier: HU01-T2 (#11) y HU01-T3 (#12). Sebastián: HU01-T4 (#13) y HU02-T3 (#17). Eduard: HU01-T5 (#14) y HU02-T1 (#15). Es el mismo reparto que está en la planeación del Sprint 1 de la wiki. |
| Fechas | Viernes 30 de octubre: desarrollo terminado. Sábado 31 de octubre: pruebas. Domingo 1 de noviembre: ajustar detalles, juntar todo y hacer la entrega. |
| Cómo integramos | Seguimos como se acordó en la semana 3: GitFlow, una rama feature por tarea y pull request hacia develop revisado por otra persona del equipo. |
| Qué se entrega | El código de la app con la HU01 y la HU02, las pruebas con Espresso, los resultados y los defectos como issues, la wiki al día (diseño y estrategia de pruebas), el APK en el repositorio y el release v1.0.0 en la rama principal. |

Estado de los compromisos de la reunión anterior (según el repositorio y la wiki al 26 de octubre):

| Compromiso | Responsable | Estado |
|---|---|---|
| Crear main y develop, proteger develop, dejar de subir .idea y bajar minSdk a 21 (HU01-T1) | Fredy | Parcial. La base del proyecto está en el repositorio desde el 15 de octubre. Falta cerrar la protección de develop, .idea y minSdk. |
| Publicar el acta de la semana 3 y la retrospectiva con la coevaluación | Eduard | Cumplido. Quedaron en la wiki el 24 de octubre. |
| Diseño de la arquitectura en la wiki: diagramas de clases, paquetes y componentes | Fredy | Cumplido. Quedó en la wiki el 25 de octubre. |
| Estrategia de pruebas en la wiki e inventario de pruebas | Eduard | Cumplido. Quedaron en la wiki el 25 de octubre. |
| Navegación y estilos (HU01-T2) y capa de datos del catálogo (HU01-T3) | Javier | Parcial. El código se subió a ramas feature el 25 de octubre. Falta integrarlo a develop con pull request. |
| Etiquetas, responsables y estado de los issues en el tablero | Sebastián | En curso. Los issues ya tienen responsable. Se siguen ajustando etiquetas y estados. |
| Pantalla del catálogo con estados de carga, vacío y error (HU01-T4) | Sebastián | Pendiente. Se hace en la semana 4. |
| Casos manuales y escenarios Espresso de la HU01 (HU01-T5) | Eduard | Pendiente. Se hace en la semana 4 junto con las pruebas de la HU02. |
| README con las instrucciones para construir la app | Javier | Pendiente. Se hace al final, cuando el código esté integrado. |

## 4. Compromisos

| Compromiso | Responsable | Fecha límite |
|---|---|---|
| Configuración base del proyecto (HU01-T1, #10): arquitectura, dependencias y conexión con el backend | Fredy | Viernes 30 de octubre de 2026 |
| Navegación y estilos (HU01-T2, #11) y capa de datos del catálogo (HU01-T3, #12), integradas con pull request | Javier | Viernes 30 de octubre de 2026 |
| Pantalla del catálogo con estados de carga, vacío y error (HU01-T4, #13) | Sebastián | Viernes 30 de octubre de 2026 |
| Capa de datos del detalle de un álbum (HU02-T1, #15) | Eduard | Viernes 30 de octubre de 2026 |
| Pantalla de detalle del álbum y navegación desde el catálogo (HU02-T2, #16) | Fredy | Viernes 30 de octubre de 2026 |
| Casos manuales y escenarios Espresso de la HU01 (HU01-T5, #14) | Eduard | Sábado 31 de octubre de 2026 |
| Pruebas de la HU02 con Espresso (HU02-T3, #17) | Sebastián | Sábado 31 de octubre de 2026 |
| Correr las pruebas en un emulador con Android Lollipop y en uno reciente, y reportar los defectos como issues | Todos | Sábado 31 de octubre de 2026 |
| README, APK y release v1.0.0 en la rama principal | Javier | Domingo 1 de noviembre de 2026 |
| Wiki al día (diseño con la HU02 y resultados de las pruebas) y tablero actualizado | Todos | Domingo 1 de noviembre de 2026 |

## 5. Seguimiento y evidencias

Seguimiento: hasta la entrega del domingo 1 de noviembre de 2026 vamos revisando el avance en el tablero de GitHub y en el chat del equipo.

Evidencias:

1. [Diseño arquitectónico](Diseno-Arquitectonico) y [Estrategia de pruebas](Estrategia-de-Pruebas).
2. [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1) y [milestone Sprint 1](https://github.com/MISO-Proyectos/MISW4203_202615/milestones) con los issues #1 a #17.
3. [Acta de la semana 3](Acta-semana-3) y [Retrospectiva Inception](Retrospectiva-Inception).

Los cuatro integrantes deben revisar y aprobar esta acta.

Nota: esta acta se escribió el 1 de noviembre de 2026 con lo que recordamos de la reunión del 26 de octubre y con el historial del repositorio y la wiki, porque no tomamos notas ni grabamos la sesión.
