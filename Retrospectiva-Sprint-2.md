# Retrospectiva del Sprint 2 (iteración 2)

**Fecha:** martes 17 de noviembre de 2026, 18:00 (el [Acta W7](Acta-semana-7) la había programado para el miércoles 18)  
**Técnica:** estrella de mar en Miro, la misma del [Sprint 1](Retrospectiva-Sprint-1)  
**Sprint evaluado:** Sprint 2, del 2 al 15 de noviembre de 2026 (HU03 a HU06, 12 puntos, más el manejo de recursos de la iteración)  
**Participantes:** Sebastián, Felipe, Fredy y Eduard  
**Tablero:** [Estrella de mar en Miro](https://miro.com/app/board/uXjVEMxMy7U=/)

Esta retrospectiva es de la iteración 2, pero la hicimos al inicio de la iteración 3 (semana 7), como pide el curso. Comparamos lo que estimamos para el Sprint 2 con lo que pasó, mostramos la gráfica de velocidad, revisamos los compromisos que salieron de la [retrospectiva del Sprint 1](Retrospectiva-Sprint-1#7-compromisos-y-acciones-de-mejora-para-el-sprint-2) y dejamos las acciones para el Sprint 3.

Todas las fechas y horas de esta página salen del historial de GitHub (fecha en que se integró cada pull request a `develop` y fecha de cierre de cada issue), en hora Colombia.

## 1. Lo planeado frente a lo entregado

| Aspecto | Planeado | Real | Diferencia |
|---|---|---|---|
| Historias | HU03, HU04, HU05 y HU06 | Las cuatro terminadas e integradas el 8 de noviembre | Ninguna. Se cumplió la meta interna de tenerlas en la primera semana |
| Puntos | 12 | 12 | 0 (velocidad del Sprint 2: **12 puntos**; en el Sprint 1 fue 8) |
| Horas de las tareas de las historias | 58 (12 tareas) | 61 | 3 h más (5 %), todas en HU05 |
| Horas del manejo de recursos (#62 a #67) | 30 | 45 | 15 h más (50 %), 13 de ellas en las micro-optimizaciones |
| Horas totales del sprint (sección 4.3 de [Sprint 2](Sprint-2#43-carga-del-sprint-por-integrante)) | 86 | 106 (61 + 45) | 20 h más (23 %). La gráfica de la sección 3 usa 88 h (58 + 30) porque solo suma las tareas con issue |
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
| #62 | Refactor común e hilos | 4 | 5 | Felipe | Felipe | 12 nov., 7:20 p. m. (#68) | Se integró primero, como se recomendó en la reunión 6 |
| #63 | Micro-optimizaciones y memoria: HU06 | 2 | 3 | Felipe | Felipe | 12 nov., 8:16 p. m. (#69) | |
| #63 | Micro-optimizaciones y memoria: HU05 (y HU01, HU02) | 2 | 9 | Eduard (HU05) y Sebastián (HU01 y HU02) | Eduard | 12 nov., 10:09 p. m. (#70) | HU01 y HU02 eran de Sebastián y las hizo Eduard en el mismo PR |
| #63 | Micro-optimizaciones y memoria: HU04 | 2 | 3 | Fredy | Fredy | 14 nov., 7:47 p. m. (#71) | |
| #63 | Micro-optimizaciones y memoria: HU03 y transversales | 2 | 6 | Sebastián | Eduard | 15 nov., 6:19 a 6:26 a. m. (#72 a #76) | Cinco PR abiertos el sábado a las 11:44 p. m. e integrados el domingo de madrugada |
| #64 | Perfilamiento en D1 | 4 | 5 | Eduard | Eduard | 15 nov., 8:32 p. m. (cierre del issue) | |
| #65 | Perfilamiento en D2 | 4 | 5 | Fredy | Fredy | 15 nov., 7:08 p. m. (cierre del issue) | |
| #66 | Perfilamiento en D3 | 4 | 5 | Sebastián | Sebastián | 15 nov., 9:12 p. m. (cierre del issue) | |
| #67 | Regresión, wiki y release `v2.0.0` | 6 | 4 | Eduard | Eduard | 15 nov., 8:32 p. m. (cierre del issue) | El release ya estaba publicado desde las 12:24 p. m. |
| | **Total** | **30** | **45** | | | | |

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

**La estimación.** El alcance otra vez lo estimamos bien: 12 puntos comprometidos y 12 entregados, y la velocidad subió de 8 a 12 puntos. En las tareas de las historias nos fue mucho mejor que en el Sprint 1: estimamos 58 horas y gastamos 61 (un 5 % más, todo en HU05), cuando en el Sprint 1 nos pasamos cerca de un 10 %. Ya conocíamos la arquitectura y las herramientas y cada historia de consulta se parecía a las del Sprint 1. En el manejo de recursos fue distinto: estimamos 30 horas y gastamos 45, 15 más (un 50 %). Casi todo está en las micro-optimizaciones (#63), que pasaron de 8 a 21 horas: las de HU05, HU01 y HU02 tomaron 9 en lugar de 2 (+7) y las de HU03 y transversales 6 en lugar de 2 (+4); las de HU06 y HU04 tomaron 3 cada una (+1). El perfilamiento se pasó poco (15 horas contra 12, una hora más por dispositivo), el refactor de hilos también (5 contra 4) y la regresión y el release `v2.0.0` fueron la única tarea por debajo de lo estimado (4 contra 6). Por eso el total del sprint quedó en 106 horas contra 86 planeadas. El bloque de HU05, HU01 y HU02 juntaba tres historias en una sola estimación de 2 horas. Aprender a usar el Profiler, `dumpsys` y LeakCanary y montar el emulador con API 22 (Fredy tuvo problemas para crearlo, ver [Acta W6](Acta-semana-6)) costó, pero por sí solo no explica la diferencia, porque el perfilamiento solo sumó 3 horas más de lo estimado.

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
| 1 | Priorizar el trabajo entre semana y no el fin de semana | No | El 89 % de las horas se cerró el 8 y el 15 de noviembre, los dos domingos del sprint | Acción A2 y ajuste R1 del Sprint 3 |
| 2 | Mantener actualizadas las tareas e historias | Parcialmente | Las tareas se cerraron al integrar su PR, pero el cambio de responsable de las micro-optimizaciones de HU01 a HU03 no quedó en el tablero | Compromiso C2 y ajuste R4 del Sprint 3 |
| 3 | Participar en los espacios de alineación y trabajo | Sí | Actas 5 y 6 con los cuatro asistentes; retrospectiva y control de avances en sus fechas | Lo mantenemos |

**Acciones de mejora**

| N.º | Acción | ¿Se cumplió? | Evidencia | Qué hacemos ahora |
|---|---|---|---|---|
| 1 | Que todos participemos en la organización de las reuniones | Parcialmente | Sebastián agendó cada reunión y Eduard escribió las actas 5 y 6 y la retrospectiva del Sprint 1 (historial de la wiki). La organización quedó en dos personas | Compromiso C1. En la estrella de mar salió «Preparación de todo el equipo para las reuniones de la semana» (sección 6) |
| 2 | Programar y confirmar con tiempo las reuniones | Sí | Las reuniones 5 y 6 y la retrospectiva quedaron agendadas desde la reunión anterior | La mantenemos |
| 3 | Revisar antes de cada reunión las actividades y los objetivos | Sí | Las actas 5 y 6 tienen objetivo y agenda | La mantenemos |
| 4 | Dar prioridad a los entregables durante la semana | Parcialmente | La gráfica baja en cuatro días, pero el 89 % de las horas cayó en domingo | Acción A2 del Sprint 3 |
| 5 | Compartir los avances durante toda la semana | Parcialmente | Hubo integraciones el 12 de noviembre (jueves), pero entre el 2 y el 7 no se integró nada | Ajuste R1 del Sprint 3 |
| 6 | Que todos revisemos los entregables | Parcialmente | Ningún PR lo integró su autor, pero ningún PR tiene comentarios de revisión | Acciones A3 y A4, compromiso C3 y ajuste R2 del Sprint 3 |
| 7 | Responder dentro de las 8 horas | Parcialmente | En la estrella de mar salieron siete notas sobre comunicación y pull requests lentos: trabajo hecho dos veces por falta de comunicación, comunicación y coordinación (2 votos), mejor comunicación, poca participación o retroalimentación (1 voto), revisar los PR el mismo día, avisar para aprobarlos rápido y PR mejor documentados (sección 6) | Compromiso C3 del Sprint 3 |

## 6. Estrella de mar, valoración y coevaluación

La hicimos en Miro el martes 17 de noviembre, con la misma dinámica del [Sprint 1](Retrospectiva-Sprint-1#6-estrella-de-mar): cada uno escribió sus notas en un color, las pusimos en común por turnos, juntamos las parecidas y después votamos con cinco votos por persona (20 en total). Los votos son los círculos de colores y no se asocian a ninguna persona; el color de las tarjetas de compromisos y acciones tampoco. En el tablero las categorías están en inglés: *Start* es «Comenzar a hacer», *More of* es «Hacer más», *Keep doing* es «Seguir haciendo», *Less of* es «Hacer menos» y *Stop* es «Dejar de hacer». El tablero está en [Miro](https://miro.com/app/board/uXjVEMxMy7U=/).

![Estrella de mar del Sprint 2](imagenes/estrella-de-mar-sprint-2.jpg)

*Azul, Eduard; rosado, Sebastián; verde, Felipe; amarillo, Fredy (en el Sprint 1 los colores eran otros).*

**Comenzar a hacer**

| Integrante | Nota | Votos |
|---|---|---|
| Sebastián | Realizar la documentación a medida que se realiza el trabajo, no todo al final | 3 |
| Eduard | Revisión integral de las actividades o entregables por parte de todo el equipo | 2 |
| Eduard | Preparación de todo el equipo para las reuniones de la semana | 1 |
| Fredy | Terminar los trabajos uno o dos días antes de la fecha límite | 0 |
| Felipe | Fecha interna de corte uno o dos días antes de la entrega | 0 |

**Hacer más**

| Integrante | Nota | Votos |
|---|---|---|
| Eduard | Comunicación y coordinación de actividades | 2 |
| Sebastián | Actualización de los estados de las tareas | 1 |
| Felipe | Revisar los PR más rápido, el mismo día si se puede | 0 |
| Eduard | Pull requests documentados con el detalle de lo que se está integrando | 0 |
| Fredy | Avisar para la aprobación rápida de los pull requests | 0 |
| Fredy | Mejor comunicación | 0 |

**Seguir haciendo**

| Integrante | Nota | Votos |
|---|---|---|
| Sebastián | Reunión semanal para alinearnos | 1 |
| Felipe | Cada uno lleva una historia completa de punta a punta | 1 |
| Eduard | Planeación inicial y distribución de actividades | 0 |
| Fredy | Planeación y distribución de actividades al inicio de la semana | 0 |
| Fredy | Una HU completa asignada a un integrante | 0 |

**Hacer menos**

| Integrante | Nota | Votos |
|---|---|---|
| Sebastián | Realizar la entrega principalmente los fines de semana | 3 |
| Eduard | Poca participación o retroalimentación del equipo | 1 |
| Eduard | Trabajo a medias o sin revisión | 0 |
| Felipe | Entregas a último momento | 0 |
| Fredy | Desarrollos desalineados, por ejemplo desarrollar antes de tener el diseño | 0 |

**Dejar de hacer**

| Integrante | Nota | Votos |
|---|---|---|
| Eduard | Falta de interés en la calidad o integridad de los entregables | 2 |
| Sebastián | Acordar reuniones y no hacerlas al final | 1 |
| Sebastián | Hacer trabajo dos veces por no tener comunicación | 1 |
| Eduard | Entregables a última hora | 1 |
| Felipe | Dejar compromisos del acta sin cerrar ni reprogramar | 0 |
| Eduard | Interesarse solo por el trabajo que le corresponde | 0 |
| Eduard | Tener una comunicación irónica o imponente | 0 |

**Lo más votado y lo que nos dice.** Los dos aspectos con más votos (3 cada uno) fueron dejar la entrega para el fin de semana y empezar a documentar a medida que se trabaja. Ninguno es nuevo: en el Sprint 1 ya habían salido con 4 y 2 votos, y la sección 1 lo confirma, con el 89 % de las horas cerradas en domingo y la documentación de tres historias aplazada hasta el último día ([Acta W6](Acta-semana-6)). Con 2 votos quedaron la revisión integral de los entregables, la falta de interés en la calidad y la comunicación y coordinación de actividades.

Hay temas que se repiten en varias notas aunque tengan pocos votos. El trabajo de último momento aparece en cuatro notas (entregables a última hora, entregas a último momento, terminar uno o dos días antes y fecha interna de corte). La comunicación aparece en otras cuatro (trabajo hecho dos veces por falta de comunicación, comunicación y coordinación, mejor comunicación y poca participación o retroalimentación). Y los pull requests en tres (revisarlos el mismo día, avisar para aprobarlos rápido y documentarlos mejor).

En «Seguir haciendo» hubo acuerdo: cuatro notas de tres personas distintas piden mantener una historia completa por integrante y la planeación al inicio de la semana. Así repartimos el Sprint 3 ([Acta W7](Acta-semana-7)). También hay una mejora frente al Sprint 1: «Acordar reuniones y no hacerlas al final» pasó de 4 votos a 1, lo que coincide con que las reuniones del Sprint 2 se hicieron en sus fechas (sección 4).

**Coevaluación.** Cada integrante diligenció la coevaluación de la iteración 2 de sus tres compañeros en el formulario de Uniandes el 16 de noviembre. La de la iteración 3 se hace en la semana 8.

## 7. Compromisos y acciones de mejora para el Sprint 3

Salen de las dos columnas de la derecha del tablero. Los compromisos no necesitan coordinar acciones: dependen de que cada uno los cumpla. Las acciones de mejora salen de la votación: los dos aspectos más votados (3 votos cada uno) y, además, la revisión de los entregables, que reunía dos notas de 2 votos con la misma idea («Revisión integral de las actividades o entregables» y «Falta de interés en la calidad o integridad de los entregables»).

### 7.1 Compromisos

| N.º | Compromiso | De dónde sale | Cómo lo revisamos al cierre del Sprint 3 |
|---|---|---|---|
| C1 | Mantener la reunión semanal de equipo para la alineación y la planeación | «Reunión semanal para alinearnos» (Seguir haciendo, 1 voto) | Actas de las semanas 7 y 8 con los cuatro asistentes |
| C2 | Mantener actualizados los estados de los issues asignados a cada integrante | «Actualización de los estados de las tareas» (Hacer más, 1 voto) | Cada issue se cierra cuando su PR entra a `develop` y el tablero coincide con el código |
| C3 | Estar atentos a los PR del equipo y revisarlos lo más pronto posible | «Revisar los PR más rápido» y «Avisar para la aprobación rápida de los PR» (Hacer más) | Tiempo entre la apertura y la integración de cada PR del Sprint 3, y ningún PR integrado por su autor |

### 7.2 Acciones de mejora

| N.º | Aspecto (votos) | Acción | Responsable | Plazo | Cómo sabremos que funcionó |
|---|---|---|---|---|---|
| A1 | Documentar a medida que se trabaja (3) | La documentación no se deja para el final: se construye durante la implementación, como parte del cierre de cada issue | Quien implementa cada historia | Sprint 3 | Cada historia del Sprint 3 tiene su diseño y su inventario de pruebas en la wiki cuando se integra su PR |
| A2 | Entregar el fin de semana (3) | La planeación permite terminar las actividades del entregable a más tardar el sábado; el domingo queda para revisar y publicar | Todos, en la reunión semanal | Cortes del 22 y del 29 de noviembre | Los PR de cada entrega quedan integrados a más tardar el sábado |
| A3 | Revisión y calidad de los entregables (2 + 2) | Cada integrante revisa los entregables completos antes de la entrega | Todos | Antes de cada corte | El acta de la semana registra la revisión de cada integrante antes de la entrega |
| A4 | Revisión y calidad de los entregables (2 + 2) | Todos ejecutan pruebas integrales sobre el entregable final | Todos | Antes del release `v3.0.0` | La regresión completa (API 22 y API 37) y la prueba del APK por cada integrante quedan registradas en la [estrategia de pruebas, sección 13](Estrategia-de-Pruebas-Sprint-3) |

### 7.3 Ajustes que salen del análisis de las secciones 1 a 4

Estos no salieron de la votación, sino de revisar el historial de GitHub para las secciones 1 a 4. Los dejamos porque atacan problemas que se ven en los datos.

| N.º | Problema | Ajuste | Responsable | Plazo | Cómo sabremos que funcionó |
|---|---|---|---|---|---|
| R1 | Seis días sin integrar nada al inicio del sprint | Abrir el PR apenas haya una parte que funcione (capa de datos, pantalla o pruebas), sin esperar a tener la historia completa | Todos | Sprint 3 | Hay al menos un PR integrado a `develop` antes del jueves de cada semana |
| R2 | La revisión de los PR no deja rastro | Quien revisa deja al menos un comentario o una aprobación en GitHub antes de integrar | Todos | Sprint 3 | Todos los PR del Sprint 3 tienen una revisión registrada |
| R3 | Los PR se integran con *merge commit* | Dejar habilitado en el repositorio solo *squash and merge* | Eduard | Miércoles 18 de noviembre | **Comprobado el 21 de noviembre de 2026** con `gh api`: solo *squash and merge* está habilitado y el historial de `develop` desde el #117 no tiene commits de merge. El #80 (HU07, 17 de noviembre) entró con *merge commit*, antes del cambio |
| R4 | Tareas que hace otra persona sin dejarlo registrado | Si alguien toma una tarea de otro, cambia el responsable del issue el mismo día | Todos | Sprint 3 | Los responsables de los issues coinciden con los autores de los PR |
| R5 | Planes con más horas de las disponibles | Nadie queda con más horas de las que declaró en la reunión de planeación | Todos | Planeación del Sprint 3 | La tabla de carga del Sprint 3 no tiene a nadie por encima de sus horas disponibles |
| R6 | Con reconocimiento, perfilamiento y revisión cruzada pueden aparecer fallas en código ya integrado | Se abre un issue `bug` (historia, severidad y milestone) para lo que cumple el criterio de la [estrategia, sección 9](Estrategia-de-Pruebas-Sprint-3): código de otro integrante o compartido, o una falla hallada en las pruebas del sprint. Lo que cada uno encuentra en su propia historia se corrige en la tarea y se documenta como hallazgo | Todos | Sprint 3 | Cada issue `bug` del Sprint 3 enlaza el PR que lo corrige |
