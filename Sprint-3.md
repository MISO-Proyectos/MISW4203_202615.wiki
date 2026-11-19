# Sprint 3 · Iteración 3: MVP completo, calidad y accesibilidad

**Fecha de inicio:** 16 de noviembre de 2026 · **Fecha de cierre:** 29 de noviembre de 2026 (11:59 p. m., hora Colombia)
**Historias de usuario del sprint:** HU07 y HU08 (planeadas en el Inception) y HU09, HU10 y HU11 (agregadas en esta planeación)
**Historias acumuladas al cierre:** 11 (HU01 a HU11). El MVP pedido son 8.
**Release a entregar:** `v3.0.0` sobre `main`, con el APK en `releases/` y en la sección Releases.

En esta página está la planeación del Sprint 3 y el índice de todo lo que se documenta en la iteración.

> **Páginas de la iteración**
>
> | Página | Qué contiene | Responsable |
> |---|---|---|
> | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | Estimación contra ejecución real, gráfica de velocidad (*burn down*), reflexión y coevaluación de la iteración 2 | ✏️ |
> | [Diseño arquitectónico · Sprint 3](Diseno-Arquitectonico-Sprint-3) | Diagramas de paquetes, componentes y clases de HU01 a HU11 | ✏️ |
> | [Estrategia de pruebas · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | Estrategia, inventario, Espresso, regresión, defectos y resultados | ✏️ |
> | [Pruebas de reconocimiento](Pruebas-de-Reconocimiento) | Pruebas aleatorias (Monkey) y de exploración sistemática (ripper) | ✏️ |
> | [Accesibilidad](Accesibilidad) | Revisión de accesibilidad con Accessibility Scanner y TalkBack | ✏️ |
> | [Micro-optimizaciones y buenas prácticas · Sprint 3](Micro-optimizaciones-Sprint-3) | Micro-optimizaciones y buenas prácticas de memoria, ANR y accesibilidad | ✏️ |
> | [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Análisis de desempeño de HU01 a HU11 en 3 dispositivos | ✏️ |
> | [Acta semana 7](Acta-semana-7) y [Acta semana 8](Acta-semana-8) | Evidencia de las reuniones de equipo | ✏️ |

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
| Historias | HU07 y HU08 | HU07, HU08, HU09, HU10 y HU11 | ✏️ |
| Puntos | 13 (HU07: 8 y HU08: 5) | ✏️ (ver 2.1) | ✏️ |
| Reparto | Cada tarea de una historia a una persona distinta | ✏️ | ✏️ |
| Pruebas | Las prueba alguien distinto a quien hizo la pantalla | ✏️ | ✏️ |
| Trabajo nuevo | No estaba en el Inception | Accesibilidad, pruebas de reconocimiento y perfilamiento de las historias nuevas | Lo pide el enunciado de la iteración 3 |
| Horas | Ver «Carga por integrante» del [Inception](Inception) (9 a 11 h por persona) | ✏️ (ver 4.3) | ✏️ |

### 2.1 Ajuste de la estimación

Velocidad de los sprints anteriores (datos de las retrospectivas):

| Sprint | Puntos entregados | Horas reales de las tareas de las historias | Horas por punto |
|---|---|---|---|
| Sprint 1 | 8 | ≈46 | ≈5,8 |
| Sprint 2 | 12 | 61 | ≈5,1 |
| Sprint 3 | ✏️ | ✏️ | ✏️ |

| Historia | Puntos en el Inception | Puntos ajustados | Justificación |
|---|---|---|---|
| HU07 – Crear un álbum | 8 | ✏️ | ✏️ |
| HU08 – Asociar tracks a un álbum | 5 | ✏️ | ✏️ |
| HU09 – Comentar un álbum | – | ✏️ | ✏️ |
| HU10 – Agregar artistas favoritos | – | 3 | ✏️ |
| HU11 – Agregar álbum a coleccionista | – | ✏️ | ✏️ |
| **Total** | **13** | ✏️ | |

✏️ Reflexión de la capacidad: horas disponibles del equipo frente a las horas estimadas.

## 3. Historias y responsables

| Id | Historia | Puntos | Responsable | Prueba (revisión cruzada) | Issue | Rama base |
|---|---|---|---|---|---|---|
| HU07 | Crear un álbum | ✏️ | ✏️ | ✏️ | #7 (tareas #30 a #34) | `feature/HU07` |
| HU08 | Asociar tracks a un álbum | ✏️ | ✏️ | ✏️ | #8 (tareas #35 a #37) | `feature/HU08` |
| HU09 | Comentar un álbum | ✏️ | ✏️ | ✏️ | #83 (tareas #84, #85 y #86) | ✏️ |
| HU10 | Agregar artistas favoritos | 3 | @jframirezp | @EduardVillamilUA | #87 (tareas #88, #89 y #90) | `feature/HU10` |
| HU11 | Agregar álbum a coleccionista | ✏️ | ✏️ | ✏️ | #91 (tareas #92, #93 y #94) | ✏️ |

**Dependencias:** HU08, HU09 y HU11 se abren desde el detalle de un álbum (HU02); HU10 desde el detalle de un artista (HU04). Las cinco historias dependen de la selección de rol (HU07-T1). Lo que se registra en HU10 y HU11 se ve en el detalle de un coleccionista (HU06).

**Identificación del coleccionista.** El enunciado pide no tener inicio de sesión. Por eso, en los formularios de HU09, HU10 y HU11 el coleccionista que hace el registro se elige en un campo del mismo formulario (lista de `GET /collectors`). Ver el [prototipo](Inception#diseño-de-uxui).

### Criterios de aceptación

| Historia | Criterios de aceptación |
|---|---|
| HU07 | ✏️ |
| HU08 | ✏️ |
| HU09 | Desde el detalle de un álbum, solo con el rol de coleccionista, aparece «Comentar»; el formulario pide el coleccionista, la calificación de 1 a 5 estrellas y el comentario, todos obligatorios; si falta un dato se muestran los errores en cada campo y no se envía; al guardar se vuelve al detalle con el comentario nuevo y un mensaje de confirmación; si falla la red se muestra un error y se conservan los datos |
| HU10 | Desde el detalle de un artista, solo con el rol de coleccionista, aparece «Agregar a favoritos»; el formulario muestra el artista y pide el coleccionista (obligatorio); al guardar se confirma con un mensaje y el artista aparece en los favoritos del coleccionista (HU06); si el artista ya es favorito de ese coleccionista se avisa y no se repite; si falla la red se muestra un error |
| HU11 | Desde el detalle de un álbum, solo con el rol de coleccionista, aparece «Agregar a colección»; el formulario pide el coleccionista, el precio (número mayor que cero) y el estado (Activo o Inactivo), todos obligatorios; si falta un dato o el precio no es válido se muestran los errores y no se envía; al guardar se confirma con un mensaje y el álbum aparece en la colección del coleccionista (HU06); si falla la red se muestra un error y se conservan los datos; si el álbum ya está en la colección de ese coleccionista se avisa y no se repite |

## 4. Tareas del sprint

Todas son issues del tablero vinculados como *sub-issues* a su historia o iniciativa, con milestone **Sprint 3**, etiqueta y responsable.

### 4.1 Tareas por historia

| ID | Tarea | Responsable | Horas estimadas | Horas reales | Issue | Estado |
|---|---|---|---|---|---|---|
| HU07-T1 | Selección de rol (visitante o coleccionista) para habilitar las acciones del coleccionista | ✏️ | 4 | | #30 | |
| HU07-T2 | Capa de datos para la creación de un álbum | ✏️ | 4 | | #31 | |
| HU07-T3 | Pantalla del formulario de creación de álbum | ✏️ | 8 | | #32 | |
| HU07-T4 | Validación de campos, mensajes de éxito o error y actualización del catálogo | ✏️ | 5 | | #33 | |
| HU07-T5 | Pruebas de la HU07 | ✏️ | 5 | | #34 | |
| HU08-T1 | Capa de datos para asociar un track a un álbum | ✏️ | 3 | | #35 | |
| HU08-T2 | Formulario para agregar un track desde el detalle del álbum | ✏️ | 7 | | #36 | |
| HU08-T3 | Pruebas de la HU08 | ✏️ | 4 | | #37 | |
| HU09-T1 | Capa de datos para comentar un álbum | ✏️ | ✏️ | | #84 | |
| HU09-T2 | Formulario para comentar un álbum desde el detalle | ✏️ | ✏️ | | #85 | |
| HU09-T3 | Pruebas de la HU09 | ✏️ | ✏️ | | #86 | |
| HU10-T1 | Capa de datos para agregar un artista favorito | @jframirezp | 3 | ✏️ | #88 | En revisión |
| HU10-T2 | Formulario para agregar un artista a favoritos desde el detalle del artista | @jframirezp | 5 | ✏️ | #89 | En revisión |
| HU10-T3 | Pruebas de la HU10 | @jframirezp | 4 | ✏️ | #90 | En revisión |
| HU11-T1 | Capa de datos para agregar un álbum a un coleccionista | ✏️ | ✏️ | | #92 | |
| HU11-T2 | Formulario para agregar un álbum a la colección de un coleccionista | ✏️ | ✏️ | | #93 | |
| HU11-T3 | Pruebas de la HU11 | ✏️ | ✏️ | | #94 | |

### 4.2 Tareas transversales de la iteración

| ID | Tarea | Responsable | Horas estimadas | Issue | Estado |
|---|---|---|---|---|---|
| S3-T1 | Retrospectiva del Sprint 2: estimación vs. real, *burn down* y reflexión | ✏️ | ✏️ | – | |
| S3-T2 | Coevaluación de la iteración 2 (semana 7) | Todos | 1 c/u | – | |
| S3-T3 | Diseño arquitectónico del Sprint 3 en la wiki | ✏️ | ✏️ | – | |
| S3-T4 | Estrategia de pruebas del Sprint 3 en la wiki | ✏️ | ✏️ | – | |
| S3-T5 | Revisión y mejoras de accesibilidad (un sub-issue por historia) | Implementador de cada historia | ✏️ (@jframirezp: 3 h, HU06 y HU10) | #95 (sub-issues #96 a #108) | |
| S3-T6 | Pruebas de reconocimiento: aleatorias y de exploración sistemática | ✏️ | ✏️ | #109 (sub-issues #110 a #115) | |
| S3-T7 | Perfilamiento de HU01 a HU11 en D1, D2 y D3 | Dueño de cada dispositivo | ✏️ | ✏️ | |
| S3-T8 | Micro-optimizaciones y buenas prácticas de las historias nuevas | ✏️ | ✏️ | ✏️ | |
| S3-T9 | Actas de las semanas 7 y 8 en la wiki | ✏️ | ✏️ | – | |
| S3-T10 | Regresión, Espresso de HU01 a HU11 en verde, README, APK y release `v3.0.0` sobre `main` | ✏️ | ✏️ | ✏️ | |
| S3-T11 | Coevaluación de la iteración 3 (semana 8) | Todos | 1 c/u | – | |

### 4.3 Carga del sprint por integrante

| Integrante | Historia(s) | Horas de historias | Horas transversales | Total estimado | Horas disponibles declaradas |
|---|---|---|---|---|---|
| @fredy-alberto-varonguzman | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| @jframirezp | HU10 (y la accesibilidad de HU06 y HU10) | 12 | 3 (S3-T5) | 15 | 12 |
| @sguerrero3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| @EduardVillamilUA | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |

## 5. Cronograma

| Semana del sprint | Fecha interna | Qué debe estar en `develop` o en la wiki |
|---|---|---|
| Primera (16–22 nov.) | ✏️ | Reunión de planeación del Sprint 3 ([Acta semana 7](Acta-semana-7)) |
| Primera (16–22 nov.) | ✏️ | Coevaluación de la iteración 2 |
| Primera (16–22 nov.) | ✏️ | Retrospectiva del Sprint 2 |
| Primera (16–22 nov.) | ✏️ | ✏️ |
| Primera (16–22 nov.) | Domingo 22 nov., 11:59 p. m. | **Primera entrega:** gráfica de velocidad y reflexión del Sprint 2, estrategia de pruebas y diseño arquitectónico del Sprint 3, GitFlow con PR *squash and merge*, código de las iteraciones 1 y 2 más el avance de la semana 7, acta de la semana 7 |
| Segunda (23–29 nov.) | ✏️ | Reunión de la semana 8 ([Acta semana 8](Acta-semana-8)) |
| Segunda (23–29 nov.) | ✏️ | ✏️ |
| Segunda (23–29 nov.) | Domingo 29 nov., 11:59 p. m. | **Entrega final:** 11 historias en `main`, accesibilidad, reconocimiento, perfilamiento, wiki completa, defectos como issues, release `v3.0.0` con el APK, acta de la semana 8 y coevaluación de la iteración 3 |

## 6. Dispositivos

| # | Dueño | Marca y modelo | Versión de Android (API) | RAM | Gama | Uso en el sprint |
|---|---|---|---|---|---|---|
| D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| D2 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| Emulador API 22 | ✏️ | ✏️ | Android 5.1 (API 22) | ✏️ | – | Versión mínima y regresión |
| Emulador reciente | ✏️ | ✏️ | ✏️ | ✏️ | – | Día a día |

## 7. Reglas de integración (GitFlow)

- `main` solo recibe releases; `develop` es la rama de integración.
- Una rama `feature/HUxx-Tn-descripcion` por tarea, creada desde `develop`.
- Toda integración a `develop` es por **pull request con *squash and merge***, revisado y aprobado por **otra** persona (nadie integra su propio PR).
- Para el release: `release/v3.0.0` desde `develop` → PR a `main` → etiqueta `v3.0.0` → volver a integrar en `develop`.
- ✏️

## 8. Checklist de la entrega

### Primera entrega (corte: domingo 22 de noviembre)

| Lo que se espera al final de la semana 7 | Evidencia | Listo |
|---|---|---|
| El equipo Uniandes puede acceder al repositorio | ✏️ | |
| La wiki tiene la gráfica de velocidad del Sprint 2 y la reflexión | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | |
| La wiki tiene la estrategia de pruebas de la iteración y el diseño arquitectónico | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3), [Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3) | |
| El repositorio muestra GitFlow; integración a `develop` con PR y *squash and merge* | ✏️ | |
| El repositorio tiene el código de las iteraciones 1 y 2 más el avance de la semana 7 | ✏️ | |
| Acta de la semana 7 | [Acta semana 7](Acta-semana-7) | |

### Entrega final (domingo 29 de noviembre)

**Prácticas ágiles**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Se puede acceder al repositorio | 1 | ✏️ | ✏️ | |
| El APK está disponible en el repositorio | 1 | `releases/vinilos-v3.0.0.apk` | ✏️ | |
| La versión a entregar aparece etiquetada como release | 1 | ✏️ | ✏️ | |
| Todos los estudiantes contribuyen a GitFlow y el código del release está en `main` | 1 | ✏️ | ✏️ | |
| Evidencia de las reuniones de las semanas 7 y 8 | 2 | [Acta semana 7](Acta-semana-7), [Acta semana 8](Acta-semana-8) | ✏️ | |
| La retrospectiva del Sprint 2 cumple los criterios | 2 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | ✏️ | |

**Documentación**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Diseño arquitectónico del sistema | 1 | [Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3) | ✏️ | |
| Estrategia de pruebas | 1 | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | ✏️ | |
| Reflexión de la estimación de la iteración 2 | 1 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2#4-cómo-nos-fue) | ✏️ | |
| Gráfica de velocidad de la iteración 2 | 1 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2#3-gráfica-de-velocidad-burn-down) | ✏️ | |
| Detalle de las micro-optimizaciones realizadas | 2 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3) | ✏️ | |
| Buenas prácticas para memoria, ANR y accesibilidad | 2 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3), [Accesibilidad](Accesibilidad) | ✏️ | |
| Reporte del perfilamiento de la app | 2 | [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | ✏️ | |
| Reporte del análisis de accesibilidad de la app | 2 | [Accesibilidad](Accesibilidad) | ✏️ | |

**Diseño y construcción**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Diagramas de clases, paquetes y componentes para todas las historias | 3 | [Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3) | ✏️ | |
| El código es coherente con el diseño | 5 | [Diseño · Sprint 3, sección 11](Diseno-Arquitectonico-Sprint-3#11-coherencia-entre-el-diseño-y-el-código) | ✏️ | |
| MVVM, Repository y Service Adapter | 5 | Paquetes `ui`, `data.repository`, `data.adapter` | ✏️ | |
| Uso de micro-optimizaciones | 5 | ✏️ | ✏️ | |
| Buenas prácticas de consumo de memoria | 6 | ✏️ | ✏️ | |
| Buenas prácticas para evitar ANR | 6 | ✏️ | ✏️ | |
| Buenas prácticas de accesibilidad | 8 | ✏️ | ✏️ | |
| Consume la API REST en las historias | 5 | [Diseño · Sprint 3, rutas de la API](Diseno-Arquitectonico-Sprint-3#rutas-de-la-api-por-historia) | ✏️ | |
| README suficiente para construir la app localmente | 5 | `README.md` | ✏️ | |

**Calidad**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| La estrategia de pruebas es clara | 2 | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | ✏️ | |
| La estrategia tiene los componentes esperados | 2 | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | ✏️ | |
| E2E para todas las historias | 2 | [Estrategia · Sprint 3, sección 10](Estrategia-de-Pruebas-Sprint-3#10-inventario-de-pruebas) | ✏️ | |
| Análisis de desempeño de todas las historias | 2 | [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | ✏️ | |
| Pruebas de reconocimiento (aleatorias y de exploración sistemática) | 2 | [Pruebas de reconocimiento](Pruebas-de-Reconocimiento) | ✏️ | |
| Revisión de accesibilidad | 3 | [Accesibilidad](Accesibilidad) | ✏️ | |
| La app implementa las historias del MVP | 8 | ✏️ | ✏️ | |
| Sin errores en Android desde la versión L (API 21) | 3 | ✏️ | ✏️ | |
| Espresso de las iteraciones 1 a 3 implementado y en verde | 3 | [Estrategia · Sprint 3, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados) | ✏️ | |
| Resultados con Accessibility Scanner en el repositorio | 2 | [Accesibilidad](Accesibilidad) | ✏️ | |
| Resultados E2E, reconocimiento y perfilamiento; errores como issues | 3 | ✏️ | ✏️ | |

## 9. Evidencia de reuniones

### Reunión 7 – Semana 7

**Acta completa:** [Acta de la semana 7](Acta-semana-7)

**Fecha y medio:** lunes 16 de noviembre de 2026, desde las 18:00, por Zoom.

**Asistentes:** los cuatro integrantes.

**Objetivo:** revisar el entregable de la iteración 3, repartir las historias de usuario, definir las fechas de implementación, accesibilidad, coevaluación y retrospectiva, y preparar la última semana del curso.

**Decisiones:** se desarrollan cinco historias (HU07 a HU11) en lugar de las dos del Inception, para aprovechar el bonus del equipo docente. Reparto: Sebastián HU07 y HU08, Fredy HU09, Felipe HU10 y Eduard HU11, cada una con su documentación en la wiki y sus pruebas. La implementación termina el viernes 20 de noviembre, la accesibilidad se revisa el sábado 21 y el domingo 22, la coevaluación es a más tardar el 17 de noviembre y la retrospectiva el 18 de noviembre, que lidera Eduard. Las pruebas de reconocimiento se planean en la reunión del lunes 23 de noviembre a las 18:00.

### Reunión 8 – Semana 8

**Acta completa:** [Acta de la semana 8](Acta-semana-8)

**Fecha y medio:** ✏️

**Asistentes:** ✏️

**Objetivo:** ✏️

**Decisiones:** ✏️
