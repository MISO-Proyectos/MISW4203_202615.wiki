# Sprint 2 · Iteración 2: Desempeño

**Fecha de inicio:** 2 de noviembre de 2026 · **Fecha de cierre:** 15 de noviembre de 2026 (11:59 p. m., hora Colombia)
**Historias de usuario del sprint:** HU03, HU04, HU05 y HU06 (12 puntos)
**Historias acumuladas al cierre:** 6 (HU01 a HU06). El mínimo pedido para esta iteración es 5.
**Release a entregar:** `v2.0.0` sobre `main`, con el APK en `releases/` y en la sección Releases.

En esta página está la planeación del Sprint 2 y el índice de todo lo que se documenta en la iteración. Cada integrante tiene una historia y es responsable de mantener al día su sección aquí y en las páginas de diseño, pruebas, micro-optimizaciones y perfilamiento.

> **Cómo se diligencia la wiki de esta iteración.** Cada quien edita su sección y no reescribe la de otro sin avisarle (acción 6 de la [retrospectiva del Inception](Retrospectiva-Inception)). Las páginas que se usan en esta iteración son:
>
> | Página | Qué contiene | Responsable de la estructura |
> |---|---|---|
> | [Retrospectiva Sprint 1](Retrospectiva-Sprint-1) | Estimación contra ejecución real, gráfica de velocidad (*burn down*), reflexión y coevaluación | Eduard (planeación de la retrospectiva) |
> | [Diseño arquitectónico · Sprint 2](Diseno-Arquitectonico-Sprint-2) | Diagramas de paquetes, componentes y clases de HU01 a HU06 y decisiones de desempeño | Eduard (estructura en la wiki) |
> | [Estrategia de pruebas · Sprint 2](Estrategia-de-Pruebas-Sprint-2) | Estrategia, inventario, Espresso, regresión, defectos y resultados | Eduard (estructura en la wiki) |
> | [Micro-optimizaciones](Micro-optimizaciones) | Hallazgos de Lint y qué se corrigió | Eduard (estructura en la wiki) |
> | [Perfilamiento de la app](Perfilamiento) | Análisis de desempeño en 3 dispositivos: CPU, memoria, red, ANR | Eduard (estructura en la wiki) |
> | [Acta semana 5](Acta-semana-5) y [Acta semana 6](Acta-semana-6) | Evidencia de las reuniones de equipo | Eduard (estructura en la wiki) |
> | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | Se entrega al inicio de la iteración 3 | Eduard (estructura en la wiki) |

---

## 1. Objetivo del sprint

Implementar las cuatro historias de consulta que faltan (artistas y coleccionistas) sobre la misma arquitectura MVVM + Repository + Service Adapter del Sprint 1 y, al mismo tiempo, mejorar el **desempeño** de las seis historias implementadas:

1. Micro-optimizaciones guiadas por Android Lint.
2. Uso de corrutinas para que ninguna operación de red, lectura de JSON o trabajo pesado se haga en el hilo principal (evitar ANR).
3. Menor consumo de memoria (imágenes, listas, caché, fugas).
4. Perfilamiento de las historias en **al menos 3 dispositivos distintos** (físicos o virtuales, como aclaró el docente el 11 de noviembre).

Todo esto sin romper lo que ya funciona: las pruebas de HU01 y HU02 se vuelven pruebas de regresión.

## 2. Revisión de la planeación del Inception

En el [Inception](Inception) el Sprint 2 quedó así: HU03 a HU06, 12 puntos, con las tareas repartidas entre los cuatro integrantes (cada historia tenía capa de datos, pantalla y pruebas a cargo de personas distintas).

