# Sprint 2 · Iteración 2: Desempeño

**Fecha de inicio:** 2 de noviembre de 2026 · **Fecha de cierre:** 15 de noviembre de 2026 (11:59 p. m., hora Colombia)
**Historias de usuario del sprint:** HU03, HU04, HU05 y HU06 (12 puntos)
**Historias acumuladas al cierre:** 6 (HU01 a HU06). El mínimo pedido para esta iteración es 5.
**Release a entregar:** `v2.0.0` sobre `main`, con el APK en `releases/` y en la sección Releases.

En esta página está la planeación del Sprint 2 y el índice de todo lo que se documenta en la iteración. Cada integrante tiene una historia y es responsable de mantener al día su sección aquí y en las páginas de diseño, pruebas, micro-optimizaciones y perfilamiento.

> **Cómo diligenciar la wiki de esta iteración.** Los espacios marcados con ✏️ son los que debe completar la persona indicada. Cuando un espacio quede listo, se borra el ✏️. Cada quien edita su sección y no reescribe la de otro sin avisarle (acción 6 de la [retrospectiva del Inception](Retrospectiva-Inception)). Las páginas que se usan en esta iteración son:
>
> | Página | Qué contiene | Responsable de la estructura |
> |---|---|---|
> | [Retrospectiva Sprint 1](Retrospectiva-Sprint-1) | Estimación contra ejecución real, gráfica de velocidad (*burn down*), reflexión y coevaluación | ✏️ |
> | [Diseño arquitectónico · Sprint 2](Diseno-Arquitectonico-Sprint-2) | Diagramas de paquetes, componentes y clases de HU01 a HU06 y decisiones de desempeño | ✏️ |
> | [Estrategia de pruebas · Sprint 2](Estrategia-de-Pruebas-Sprint-2) | Estrategia, inventario, Espresso, regresión, defectos y resultados | ✏️ |
> | [Micro-optimizaciones](Micro-optimizaciones) | Hallazgos de Lint (y SonarQube si se usa) y qué se corrigió | ✏️ |
> | [Perfilamiento de la app](Perfilamiento) | Análisis de desempeño en 3 celulares físicos: CPU, memoria, red, ANR | ✏️ |
> | [Acta semana 5](Acta-semana-5) y [Acta semana 6](Acta-semana-6) | Evidencia de las reuniones de equipo | ✏️ |
> | [Retrospectiva Sprint 2](Retrospectiva-Sprint-2) | Se entrega al inicio de la iteración 3 | ✏️ |

---

## 1. Objetivo del sprint

Implementar las cuatro historias de consulta que faltan (artistas y coleccionistas) sobre la misma arquitectura MVVM + Repository + Service Adapter del Sprint 1 y, al mismo tiempo, mejorar el **desempeño** de las seis historias implementadas:

1. Micro-optimizaciones guiadas por Android Lint (y SonarQube si el equipo lo decide).
2. Uso de corrutinas para que ninguna operación de red, lectura de JSON o trabajo pesado se haga en el hilo principal (evitar ANR).
3. Menor consumo de memoria (imágenes, listas, caché, fugas).
4. Perfilamiento de las historias en **al menos 3 celulares físicos distintos**.

Todo esto sin romper lo que ya funciona: las pruebas de HU01 y HU02 se vuelven pruebas de regresión.

## 2. Revisión de la planeación del Inception

En el [Inception](Inception) el Sprint 2 quedó así: HU03 a HU06, 12 puntos, con las tareas repartidas entre los cuatro integrantes (cada historia tenía capa de datos, pantalla y pruebas a cargo de personas distintas).

| Aspecto | Planeado en el Inception | Ajuste en la planeación del Sprint 2 | Por qué |
|---|---|---|---|
| Historias | HU03, HU04, HU05 y HU06 | Se mantienen | Son las historias de consulta que faltan y no dependen de las de creación |
| Puntos | 12 (3 por historia) | ✏️ Se mantienen / se re-estiman (indicar) | ✏️ Revisar con lo aprendido en el Sprint 1 (ver [Retrospectiva Sprint 1](Retrospectiva-Sprint-1)) |
| Reparto | Cada tarea de una historia a una persona distinta | **Cada integrante toma una historia completa** (datos, pantalla, optimización y perfilamiento) | Decisión de la reunión de la semana 5. Reduce las dependencias entre personas que en el Sprint 1 concentraron la integración en el último día |
| Pruebas | Las prueba alguien distinto a quien hizo la pantalla | ✏️ Se mantiene la regla con revisión cruzada (ver tabla de la sección 3) | Para no probar el propio trabajo |
| Trabajo nuevo | No estaba en el Inception | Micro-optimizaciones, ANR, memoria y perfilamiento de **las 6 historias** | Lo pide el enunciado de la iteración 2 |
| Horas | Ver «Carga por integrante» del Inception (14 a 15 h por persona) | ✏️ Re-estimar con las tareas nuevas de desempeño (sección 4) | |

