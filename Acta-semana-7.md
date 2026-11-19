# Acta de reunión de equipo – Semana 7

Nov 16, 2026

En la reunión revisamos el entregable de la iteración 3 y acordamos desarrollar cinco historias de usuario (HU07 a HU11) en lugar de las dos planteadas en el Inception, para aprovechar el bonus que abrió el equipo docente. Definimos que la implementación termina el viernes 20 de noviembre, que el fin de semana revisamos accesibilidad y que el domingo 22 todo queda listo; además, fijamos la coevaluación para el 17 de noviembre y la retrospectiva para el 18 de noviembre.

Documento original: [Acta de reunión – Semana 7 (Word)](https://uniandes-my.sharepoint.com/:w:/g/personal/e_villamila_uniandes_edu_co/IQAg_6EL0ENXQ7uUVfIKuqgDAZStCPIxqUqlUtofvCvArA0?e=bFbLe8)

## 1. Datos de la reunión

| Campo | Detalle |
|---|---|
| Reunión | N.º 7 – Semana 7 (Sprint 3, primera semana) |
| Fecha | Lunes 16 de noviembre de 2026 |
| Hora | Desde las 18:00 |
| Medio | Zoom |

| Integrante | Correo | Asistió |
|---|---|---|
| Sebastián Guerrero Ríos | s.guerrero3@uniandes.edu.co | Sí |
| Javier Felipe Ramírez Páez | jf.ramirezp12@uniandes.edu.co | Sí |
| Fredy Alberto Varón Guzman | f.varon@uniandes.edu.co | Sí |
| Eduard Alonso Villamil Avellaneda | e.villamila@uniandes.edu.co | Sí |

## 2. Objetivo y agenda

Objetivo: revisar el entregable de la iteración 3, repartir las historias de usuario, definir las fechas de implementación, accesibilidad, coevaluación y retrospectiva, y preparar la última semana del curso.

1. Detalles del entregable de la iteración 3.
2. Alcance de la iteración: cinco historias de usuario (HU07 a HU11) y su reparto.
3. Fechas de implementación, accesibilidad y cierre.
4. Coevaluación y retrospectiva de la iteración 2.
5. Planeación de la semana 8 (pruebas de reconocimiento).
6. Compromisos de la semana 7.

## 3. Decisiones tomadas

Las decisiones se tomaron por consenso, de acuerdo con el contrato de equipo.

| Tema | Decisión |
|---|---|
| Entregable de la iteración 3 | Revisamos los detalles de la actividad del entregable que se debe ejecutar durante la iteración 3: las historias nuevas, la accesibilidad, las pruebas de reconocimiento y el cierre del curso. Todo queda documentado en la wiki de la iteración 3 ([Sprint 3](Sprint-3)). |
| Alcance de la iteración | Se van a desarrollar cinco historias de usuario en lugar de las dos planteadas desde el inicio del proyecto en el Inception (HU07 y HU08). La idea es obtener el bonus que el equipo docente abrió dentro de las posibilidades del curso. Con esto la app queda con 11 historias (HU01 a HU11), y el MVP que pide el curso son 8. |
| Reparto de las historias | Sebastián: HU07 y HU08. Fredy: HU09. Felipe: HU10. Eduard: HU11. Igual que en el Sprint 2, cada quien se encarga de su historia completa. Sebastián tiene dos historias, pero son las que venían del Inception. |
| Alcance de cada historia | La implementación de cada historia incluye la documentación en la wiki y la ejecución de las pruebas. No se da por terminada una historia si le falta alguna de las tres cosas. |
| Fechas de implementación y accesibilidad | Viernes 20 de noviembre de 2026 (viernes de la primera semana de la iteración): implementación de las historias terminada. Sábado 21 y domingo 22 de noviembre: revisión de los detalles de accesibilidad. Domingo 22 de noviembre: todo listo hasta ese punto, que es el corte de la primera entrega. |
| Coevaluación | El equipo hace la coevaluación a más tardar el martes 17 de noviembre de 2026. Todos están comprometidos con este entregable en esa fecha. |
| Retrospectiva | Se programó para el miércoles 18 de noviembre de 2026. Cada integrante lleva sus ideas y comentarios sobre los resultados de la iteración 2, sobre la metodología de trabajo ejecutada y sobre cualquier otro detalle que quiera aportar a la discusión. Si para esa fecha ya está la retroalimentación del entregable por parte del equipo docente y de los tutores, también se tiene en cuenta. Eduard construye y lidera la retrospectiva: su formato y su metodología. |
| Cómo integramos | Seguimos con la metodología de las iteraciones anteriores: una rama feature por historia o tarea, pull request hacia develop con *squash and merge*, y otro integrante revisa, aprueba y hace el merge. Nadie integra su propio pull request. |
| Semana 8 | En la sesión de alineación del lunes 23 de noviembre de 2026 a las 18:00, como se ha programado siempre, se planean las actividades de las pruebas de reconocimiento. En la última semana del curso y de la iteración, el objetivo es ejecutar estas pruebas, dividir las actividades correspondientes y culminar el entregable propuesto para el curso. |

Estado de los compromisos de la reunión anterior ([Acta W6](Acta-semana-6)):

| Compromiso | Responsable | Estado |
|---|---|---|
| Documentar en la wiki lo relacionado con la HU03 | Sebastián | Cumplido. |
| Documentar en la wiki lo relacionado con la HU04 | Fredy | Cumplido. |
| Documentar en la wiki lo relacionado con la HU06 | Felipe | Cumplido. |
| Refactor común e hilos (#62) | Felipe | Cumplido. |
| Micro-optimizaciones y memoria (#63): historias HU01 a HU06 | Los cuatro, por historia | Cumplido. |
| Perfilamiento en D1 (#64) | Eduard | Cumplido. |
| Perfilamiento en D2 (#65) | Fredy | Cumplido. |
| Perfilamiento en D3 (#66) | Sebastián | Cumplido. |
| Regresión, wiki completa, README, APK y release v2.0.0 (#67) | Eduard | Cumplido. |
| Consulta en clase sobre dispositivos físicos, emuladores o Firebase para el perfilamiento | Equipo | Cumplido. El docente respondió que sí es posible hacer el perfilamiento con dispositivos virtuales o emuladores. |
| Emulador con API 22 | Fredy (apoyo de Eduard) | Cumplido. |
| Entregable de la iteración 2 | Todos | Cumplido. El entregable se finalizó exitosamente. |

## 4. Compromisos

| Compromiso | Responsable | Fecha límite |
|---|---|---|
| Implementar las historias HU07 y HU08, con su documentación en la wiki y la ejecución de las pruebas | Sebastián | Viernes 20 de noviembre de 2026 |
| Implementar la historia HU09, con su documentación en la wiki y la ejecución de las pruebas | Fredy | Viernes 20 de noviembre de 2026 |
| Implementar la historia HU10, con su documentación en la wiki y la ejecución de las pruebas | Felipe | Viernes 20 de noviembre de 2026 |
| Implementar la historia HU11, con su documentación en la wiki y la ejecución de las pruebas | Eduard | Viernes 20 de noviembre de 2026 |
| Hacer la coevaluación del equipo | Todos | Martes 17 de noviembre de 2026 |
| Llevar las ideas y comentarios sobre la iteración 2, la metodología de trabajo y otros detalles a la retrospectiva (incluida la retroalimentación del equipo docente y de los tutores, si ya está) | Todos | Miércoles 18 de noviembre de 2026 |
| Construir y liderar la retrospectiva: formato y metodología | Eduard | Miércoles 18 de noviembre de 2026 |
| Revisar los detalles de accesibilidad y dejar todo listo | Todos | Sábado 21 y domingo 22 de noviembre de 2026 |
| Planear y dividir las actividades de las pruebas de reconocimiento (semana 8) | Todos | Lunes 23 de noviembre de 2026, 18:00 |
| Publicar esta acta | Eduard | Miércoles 18 de noviembre de 2026 |

## 5. Seguimiento y evidencias

Seguimiento: la próxima sesión de alineación es el lunes 23 de noviembre de 2026 a las 18:00 (semana 8, última semana del curso y de la iteración), donde se planean las pruebas de reconocimiento y se dividen las actividades para cerrar el entregable. Mientras tanto, el avance de las historias se sigue en el tablero de GitHub y el domingo 22 de noviembre se revisa que todo lo de la primera entrega esté listo.

Evidencias:

1. [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1) y milestone Sprint 3 con los issues de la iteración 3.
2. [Sprint 3](Sprint-3).
3. [Acta de la semana 6](Acta-semana-6).

Los cuatro integrantes deben revisar y aprobar esta acta.