| Aspecto | Planeado en el Inception | Ajuste en la planeación del Sprint 2 | Por qué |
|---|---|---|---|
| Historias | HU03, HU04, HU05 y HU06 | Se mantienen | Son las historias de consulta que faltan y no dependen de las de creación |
| Puntos | 12 (3 por historia) | Se mantienen (12 puntos, 3 por historia) | Se revisaron en la reunión de la semana 5 junto con la [Retrospectiva Sprint 1](Retrospectiva-Sprint-1) |
| Reparto | Cada tarea de una historia a una persona distinta | **Cada integrante toma una historia completa** (datos, pantalla, optimización y perfilamiento) | Decisión de la reunión de la semana 5. Reduce las dependencias entre personas que en el Sprint 1 concentraron la integración en el último día |
| Pruebas | Las prueba alguien distinto a quien hizo la pantalla | Se mantiene la regla con revisión cruzada (ver tabla de la sección 3) | Para no probar el propio trabajo |
| Trabajo nuevo | No estaba en el Inception | Micro-optimizaciones, ANR, memoria y perfilamiento de **las 6 historias** | Lo pide el enunciado de la iteración 2 |
| Horas | Ver «Carga por integrante» del Inception (14 a 15 h por persona) | Entre 17 y 25 h por persona con las tareas nuevas de desempeño (sección 4.3) | |

## 3. Historias y responsables

| Id | Historia | Puntos | Responsable | Prueba (revisión cruzada) | Issue | Rama base |
|---|---|---|---|---|---|---|
| HU03 | Consultar el listado de artistas | 3 | @sguerrero3 | @fredy-alberto-varonguzman | #3 (tareas #18, #19 y #20) | `feature/HU03` |
| HU04 | Consultar la información detallada de un artista | 3 | @fredy-alberto-varonguzman | @jframirezp | #4 (tareas #21, #22 y #23) | `feature/HU04` |
| HU05 | Consultar el listado de coleccionistas | 3 | @EduardVillamilUA | @sguerrero3 | #5 | `feature/HU05-T1-datos-coleccionistas` |
| HU06 | Consultar la información detallada de un coleccionista | 3 | @jframirezp | @EduardVillamilUA | #6 (tareas #27, #28 y #29) | `feature/HU06-detalle-coleccionista` |
| HU01 y HU02 | Optimización y perfilamiento de las historias del Sprint 1 | – | Todos (S2-T6) | – | #63 | `feature/HU01-perf-...` |

**Dependencias:** HU04 depende de HU03 (se abre desde el listado) y enlaza con HU02 (álbumes del artista). HU06 depende de HU05. Por eso las capas de datos de HU03 y HU05 deben estar en `develop` primero (ver cronograma).

### Criterios de aceptación

| Historia | Criterios de aceptación |
|---|---|
| HU03 | Se ve el listado de artistas (músicos y bandas) con imagen y nombre; estados de carga, vacío y error con Reintentar; tocar un artista abre su detalle; la lista se mantiene al rotar |
| HU04 | Se ven la imagen, el nombre, la descripción, la fecha (nacimiento o creación) y los álbumes del artista; tocar un álbum abre el detalle del álbum (HU02); estados de carga y error |
| HU05 | Se ve el listado de coleccionistas, cada uno con sus iniciales, nombre, correo y teléfono, y arriba un contador («2 coleccionistas»); hay estados de carga, vacío y error con Reintentar; la lista se mantiene al rotar; tocar un coleccionista abre su detalle (HU06) |
| HU06 | Se ven el nombre, el teléfono, el correo, los álbumes de su colección (con su carátula, precio y estado), sus artistas favoritos y sus comentarios; cada sección dice cuántos elementos tiene y muestra un mensaje si está vacía; tocar un álbum de la colección abre el detalle del álbum (HU02); los artistas favoritos no se pueden tocar porque el backend no dice si son músicos o bandas; hay estados de carga y de error con Reintentar, y si el coleccionista no existe el mensaje lo dice |

## 4. Tareas del sprint

Las tareas de cada historia salen del [Inception](Inception) y se agregan las de desempeño. Todas son issues del tablero vinculados como *sub-issues* a su historia, con milestone **Sprint 2**, etiqueta y responsable.

### 4.1 Tareas por historia

