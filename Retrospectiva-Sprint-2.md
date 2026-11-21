# Retrospectiva del Sprint 2 (iteración 2)

**Fecha:** ✏️ jueves 19 de noviembre de 2026, 17:30 (ver [Acta W7](Acta-semana-7))  
**Técnica:** estrella de mar en Miro, la misma del [Sprint 1](Retrospectiva-Sprint-1)  
**Sprint evaluado:** Sprint 2, del 2 al 15 de noviembre de 2026 (HU03 a HU06, 12 puntos, más el manejo de recursos de la iteración)  
**Participantes:** Sebastián, Felipe, Fredy y Eduard  
**Tablero:** ✏️ enlace al tablero de Miro de la retrospectiva 2

Esta retrospectiva es de la iteración 2, pero la hicimos al inicio de la iteración 3 (semana 7), como pide el curso. Comparamos lo que estimamos para el Sprint 2 con lo que pasó, mostramos la gráfica de velocidad, revisamos los compromisos que salieron de la [retrospectiva del Sprint 1](Retrospectiva-Sprint-1#7-compromisos-y-acciones-de-mejora-para-el-sprint-2) y dejamos las acciones para el Sprint 3.

Todas las fechas y horas de esta página salen del historial de GitHub (fecha en que se integró cada pull request a `develop` y fecha de cierre de cada issue), en hora Colombia.

## 1. Lo planeado frente a lo entregado

| Aspecto | Planeado | Real | Diferencia |
|---|---|---|---|
| Historias | HU03, HU04, HU05 y HU06 | Las cuatro terminadas e integradas el 8 de noviembre | Ninguna. Se cumplió la meta interna de tenerlas en la primera semana |
| Puntos | 12 | 12 | 0 (velocidad del Sprint 2: **12 puntos**; en el Sprint 1 fue 8) |
| Horas de las tareas de las historias | 58 (12 tareas) | 61 | 3 h más (5 %), todas en HU05 |
| Horas del manejo de recursos (#62 a #67) | 30 | ✏️ | ✏️ |
| Horas totales del sprint (sección 4.3 de [Sprint 2](Sprint-2#43-carga-del-sprint-por-integrante)) | 86 | ✏️ | ✏️ |
| Historias perfiladas en 3 dispositivos | 6 | 6 en D1, D2 y D3 ([Perfilamiento](Perfilamiento)) | Ninguna |
| Escenarios Espresso | Los de HU01 y HU02 como regresión, más los de HU03 a HU06 | 37 de 37 en API 22 y en API 37 sobre `v2.0.0` | – |
| Defectos reportados como issues | Todos los que encontráramos | No se reportaron defectos en el sprint | – |
| Release `v1.1.0` (primera entrega) | 8 de noviembre | 8 de noviembre, 10:05 p. m. (PR #59 y #60) | Con casi 2 horas de margen |
| Release `v2.0.0` | 15 de noviembre | 15 de noviembre, 12:24 p. m. (PR #77 y #78) | Con más de 11 horas de margen (en el Sprint 1 fue hora y media) |
| No entregar en fin de semana (compromiso 1 del Sprint 1) | Repartir el trabajo durante la semana | El 89 % de las horas se cerró en los dos domingos (8 y 15 de noviembre) | No se cumplió |

## 2. Estimación por tarea

Igual que en el Sprint 1, una tarea la damos por terminada cuando su pull request se integra a `develop`. Las tareas de perfilamiento (#64 a #66) y la de regresión y release (#67) no tienen un PR propio, así que para esas usamos la fecha de cierre del issue.

### 2.1 Tareas de las historias

| Tarea | Horas estimadas | Horas reales | Responsable | Integrada a `develop` | Comentario |
|---|---|---|---|---|---|
| HU03-T1 Capa de datos del listado de artistas | 5 | 5 | Sebastián | 8 nov., 9:56 a. m. (#56) | Las tres tareas de HU03 se integraron en un solo PR |
| HU03-T2 Pantalla del listado de artistas | 6 | 6 | Sebastián | 8 nov., 9:56 a. m. (#56) | |
| HU03-T3 Pruebas de la HU03 | 4 | 4 | Sebastián | 8 nov., 9:56 a. m. (#56) | La prueba E2E quedó desactualizada cuando entró HU04 y se arregló el 15 nov. (#76) |
| HU04-T1 Capa de datos del detalle de un artista | 5 | 5 | Fredy | 8 nov., 12:17 p. m. (#57) | |
| HU04-T2 Pantalla de detalle del artista | 7 | 7 | Fredy | 8 nov., 12:17 p. m. (#57) | |
| HU04-T3 Pruebas de la HU04 | 4 | 4 | Fredy | 8 nov., 12:17 p. m. (#57) | Se completaron en el PR #71 junto con las micro-optimizaciones |
| HU05-T1 Capa de datos del listado de coleccionistas | 3 | 4 | Eduard | 8 nov., 8:55 a. m. (#54) | Primera historia integrada del sprint |
| HU05-T2 Pantalla del listado de coleccionistas | 5 | 6 | Eduard | 8 nov., 8:55 a. m. (#54) | |
| HU05-T3 Pruebas de la HU05 | 3 | 4 | Eduard | 8 nov., 8:55 a. m. (#54) | |
| HU06-T1 Capa de datos del detalle de un coleccionista | 5 | 5 | Felipe | 8 nov., 7:41 p. m. (#58) | El backend no trae el nombre del álbum en la colección; tocó una segunda llamada |
| HU06-T2 Pantalla de detalle del coleccionista | 7 | 7 | Felipe | 8 nov., 7:41 p. m. (#58) | En el mismo PR se corrigió la `BASE_URL`, que había quedado apuntando a otro puerto |
| HU06-T3 Pruebas de la HU06 | 4 | 4 | Felipe | 8 nov., 7:41 p. m. (#58) | |
| **Total** | **58** | **61** | | | |

### 2.2 Manejo de recursos (issue padre #61)

| Issue | Tarea | Horas estimadas | Horas reales | Responsable planeado | Quién la cerró | Terminada | Comentario |
|---|---|---|---|---|---|---|---|
| #62 | Refactor común e hilos | 4 | ✏️ | Felipe | Felipe | 12 nov., 7:20 p. m. (#68) | Se integró primero, como se recomendó en la reunión 6 |
| #63 | Micro-optimizaciones y memoria: HU06 | 2 | ✏️ | Felipe | Felipe | 12 nov., 8:16 p. m. (#69) | |
| #63 | Micro-optimizaciones y memoria: HU05 (y HU01, HU02) | 2 | ✏️ | Eduard (HU05) y Sebastián (HU01 y HU02) | Eduard | 12 nov., 10:09 p. m. (#70) | HU01 y HU02 eran de Sebastián y las hizo Eduard en el mismo PR |
| #63 | Micro-optimizaciones y memoria: HU04 | 2 | ✏️ | Fredy | Fredy | 14 nov., 7:47 p. m. (#71) | |
| #63 | Micro-optimizaciones y memoria: HU03 y transversales | 2 | ✏️ | Sebastián | Eduard | 15 nov., 6:19 a 6:26 a. m. (#72 a #76) | Cinco PR abiertos el sábado a las 11:44 p. m. e integrados el domingo de madrugada |
| #64 | Perfilamiento en D1 | 4 | ✏️ | Eduard | Eduard | 15 nov., 8:32 p. m. (cierre del issue) | |
| #65 | Perfilamiento en D2 | 4 | ✏️ | Fredy | Fredy | 15 nov., 7:08 p. m. (cierre del issue) | |
| #66 | Perfilamiento en D3 | 4 | ✏️ | Sebastián | Sebastián | 15 nov., 9:12 p. m. (cierre del issue) | |
| #67 | Regresión, wiki y release `v2.0.0` | 6 | ✏️ | Eduard | Eduard | 15 nov., 8:32 p. m. (cierre del issue) | El release ya estaba publicado desde las 12:24 p. m. |
| | **Total** | **30** | ✏️ | | | | |

## 3. Gráfica de velocidad (*burn down*)

![Burn down del Sprint 2](imagenes/burndown-sprint-2.png)

La gráfica tiene las 88 horas de las tareas con issue (58 de las historias y 30 del manejo de recursos) y los 12 puntos. La línea punteada oscura es lo ideal: bajar parejo durante los 14 días. La línea gris clara es lo que planeamos en el [cronograma](Sprint-2#5-cronograma): las cuatro historias el 8 de noviembre y el manejo de recursos el 15. La línea azul es lo que de verdad quedaba pendiente al final de cada día. El script para generarla es `imagenes/burndown-sprint-2.py`.

| Día | Ideal (horas) | Real (horas) | Ideal (puntos) | Real (puntos) | Qué pasó |
|---|---|---|---|---|---|
| 2 nov. (lunes) | 88,0 | 88 | 12,0 | 12 | Reunión 5: planeación del Sprint 2 ([Acta W5](Acta-semana-5)) |
| 3–7 nov. | 81,2 → 54,2 | 88 | 11,1 → 7,4 | 12 | Coevaluación (3 nov.), retrospectiva del Sprint 1 (5 nov.), control de avances (7 nov.). Desarrollo en ramas *feature*, sin integrar nada |
| 8 nov. (domingo) | 47,4 | 30 | 6,5 | 0 | Se integran #54, #56, #57 y #58 (HU05, HU03, HU04 y HU06, 58 h); release `v1.1.0` |
| 9–11 nov. | 40,6 → 27,1 | 30 | 5,5 → 3,7 | 0 | Reunión 6: reparto de #61 a #67 ([Acta W6](Acta-semana-6)); consulta al docente sobre los dispositivos (11 nov.) |
| 12 nov. (jueves) | 20,3 | 22 | 2,8 | 0 | Se integran #68 (refactor e hilos), #69 y #70 (micro-optimizaciones de HU06, HU05, HU01 y HU02) |
| 13 nov. | 13,5 | 22 | 1,8 | 0 | Sin integraciones |
| 14 nov. (sábado) | 6,8 | 20 | 0,9 | 0 | Se integra #71 (HU04) |
| 15 nov. (domingo) | 0 | 0 | 0 | 0 | Se integran #72 a #76; se cierran #64, #65, #66 y #67; release `v2.0.0` |

**Qué muestra la gráfica.** Comparada con la del Sprint 1, que se quedó plana 12 días y cayó toda el último, esta vez la línea real baja en cuatro días distintos (8, 12, 14 y 15 de noviembre) y la de puntos llega a cero a mitad del sprint, una semana antes del cierre. Eso es lo que buscábamos con la acción 4 del Sprint 1. Pero la forma sigue siendo de escalones grandes: los primeros seis días no se integró nada y después el 66 % de las horas (58 de 88) se cerró el domingo 8, y otro 23 % (20 de 88) el domingo 15. En la segunda semana la línea real anduvo cerca de la ideal entre el 11 y el 12 de noviembre, pero se volvió a separar el 13 y el 14.

## 4. Cómo nos fue

**La estimación.** El alcance otra vez lo estimamos bien: 12 puntos comprometidos y 12 entregados, y la velocidad subió de 8 a 12 puntos. En las tareas de las historias nos fue mucho mejor que en el Sprint 1: estimamos 58 horas y gastamos 61 (un 5 % más, todo en HU05), cuando en el Sprint 1 nos pasamos cerca de un 10 %. Ya conocíamos la arquitectura y las herramientas y cada historia de consulta se parecía a las del Sprint 1. ✏️ Lo que más se nos fue de las manos fue el manejo de recursos: el perfilamiento en tres dispositivos, aprender a usar el Profiler, `dumpsys` y LeakCanary, y montar el emulador con API 22 (Fredy tuvo problemas para crearlo, ver [Acta W6](Acta-semana-6)). Esas horas reales las confirmamos en la sesión.

**La carga.** La carga no quedó pareja desde la planeación: en la sección 4.3 de [Sprint 2](Sprint-2#43-carga-del-sprint-por-integrante) Sebastián tenía 25 horas con 20 disponibles, Fredy y Felipe 22 con 20, y Eduard 17 con 20. Al final, las micro-optimizaciones de HU01, HU02 y HU03 que eran de Sebastián las hizo Eduard (PR #70 y #72), y eso no quedó registrado en el tablero, igual que pasó en el Sprint 1 con las tareas de HU02. Para el Sprint 3 no deberíamos aprobar un plan donde alguien tiene más horas de las que dijo tener.

**El ritmo.** Mejoramos, pero no lo suficiente. Las cuatro historias se integraron el 8 de noviembre, como estaba planeado, y por eso la primera entrega salió completa; el problema es que ese día era domingo, y el 15 también. El compromiso 1 del Sprint 1 (priorizar el trabajo entre semana) no se cumplió: el 89 % de las horas se cerró en esos dos domingos. Los PR #72 a #76 se abrieron el sábado 14 a las 11:44 p. m. y se integraron el domingo entre las 6:19 y las 6:26 a. m., uno tras otro. Lo bueno es que el release `v2.0.0` salió con más de 11 horas de margen, y no con hora y media como en el Sprint 1.

**Revisión cruzada.** Aquí sí cumplimos: ninguno de los 15 pull requests del sprint (#54 a #78) lo integró su autor, cuando en el Sprint 1 fueron cuatro. Lo que falta es que la revisión deje rastro: en ninguno de esos PR hay comentarios de revisión, así que no se ve qué se revisó.

***Squash and merge*.** Seguimos sin cumplirlo. Todos los PR del Sprint 2 se integraron con *merge commit*, igual que en el Sprint 1, aunque lo pusimos como regla en el [Acta W5](Acta-semana-5), en la [planeación del Sprint 2](Sprint-2#7-reglas-de-integración-gitflow) y está en la rúbrica. Como ya van dos sprints, no basta con recordarlo: hay que dejar habilitada en el repositorio solo la opción de *squash*.

**Defectos.** En el Sprint 2 no se reportaron defectos como issues. Los ajustes que salieron durante el trabajo, como la prueba E2E de artistas que había que actualizar después de HU04 (PR #76) y la `BASE_URL` de HU06 (corregida en el mismo PR #58), se resolvieron dentro de las mismas tareas. En el Sprint 3, con las pruebas de reconocimiento y la revisión de accesibilidad, es más probable que aparezcan fallas, así que cada una se reporta como issue apenas se encuentre.

**Tablero.** Mejoró bastante. Las tareas de las historias se cerraron el mismo día en que se integró su PR, y el manejo de recursos se organizó con un issue padre (#61) y seis *sub-issues* con responsable. La parte que falta es la que ya dijimos: cuando alguien termina una tarea que no era suya, hay que cambiar el responsable en el tablero.

**Documentación.** La documentación por historia se volvió a quedar atrás: en el [Acta W6](Acta-semana-6) solo HU05 estaba documentada y las otras tres quedaron como compromiso para el 15 de noviembre. En la wiki, entre el 2 y el 15 de noviembre, Eduard hizo 20 commits, Fredy 9, Felipe 3 y Sebastián 2. Está mejor repartido que en el Sprint 1, pero la estructura y el cierre de las páginas siguen en una sola persona.

**Reuniones.** Las dos reuniones de planeación (2 y 9 de noviembre), la retrospectiva del Sprint 1 (5 de noviembre) y el control de avances del 7 de noviembre se hicieron en las fechas acordadas y con los cuatro, que era lo más votado en «Dejar de hacer» del Sprint 1. Además, llevar a clase la duda de los dispositivos físicos nos evitó perfilar con celulares que no teníamos.

## 5. Seguimiento de los compromisos y acciones del Sprint 1

**Compromisos de todo el equipo**

| N.º | Compromiso | ¿Se cumplió? | Evidencia | Qué hacemos ahora |
|---|---|---|---|---|
| 1 | Priorizar el trabajo entre semana y no el fin de semana | No | El 89 % de las horas se cerró el 8 y el 15 de noviembre, los dos domingos del sprint | Acciones 1 y 2 del Sprint 3 |
| 2 | Mantener actualizadas las tareas e historias | Parcialmente | Las tareas se cerraron al integrar su PR, pero el cambio de responsable de las micro-optimizaciones de HU01 a HU03 no quedó en el tablero | Acción 5 del Sprint 3 |
| 3 | Participar en los espacios de alineación y trabajo | Sí | Actas 5 y 6 con los cuatro asistentes; retrospectiva y control de avances en sus fechas | Lo mantenemos |

**Acciones de mejora**

| N.º | Acción | ¿Se cumplió? | Evidencia | Qué hacemos ahora |
|---|---|---|---|---|
| 1 | Que todos participemos en la organización de las reuniones | ✏️ | ✏️ quién agendó cada reunión | ✏️ |
| 2 | Programar y confirmar con tiempo las reuniones | Sí | Las reuniones 5 y 6 y la retrospectiva quedaron agendadas desde la reunión anterior | La mantenemos |
| 3 | Revisar antes de cada reunión las actividades y los objetivos | Sí | Las actas 5 y 6 tienen objetivo y agenda | La mantenemos |
| 4 | Dar prioridad a los entregables durante la semana | Parcialmente | La gráfica baja en cuatro días, pero el 89 % de las horas cayó en domingo | Acción 1 del Sprint 3 |
| 5 | Compartir los avances durante toda la semana | Parcialmente | Hubo integraciones el 12 de noviembre (jueves), pero entre el 2 y el 7 no se integró nada | Acción 2 del Sprint 3 |
| 6 | Que todos revisemos los entregables | Parcialmente | Ningún PR lo integró su autor, pero ningún PR tiene comentarios de revisión | Acción 3 del Sprint 3 |
| 7 | Responder dentro de las 8 horas | ✏️ | ✏️ | ✏️ |

## 6. Estrella de mar, valoración y coevaluación

✏️ Imagen del tablero: `![Estrella de mar del Sprint 2](imagenes/estrella-de-mar-sprint-2.png)` y, como en el Sprint 1, una tabla por categoría (Comenzar a hacer, Hacer más, Seguir haciendo, Hacer menos y Dejar de hacer) con integrante, nota y votos.

✏️ Resumen de lo más votado.

**Coevaluación.** Cada integrante diligenció la coevaluación de la iteración 2 de sus tres compañeros en el formulario de Uniandes el ✏️ de noviembre. La de la iteración 3 se hace en la semana 8.

## 7. Acciones de mejora para el Sprint 3

✏️ Ajustar con lo que salga de la estrella de mar.

| N.º | Problema | Acción | Responsable | Plazo | Cómo sabremos que funcionó |
|---|---|---|---|---|---|
| 1 | El trabajo se cierra el domingo | Cada historia tiene una fecha interna de integración entre semana (ver [cronograma del Sprint 3](Sprint-3)) y el domingo solo queda para el release | Todos | Sprint 3 | En la gráfica del Sprint 3 menos de la mitad de las horas se cierran en domingo |
| 2 | Seis días sin integrar nada al inicio del sprint | Abrir el PR apenas haya una parte que funcione (capa de datos, pantalla o pruebas), sin esperar a tener la historia completa | Todos | Sprint 3 | Hay al menos un PR integrado a `develop` antes del jueves de cada semana |
| 3 | La revisión de los PR no deja rastro | Quien revisa deja al menos un comentario o una aprobación en GitHub antes de integrar | Todos | Sprint 3 | Todos los PR del Sprint 3 tienen una revisión registrada |
| 4 | Los PR se integran con *merge commit* | Dejar habilitado en el repositorio solo *squash and merge* (Settings → General → Pull Requests) | ✏️ quien tenga permisos de administrador | Miércoles 18 de noviembre | El historial de `develop` del Sprint 3 no tiene commits «Merge pull request» de ramas *feature*. **Comprobado el 21 de noviembre de 2026** con `gh api`: solo *squash and merge* está habilitado (`allow_squash_merge` verdadero; `allow_merge_commit` y `allow_rebase_merge` falsos) y el historial de `develop` desde el #117 no tiene commits de merge |
| 5 | Tareas que hace otra persona sin dejarlo registrado | Si alguien toma una tarea de otro, cambia el responsable del issue el mismo día | Todos | Sprint 3 | Los responsables de los issues coinciden con los autores de los PR |
| 6 | Con reconocimiento y accesibilidad van a aparecer fallas nuevas | Todo defecto que encontremos (pruebas E2E, reconocimiento, accesibilidad o perfilamiento) se abre como issue con la etiqueta `bug`, la historia y el milestone Sprint 3 | Todos | Sprint 3 | Hay issues de defectos del Sprint 3 y cada uno enlaza el PR que lo corrige |
| 7 | Planes con más horas de las disponibles | Ninguna persona queda con más horas de las que declaró en la reunión de planeación | Todos | Planeación del Sprint 3 | La tabla de carga del Sprint 3 no tiene a nadie por encima de sus horas disponibles |
