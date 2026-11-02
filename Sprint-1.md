# Sprint 1

**Fecha de cierre:** 1 de noviembre de 2026

**Historias de usuario:** HU01 y HU02 (8 puntos)

## Planeación del sprint

El Sprint 1 se desarrolla en dos semanas. La primera semana cierra el 25 de octubre de 2026 y la segunda el 1 de noviembre de 2026.

| Semana | Foco | Productos |
|---|---|---|
| Semana 3 (hasta el 25 de oct.) | Terminar el código de la HU01, escribir en la wiki el diseño y la estrategia de pruebas, y organizar el repositorio | Ramas `main` y `develop`, pull requests con revisión, catálogo de álbumes, diseño de la arquitectura, estrategia de pruebas, README y tablero con responsables |
| Semana 4 (hasta el 1 de nov.) | Hacer la HU02, terminar las pruebas y publicar el APK y el release | Detalle de álbum, escenarios Espresso de HU01 y HU02, reportes de defectos como issues, APK en el repositorio y release `v1.0.0` sobre `main` |

### Carga del sprint (horas estimadas)

| Integrante | Tareas del backlog | Otras tareas | Total |
|---|---|---|---|
| @fredy-alberto-varonguzman | 12 (HU01-T1, HU02-T2) | 3 (diseño de la arquitectura) | 15 |
| @jframirezp | 9 (HU01-T2, HU01-T3) | 4 (README, release y APK) | 13 |
| @sguerrero3 | 12 (HU01-T4, HU02-T3) | 1 (etiquetas y tablero) | 13 |
| @EduardVillamilUA | 9 (HU01-T5, HU02-T1) | 3 (estrategia de pruebas) | 12 |

## Evidencia de reuniones

### Reunión 3 – Semana 3 (lunes 19 de octubre de 2026, 18:00–19:30, Zoom)

**Acta completa:** [Acta de la semana 3](https://github.com/MISO-Proyectos/MISW4203_202615/wiki/Acta-semana-3)

**Asistentes:** los cuatro integrantes.

**Objetivo:** cerrar el Inception con la retrospectiva y la coevaluación, y planear la primera semana del Sprint 1.

**Agenda:** compromisos anteriores; retrospectiva con la estrella de mar y comentarios de la coevaluación; planeación del Sprint 1; estrategia de pruebas y diseño de la arquitectura; repositorio (GitFlow, README, tablero, APK y release); compromisos de la semana.

**Decisiones:** se mantienen HU01 y HU02; se harán pruebas manuales y automáticas con Espresso; la app usa MVVM con Repository y Service Adapter; la versión mínima de Android pasa a Lollipop (API 21); se trabaja con GitFlow (`main`, `develop` y una rama `feature/HUxx-Tn-descripcion` por tarea); y se acordaron seis acciones de mejora en la [retrospectiva](https://github.com/MISO-Proyectos/MISW4203_202615/wiki/Retrospectiva-Inception).

| Compromiso | Responsable | Fecha límite |
|---|---|---|
| Crear `main` y `develop`, bajar minSdk a 21 y dejar de versionar `.idea` (HU01-T1) | Fredy | 24 oct. 2026 |
| Publicar el acta de la semana 3 y la retrospectiva con los comentarios de coevaluación | Eduard | 24 oct. 2026 |
| Diseño de la arquitectura en la wiki | Fredy | 24 oct. 2026 |
| Estrategia de pruebas en la wiki y datos de prueba del backend | Eduard | 24 oct. 2026 |
| Navegación y estilos (HU01-T2) y capa de datos del catálogo (HU01-T3) | Javier | 24 oct. 2026 |
| Etiquetas, responsables y estado del tablero | Sebastián | 24 oct. 2026 |
| Pantalla del catálogo (HU01-T4) | Sebastián | 25 oct. 2026 |
| Casos manuales y escenarios Espresso de la HU01 (HU01-T5) | Eduard | 25 oct. 2026 |
| README con instrucciones de construcción y verificación final | Javier | 25 oct. 2026 |

**Evidencias:** [Retrospectiva Inception](https://github.com/MISO-Proyectos/MISW4203_202615/wiki/Retrospectiva-Inception) · [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1)

### Reunión 4 – Semana 4 (lunes 26 de octubre de 2026, 18:00–19:00, Zoom)

**Acta completa:** [Acta de la semana 4](https://github.com/MISO-Proyectos/MISW4203_202615/wiki/Acta-semana-4)

**Asistentes:** los cuatro integrantes.

**Objetivo:** revisar lo que hicimos en la primera semana del Sprint 1, aclarar el alcance de las tareas de la HU01 y la HU02 y definir cómo vamos a cerrar.

**Agenda:** compromisos anteriores; avance de la semana 3 (base del proyecto, diseño de la arquitectura y primera versión de la estrategia de pruebas); lo que estudiamos; reparto de tareas y dudas; fechas de cierre; compromisos de la semana 4.

**Decisiones:** seguimos con la HU01 y la HU02 y sus tareas (#10 a #17), cada una con responsable. Desarrollo terminado el viernes 30 de octubre, pruebas el sábado 31 y ajustes y entrega el domingo 1 de noviembre. Seguimos con GitFlow y pull requests revisados.

**Evidencias:** [Acta de la semana 4](https://github.com/MISO-Proyectos/MISW4203_202615/wiki/Acta-semana-4) · [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1)
