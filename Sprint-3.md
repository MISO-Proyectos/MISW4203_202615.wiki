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
> | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | Estimación contra ejecución real, gráfica de velocidad (*burn down*), reflexión y coevaluación de la iteración 2 | Eduard (construye y lidera la retrospectiva, [Acta 7](Acta-semana-7)) |
> | [Diseño arquitectónico · Sprint 3](Diseno-Arquitectonico-Sprint-3) | Diagramas de paquetes, componentes y clases de HU01 a HU11 | ✏️ |
> | [Estrategia de pruebas · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | Estrategia, inventario, Espresso, regresión, defectos y resultados | ✏️ |
> | [Pruebas de reconocimiento](Pruebas-de-Reconocimiento) | Pruebas aleatorias (Monkey) y de exploración sistemática (ripper) | Eduard (resultados en la wiki, #115); las corridas: Eduard (#110 y #113), Fredy (#111), Sebastián (#112) y Felipe (#114) |
> | [Accesibilidad](Accesibilidad) | Revisión de accesibilidad con Accessibility Scanner y TalkBack | Eduard (reporte en la wiki, #108) |
> | [Micro-optimizaciones y buenas prácticas · Sprint 3](Micro-optimizaciones-Sprint-3) | Micro-optimizaciones y buenas prácticas de memoria, ANR y accesibilidad | ✏️ |
> | [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Análisis de desempeño de HU01 a HU11 en 3 dispositivos | ✏️ (el dueño de cada dispositivo) |
> | [Acta semana 7](Acta-semana-7) y [Acta semana 8](Acta-semana-8) | Evidencia de las reuniones de equipo | Eduard (acta 7, [Acta 7](Acta-semana-7)); acta 8 ✏️ |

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
| Sprint 3 | ✏️ (se llena al cierre del sprint) | ✏️ | ✏️ |

La **justificación del ajuste es la curva de aprendizaje**: la velocidad pasó de 8 puntos en el Sprint 1 a 12 en el Sprint 2 y las horas por punto bajaron de ≈5,8 a ≈5,1. Con esa velocidad el equipo se comprometió con más puntos que los 13 del Inception. Los puntos de cada historia salen del cuerpo de su issue (#83, #87 y #91); los issues #7 y #8 no traen puntos, así que HU07 y HU08 conservan los del Inception.

| Historia | Puntos en el Inception | Puntos ajustados | Justificación |
|---|---|---|---|
| HU07 – Crear un álbum | 8 | 8 | Sin cambio frente al Inception (el issue #7 no trae puntos) |
| HU08 – Asociar tracks a un álbum | 5 | 5 | Sin cambio frente al Inception (el issue #8 no trae puntos) |
| HU09 – Comentar un álbum | – | 3 (issue #83) | Historia nueva: formulario con un solo `POST`, que el equipo ya sabe hacer después de dos sprints (curva de aprendizaje) |
| HU10 – Agregar artistas favoritos | – | 3 (el issue #87 dice 2; se usan los 3 de esta wiki) | Historia nueva: formulario que además comprueba el duplicado antes de enviar; mismo tamaño que HU09 y HU11 |
| HU11 – Agregar álbum a coleccionista | – | 3 (issue #91) | Historia nueva: formulario con precio y estado que además comprueba el duplicado antes de enviar |
| **Total** | **13** | **22** | |

**Reflexión de la capacidad.** 22 puntos × ≈5,1 h por punto ≈ 112 h. Las tareas de las cinco historias suman 78 h estimadas (HU07: 26, HU08: 14, HU09: 13, HU10: 12 y HU11: 13), y a eso se suman las tareas transversales de 4.2. Horas disponibles declaradas hasta hoy: @jframirezp 12 h (con 15 h estimadas en 4.3) y @EduardVillamilUA 24 h. Faltan las horas disponibles de @fredy-alberto-varonguzman y @sguerrero3 (✏️ las dicen ellos), así que todavía no se puede comparar la capacidad del equipo con las horas estimadas. Las tareas suman 78 h (≈3,5 h por punto), por debajo de las ≈112 h que predice la velocidad del Sprint 2: o las tareas quedaron subestimadas o los puntos de HU09 a HU11 están altos. Lo contrastamos al cierre con las horas reales.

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
| HU07 | ✏️ Los issues #7 y #8 solo traen la frase de la historia («Como coleccionista quiero agragar un álbum al listado») y no tienen criterios de aceptación; los redacta @sguerrero3 |
| HU08 | ✏️ Igual: el issue #8 solo trae la frase de la historia («Como coleccionista quiero agragar tracks a un álbum para actualizar el catálogo»); los redacta @sguerrero3 |
| HU09 | Desde el detalle de un álbum, solo con el rol de coleccionista, aparece «Comentar»; el formulario pide el coleccionista, la calificación de 1 a 5 estrellas y el comentario, todos obligatorios; si falta un dato se muestran los errores en cada campo y no se envía; al guardar se vuelve al detalle con el comentario nuevo y un mensaje de confirmación; si falla la red se muestra un error y se conservan los datos |
| HU10 | Desde el detalle de un artista, solo con el rol de coleccionista, aparece «Agregar a favoritos»; el formulario muestra el artista y pide el coleccionista (obligatorio); al guardar se confirma con un mensaje y el artista aparece en los favoritos del coleccionista (HU06); si el artista ya es favorito de ese coleccionista se avisa y no se repite; si falla la red se muestra un error |
| HU11 | Desde el detalle de un álbum, solo con el rol de coleccionista, aparece «Agregar a colección»; el formulario pide el coleccionista, el precio (número mayor que cero) y el estado (Activo o Inactivo), todos obligatorios; si falta un dato o el precio no es válido se muestran los errores y no se envía; al guardar se confirma con un mensaje y el álbum aparece en la colección del coleccionista (HU06); si falla la red se muestra un error y se conservan los datos; si el álbum ya está en la colección de ese coleccionista se avisa y no se repite |

## 4. Tareas del sprint

Todas son issues del tablero vinculados como *sub-issues* a su historia o iniciativa, con milestone **Sprint 3**, etiqueta y responsable.

### 4.1 Tareas por historia

En «Estado», *Hecha* quiere decir que el trabajo de la tarea ya está en `develop`, aunque el issue siga abierto. Las horas estimadas salen del cuerpo de cada issue (`**Estimación:**`) y el responsable, de quien tiene asignado el issue. Las horas reales de HU11 las dio Eduard; las demás las llena cada responsable.

| ID | Tarea | Responsable | Horas estimadas | Horas reales | Issue | Estado |
|---|---|---|---|---|---|---|
| HU07-T1 | Selección de rol (visitante o coleccionista) para habilitar las acciones del coleccionista | @sguerrero3 | 4 | | #30 | Hecha (PR #80; la selección de rol ya venía de HU01-T2) |
| HU07-T2 | Capa de datos para la creación de un álbum | @sguerrero3 | 4 | | #31 | Hecha (PR #80) |
| HU07-T3 | Pantalla del formulario de creación de álbum | @sguerrero3 | 8 | | #32 | Hecha (PR #80) |
| HU07-T4 | Validación de campos, mensajes de éxito o error y actualización del catálogo | @sguerrero3 | 5 | | #33 | Hecha (PR #80) |
| HU07-T5 | Pruebas de la HU07 | @sguerrero3 | 5 | | #34 | Hecha (PR #80) |
| HU08-T1 | Capa de datos para asociar un track a un álbum | @sguerrero3 | 3 | | #35 | Hecha (PR #116) |
| HU08-T2 | Formulario para agregar un track desde el detalle del álbum | @sguerrero3 | 7 | | #36 | Hecha (PR #116) |
| HU08-T3 | Pruebas de la HU08 | @sguerrero3 | 4 | | #37 | Hecha (PR #116) |
| HU09-T1 | Capa de datos para comentar un álbum | @fredy-alberto-varonguzman | 3 | | #84 | Hecha (PR #117 y #121) |
| HU09-T2 | Formulario para comentar un álbum desde el detalle | @fredy-alberto-varonguzman | 6 | | #85 | Hecha (PR #117 y #121) |
| HU09-T3 | Pruebas de la HU09 | @fredy-alberto-varonguzman | 4 | | #86 | Hecha (PR #117 y #121) |
| HU10-T1 | Capa de datos para agregar un artista favorito | @jframirezp | 3 | ✏️ | #88 | Hecha (PR #123) |
| HU10-T2 | Formulario para agregar un artista a favoritos desde el detalle del artista | @jframirezp | 5 | ✏️ | #89 | Hecha (PR #124) |
| HU10-T3 | Pruebas de la HU10 | @jframirezp | 4 | ✏️ | #90 | Hecha (PR #146) |
| HU11-T1 | Capa de datos para agregar un álbum a un coleccionista | @EduardVillamilUA | 3 | 2 | #92 | Hecha (PR #119 y #120); issue cerrado |
| HU11-T2 | Formulario para agregar un álbum a la colección de un coleccionista | @EduardVillamilUA | 6 | 4 | #93 | Hecha (PR #120, con ajustes en #141, #142 y #149); issue cerrado |
| HU11-T3 | Pruebas de la HU11 | @EduardVillamilUA | 4 | 3 | #94 | Hecha (PR #120 y #141); issue cerrado |

En los cuerpos de los issues #31 a #33, #35 a #37, #86, #90 y #94 el «Responsable» escrito es el del Inception y no coincide con quien tiene el issue asignado; aquí se usa el asignado, que es el reparto del [Acta 7](Acta-semana-7).

### 4.2 Tareas transversales de la iteración

| ID | Tarea | Responsable | Horas estimadas | Issue | Estado |
|---|---|---|---|---|---|
| S3-T1 | Retrospectiva del Sprint 2: estimación vs. real, *burn down* y reflexión | Eduard (construye y lidera la retrospectiva, [Acta 7](Acta-semana-7)) | ✏️ estimadas; 1 real | – | |
| S3-T2 | Coevaluación de la iteración 2 (semana 7) | Todos | 1 c/u | – | |
| S3-T3 | Diseño arquitectónico del Sprint 3 en la wiki | ✏️ | ✏️ | – | |
| S3-T4 | Estrategia de pruebas del Sprint 3 en la wiki | ✏️ | ✏️ | – | |
| S3-T5 | Revisión y mejoras de accesibilidad (un sub-issue por historia) | Sebastián (#96 a #98, #102 y #103), Fredy (#99 y #104), Felipe (#101, #105 y #107) y Eduard (#100, #106 y #108) | ✏️ (@jframirezp: 3 h, HU06 y HU10) | #95 (sub-issues #96 a #108) | En curso: #100 y #106 cerrados |
| S3-T6 | Pruebas de reconocimiento: aleatorias y de exploración sistemática | Eduard (#110, #113 y #115), Fredy (#111), Sebastián (#112) y Felipe (#114) | ✏️ | #109 (sub-issues #110 a #115) | Pendiente (semana 8) |
| S3-T7 | Perfilamiento de HU01 a HU11 en D1, D2 y D3 | Dueño de cada dispositivo | ✏️ | ✏️ | |
| S3-T8 | Micro-optimizaciones y buenas prácticas de las historias nuevas | ✏️ | ✏️ | ✏️ | |
| S3-T9 | Actas de las semanas 7 y 8 en la wiki | Eduard (acta 7, [Acta 7](Acta-semana-7)); acta 8 ✏️ | ✏️ | – | |
| S3-T10 | Regresión, Espresso de HU01 a HU11 en verde, README, APK y release `v3.0.0` sobre `main` | ✏️ | ✏️ | ✏️ | |
| S3-T11 | Coevaluación de la iteración 3 (semana 8) | Todos | 1 c/u | – | |

### 4.3 Carga del sprint por integrante

| Integrante | Historia(s) | Horas de historias | Horas transversales | Total estimado | Horas disponibles declaradas |
|---|---|---|---|---|---|
| @fredy-alberto-varonguzman | HU09 | 13 (HU09-T1 a T3: 3 + 6 + 4) | ✏️ (sus tareas de accesibilidad #99 y #104 y REC-02, #111, no tienen horas) | 13 + ✏️ | ✏️ |
| @jframirezp | HU10 (y la accesibilidad de HU06 y HU10) | 12 | 3 (S3-T5) | 15 | 12 |
| @sguerrero3 | HU07 y HU08 | 40 (HU07: 26 y HU08: 14) | ✏️ (sus tareas de accesibilidad #96 a #98, #102 y #103 y REC-03, #112, no tienen horas) | 40 + ✏️ | ✏️ |
| @EduardVillamilUA | HU11 | 13 estimadas (3 + 6 + 4); 9 reales (2 + 4 + 3) | ✏️ (S3-T1, retrospectiva: 1 h real y sin estimación; #100, #106, #108, #110, #113 y #115: sin estimación en el issue) | 13 + ✏️ | 24 |

## 5. Cronograma

| Semana del sprint | Fecha interna | Qué debe estar en `develop` o en la wiki |
|---|---|---|
| Primera (16–22 nov.) | Lunes 16 nov., 18:00 | Reunión de planeación del Sprint 3 ([Acta semana 7](Acta-semana-7)) |
| Primera (16–22 nov.) | A más tardar el martes 17 nov. | Coevaluación de la iteración 2 |
| Primera (16–22 nov.) | Martes 17 nov. | Retrospectiva del Sprint 2 (el Acta 7 la programó para el 18) |
| Primera (16–22 nov.) | Viernes 20 nov. | Implementación de HU07 a HU11 terminada en `develop`, con su documentación y sus pruebas |
| Primera (16–22 nov.) | Sábado 21 y domingo 22 nov. | Revisión de los detalles de accesibilidad |
| Primera (16–22 nov.) | Domingo 22 nov., 11:59 p. m. | **Primera entrega:** gráfica de velocidad y reflexión del Sprint 2, estrategia de pruebas y diseño arquitectónico del Sprint 3, GitFlow con PR *squash and merge*, código de las iteraciones 1 y 2 más el avance de la semana 7, acta de la semana 7 |
| Segunda (23–29 nov.) | Lunes 23 nov., 18:00 | Reunión de la semana 8 ([Acta semana 8](Acta-semana-8)): se planean y se reparten las pruebas de reconocimiento |
| Segunda (23–29 nov.) | ✏️ (el equipo las fija el lunes 23) | Reconocimiento (Monkey y ripper), regresión con el backend limpio, perfilamiento y release `v3.0.0` |
| Segunda (23–29 nov.) | Domingo 29 nov., 11:59 p. m. | **Entrega final:** 11 historias en `main`, accesibilidad, reconocimiento, perfilamiento, wiki completa, defectos como issues, release `v3.0.0` con el APK, acta de la semana 8 y coevaluación de la iteración 3 |

## 6. Dispositivos

| # | Dueño | Marca y modelo | Versión de Android (API) | RAM | Gama | Uso en el sprint |
|---|---|---|---|---|---|---|
| D1 | Eduard | HUAWEI JLN-LX3 (físico) | Android 12 (API 31) | 5.5 GB | Media-baja | Perfilamiento, compatibilidad y reconocimiento (REC-01) |
| D2 | Fredy | Pixel 8 (emulador) | Android 17 (API 37) | 4 GB | Alta | Perfilamiento, compatibilidad y reconocimiento (REC-02) |
| D3 | Sebastián | Small Phone Low-End (emulador) | Android 17 (API 37) | 4 GB | Baja (perfil emulado) | Perfilamiento, compatibilidad y reconocimiento (REC-03) |
| Emulador API 22 | Fredy (apoyo de Eduard) | Pixel «Lollipop» (el de Eduard: `Lollipop-22`, Pixel 2) | Android 5.1 (API 22) | 2 GB (el de Eduard) | – | Versión mínima y regresión |
| Emulador reciente | Eduard | «Reciente-GPS» (Pixel 10) | Android 17 (API 37) | 3 GB | – | Día a día, TalkBack y regresión |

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
| La wiki tiene la estrategia de pruebas de la iteración | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) (faltan en la página lo que decide el equipo y las horas de Fredy, Sebastián y Eduard; la sección 13 se llena en la semana 8) | |
| El repositorio muestra GitFlow; integración a `develop` con PR y *squash and merge* | Solo *squash and merge* está habilitado en el repositorio. El PR #80 (HU07, 17 de noviembre) entró con *merge commit*, antes de dejar habilitado solo *squash*; desde el #117 todo entra con *squash* (`git log --merges origin/develop` no muestra otro *merge commit* desde el 16 de noviembre). PR integrados a `develop` con *squash* después del #80: [#117](https://github.com/MISO-Proyectos/MISW4203_202615/pull/117), [#118](https://github.com/MISO-Proyectos/MISW4203_202615/pull/118), [#119](https://github.com/MISO-Proyectos/MISW4203_202615/pull/119), [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120), [#121](https://github.com/MISO-Proyectos/MISW4203_202615/pull/121), [#123](https://github.com/MISO-Proyectos/MISW4203_202615/pull/123), [#124](https://github.com/MISO-Proyectos/MISW4203_202615/pull/124), [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135), [#139](https://github.com/MISO-Proyectos/MISW4203_202615/pull/139), [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141), [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142), [#144](https://github.com/MISO-Proyectos/MISW4203_202615/pull/144), [#146](https://github.com/MISO-Proyectos/MISW4203_202615/pull/146), [#147](https://github.com/MISO-Proyectos/MISW4203_202615/pull/147), [#148](https://github.com/MISO-Proyectos/MISW4203_202615/pull/148), [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149) y [#150](https://github.com/MISO-Proyectos/MISW4203_202615/pull/150) | ✅ |
| El repositorio tiene el código de las iteraciones 1 y 2 más el avance de la semana 7 | Último commit de `develop`: [`e2fee65`](https://github.com/MISO-Proyectos/MISW4203_202615/commit/e2fee65c4622526d2302360f760f896f9c6f5e79). El código de la iteración 2 está en `main` con el release `v2.0.0` (PR #77) | ✅ |
| Acta de la semana 7 | [Acta semana 7](Acta-semana-7) | ✅ |

### Entrega final (domingo 29 de noviembre)

**Prácticas ágiles**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Se puede acceder al repositorio | 1 | [Repositorio público](https://github.com/MISO-Proyectos/MISW4203_202615) | ✏️ | |
| El APK está disponible en el repositorio | 1 | `releases/vinilos-v3.0.0.apk` | ✏️ | |
| La versión a entregar aparece etiquetada como release | 1 | [Releases](https://github.com/MISO-Proyectos/MISW4203_202615/releases), etiqueta `v3.0.0` (se crea al cerrar el sprint) | ✏️ | |
| Todos los estudiantes contribuyen a GitFlow y el código del release está en `main` | 1 | [Pull requests integrados](https://github.com/MISO-Proyectos/MISW4203_202615/pulls?q=is%3Apr+is%3Amerged) y la rama `main` | ✏️ | |
| Evidencia de las reuniones de las semanas 7 y 8 | 2 | [Acta semana 7](Acta-semana-7), [Acta semana 8](Acta-semana-8) | ✏️ | |
| La retrospectiva del Sprint 2 cumple los criterios | 2 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | Eduard | ✅ |

**Documentación**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Diseño arquitectónico del sistema | 1 | [Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3) | ✏️ | |
| Estrategia de pruebas | 1 | [Estrategia · Sprint 3](Estrategia-de-Pruebas-Sprint-3) | ✏️ | |
| Reflexión de la estimación de la iteración 2 | 1 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2#4-cómo-nos-fue) | Eduard | ✅ |
| Gráfica de velocidad de la iteración 2 | 1 | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2#3-gráfica-de-velocidad-burn-down) | Eduard | ✅ |
| Detalle de las micro-optimizaciones realizadas | 2 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3) | ✏️ | |
| Buenas prácticas para memoria, ANR y accesibilidad | 2 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3), [Accesibilidad](Accesibilidad) | ✏️ | |
| Reporte del perfilamiento de la app | 2 | [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | ✏️ | |
| Reporte del análisis de accesibilidad de la app | 2 | [Accesibilidad](Accesibilidad) | ✏️ | |

**Diseño y construcción**

| Criterio de la rúbrica | Puntos | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|---|
| Diagramas de clases, paquetes y componentes para todas las historias | 3 | [Diseño · Sprint 3](Diseno-Arquitectonico-Sprint-3) | ✏️ | |
| El código es coherente con el diseño | 5 | [Diseño · Sprint 3, sección 11](Diseno-Arquitectonico-Sprint-3#11-coherencia-entre-el-diseño-y-el-código) | ✏️ | |
| MVVM, Repository y Service Adapter | 5 | Paquetes `ui`, `data.repository`, `data.adapter`; comprobado con `grep` en [Diseño · Sprint 3, sección 11](Diseno-Arquitectonico-Sprint-3#11-coherencia-entre-el-diseño-y-el-código) | ✏️ | |
| Uso de micro-optimizaciones | 5 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3) | ✏️ | |
| Buenas prácticas de consumo de memoria | 6 | [Micro-optimizaciones · Sprint 3](Micro-optimizaciones-Sprint-3) y [Diseño · Sprint 3, sección 9.2](Diseno-Arquitectonico-Sprint-3#92-memoria) | ✏️ | |
| Buenas prácticas para evitar ANR | 6 | [Diseño · Sprint 3, sección 9.1](Diseno-Arquitectonico-Sprint-3#91-hilos-y-corrutinas-evitar-anr) | ✏️ | |
| Buenas prácticas de accesibilidad | 8 | [Diseño · Sprint 3, sección 9.3](Diseno-Arquitectonico-Sprint-3#93-accesibilidad) y [Accesibilidad](Accesibilidad) | ✏️ | |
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
| La app implementa las historias del MVP | 8 | [Diseño · Sprint 3, sección 7](Diseno-Arquitectonico-Sprint-3#7-qué-clases-hacen-cada-historia) (clases y pantalla de cada historia) | ✏️ | |
| Sin errores en Android desde la versión L (API 21) | 3 | [Estrategia · Sprint 3, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados) (regresión en API 22) | ✏️ | |
| Espresso de las iteraciones 1 a 3 implementado y en verde | 3 | [Estrategia · Sprint 3, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados) | ✏️ | |
| Resultados con Accessibility Scanner en el repositorio | 2 | [Accesibilidad](Accesibilidad) | ✏️ | |
| Resultados E2E, reconocimiento y perfilamiento; errores como issues | 3 | [Estrategia · Sprint 3, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados), [Pruebas de reconocimiento](Pruebas-de-Reconocimiento), [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) y los [issues `bug`](https://github.com/MISO-Proyectos/MISW4203_202615/issues?q=is%3Aissue+label%3Abug) | ✏️ | |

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