| ID | Tarea | Responsable | Horas estimadas | Horas reales | Issue | Estado |
|---|---|---|---|---|---|---|
| HU03-T1 | Capa de datos del listado de artistas (músicos y bandas) | Sebastián | 5 | ≈5 | #18 | Terminada (PR #56) |
| HU03-T2 | Pantalla del listado de artistas, con estados de carga, vacío y error | Sebastián | 6 | ≈6 | #19 | Terminada (PR #56) |
| HU03-T3 | Pruebas de la HU03 (Espresso y manuales) | Sebastián | 4 | ≈4 | #20 | Terminada (PR #56) |
| HU04-T1 | Capa de datos del detalle de un artista | Fredy | 5 | ≈5 | #21 | Terminada (PR #57) |
| HU04-T2 | Pantalla de detalle del artista, navegación desde el listado y hacia sus álbumes | Fredy | 7 | ≈7 | #22 | Terminada (PR #57) |
| HU04-T3 | Pruebas de la HU04 | Fredy | 4 | ≈4 | #23 | Terminada (PR #57 y #71) |
| HU05-T1 | Capa de datos del listado de coleccionistas | Eduard | 3 | 4 | #24 | Terminada (PR #54) |
| HU05-T2 | Pantalla del listado de coleccionistas, con estados de carga, vacío y error | Eduard | 5 | 6 | #25 | Terminada (PR #54) |
| HU05-T3 | Pruebas de la HU05 | Eduard | 3 | 4 | #26 | Terminada (PR #54) |
| HU06-T1 | Capa de datos del detalle de un coleccionista y sus álbumes | Felipe | 5 | 5 | #27 | Terminada (PR #58) |
| HU06-T2 | Pantalla de detalle del coleccionista y navegación desde el listado | Felipe | 7 | 7 | #28 | Terminada (PR #58) |
| HU06-T3 | Pruebas de la HU06 | Felipe | 4 | 4 | #29 | Terminada (PR #58) |

La micro-optimización, los hilos, la memoria y el perfilamiento no se planean por historia. Están en la sección 4.2 (S2-T5 a S2-T9 y S2-T12), con una lista de verificación por historia dentro de S2-T6, y no se repiten en cada una.

### 4.2 Tareas transversales de la iteración

