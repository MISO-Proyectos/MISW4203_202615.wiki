# Sprint 3 · Iteración 3: MVP completo, calidad y accesibilidad

**Fecha de inicio:** 16 de noviembre de 2026 · **Fecha de cierre:** 28 de noviembre de 2026 (11:59 p. m., hora Colombia)
**Historias de usuario del sprint:** HU07 y HU08 (planeadas en el Inception) y HU09, HU10 y HU11 (agregadas en esta planeación)
**Historias acumuladas al cierre:** 11 (HU01 a HU11). El MVP pedido son 8.
**Release a entregar:** `v3.0.0` sobre `main`, con el APK en `releases/` y en la sección Releases.

En esta página está la planeación del Sprint 3 y el índice de todo lo que se documenta en la iteración.

> **Páginas de la iteración**
>
> | Página | Qué contiene | Responsable |
> |---|---|---|
> | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | Estimación contra ejecución real, gráfica de velocidad (*burn down*), reflexión y coevaluación de la iteración 2 | Eduard (construye y lidera la retrospectiva, [Acta 7](Acta-semana-7)) |
> | [Diseño arquitectónico · Sprint 3](Diseno-Arquitectonico-Sprint-3) | Diagramas de paquetes, componentes y clases de HU01 a HU11 | Eduard (consolidación); cada responsable, su historia |
> | [Estrategia de pruebas · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | Estrategia, inventario, Espresso, regresión, defectos y resultados | Eduard (consolidación); cada responsable, su historia |
> | [Pruebas de reconocimiento](Pruebas-de-Reconocimiento) | Pruebas aleatorias (Monkey) y de exploración sistemática (Droidbot y recorrido propio) | Eduard (corridas #111 y #113, y resultados #115) |
> | [Accesibilidad](Accesibilidad) | Revisión de accesibilidad con Accessibility Scanner y TalkBack | Eduard (reporte en la wiki, #108) |
> | [Micro-optimizaciones y buenas prácticas · Sprint 3](Micro-optimizaciones-Sprint-3) | Micro-optimizaciones y buenas prácticas de memoria, ANR y accesibilidad | Responsable de cada historia nueva |
> | [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Análisis de desempeño de HU01 a HU11 en 3 dispositivos | Dueño de cada dispositivo |
> | [Acta semana 7](Acta-semana-7) y [Acta semana 8](Acta-semana-8) | Evidencia de las reuniones de equipo | Eduard |

---

## 1. Objetivo del sprint

Consolidar la app con las ocho historias del MVP (HU01 a HU08) y las tres que agregamos (HU09, HU10 y HU11), sobre la misma arquitectura MVVM + Repository + Service Adapter, y asegurar su calidad:

1. Probar las funcionalidades nuevas con pruebas E2E (Espresso).
2. Asegurar que no se inyectan daños colaterales en HU01 a HU06 (regresión).
3. Perfilar el desempeño de la app en diferentes dispositivos.
4. Hacer pruebas de reconocimiento: aleatorias y de exploración sistemática.
5. Revisar y mejorar la accesibilidad de todas las vistas.

## 2. Revisión de la planeación del Inception

| Aspecto | Planeado en el Inception | Ajuste en la planeación del Sprint 3 | Por qué |
|---|---|---|---|
| Historias | HU07 y HU08 | HU07, HU08, HU09, HU10 y HU11 | Se tomaron cinco historias en lugar de dos para aprovechar el bonus que abrió el equipo docente; con ellas la app queda con 11 historias y el MVP que pide el curso son 8 ([Acta 7](Acta-semana-7)) |
| Puntos | 13 (HU07: 8 y HU08: 5) | 22 (ver 2.1) | Se suman HU09, HU10 y HU11 (3 puntos cada una) y el equipo se comprometió con más puntos que los 13 del Inception porque la velocidad subió (curva de aprendizaje, ver 2.1) |
| Reparto | Cada tarea de una historia a una persona distinta | Una historia completa por persona, con su documentación y sus pruebas: Sebastián HU07 y HU08, Fredy HU09, Felipe HU10 y Eduard HU11 | Se acordó en la [reunión 7](Acta-semana-7): igual que en el Sprint 2, cada quien se encarga de su historia completa. Sebastián tiene dos historias, pero son las que venían del Inception |
| Pruebas | Las prueba alguien distinto a quien hizo la pantalla | Las corre quien implementa la historia; otra persona revisa e integra el PR | La implementación incluye la documentación y la ejecución de las pruebas, y nadie integra su propio PR ([Acta 7](Acta-semana-7)) |
| Trabajo nuevo | No estaba en el Inception | Accesibilidad, pruebas de reconocimiento y perfilamiento de las historias nuevas | Lo pide el enunciado de la iteración 3 |
| Horas | Ver «Carga por integrante» del [Inception](Inception) (9 a 11 h por persona) | Ver 4.3: horas de historias y transversales de cada integrante, con las horas disponibles que declara cada uno | Pasamos de dos a cinco historias y se agregaron la accesibilidad, el reconocimiento y el perfilamiento |

### 2.1 Ajuste de la estimación

Velocidad de los sprints anteriores (datos de las retrospectivas):

| Sprint | Puntos entregados | Horas reales de las tareas de las historias | Horas por punto |
|---|---|---|---|
| Sprint 1 | 8 | ≈46 | ≈5,8 |
| Sprint 2 | 12 | 61 | ≈5,1 |
| Sprint 3 | 22 | Sin dato (solo hay registro de HU11: 9 h) | Sin dato |

La **justificación del ajuste es la curva de aprendizaje**: la velocidad pasó de 8 puntos en el Sprint 1 a 12 en el Sprint 2 y las horas por punto bajaron de ≈5,8 a ≈5,1. Con esa velocidad el equipo se comprometió con más puntos que los 13 del Inception. Los puntos de cada historia salen del cuerpo de su issue (#83, #87 y #91); los issues #7 y #8 no traen puntos, así que HU07 y HU08 conservan los del Inception.

| Historia | Puntos en el Inception | Puntos ajustados | Justificación |
|---|---|---|---|
| HU07 – Crear un álbum | 8 | 8 | Sin cambio frente al Inception (el issue #7 no trae puntos) |
| HU08 – Asociar tracks a un álbum | 5 | 5 | Sin cambio frente al Inception (el issue #8 no trae puntos) |
| HU09 – Comentar un álbum | – | 3 (issue #83) | Historia nueva: formulario con un solo `POST`, que el equipo ya sabe hacer después de dos sprints (curva de aprendizaje) |
| HU10 – Agregar artistas favoritos | – | 3 (el issue #87 dice 2; se usan los 3 de esta wiki) | Historia nueva: formulario que además comprueba el duplicado antes de enviar; mismo tamaño que HU09 y HU11 |
| HU11 – Agregar álbum a coleccionista | – | 3 (issue #91) | Historia nueva: formulario con precio y estado que además comprueba el duplicado antes de enviar |
| **Total** | **13** | **22** | |

**Reflexión de la capacidad.** 22 puntos × ≈5,1 h por punto ≈ 112 h. Las tareas de las cinco historias suman 78 h estimadas (HU07: 26, HU08: 14, HU09: 13, HU10: 12 y HU11: 13), y a eso se suman las tareas transversales de 4.2. Las horas disponibles declaradas hasta hoy son las de @jframirezp (12 h) y @EduardVillamilUA (24 h); para @fredy-alberto-varonguzman y @sguerrero3 la tabla de 4.3 dice «Sin dato», así que la capacidad del equipo completo se compara con las horas estimadas al cierre. Las tareas de las historias suman 78 h (≈3,5 h por punto), por debajo de las ≈112 h que predice la velocidad del Sprint 2: o las tareas quedaron subestimadas o los puntos de HU09 a HU11 están altos. Al cierre (28 nov.) las cinco historias (#7, #8, #83, #87 y #91) están cerradas: 22 puntos. El contraste en horas no se puede hacer para el sprint, porque solo hay horas reales de HU11 (9 h frente a 13 estimadas). Sumando las transversales, el sprint queda en 181 h estimadas (ver 4.3).

## 3. Historias y responsables

| Id | Historia | Puntos | Responsable | Prueba (revisión cruzada) | Issue | Rama base |
|---|---|---|---|---|---|---|
| HU07 | Crear un álbum | 8 | @sguerrero3 | @jframirezp (aprobó e integró el PR #80) | #7 (tareas #30 a #34) | `feature/HU07` (PR #80 a `develop`) |
| HU08 | Asociar tracks a un álbum | 5 | @sguerrero3 | @EduardVillamilUA (aprobó e integró el PR #116) | #8 (tareas #35 a #37) | `feature/HU08` (PR #116 a `develop`) |
| HU09 | Comentar un álbum | 3 | @fredy-alberto-varonguzman (Acta 7). La primera versión entró en el PR #117 (@sguerrero3, con Fredy de coautor) y se rehízo como pantalla en el PR #121 (@EduardVillamilUA) | @EduardVillamilUA (aprobó e integró el #117) y @jframirezp (aprobó e integró el #121) | #83 (tareas #84, #85 y #86) | `feature/HU09` (PR #117) y `feature/HU09-comentar-album` (PR #121), los dos a `develop` |
| HU10 | Agregar artistas favoritos | 3 | @jframirezp | @EduardVillamilUA (aprobó e integró el #123, el #124 y el #146; @fredy-alberto-varonguzman también aprobó el #146) | #87 (tareas #88, #89 y #90) | `feature/HU10-T1-capa-datos-favoritos` (PR #123), `feature/HU10-T2-formulario-favoritos` (PR #124) y `feature/HU10-T3-pruebas` (PR #146), todos a `develop` |
| HU11 | Agregar álbum a coleccionista | 3 | @EduardVillamilUA | @jframirezp (aprobó e integró el PR #119 y el #120) | #91 (tareas #92, #93 y #94) | `feature/S3-base-formularios-coleccionista` (PR #119) y `feature/HU11-album-coleccionista` (PR #120), los dos a `develop` |

**Dependencias:** HU08, HU09 y HU11 se abren desde el detalle de un álbum (HU02); HU10 desde el detalle de un artista (HU04). Las cinco historias dependen de la selección de rol (HU07-T1). Lo que se registra en HU10 y HU11 se ve en el detalle de un coleccionista (HU06).

**Identificación del coleccionista.** El enunciado pide no tener inicio de sesión. Por eso, en los formularios de HU09, HU10 y HU11 el coleccionista que hace el registro se elige en un campo del mismo formulario (lista de `GET /collectors`). Ver el [prototipo](Inception#diseño-de-uxui).

### Criterios de aceptación

| Historia | Criterios de aceptación |
|---|---|
| HU07 | Desde el catálogo de álbumes, solo con el rol de coleccionista, aparece «Agregar álbum»; el formulario pide el nombre, la portada (un enlace que empiece por http:// o https://), la fecha de lanzamiento (se elige en el calendario y no puede ser futura), el género, el sello discográfico y la descripción, todos obligatorios; si falta un dato o la portada no es un enlace válido se muestra el error en cada campo y no se envía, y al corregir un campo se quita su error; se puede salir con «Cancelar», con la «X» o con atrás sin crear nada; al guardar se vuelve al catálogo con el aviso «Álbum «nombre» creado» y el álbum aparece en la lista; si falla la red se muestra un error y se conservan los datos (según las pruebas E2E de la historia) |
| HU08 | Desde el detalle de un álbum, solo con el rol de coleccionista, aparece «Agregar track»; el formulario muestra la tarjeta del álbum y pide el nombre y la duración en formato MM:SS (de más de cero segundos), los dos obligatorios; si falta un dato o la duración no tiene el formato se muestra un aviso de campos obligatorios y el error en cada campo y no se envía, y al corregir los campos desaparecen los errores y el aviso; se puede salir con «Cancelar», con la «X» o con atrás sin agregar nada; al guardar se vuelve al detalle con el aviso «Track «nombre» agregado» y el track aparece en la lista con su duración (por ejemplo 07:41); si falla la red se muestra un error y se conservan los datos (según las pruebas E2E de la historia) |
| HU09 | Desde el detalle de un álbum, solo con el rol de coleccionista, aparece «Comentar»; el formulario pide el coleccionista, la calificación de 1 a 5 estrellas y el comentario, todos obligatorios; si falta un dato se muestran los errores en cada campo y no se envía; al guardar se vuelve al detalle con el comentario nuevo y un mensaje de confirmación; si falla la red se muestra un error y se conservan los datos |
| HU10 | Desde el detalle de un artista, solo con el rol de coleccionista, aparece «Agregar a favoritos»; el formulario muestra el artista y pide el coleccionista (obligatorio); al guardar se confirma con un mensaje y el artista aparece en los favoritos del coleccionista (HU06); si el artista ya es favorito de ese coleccionista se avisa y no se repite; si falla la red se muestra un error |
| HU11 | Desde el detalle de un álbum, solo con el rol de coleccionista, aparece «Agregar a colección»; el formulario pide el coleccionista, el precio (número mayor que cero) y el estado (Activo o Inactivo), todos obligatorios; si falta un dato o el precio no es válido se muestran los errores y no se envía; al guardar se confirma con un mensaje y el álbum aparece en la colección del coleccionista (HU06); si falla la red se muestra un error y se conservan los datos; si el álbum ya está en la colección de ese coleccionista se avisa y no se repite |

## 4. Tareas del sprint

Todas son issues del tablero vinculados como *sub-issues* a su historia o iniciativa, con milestone **Sprint 3**, etiqueta y responsable.

### 4.1 Tareas por historia

En «Estado», *Hecha* quiere decir que el trabajo de la tarea ya está en `develop`, aunque el issue siga abierto. Las horas estimadas salen del cuerpo de cada issue (`**Estimación:**`) y el responsable, de quien tiene asignado el issue. Las horas reales son las que quedaron registradas (hoy, las de HU11); donde no hay registro dice «Sin registro».

| ID | Tarea | Responsable | Horas estimadas | Horas reales | Issue | Estado |
|---|---|---|---|---|---|---|
| HU07-T1 | Selección de rol (visitante o coleccionista) para habilitar las acciones del coleccionista | @sguerrero3 | 4 | Sin registro | #30 | Hecha (PR #80; la selección de rol ya venía de HU01-T2) |
| HU07-T2 | Capa de datos para la creación de un álbum | @sguerrero3 | 4 | Sin registro | #31 | Hecha (PR #80) |
| HU07-T3 | Pantalla del formulario de creación de álbum | @sguerrero3 | 8 | Sin registro | #32 | Hecha (PR #80) |
| HU07-T4 | Validación de campos, mensajes de éxito o error y actualización del catálogo | @sguerrero3 | 5 | Sin registro | #33 | Hecha (PR #80) |
| HU07-T5 | Pruebas de la HU07 | @sguerrero3 | 5 | Sin registro | #34 | Hecha (PR #80) |
| HU08-T1 | Capa de datos para asociar un track a un álbum | @sguerrero3 | 3 | Sin registro | #35 | Hecha (PR #116) |
| HU08-T2 | Formulario para agregar un track desde el detalle del álbum | @sguerrero3 | 7 | Sin registro | #36 | Hecha (PR #116) |
| HU08-T3 | Pruebas de la HU08 | @sguerrero3 | 4 | Sin registro | #37 | Hecha (PR #116) |
| HU09-T1 | Capa de datos para comentar un álbum | @fredy-alberto-varonguzman | 3 | Sin registro | #84 | Hecha (PR #117 y #121) |
| HU09-T2 | Formulario para comentar un álbum desde el detalle | @fredy-alberto-varonguzman | 6 | Sin registro | #85 | Hecha (PR #117 y #121) |
| HU09-T3 | Pruebas de la HU09 | @fredy-alberto-varonguzman | 4 | Sin registro | #86 | Hecha (PR #117 y #121) |
| HU10-T1 | Capa de datos para agregar un artista favorito | @jframirezp | 3 | Sin registro | #88 | Hecha (PR #123) |
| HU10-T2 | Formulario para agregar un artista a favoritos desde el detalle del artista | @jframirezp | 5 | Sin registro | #89 | Hecha (PR #124) |
| HU10-T3 | Pruebas de la HU10 | @jframirezp | 4 | Sin registro | #90 | Hecha (PR #146) |
| HU11-T1 | Capa de datos para agregar un álbum a un coleccionista | @EduardVillamilUA | 3 | 2 | #92 | Hecha (PR #119 y #120); issue cerrado |
| HU11-T2 | Formulario para agregar un álbum a la colección de un coleccionista | @EduardVillamilUA | 6 | 4 | #93 | Hecha (PR #120, con ajustes en #141, #142 y #149); issue cerrado |
| HU11-T3 | Pruebas de la HU11 | @EduardVillamilUA | 4 | 3 | #94 | Hecha (PR #120 y #141); issue cerrado |

En los cuerpos de los issues #31 a #33, #35 a #37, #86, #90 y #94 el «Responsable» escrito es el del Inception y no coincide con quien tiene el issue asignado; aquí se usa el asignado, que es el reparto del [Acta 7](Acta-semana-7).

### 4.2 Tareas transversales de la iteración

| ID | Tarea | Responsable | Horas estimadas | Issue | Estado |
|---|---|---|---|---|---|
| S3-T1 | Retrospectiva del Sprint 2: estimación vs. real, *burn down* y reflexión | Eduard | 3 (1 real) | – | Hecha |
| S3-T2 | Coevaluación de la iteración 2 (semana 7) | Todos | 1 c/u (4) | – | Hecha (16 nov., [Retrospectiva Sprint 2, sección 6](Retrospectiva-Sprint-2#6-estrella-de-mar-valoración-y-coevaluación)) |
| S3-T3 | Diseño arquitectónico del Sprint 3 en la wiki | Eduard (consolidación); el diseño de cada historia va en su tarea | 5 | – | Hecha ([Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3)) |
| S3-T4 | Estrategia de pruebas del Sprint 3 en la wiki | Eduard (consolidación); el inventario de cada historia va en su tarea | 5 | – | Hecha ([Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3)) |
| S3-T5 | Revisión y mejoras de accesibilidad (un sub-issue por historia) | Responsable de cada historia: Sebastián (#96 a #98, #102 y #103), Fredy (#99 y #104), Felipe (#101, #105 y #107) y Eduard (#100, #106 y #108, el reporte consolidado) | 31 | #95 (sub-issues #96 a #108) | Hecha (#95 cerrado) |
| S3-T6 | Pruebas de reconocimiento: aleatorias y de exploración sistemática | Eduard (#110, #113 y #115), Fredy (#111), Sebastián (#112) y Felipe (#114) | 17 | #109 (sub-issues #110 a #115) | Hecha en los cinco dispositivos de la estrategia (ver 4.4): #110 a #115 cerrados como completados |
| S3-T7 | Perfilamiento de HU01 a HU11 en D1, D2 y D3 | Dueño de cada dispositivo: D1 Eduard, D2 Fredy y D3 Sebastián | 18 (6 por dispositivo) | – | Hecha con el alcance de 4.4: D1 completo, D3 en HU07 a HU11 y PERF-00, D2 parcial ([Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)); #160 a #162 cerrados |
| S3-T8 | Micro-optimizaciones y buenas prácticas de las historias nuevas | Responsable de cada historia nueva | 8 (2 c/u) | – | Hecha (#158 y sus sub-issues #163 a #166 cerrados) |
| S3-T9 | Actas de las semanas 7 y 8 en la wiki | Eduard | 2 (1 por acta) | – | Hecha (#173 cerrado) |
| S3-T10 | Regresión, Espresso de HU01 a HU11 en verde, README, APK y release `v3.0.0` sobre `main` | Eduard | 6 | – | Hecha ([Release v3.0.0](https://github.com/MISO-Proyectos/MISW4203_202615/releases/tag/v3.0.0)) |
| S3-T11 | Coevaluación de la iteración 3 (semana 8) | Todos | 1 c/u (4) | – | Cada integrante, en el formulario de Uniandes |
| | **Total transversales** | | **103** | | |

**Cómo estimamos las tareas transversales.** Partimos de las horas reales del Sprint 2 ([Retrospectiva Sprint 2](Retrospectiva-Sprint-2), sección 2.2) y del tamaño del Sprint 3, que tiene 11 historias en lugar de 6. La retrospectiva (S3-T1) se estimó en 3 h por preparar el tablero, la gráfica y el análisis. Las coevaluaciones (S3-T2 y S3-T11) siguen en 1 h por persona, como en el Sprint 2. En el diseño y en la estrategia (S3-T3 y S3-T4) solo va la consolidación, 5 h cada una, porque según el [Acta 7](Acta-semana-7) la documentación de cada historia está dentro de las horas de la historia (paquetes, componentes, secuencia y coherencia). La accesibilidad (S3-T5) suma 31 h: 2 h por vista de consulta (HU01 a HU06) y 3 h por formulario (HU07 a HU11), con sus correcciones; 2 h para el rol y la navegación (#107) y 4 h para el reporte (#108); las 3 h que ya estaban estimadas para HU06 y HU10 se respetan. El reconocimiento (S3-T6) suma 17 h: Monkey, 2 h por dispositivo con el análisis y los issues (#110 a #112); ripper, 4 h por versión con la preparación de la herramienta (#113 y #114); y 3 h de consolidación (#115). El perfilamiento (S3-T7) son 6 h por dispositivo: en el Sprint 2 fueron 5 h reales por dispositivo para 6 historias y ahora son 11, con las herramientas ya aprendidas. En las micro-optimizaciones (S3-T8) son 2 h por historia nueva, porque esas historias ya siguen las prácticas y queda el Lint antes y después y la documentación. Las actas (S3-T9) son 1 h por semana. La regresión y el release (S3-T10) son 6 h: en el Sprint 2 fueron 4 h reales y ahora son 106 pruebas E2E en API 22 y en API 37, con el backend limpio.

### 4.3 Carga del sprint por integrante

| Integrante | Historia(s) | Horas de historias | Horas transversales | Total estimado | Horas disponibles declaradas | Detalle de las transversales |
|---|---|---|---|---|---|---|
| @EduardVillamilUA | HU11 | 13 (3 + 6 + 4; 9 reales) | 49 | 62 | 24 | S3-T1 3, S3-T2 1, S3-T3 5, S3-T4 5, accesibilidad 9 (#100 2, #106 3, #108 4), reconocimiento 9 (#110 2, #113 4, #115 3), perfilamiento D1 6, micro-optimizaciones 2, actas 2, S3-T10 6, S3-T11 1 |
| @sguerrero3 | HU07 y HU08 | 40 (HU07: 26 y HU08: 14) | 24 | 64 | Sin dato | S3-T2 1, accesibilidad 12 (#96 a #98, 2 c/u; #102 y #103, 3 c/u), #112 2, perfilamiento D3 6, micro-optimizaciones 2, S3-T11 1 |
| @fredy-alberto-varonguzman | HU09 | 13 (3 + 6 + 4) | 17 | 30 | Sin dato | S3-T2 1, accesibilidad 5 (#99 2 y #104 3), #111 2, perfilamiento D2 6, micro-optimizaciones 2, S3-T11 1 |
| @jframirezp | HU10 | 12 (3 + 5 + 4) | 13 | 25 | 12 | S3-T2 1, accesibilidad 5 (#101 y #105: 3 h entre los dos; #107: 2), #114 4, micro-optimizaciones 2, S3-T11 1 |
| **Total** | | **78** | **103** | **181** | | |

**Reflexión de la carga.** Con las tareas transversales, el sprint suma 181 h estimadas: 78 de historias y 103 de calidad, documentación y release. En el Sprint 2 fueron 106 h reales con 12 puntos. La segunda semana concentra la carga de calidad: perfilamiento, reconocimiento, regresión y release. Las horas disponibles que se declararon quedan por debajo de la carga asignada, y ese es el principal riesgo de la semana 8. Es el punto del ajuste R5 de la [Retrospectiva Sprint 2](Retrospectiva-Sprint-2#73-ajustes-que-salen-del-análisis-de-las-secciones-1-a-4); los cambios de responsables de la semana 8 están en 4.4.

### 4.4 Ajustes del plan en la semana 8

Lo planeado en 4.1 a 4.3 se queda como estaba. Esta sección registra lo que cambió después, con la razón. Los responsables están en los issues #158 a #173 y en el [checklist de la entrega](#8-checklist-de-la-entrega).

| Tarea | Antes | Ahora | Razón |
|---|---|---|---|
| S3-T6 · Alcance del reconocimiento | Monkey en D1, D2 y D3 (#110 a #112) y ripper en dos versiones de Android (#113 y #114); consolidación en #115. 17 h | Un solo dispositivo: un emulador con Android 17 (API 37). Monkey con las semillas 42, 43 y 44 (#111), exploración con Droidbot y un recorrido propio (#113) y consolidación en #115. #110, #112 y #114 se cerraron como no planificados. 9 h (Monkey 2, ripper 4 y consolidación 3) | Acuerdo del equipo ([Acta semana 8](Acta-semana-8), «Acuerdos de trabajo del Sprint 3»). La verificación en Android 5.1 (API 22) queda dentro de la regresión |
| S3-T6 · Corridas (#111 y #113) | Fredy (Monkey, #111) y Eduard (ripper, #113) | Eduard | Las dos usan el mismo dispositivo y la misma configuración. La consolidación (#115) sigue con Eduard |
| S3-T7 · Alcance del perfilamiento | HU01 a HU11 en D1, D2 y D3 (6 h por dispositivo) | HU07 a HU11 más PERF-00 y PERF-12 a PERF-14 en D1, D2 y D3 (#160 a #162). Las horas por dispositivo no se recalcularon | HU01 a HU06 ya están perfiladas en los tres dispositivos en el Sprint 2 (página [Perfilamiento](Perfilamiento)), que es la línea base |
| S3-T8 · Micro-optimizaciones | Responsable de cada historia nueva | Sin cambio de responsables: HU07 y HU08 Sebastián (#163), HU09 Fredy (#164), HU10 Felipe (#165), HU11 y consolidación de la página Eduard (#166) | Se crearon los sub-issues en el padre #158 |
| S3-T10 · Regresión | Dentro de S3-T10, con Eduard | Regresión completa en API 37 (#167) y en API 22 (#168), con la misma persona: Felipe | Se separa de README, APK y release para repartir la carga |
| S3-T10 · Revisiones finales | Dentro de S3-T10, con Eduard (README, APK y release). La revisión de la wiki no era una tarea aparte | Revisión del README siguiendo los pasos: Fredy (#169). Revisión de la wiki completa (#170) y prueba del APK final `v3.0.0` (#171): Sebastián. README, APK y release: Eduard (#172) | Se reparten las revisiones. La prueba del APK final se hace cuando `v3.0.0` esté publicado |
| S3-T9 · Actas | Eduard | Sin cambio (#173) | Se crea el issue en el padre #159 |

**Recálculo de S3-T6 con las horas de #110 a #115.** El plan original suma 17 h (2 + 2 + 2 + 4 + 4 + 3). Con un solo dispositivo suma 9 h (#111 2, #113 4 y #115 3). Por persona: Eduard pasa de 9 h a 3 h, Fredy de 2 h a 6 h, Sebastián de 2 h a 0 h y Felipe de 4 h a 0 h. Con solo ese cambio, el total de las transversales pasaría de 103 h a 95 h. Las tablas 4.2 y 4.3 se dejan como se planearon.

Al cierre, la medición de D2 se repitió el 28/11 (ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)).

El 28/11 el reconocimiento se completó en los cinco dispositivos de la estrategia (D1, D2, D3, emulador reciente y API 22); ver [Pruebas de reconocimiento](Pruebas-de-Reconocimiento).

## 5. Cronograma

| Semana del sprint | Fecha interna | Qué debe estar en `develop` o en la wiki |
|---|---|---|
| Primera (16–22 nov.) | Lunes 16 nov., 18:00 | Reunión de planeación del Sprint 3 ([Acta semana 7](Acta-semana-7)) |
| Primera (16–22 nov.) | A más tardar el martes 17 nov. | Coevaluación de la iteración 2 |
| Primera (16–22 nov.) | Miércoles 18 nov. | Retrospectiva del Sprint 2 |
| Primera (16–22 nov.) | Viernes 20 nov. | Implementación de HU07 a HU11 terminada en `develop`, con su documentación y sus pruebas |
| Primera (16–22 nov.) | Sábado 21 y domingo 22 nov. | Revisión de los detalles de accesibilidad |
| Primera (16–22 nov.) | Domingo 22 nov., 11:59 p. m. | **Primera entrega:** gráfica de velocidad y reflexión del Sprint 2, estrategia de pruebas y diseño arquitectónico del Sprint 3, GitFlow con PR *squash and merge*, código de las iteraciones 1 y 2 más el avance de la semana 7, acta de la semana 7 |
| Segunda (23–29 nov.) | Lunes 23 nov., 18:00 | Reunión de la semana 8 ([Acta semana 8](Acta-semana-8)): se planean y se reparten las pruebas de reconocimiento |
| Segunda (23–29 nov.) | Se fija en la reunión del lunes 23 de noviembre | Reconocimiento (Monkey y ripper), regresión con el backend limpio, perfilamiento y release `v3.0.0` |
| Segunda (23–29 nov.) | Sábado 28 nov., 11:59 p. m. | **Entrega final:** 11 historias en `main`, accesibilidad, reconocimiento, perfilamiento, wiki completa, defectos como issues, release `v3.0.0` con el APK, acta de la semana 8 y coevaluación de la iteración 3 |

## 6. Dispositivos

| # | Dueño | Marca y modelo | Versión de Android (API) | RAM | Gama | Uso en el sprint |
|---|---|---|---|---|---|---|
| D1 | Eduard | HUAWEI JLN-LX3 (físico) | Android 12 (API 31) | 5.5 GB | Media-baja | Perfilamiento, compatibilidad y reconocimiento |
| D2 | Eduard (medición del 28/11) | Pixel 8 (emulador) | Android 17 (API 37) | 4 GB | Alta | Perfilamiento, compatibilidad y reconocimiento |
| D3 | Sebastián | Small Phone Low-End (emulador) | Android 17 (API 37) | 4 GB | Baja (perfil emulado) | Perfilamiento, compatibilidad y reconocimiento |
| Emulador API 22 | Felipe y Eduard (cada uno con su emulador) | `Lollipop-22`, perfil Pixel 2 | Android 5.1 (API 22) | 4 GB (Felipe) y 2 GB (Eduard) | – | Versión mínima y regresión (#168 y regresión final) y reconocimiento |
| Emulador reciente | Eduard | «Reciente-GPS» (Pixel 10) | Android 17 (API 37) | 3 GB | – | Día a día, TalkBack, regresión y reconocimiento |

## 7. Reglas de integración (GitFlow)

- `main` solo recibe releases; `develop` es la rama de integración.
- Una rama `feature/HUxx-Tn-descripcion` por tarea, creada desde `develop`.
- Toda integración a `develop` es por **pull request con *squash and merge***, revisado y aprobado por **otra** persona (nadie integra su propio PR).
- Para el release: `release/v3.0.0` desde `develop` → PR a `main` → etiqueta `v3.0.0` → volver a integrar en `develop`.
- **Los PR de tarea van siempre contra `develop`; `main` solo recibe `release/*`.** El #137 entró a `main` por error y se corrigió con el revert #145 y el #146.
- **Qué protege hoy a las ramas** (revisado con `gh api` el 20 de noviembre de 2026): hay un *ruleset* activo, `proteger-develop`, que cubre `develop` y `main`. No deja borrar las ramas ni reescribirlas con *force push*, y exige un pull request con una aprobación. No hay «branch protection» clásica en `main` (la API responde 404, «Branch not protected»). El *ruleset* no exige que el PR a `main` venga de una rama `release/*`; por eso el #137 pudo entrar con una aprobación. La regla de arriba depende de que quien aprueba revise la rama base.
- **Configuración del repositorio** (misma fecha): solo *squash and merge* está habilitado; *merge commit* y *rebase* están deshabilitados.

## 8. Checklist de la entrega

### Primera entrega (corte: domingo 22 de noviembre)

| Lo que se espera al final de la semana 7 | Evidencia | Listo |
|---|---|---|
| El equipo Uniandes puede acceder al repositorio | [Repositorio público](https://github.com/MISO-Proyectos/MISW4203_202615) (visibilidad pública) | ✅ |
| La wiki tiene la gráfica de velocidad del Sprint 2 y la reflexión | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | ✅ |
| La wiki tiene el diseño arquitectónico de la iteración | [Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3) | ✅ |
| La wiki tiene la estrategia de pruebas de la iteración | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) (la sección 13, resultados, se llena en la semana 8) | ✅ |
| El repositorio muestra GitFlow; integración a `develop` con PR y *squash and merge* | Solo *squash and merge* está habilitado en el repositorio. El PR #80 (HU07, 17 de noviembre) entró con *merge commit*, antes de dejar habilitado solo *squash*; desde el #117 todo entra con *squash* (`git log --merges origin/develop` no muestra otro *merge commit* desde el 16 de noviembre). PR integrados a `develop` con *squash* después del #80: [#117](https://github.com/MISO-Proyectos/MISW4203_202615/pull/117), [#118](https://github.com/MISO-Proyectos/MISW4203_202615/pull/118), [#119](https://github.com/MISO-Proyectos/MISW4203_202615/pull/119), [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120), [#121](https://github.com/MISO-Proyectos/MISW4203_202615/pull/121), [#123](https://github.com/MISO-Proyectos/MISW4203_202615/pull/123), [#124](https://github.com/MISO-Proyectos/MISW4203_202615/pull/124), [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135), [#139](https://github.com/MISO-Proyectos/MISW4203_202615/pull/139), [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141), [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142), [#144](https://github.com/MISO-Proyectos/MISW4203_202615/pull/144), [#146](https://github.com/MISO-Proyectos/MISW4203_202615/pull/146), [#147](https://github.com/MISO-Proyectos/MISW4203_202615/pull/147), [#148](https://github.com/MISO-Proyectos/MISW4203_202615/pull/148), [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149) y [#150](https://github.com/MISO-Proyectos/MISW4203_202615/pull/150) | ✅ |
| El repositorio tiene el código de las iteraciones 1 y 2 más el avance de la semana 7 | Último commit de `develop`: [`7639641`](https://github.com/MISO-Proyectos/MISW4203_202615/commit/763964101436d1165d22cd71a0eb2898a78bc816). El código de la iteración 2 está en `main` con el release `v2.0.0` (PR #77) | ✅ |
| Release de avance `v2.1.0` en `main` | [Release v2.1.0](https://github.com/MISO-Proyectos/MISW4203_202615/releases/tag/v2.1.0), con los PR [#155](https://github.com/MISO-Proyectos/MISW4203_202615/pull/155) (a `main`) y [#156](https://github.com/MISO-Proyectos/MISW4203_202615/pull/156) (de vuelta a `develop`) | ✅ |
| Acta de la semana 7 | [Acta semana 7](Acta-semana-7) | ✅ |

### Entrega final (sábado 28 de noviembre)

| Hito | Evidencia | Listo |
|---|---|---|
| Release `v3.0.0` en `main` | [Release v3.0.0](https://github.com/MISO-Proyectos/MISW4203_202615/releases/tag/v3.0.0), con los PR [#188](https://github.com/MISO-Proyectos/MISW4203_202615/pull/188) (a `main`) y [#189](https://github.com/MISO-Proyectos/MISW4203_202615/pull/189) (de vuelta a `develop`) | ✅ |

**Prácticas ágiles**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Se puede acceder al repositorio | 1 | [Repositorio público](https://github.com/MISO-Proyectos/MISW4203_202615) | Eduard (S3-T10) | ✅ |
| El APK está disponible en el repositorio | 1 | [`releases/vinilos-v3.0.0.apk`](https://github.com/MISO-Proyectos/MISW4203_202615/blob/main/releases/vinilos-v3.0.0.apk) | Eduard (S3-T10) | ✅ |
| La versión a entregar aparece etiquetada como release | 1 | [Release v3.0.0](https://github.com/MISO-Proyectos/MISW4203_202615/releases/tag/v3.0.0), etiqueta `v3.0.0` sobre [`8757427`](https://github.com/MISO-Proyectos/MISW4203_202615/commit/875742784bb87727f6165d59225114c6346b8244) | Eduard (S3-T10) | ✅ |
| Todos los estudiantes contribuyen a GitFlow y el código del release está en `main` | 1 | [Pull requests integrados](https://github.com/MISO-Proyectos/MISW4203_202615/pulls?q=is%3Apr+is%3Amerged) y la rama `main` | Todos; el release, Eduard (S3-T10) | ✅ |
| Evidencia de las reuniones de las semanas 7 y 8 | 2 | [Acta semana 7](Acta-semana-7), [Acta semana 8](Acta-semana-8) | Eduard (S3-T9) | ✅ |
| La retrospectiva del Sprint 2 cumple los criterios | 2 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | Eduard | ✅ |

**Documentación**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Diseño arquitectónico del sistema | 1 | [Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3) | Eduard (consolidación); cada responsable, su historia (S3-T3) | ✅ |
| Estrategia de pruebas | 1 | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | Eduard (consolidación); cada responsable, su historia (S3-T4) | ✅ |
| Reflexión de la estimación de la iteración 2 | 1 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2#4-cómo-nos-fue) | Eduard | ✅ |
| Gráfica de velocidad de la iteración 2 | 1 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2#3-gráfica-de-velocidad-burn-down) | Eduard | ✅ |
| Detalle de las micro-optimizaciones realizadas | 2 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3) | Sebastián (HU07 y HU08), Fredy (HU09), Felipe (HU10), Eduard (HU11 y consolidación) (S3-T8) | ✅ |
| Buenas prácticas para memoria, ANR y accesibilidad | 2 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3), [Accesibilidad](Accesibilidad) | Sebastián (HU07 y HU08), Fredy (HU09), Felipe (HU10), Eduard (HU11 y consolidación) (S3-T8) | ✅ |
| Reporte del perfilamiento de la app | 2 | [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Eduard (D1 y D2) y Sebastián (D3); consolidación, Eduard (S3-T7) | ✅ |
| Reporte del análisis de accesibilidad de la app | 2 | [Accesibilidad](Accesibilidad) | Eduard (reporte, #108; S3-T5) | ✅ |

**Diseño y construcción**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Diagramas de clases, paquetes y componentes para todas las historias | 3 | [Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3) | Eduard (consolidación); cada responsable, su historia (S3-T3) | ✅ |
| El código es coherente con el diseño | 5 | [Diseño · Sprint 3, sección 11](Diseno-Arquitectonico-Sprint-3#11-coherencia-entre-el-diseño-y-el-código) | Eduard (consolidación); cada responsable, su historia (S3-T3) | ✅ |
| MVVM, Repository y Service Adapter | 5 | Paquetes `ui`, `data.repository`, `data.adapter`; comprobado con `grep` en [Diseño · Sprint 3, sección 11](Diseno-Arquitectonico-Sprint-3#11-coherencia-entre-el-diseño-y-el-código) | Eduard (consolidación); cada responsable, su historia (S3-T3) | ✅ |
| Uso de micro-optimizaciones | 5 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3) | Sebastián (HU07 y HU08), Fredy (HU09), Felipe (HU10), Eduard (HU11 y consolidación) (S3-T8) | ✅ |
| Buenas prácticas de consumo de memoria | 6 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3) y [Diseño · Sprint 3, sección 9.2](Diseno-Arquitectonico-Sprint-3#92-memoria) | Sebastián (HU07 y HU08), Fredy (HU09), Felipe (HU10), Eduard (HU11 y consolidación) (S3-T8) | ✅ |
| Buenas prácticas para evitar ANR | 6 | [Diseño · Sprint 3, sección 9.1](Diseno-Arquitectonico-Sprint-3#91-hilos-y-corrutinas-evitar-anr) | Sebastián (HU07 y HU08), Fredy (HU09), Felipe (HU10), Eduard (HU11 y consolidación) (S3-T8) | ✅ |
| Buenas prácticas de accesibilidad | 8 | [Diseño · Sprint 3, sección 9.3](Diseno-Arquitectonico-Sprint-3#93-accesibilidad) y [Accesibilidad](Accesibilidad) | Responsable de cada historia; reporte, Eduard (S3-T5) | ✅ |
| Consume la API REST en las historias | 5 | [Diseño · Sprint 3, rutas de la API](Diseno-Arquitectonico-Sprint-3#rutas-de-la-api-por-historia) | Eduard (consolidación); cada responsable, su historia (S3-T3) | ✅ |
| README suficiente para construir la app localmente | 5 | [`README.md`](https://github.com/MISO-Proyectos/MISW4203_202615#readme); pasos seguidos en un clon limpio ([#169](https://github.com/MISO-Proyectos/MISW4203_202615/issues/169)) | Eduard (S3-T10); revisión de los pasos, Fredy (#169) | ✅ |

**Calidad**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| La estrategia de pruebas es clara | 2 | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | Eduard (consolidación); cada responsable, su historia (S3-T4) | ✅ |
| La estrategia tiene los componentes esperados | 2 | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | Eduard (consolidación); cada responsable, su historia (S3-T4) | ✅ |
| E2E para todas las historias | 2 | [Estrategia · Sprint 3, sección 10](Estrategia-de-Pruebas-Sprint-3#10-inventario-de-pruebas) | Eduard (consolidación); cada responsable, su historia (S3-T4) | ✅ |
| Análisis de desempeño de todas las historias | 2 | [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Eduard (D1 y D2) y Sebastián (D3); consolidación, Eduard (S3-T7) | ✅ |
| Pruebas de reconocimiento (aleatorias y de exploración sistemática) | 2 | [Pruebas de reconocimiento](Pruebas-de-Reconocimiento) | Eduard (Monkey #111, exploración #113 y resultados #115) (S3-T6) | ✅ |
| Revisión de accesibilidad | 3 | [Accesibilidad](Accesibilidad) | Responsable de cada historia; reporte, Eduard (S3-T5) | ✅ |
| La app implementa las historias del MVP | 8 | [Diseño · Sprint 3, sección 7](Diseno-Arquitectonico-Sprint-3#7-qué-clases-hacen-cada-historia) (clases y pantalla de cada historia) | Responsable de cada historia (tareas de 4.1) | ✅ |
| Sin errores en Android desde la versión L (API 21) | 3 | [Estrategia · Sprint 3, sección 13.6](Estrategia-de-Pruebas-Sprint-3#136-regresión-final-sobre-d0a9436) (regresión final en API 22, 124 de 124; limitaciones en la 13.5) | Felipe (regresión en API 22, #168); consolidación, Eduard (S3-T10) | ✅ |
| Espresso de las iteraciones 1 a 3 implementado y en verde | 3 | [Estrategia · Sprint 3, sección 13.6](Estrategia-de-Pruebas-Sprint-3#136-regresión-final-sobre-d0a9436) | Felipe (regresión en API 37, #167 y API 22, #168); consolidación, Eduard (S3-T10) | ✅ |
| Resultados con Accessibility Scanner en el repositorio | 2 | [Accesibilidad](Accesibilidad) | Responsable de cada historia; reporte, Eduard (S3-T5) | ✅ |
| Resultados E2E, reconocimiento y perfilamiento; errores como issues | 3 | [Estrategia · Sprint 3, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados), [Pruebas de reconocimiento](Pruebas-de-Reconocimiento), [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) y los [issues `bug`](https://github.com/MISO-Proyectos/MISW4203_202615/issues?q=is%3Aissue+label%3Abug) | Eduard (S3-T10, consolidación #115 y perfilamiento); regresión, Felipe (#167 y #168) | ✅ |

## 9. Evidencia de reuniones

### Reunión 7 – Semana 7

**Acta completa:** [Acta de la semana 7](Acta-semana-7)

**Fecha y medio:** lunes 16 de noviembre de 2026, desde las 18:00, por Zoom.

**Asistentes:** los cuatro integrantes.

**Objetivo:** revisar el entregable de la iteración 3, repartir las historias de usuario, definir las fechas de implementación, accesibilidad, coevaluación y retrospectiva, y preparar la última semana del curso.

**Decisiones:** se desarrollan cinco historias (HU07 a HU11) en lugar de las dos del Inception, para aprovechar el bonus del equipo docente. Reparto: Sebastián HU07 y HU08, Fredy HU09, Felipe HU10 y Eduard HU11, cada una con su documentación en la wiki y sus pruebas. La implementación termina el viernes 20 de noviembre, la accesibilidad se revisa el sábado 21 y el domingo 22, la coevaluación es a más tardar el 17 de noviembre y la retrospectiva el 18 de noviembre, que lidera Eduard. Las pruebas de reconocimiento se planean en la reunión del lunes 23 de noviembre a las 18:00.

### Reunión 8 – Semana 8

**Acta completa:** [Acta de la semana 8](Acta-semana-8)

**Fecha y medio:** lunes 23 de noviembre de 2026, desde las 18:00, por Zoom.

**Asistentes:** los cuatro integrantes.

**Objetivo:** coordinar las actividades pendientes de la iteración 3, principalmente las relacionadas con las pruebas de reconocimiento, y revisar el cierre de las actividades de la semana 7.

**Decisiones:** se confirmó el cierre de las actividades de la semana 7 y se repartieron las pendientes de la iteración 3. Cada integrante cierra las suyas antes del sábado, con el viernes 27 de noviembre como objetivo; la entrega está programada para el sábado 28 de noviembre a las 23:59. Todos hacen una revisión integral del entregable, la coevaluación se diligencia a más tardar el viernes 27 y Eduard carga la información del acta.