## 3. Historias y responsables

| Id | Historia | Puntos | Responsable | Prueba (revisión cruzada) | Issue | Rama base |
|---|---|---|---|---|---|---|
| HU03 | Consultar el listado de artistas | 3 | ✏️ @usuario | ✏️ @usuario | ✏️ #__ | `feature/HU03-...` |
| HU04 | Consultar la información detallada de un artista | 3 | ✏️ @usuario | ✏️ @usuario | ✏️ #__ | `feature/HU04-...` |
| HU05 | Consultar el listado de coleccionistas | 3 | ✏️ @usuario | ✏️ @usuario | ✏️ #__ | `feature/HU05-...` |
| HU06 | Consultar la información detallada de un coleccionista | 3 | ✏️ @usuario | ✏️ @usuario | ✏️ #__ | `feature/HU06-...` |
| HU01 y HU02 | Optimización y perfilamiento de las historias del Sprint 1 | – | ✏️ (repartido o un responsable) | – | ✏️ #__ | `feature/HU01-perf-...` |

**Dependencias:** HU04 depende de HU03 (se abre desde el listado) y enlaza con HU02 (álbumes del artista). HU06 depende de HU05. Por eso las capas de datos de HU03 y HU05 deben estar en `develop` primero (ver cronograma).

### Criterios de aceptación

> ✏️ Cada responsable confirma o ajusta los criterios de su historia.

| Historia | Criterios de aceptación |
|---|---|
| HU03 | Se ve el listado de artistas (músicos y bandas) con imagen y nombre; estados de carga, vacío y error con Reintentar; tocar un artista abre su detalle; la lista se mantiene al rotar |
| HU04 | Se ven la imagen, el nombre, la descripción, la fecha (nacimiento o creación) y los álbumes del artista; tocar un álbum abre el detalle del álbum (HU02); estados de carga y error |
| HU05 | Se ve el listado de coleccionistas con su nombre (y dato de contacto); estados de carga, vacío y error con Reintentar; tocar un coleccionista abre su detalle |
| HU06 | Se ven el nombre, el teléfono, el correo, los álbumes de su colección, sus artistas favoritos y sus comentarios; estados de carga y error |

## 4. Tareas del sprint

Las tareas de cada historia salen del [Inception](Inception) y se agregan las de desempeño. Todas son issues del tablero vinculados como *sub-issues* a su historia, con milestone **Sprint 2**, etiqueta y responsable.

### 4.1 Tareas por historia

> ✏️ Cada responsable completa las horas y el número del issue de sus tareas.

| ID | Tarea | Responsable | Horas estimadas | Horas reales | Issue | Estado |
|---|---|---|---|---|---|---|
| HU03-T1 | Capa de datos del listado de artistas (músicos y bandas) | ✏️ | 5 | ✏️ | ✏️ | ✏️ |
| HU03-T2 | Pantalla del listado de artistas, con estados de carga, vacío y error | ✏️ | 6 | ✏️ | ✏️ | ✏️ |
| HU03-T3 | Pruebas de la HU03 (Espresso y manuales) | ✏️ | 4 | ✏️ | ✏️ | ✏️ |
| HU03-T4 | Optimización y perfilamiento de la HU03 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU04-T1 | Capa de datos del detalle de un artista | ✏️ | 5 | ✏️ | ✏️ | ✏️ |
| HU04-T2 | Pantalla de detalle del artista, navegación desde el listado y hacia sus álbumes | ✏️ | 7 | ✏️ | ✏️ | ✏️ |
| HU04-T3 | Pruebas de la HU04 | ✏️ | 4 | ✏️ | ✏️ | ✏️ |
| HU04-T4 | Optimización y perfilamiento de la HU04 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU05-T1 | Capa de datos del listado de coleccionistas | ✏️ | 3 | ✏️ | ✏️ | ✏️ |
| HU05-T2 | Pantalla del listado de coleccionistas, con estados de carga, vacío y error | ✏️ | 5 | ✏️ | ✏️ | ✏️ |
| HU05-T3 | Pruebas de la HU05 | ✏️ | 3 | ✏️ | ✏️ | ✏️ |
| HU05-T4 | Optimización y perfilamiento de la HU05 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU06-T1 | Capa de datos del detalle de un coleccionista y sus álbumes | ✏️ | 5 | ✏️ | ✏️ | ✏️ |
| HU06-T2 | Pantalla de detalle del coleccionista y navegación desde el listado | ✏️ | 7 | ✏️ | ✏️ | ✏️ |
| HU06-T3 | Pruebas de la HU06 | ✏️ | 4 | ✏️ | ✏️ | ✏️ |
| HU06-T4 | Optimización y perfilamiento de la HU06 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |

### 4.2 Tareas transversales de la iteración

| ID | Tarea | Responsable | Horas estimadas | Issue | Estado |
|---|---|---|---|---|---|
| S2-T1 | Retrospectiva del Sprint 1: estimación vs. real, *burn down* y reflexión | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T2 | Coevaluación (cada integrante evalúa a sus compañeros en el formulario de Uniandes) | Todos | 1 c/u | – | ✏️ |
| S2-T3 | Diseño arquitectónico del Sprint 2 en la wiki (estructura y partes comunes) | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T4 | Estrategia de pruebas del Sprint 2 en la wiki (estructura, regresión y desempeño) | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T5 | Refactor común: excepción y `safeCall` compartidos por todos los repositorios, caché en memoria y `Dispatchers` (ver diseño, sección 9) | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T6 | Micro-optimizaciones y memoria de HU01 y HU02 (Lint, Glide, recursos) | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T7 | Perfilamiento de HU01 y HU02 en los 3 celulares | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T8 | Regresión completa de HU01 y HU02 en API 22 y en la versión reciente | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T9 | README actualizado, APK y release `v2.0.0` sobre `main` | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T10 | Actas de las semanas 5 y 6 en la wiki | ✏️ | ✏️ | ✏️ | ✏️ |
| S2-T11 | Crear en el tablero los issues de las 3 iteraciones con responsable (pedido para la semana 5) | ✏️ | ✏️ | ✏️ | ✏️ |

### 4.3 Carga del sprint por integrante

| Integrante | Historia | Horas de la historia | Horas transversales | Total estimado | Horas disponibles declaradas (acción 2) |
|---|---|---|---|---|---|
| @fredy-alberto-varonguzman | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| @jframirezp | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| @sguerrero3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| @EduardVillamilUA | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |

## 5. Cronograma

Para no repetir lo del Sprint 1 (todo integrado el último día, ver la [gráfica de velocidad](Retrospectiva-Sprint-1)), cada semana tiene fechas internas de integración a `develop`.

| Semana | Fecha interna | Qué debe estar en `develop` o en la wiki |
|---|---|---|
| 5 (2–8 nov.) | Miércoles 4 nov. | Planeación del Sprint 2 en esta página, issues de las 3 iteraciones con responsable en el tablero |
| 5 (2–8 nov.) | Viernes 6 nov. | Retrospectiva del Sprint 1 con *burn down* y reflexión; coevaluación diligenciada |
| 5 (2–8 nov.) | Sábado 7 nov. | Capas de datos de HU03 y HU05 (T1) integradas; diseño arquitectónico y estrategia de pruebas del Sprint 2 en la wiki |
| 5 (2–8 nov.) | Domingo 8 nov., 11:59 p. m. | **Corte de la semana 5:** acta de la semana 5, avance de código de la semana |
| 6 (9–15 nov.) | Miércoles 11 nov. | Pantallas de HU03 a HU06 integradas; refactor común y optimizaciones de HU01/HU02 integradas |
| 6 (9–15 nov.) | Viernes 13 nov. | Espresso de HU03 a HU06 y regresión de HU01/HU02 en verde; perfilamiento en los 3 celulares |
| 6 (9–15 nov.) | Sábado 14 nov. | Wiki completa (micro-optimizaciones, perfilamiento, resultados), defectos como issues, PR `develop → main` |
| 6 (9–15 nov.) | Domingo 15 nov., 11:59 p. m. | **Entrega:** release `v2.0.0` en `main` con el APK, acta de la semana 6 |

## 6. Dispositivos físicos para el perfilamiento

El enunciado pide perfilar en **al menos 3 celulares físicos diferentes**. El detalle y los resultados están en [Perfilamiento de la app](Perfilamiento).

