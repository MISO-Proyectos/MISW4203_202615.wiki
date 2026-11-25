# Acta de reunión de equipo – Semana 8

✏️ Fecha

✏️ Resumen de la reunión.

Documento original: ✏️

## 1. Datos de la reunión

| Campo | Detalle |
|---|---|
| Reunión | N.º 8 – Semana 8 (Sprint 3, segunda semana) |
| Fecha | ✏️ |
| Hora | ✏️ |
| Medio | ✏️ |

| Integrante | Correo | Asistió |
|---|---|---|
| Sebastián Guerrero Ríos | s.guerrero3@uniandes.edu.co | ✏️ |
| Javier Felipe Ramírez Páez | jf.ramirezp12@uniandes.edu.co | ✏️ |
| Fredy Alberto Varón Guzman | f.varon@uniandes.edu.co | ✏️ |
| Eduard Alonso Villamil Avellaneda | e.villamila@uniandes.edu.co | ✏️ |

## 2. Objetivo y agenda

Objetivo: ✏️

1. ✏️

## 3. Decisiones tomadas

| Tema | Decisión |
|---|---|
| Cambio del #137 que llegó a `main` | El PR [#137](https://github.com/MISO-Proyectos/MISW4203_202615/pull/137) (pruebas E2E de HU10, rama `feature/HU10-T3-pruebas`) se abrió contra `main` y no contra `develop`, y se integró el 19 de noviembre a las 15:48. Con él llegaron a `main` 107 archivos del trabajo de `develop`, sin pasar por una rama `release/*`. Se corrigió ese mismo día a las 22:28: el [#145](https://github.com/MISO-Proyectos/MISW4203_202615/pull/145) revirtió el cambio y dejó `main` igual que en `v2.0.0` (no hay diferencias con el commit `26b3e56`), y el [#146](https://github.com/MISO-Proyectos/MISW4203_202615/pull/146) volvió a proponer las pruebas E2E de HU10 hacia `develop`. Después, `main` solo recibió el release `v2.1.0` ([#155](https://github.com/MISO-Proyectos/MISW4203_202615/pull/155), el 22 de noviembre) |
| Qué entra a `main` | `main` solo recibe ramas `release/*`. El trabajo llega a `develop` con un PR (*squash and merge*, revisado por otra persona) y de `develop` pasa a `main` solo con una rama `release/vX.Y.Z`, que después vuelve a `develop` (como en `v2.1.0`: #155 y [#156](https://github.com/MISO-Proyectos/MISW4203_202615/pull/156)). Está en la sección «Ramas (GitFlow)» del README |
| Criterio de defecto | Es `bug` (issue) lo que se encuentra en código ya integrado en `develop` cuando afecta la historia de otra persona o código compartido, o lo que sale de una actividad de prueba del sprint (regresión, revisión cruzada, reconocimiento o perfilamiento). No es `bug` lo que quien implementa encuentra en su propia historia: se corrige dentro de la tarea y se documenta como hallazgo. Está en la [estrategia de pruebas, sección 9](Estrategia-de-Pruebas-Sprint-3#9-registro-de-defectos) y aplica desde el Sprint 3 |
| Reconocimiento en un solo dispositivo (API 37) | ✏️ |

Estado de los compromisos de la reunión anterior ([Acta W7](Acta-semana-7)):

| Compromiso | Responsable | Estado |
|---|---|---|
| Implementar las historias HU07 y HU08, con su documentación en la wiki y la ejecución de las pruebas | Sebastián | HU07 ([#80](https://github.com/MISO-Proyectos/MISW4203_202615/pull/80)) y HU08 ([#116](https://github.com/MISO-Proyectos/MISW4203_202615/pull/116)) integradas en `develop` el 17 y el 18 de noviembre. Documentación en la wiki: ✏️ |
| Implementar la historia HU09, con su documentación en la wiki y la ejecución de las pruebas | Fredy | HU09 ([#117](https://github.com/MISO-Proyectos/MISW4203_202615/pull/117) y [#121](https://github.com/MISO-Proyectos/MISW4203_202615/pull/121)) integrada en `develop` el 18 de noviembre. Documentación en la wiki: ✏️ |
| Implementar la historia HU10, con su documentación en la wiki y la ejecución de las pruebas | Felipe | HU10 ([#123](https://github.com/MISO-Proyectos/MISW4203_202615/pull/123) y [#124](https://github.com/MISO-Proyectos/MISW4203_202615/pull/124)) integrada en `develop` el 19 de noviembre; las pruebas E2E, con el [#146](https://github.com/MISO-Proyectos/MISW4203_202615/pull/146) el 19 de noviembre. Documentación en la wiki: ✏️ |
| Implementar la historia HU11, con su documentación en la wiki y la ejecución de las pruebas | Eduard | HU11 ([#119](https://github.com/MISO-Proyectos/MISW4203_202615/pull/119) y [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120)) integrada en `develop` el 18 de noviembre. Documentación en la wiki: ✏️ |
| Hacer la coevaluación del equipo | Todos | ✏️ |
| Llevar las ideas y comentarios a la retrospectiva | Todos | La retrospectiva se hizo el 17 de noviembre a las 18:00 ([Retrospectiva Sprint 2](Retrospectiva-Sprint-2)) |
| Construir y liderar la retrospectiva | Eduard | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) publicada en la wiki |
| Revisar los detalles de accesibilidad y dejar todo listo | Todos | Correcciones de accesibilidad integradas el 21 de noviembre ([#152](https://github.com/MISO-Proyectos/MISW4203_202615/pull/152), [#153](https://github.com/MISO-Proyectos/MISW4203_202615/pull/153) y [#154](https://github.com/MISO-Proyectos/MISW4203_202615/pull/154)) y release `v2.1.0` integrado el 22 de noviembre (#155). La revisión ATF de [#157](https://github.com/MISO-Proyectos/MISW4203_202615/pull/157) se integró el 24 de noviembre |
| Planear y dividir las actividades de las pruebas de reconocimiento (semana 8) | Todos | Issues de reconocimiento ([#109](https://github.com/MISO-Proyectos/MISW4203_202615/issues/109) a [#115](https://github.com/MISO-Proyectos/MISW4203_202615/issues/115)) creados el 17 de noviembre (hora Colombia). Reunión de planeación: ✏️ |
| Publicar esta acta | Eduard | [Acta de la semana 7](Acta-semana-7) publicada el 18 de noviembre |

## 4. Compromisos

### 4.1 Compromisos del Sprint 3 (C1 a C3, de la [retrospectiva del Sprint 2](Retrospectiva-Sprint-2#7-compromisos-y-acciones-de-mejora-para-el-sprint-3))

La evidencia de C2 y C3 es agregada y sale de GitHub (consultado el 24 de noviembre de 2026).

| N.º | Compromiso | Cómo se revisa | Evidencia | Estado |
|---|---|---|---|---|
| C1 | Mantener la reunión semanal de equipo para la alineación y la planeación | Actas de las semanas 7 y 8 con los cuatro asistentes | Acta de la semana 7 con los cuatro asistentes. Acta de la semana 8: ✏️ | ✏️ |
| C2 | Mantener actualizados los estados de los issues asignados a cada integrante | Cada issue se cierra cuando su PR entra a `develop` y el tablero coincide con el código | Los 57 issues del milestone Sprint 3 están en el [tablero](https://github.com/orgs/MISO-Proyectos/projects/1): 48 cerrados, todos en `Done`, y 9 abiertos (6 en `TO-DO` y 3 en `Implementación`). Ningún issue cerrado está fuera de `Done` ni ninguno abierto está en `Done` | En curso (quedan 9 issues abiertos) |
| C3 | Estar atentos a los PR del equipo y revisarlos lo más pronto posible | Tiempo entre la apertura y la integración de cada PR del Sprint 3, y ningún PR integrado por su autor | De los 32 PR abiertos desde el 16 de noviembre, 28 se integraron y 4 se cerraron sin integrar. Los 28 integrados tienen al menos una aprobación. La mediana entre abrir el PR y su primera aprobación es de 0,8 horas (unos 47 minutos), y hasta la integración, también de 0,8 horas. Un PR (#142) lo integró la misma cuenta que lo abrió | En curso |

### 4.2 Acciones de mejora (A1 a A4, de la [retrospectiva del Sprint 2](Retrospectiva-Sprint-2#72-acciones-de-mejora))

| N.º | Acción | Responsable | Plazo | Estado | Evidencia |
|---|---|---|---|---|---|
| A1 | Documentar a medida que se trabaja: la documentación se construye durante la implementación, como parte del cierre de cada issue | Quien implementa cada historia | Sprint 3 | En curso | Páginas del Sprint 3 en la wiki ([Diseño arquitectónico](Diseno-Arquitectonico-Sprint-3), [Estrategia de pruebas](Estrategia-de-Pruebas-Sprint-3), [Accesibilidad](Accesibilidad), [Micro-optimizaciones](Micro-optimizaciones-Sprint-3), [Perfilamiento](Perfilamiento-Sprint-3), [Pruebas de reconocimiento](Pruebas-de-Reconocimiento)). Resultados de varias secciones: ✏️ |
| A2 | Entregar el fin de semana: la planeación permite terminar las actividades del entregable a más tardar el sábado; el domingo queda para revisar y publicar | Todos, en la reunión semanal | Cortes del 22 y del 29 de noviembre | En curso | Corte del 22: correcciones integradas el 21 de noviembre y release `v2.1.0` el 22. Corte del 29: ✏️ |
| A3 | Cada integrante revisa los entregables completos antes de la entrega | Todos | Antes de cada corte | ✏️ | Registro de la revisión de cada integrante: ✏️ |
| A4 | Todos ejecutan pruebas integrales sobre el entregable final | Todos | Antes del release `v3.0.0` | En curso | En el release `v2.1.0` (#155): 106 de 106 pruebas E2E en API 37 con el backend limpio y prueba del APK. Regresión en API 22 y prueba del APK por cada integrante: ✏️ (ver la [estrategia, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados)) |

### 4.3 Compromisos de esta reunión

| Compromiso | Responsable | Fecha límite |
|---|---|---|
| ✏️ | ✏️ | ✏️ |

## 5. Seguimiento y evidencias

Seguimiento: ✏️

Evidencias:

1. [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1) y milestone Sprint 3.
2. [Sprint 3](Sprint-3).
3. Pull requests: [#137](https://github.com/MISO-Proyectos/MISW4203_202615/pull/137), [#145](https://github.com/MISO-Proyectos/MISW4203_202615/pull/145), [#146](https://github.com/MISO-Proyectos/MISW4203_202615/pull/146), [#155](https://github.com/MISO-Proyectos/MISW4203_202615/pull/155) y [#156](https://github.com/MISO-Proyectos/MISW4203_202615/pull/156).
4. Issues de reconocimiento: [#109](https://github.com/MISO-Proyectos/MISW4203_202615/issues/109) a [#115](https://github.com/MISO-Proyectos/MISW4203_202615/issues/115).
5. [Estrategia de pruebas · Sprint 3](Estrategia-de-Pruebas-Sprint-3), [Pruebas de reconocimiento](Pruebas-de-Reconocimiento), [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) y [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3).
6. [Acta de la semana 7](Acta-semana-7) y [Retrospectiva Sprint 2](Retrospectiva-Sprint-2).