Las tareas S2-T5 a S2-T9 y S2-T12 son sub-issues del issue [#61](https://github.com/MISO-Proyectos/MISW4203_202615/issues/61), «Manejo de recursos del Sprint 2». Todas tienen como fecha límite el domingo 15 de noviembre, sin fechas intermedias, por si aparecen novedades. Las horas y los responsables se acuerdan en la reunión del lunes 9 de noviembre.

| ID | Tarea | Responsable | Horas estimadas | Issue | Estado |
|---|---|---|---|---|---|
| S2-T1 | Retrospectiva del Sprint 1: estimación vs. real, *burn down* y reflexión | Eduard (planeación) | 2 | – | Terminada ([Retrospectiva Sprint 1](Retrospectiva-Sprint-1)) |
| S2-T2 | Coevaluación (cada integrante evalúa a sus compañeros en el formulario de Uniandes) | Todos | 1 c/u | – | Terminada |
| S2-T3 | Diseño arquitectónico del Sprint 2 en la wiki (estructura y partes comunes) | Eduard | 3 | – | Terminada ([Diseño · Sprint 2](Diseno-Arquitectonico-Sprint-2)) |
| S2-T4 | Estrategia de pruebas del Sprint 2 en la wiki (estructura, regresión y desempeño) | Eduard | 3 | – | Terminada ([Estrategia · Sprint 2](Estrategia-de-Pruebas-Sprint-2)) |
| S2-T5 | Refactor común e hilos: excepción y `safeCall` compartidos por todos los repositorios, caché en memoria, `Dispatchers` inyectables y revisión de ANR con StrictMode en todas las pantallas (ver diseño, sección 9) | Felipe | 4 | #62 | Terminada (PR #68) |
| S2-T6 | Micro-optimizaciones y memoria de HU01 a HU06 (Lint, Glide, recursos, fugas), con una lista por historia que marca cada responsable | Todos | 2 c/u | #63 | Terminada (PR #69 a #76 integrados en `develop`); falta la parte de perfilamiento |
| S2-T7 | Perfilamiento de HU01 a HU06 en el celular D1 | Dueño de D1 | 4 | #64 | Terminada (medido en el HUAWEI JLN-LX3 sobre `ae08362`, ver [Perfilamiento](Perfilamiento)) |
| S2-T8 | Perfilamiento de HU01 a HU06 en el celular D2 | Dueño de D2 | 4 | #65 | Terminada (issue cerrado; ver el estado de los datos de D2 en [Perfilamiento](Perfilamiento)) |
| S2-T9 | Perfilamiento de HU01 a HU06 en el celular D3 | Dueño de D3 | 4 | #66 | Terminada (medido en el emulador Small Phone Low-End, ver [Perfilamiento](Perfilamiento)) |
| S2-T10 | Actas de las semanas 5 y 6 en la wiki | Eduard | 2 | – | Terminada ([acta 5](Acta-semana-5) y [acta 6](Acta-semana-6)) |
| S2-T11 | Crear en el tablero los issues de las 3 iteraciones con responsable (pedido para la semana 5) | Eduard | 1 | – | Terminada |
| S2-T12 | Regresión de HU01 y HU02 en API 22 y en la versión reciente, Espresso de HU03 a HU06 en verde, wiki completa, README, APK y release `v2.0.0` sobre `main` | Eduard (coordina) | 6 | #67 | Terminada: release `v2.0.0` publicado (PR #77 y #78), Espresso 37 de 37 en API 22 y API 37, wiki completa |

### 4.3 Carga del sprint por integrante

| Integrante | Historia | Horas de la historia | Horas transversales | Total estimado | Horas disponibles declaradas (acción 2) |
|---|---|---|---|---|---|
| @fredy-alberto-varonguzman | HU04 | 16 | 6 (2 de las micro-optimizaciones #63 y 4 del perfilamiento en D2 #65) | 22 | 20 |
| @jframirezp | HU06 | 16 | 6 (4 del refactor #62 y 2 de las micro-optimizaciones de HU06 #63) | 22 | 20 |
| @sguerrero3 | HU03 | 15 | 10 (6 de las micro-optimizaciones de HU01 a HU03 en #63 y 4 del perfilamiento en D3 #66) | 25 | 20 |
| @EduardVillamilUA | HU05 | 11 | 6 | 17 | 20 |

## 5. Cronograma

Para no repetir lo del Sprint 1 (todo integrado el último día, ver la [gráfica de velocidad](Retrospectiva-Sprint-1)), cada semana tiene fechas internas de integración a `develop`.

Las semanas del sprint se cuentan como en el curso: la primera semana del sprint (2 al 8 de noviembre) es la semana 6 del curso y la segunda (9 al 15 de noviembre) es la semana 7. Las actas se numeran según la reunión: la reunión 5 fue el lunes 2 de noviembre y la reunión 6 es el lunes 9 de noviembre. Las fechas salen de lo que acordamos en la [reunión de la semana 5](Acta-semana-5).

| Semana del sprint | Fecha interna | Qué debe estar en `develop` o en la wiki |
|---|---|---|
| Primera (2–8 nov.) | Lunes 2 nov., 18:00 | Reunión de planeación del Sprint 2 ([Acta semana 5](Acta-semana-5)) |
| Primera (2–8 nov.) | Martes 3 nov. | Autoevaluación y coevaluación diligenciadas |
| Primera (2–8 nov.) | Miércoles 4 nov. | Planeación del Sprint 2 en esta página, issues de las 3 iteraciones con responsable en el tablero |
| Primera (2–8 nov.) | Jueves 5 nov. | Estructura de documentación de la wiki sin diligenciar (Eduard); retrospectiva del Sprint 1 a las 17:30 |
| Primera (2–8 nov.) | Viernes 6 nov. | *Burn down* y reflexión de la retrospectiva del Sprint 1 en la wiki |
| Primera (2–8 nov.) | Sábado 7 nov. | Control de avances e impedimentos; diseño arquitectónico y estrategia de pruebas del Sprint 2 en la wiki |
| Primera (2–8 nov.) | Domingo 8 nov., 11:59 p. m. | **Primera entrega del Sprint 2:** HU03 a HU06 terminadas (código, pruebas y PR a `develop`), documentadas en la wiki, y acta de la semana 5 |
| Segunda (9–15 nov.) | Lunes 9 nov. | Reunión de planeación de la semana 7: reparto de las actividades de manejo de recursos |
| Segunda (9–15 nov.) | Domingo 15 nov., 11:59 p. m. | **Entrega:** todas las tareas de manejo de recursos cerradas (S2-T5 a S2-T9: refactor e hilos, micro-optimizaciones y memoria, perfilamiento en los 3 celulares), regresión y Espresso de HU03 a HU06 en verde, wiki completa, defectos como issues, PR `develop → main`, release `v2.0.0` en `main` con el APK y acta de la semana 6 |

## 6. Dispositivos para el perfilamiento

El enunciado pide perfilar en **al menos 3 dispositivos diferentes**, y el 11 de noviembre el docente aclaró que pueden ser físicos o virtuales. D1 es un celular físico y D2 y D3 son emuladores. El detalle y los resultados están en [Perfilamiento de la app](Perfilamiento).

| # | Dueño | Marca y modelo | Versión de Android (API) | RAM | Gama |
|---|---|---|---|---|---|
| D1 | Eduard | HUAWEI JLN-LX3 | Android 12 (API 31) | 5.5 GB | Media-baja |
| D2 | Fredy | Pixel 8 (emulador) | Android 17 (API 37) | 4 GB | Alta |
| D3 | Sebastián | Small Phone Low-End (emulador) | Android 17 (API 37) | 4 GB | Baja (perfil emulado) |
| D4 (opcional) | – | – | – | – | – |

Qué celulares usamos y quién perfila cada historia se define en la reunión del lunes 9 de noviembre (ver [Acta semana 5](Acta-semana-5)). Conviene que los celulares sean de gamas y versiones distintas (fragmentación). Recordatorio: en un celular físico el APK debe compilarse con la IP del computador que corre el backend (ver README, «URL del backend»).

## 7. Reglas de integración (GitFlow)

Se mantiene lo acordado en el Sprint 1, corrigiendo lo que no se cumplió (ver retrospectiva):

- `main` solo recibe releases; `develop` es la rama de integración.
- Una rama `feature/HUxx-Tn-descripcion` por tarea, creada desde `develop`.
- Toda integración a `develop` es por **pull request con *squash and merge***, revisado y aprobado por **otra** persona (nadie integra su propio PR).
- Para el release: `release/v2.0.0` desde `develop` → PR a `main` → etiqueta `v2.0.0` → volver a integrar en `develop`.

## 8. Checklist de la entrega

### Primera entrega (corte: domingo 8 de noviembre)

- [ ] El equipo Uniandes puede acceder al repositorio
- [x] Gráfica de velocidad del Sprint 1 y reflexión en la wiki ([Retrospectiva Sprint 1](Retrospectiva-Sprint-1))
- [x] Estrategia de pruebas y diseño arquitectónico del Sprint 2 en la wiki
- [x] GitFlow visible: PR a `develop` (se integraron con *merge commit*, no con *squash*)
- [x] Código de HU03 a HU06 (desarrollo, implementación y pruebas) en `develop`, cada una con su pull request (#56, #57, #54 y #58)
- [x] Tablero con los issues de las 3 iteraciones, asignados
- [x] Acta de la semana 5

### Segunda entrega (domingo 15 de noviembre)

| Criterio de la rúbrica | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|
| APK en el repositorio y release etiquetado sobre `main` | `releases/vinilos-v2.0.0.apk` y [release v2.0.0](https://github.com/MISO-Proyectos/MISW4203_202615/releases/tag/v2.0.0) (tag sobre `main`, PR #77 a `main` y #78 de vuelta a `develop`) | Eduard | ✅ |
| Todos contribuyen a GitFlow | PR de cada integrante a `develop` | Todos | ✅ |
| Evidencia de reuniones de las semanas 5 y 6 | [Acta semana 5](Acta-semana-5), [Acta semana 6](Acta-semana-6) | Eduard | ✅ |
| Retrospectiva (Sprint 1) | [Retrospectiva Sprint 1](Retrospectiva-Sprint-1) | Eduard | ✅ |
| Diseño con clases, paquetes y componentes para ≥ 5 HU | [Diseño · Sprint 2](Diseno-Arquitectonico-Sprint-2) | Fredy y Eduard | ✅ |
| Estrategia de pruebas (E2E de HU01–HU06 y desempeño) | [Estrategia · Sprint 2](Estrategia-de-Pruebas-Sprint-2) | Eduard | ✅ |
| Reflexión de la estimación y gráfica de velocidad | [Retrospectiva Sprint 1](Retrospectiva-Sprint-1) | Eduard | ✅ |
| Detalle de micro-optimizaciones | [Micro-optimizaciones](Micro-optimizaciones) | Todos | ✅ |
| Reporte de perfilamiento | [Perfilamiento](Perfilamiento) | Todos (cada dueño de su celular) | ✅ |
| MVVM, Repository y Service Adapter en el código | Paquetes `ui`, `data.repository`, `data.adapter` | Todos | ✅ |
| Buenas prácticas de memoria y ANR en el código | Ver diseño, sección 9 | Todos | ✅ |
| README suficiente para construir | `README.md` | Eduard | ✅ |
| Sin errores desde Android 5.0 (API 21) | Suite completa de Espresso (37 pruebas) en API 22 y API 37 sobre `v2.0.0`: 37 de 37 en cada una ([Estrategia · sección 13](Estrategia-de-Pruebas-Sprint-2)); sin ANR ni crash en el [perfilamiento](Perfilamiento) de D1 | Eduard | ✅ |
| Espresso de HU01–HU06 en verde | [Estrategia · sección 13](Estrategia-de-Pruebas-Sprint-2): 37 de 37 en API 22 y en API 37 sobre `v2.0.0` (las 7 clases, HU01 a HU06 y selección de rol) | Todos | ✅ |
| Defectos reportados como issues | Issues con etiqueta `bug` y milestone Sprint 2 | Todos | ✅ |

## 9. Evidencia de reuniones

### Reunión 5 – Semana 5

**Acta completa:** [Acta de la semana 5](Acta-semana-5)

**Fecha y medio:** lunes 2 de noviembre de 2026, desde las 18:00, por Zoom.

**Asistentes:** los cuatro integrantes.

**Objetivo:** revisar las actividades de la segunda iteración, repartir las historias HU03 a HU06 y definir las fechas de la autoevaluación y coevaluación, la retrospectiva, el desarrollo de la semana 6 y el seguimiento del sprint.

**Decisiones:** cada integrante trabaja una historia completa: HU03 (Sebastián), HU04 (Fredy), HU05 (Eduard) y HU06 (Felipe), y las cuatro se terminan en la primera semana del sprint. Autoevaluación y coevaluación a más tardar el 3 de noviembre, retrospectiva del Sprint 1 el jueves 5 de noviembre a las 17:30, control de avances e impedimentos el sábado 7 y planeación de la semana 7 (manejo de recursos) el lunes 9. Cada historia va en una rama feature y se integra a `develop` con pull request revisado por otra persona.

**Evidencias:** [Acta de la semana 5](Acta-semana-5) · [Tablero de GitHub Projects](https://github.com/orgs/MISO-Proyectos/projects/1)

### Reunión 6 – Semana 6

**Acta completa:** [Acta de la semana 6](Acta-semana-6)

**Fecha y medio:** lunes 9 de noviembre de 2026, desde las 18:00, por Zoom.

**Asistentes:** los cuatro integrantes.

**Objetivo:** revisar los pendientes de la semana anterior del Sprint 2 y aprobar cómo se reparten las actividades de manejo de recursos de esta segunda semana.

**Decisiones:** se aprobó la propuesta de siete issues (#61 a #67), repartidos por tipo de trabajo y no por historia. Felipe es el único dueño del refactor común y los hilos (#62). Cada autor hace las micro-optimizaciones de su historia (#63; Sebastián también las de HU01 y HU02). El perfilamiento se reparte por celular: D1 Eduard (#64), D2 Fredy (#65) y D3 Sebastián (#66). Eduard coordina la regresión, la wiki y el release (#67). La fecha límite de todo es el domingo 15 de noviembre. Se llevó a la clase del 11 de noviembre la duda sobre si el perfilamiento exige dispositivos físicos; el docente respondió que se puede hacer con dispositivos virtuales o emuladores.