| # | Dueño | Marca y modelo | Versión de Android (API) | RAM | Gama |
|---|---|---|---|---|---|
| D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| D2 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| D4 (opcional) | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |

Conviene que los celulares sean de gamas y versiones distintas (fragmentación). Recordatorio: en un celular físico el APK debe compilarse con la IP del computador que corre el backend (ver README, «URL del backend»).

## 7. Reglas de integración (GitFlow)

Se mantiene lo acordado en el Sprint 1, corrigiendo lo que no se cumplió (ver retrospectiva):

- `main` solo recibe releases; `develop` es la rama de integración.
- Una rama `feature/HUxx-Tn-descripcion` por tarea, creada desde `develop`.
- Toda integración a `develop` es por **pull request con *squash and merge***, revisado y aprobado por **otra** persona (nadie integra su propio PR).
- Para el release: `release/v2.0.0` desde `develop` → PR a `main` → etiqueta `v2.0.0` → volver a integrar en `develop`.

## 8. Checklist de la entrega

### Semana 5 (corte: domingo 8 de noviembre)

- [ ] El equipo Uniandes puede acceder al repositorio
- [ ] Gráfica de velocidad del Sprint 1 y reflexión en la wiki ([Retrospectiva Sprint 1](Retrospectiva-Sprint-1))
- [ ] Estrategia de pruebas y diseño arquitectónico del Sprint 2 en la wiki
- [ ] GitFlow visible: PR a `develop` con *squash and merge*
- [ ] Código de HU01/HU02 más el progreso de la semana 5 en el repositorio
- [ ] Tablero con los issues de las 3 iteraciones, asignados
- [ ] Acta de la semana 5

### Semana 6 (entrega: domingo 15 de noviembre)

| Criterio de la rúbrica | Dónde queda la evidencia | Responsable | Listo |
|---|---|---|---|
| APK en el repositorio y release etiquetado sobre `main` | `releases/vinilos-v2.0.0.apk`, Releases | ✏️ | ⬜ |
| Todos contribuyen a GitFlow | PR de cada integrante a `develop` | Todos | ⬜ |
| Evidencia de reuniones de las semanas 5 y 6 | [Acta semana 5](Acta-semana-5), [Acta semana 6](Acta-semana-6) | ✏️ | ⬜ |
| Retrospectiva (Sprint 1) | [Retrospectiva Sprint 1](Retrospectiva-Sprint-1) | ✏️ | ⬜ |
| Diseño con clases, paquetes y componentes para ≥ 5 HU | [Diseño · Sprint 2](Diseno-Arquitectonico-Sprint-2) | ✏️ | ⬜ |
| Estrategia de pruebas (E2E de HU01–HU06 y desempeño) | [Estrategia · Sprint 2](Estrategia-de-Pruebas-Sprint-2) | ✏️ | ⬜ |
| Reflexión de la estimación y gráfica de velocidad | [Retrospectiva Sprint 1](Retrospectiva-Sprint-1) | ✏️ | ⬜ |
| Detalle de micro-optimizaciones | [Micro-optimizaciones](Micro-optimizaciones) | ✏️ | ⬜ |
| Reporte de perfilamiento | [Perfilamiento](Perfilamiento) | ✏️ | ⬜ |
| MVVM, Repository y Service Adapter en el código | Paquetes `ui`, `data.repository`, `data.adapter` | Todos | ⬜ |
| Buenas prácticas de memoria y ANR en el código | Ver diseño, sección 9 | Todos | ⬜ |
| README suficiente para construir | `README.md` | ✏️ | ⬜ |
| Sin errores desde Android 5.0 (API 21) | Resultados en API 22 + versión reciente + 3 celulares | ✏️ | ⬜ |
| Espresso de HU01–HU06 en verde | Estrategia, sección de resultados | ✏️ | ⬜ |
| Defectos reportados como issues | Issues con etiqueta `bug` y milestone Sprint 2 | Todos | ⬜ |

## 9. Evidencia de reuniones

### Reunión 5 – Semana 5

**Acta completa:** [Acta de la semana 5](Acta-semana-5)

✏️ Fecha, asistentes, objetivo, decisiones principales y compromisos (resumen como en la página [Sprint 1](Sprint-1)).

### Reunión 6 – Semana 6

**Acta completa:** [Acta de la semana 6](Acta-semana-6)

✏️ Fecha, asistentes, objetivo, decisiones principales y compromisos.
