# Retrospectiva del Sprint 1 (iteración 1)

**Fecha de la sesión:** jueves 5 de noviembre de 2026, 17:30 (acordada en la reunión de la semana 5, ver [Acta W5](Acta-semana-5))  
**Técnica:** estrella de mar, hecha en Miro (la misma del [Inception](Retrospectiva-Inception), para poder comparar)  
**Sprint evaluado:** Sprint 1, del 19 de octubre al 1 de noviembre de 2026 · HU01 y HU02 (8 puntos)  
**Participantes:** los cuatro integrantes del equipo  
**Tablero:** [Retrospectiva-Móviles-Iteración-1 en Miro](https://miro.com/app/board/uXjVERU8FLI=/?share_link_id=845484552674) (solo lectura)

En esta página comparamos lo que estimamos para el Sprint 1 con lo que realmente pasó, mostramos la gráfica de velocidad (*burn down*), escribimos la reflexión del equipo, revisamos si cumplimos las acciones de mejora del Inception y dejamos los compromisos y acciones que acordamos para el Sprint 2.

> **Fuente de los datos.** La comparación entre lo planeado y lo real sale del historial del repositorio (fechas de integración de cada pull request a `develop`) y de la [revisión final del Sprint 1](Sprint-1). La estrella de mar, los votos, los compromisos y las acciones salen del tablero de Miro. El esfuerzo real es una estimación a alto nivel del equipo.

---

## 1. Lo planeado frente a lo entregado

| Aspecto | Planeado | Real | Diferencia |
|---|---|---|---|
| Historias | HU01 y HU02 | HU01 y HU02 terminadas e integradas | Ninguna |
| Puntos | 8 | 8 | 0 (velocidad del Sprint 1 = **8 puntos**) |
| Horas de tareas del backlog | 42 (8 tareas) | ≈ 46 (estimación a alto nivel del equipo) | ≈ +10 % |
| Horas totales del sprint (backlog + otras tareas) | 53 | ≈ 58 (estimación a alto nivel del equipo) | ≈ +10 % |
| Escenarios Espresso | Mínimo 3 por historia (6) | 16 (9 de HU01 y 7 de HU02) | +10 |
| Ejecución en Android 5.1 y reciente | Sí | Sí: 17 de 17 en API 22 y 17 de 17 en API 37 | – |
| Defectos encontrados | – | 3 (#44, #45 y #51), todos cerrados al cierre | – |
| Release `v1.0.0` y APK | 1 de noviembre | 1 de noviembre a las 10:30 p. m. (PR #49 y #50) | Se entregó con hora y media de margen |
| Fecha interna (acción 3: integrar un día antes) | 31 de octubre | 2 de 8 tareas integradas el 31 de octubre; 6 de 8 el 1 de noviembre | No se cumplió |

## 2. Estimación por tarea

Una tarea cuenta como terminada cuando su pull request se integra a `develop`.

| Tarea | Horas estimadas | Responsable planeado | Quién la cerró (según el PR) | Integrada a `develop` | Comentario |
|---|---|---|---|---|---|
| HU01-T1 Configuración base | 4 | Fredy | Fredy (base, 15 oct.) y Eduard (cierre de configuración en #43) | 1 nov., 3:22 p. m. (#43) | La base se subió antes del sprint; minSdk 21, `.idea` y la configuración final se cerraron el último día |
| HU01-T2 Navegación y estilos | 4 | Javier | Javier | 31 oct., 1:06 p. m. (#39) | El código estaba en su rama desde el 25 oct.; el PR esperó revisión 6 días |
| HU01-T3 Capa de datos del catálogo | 5 | Javier | Javier | 31 oct., 1:06 p. m. (#40) | Igual que T2 |
| HU01-T4 Pantalla del catálogo | 8 | Sebastián | Sebastián (#41) y Eduard (estados en #43) | 1 nov., 9:01 a. m. (#41) | |
| HU01-T5 Pruebas de la HU01 | 5 | Eduard | Eduard | 1 nov., 3:22 p. m. (#43) | |
| HU02-T1 Capa de datos del detalle | 4 | Eduard | Sebastián | 1 nov., 11:20 a. m. (#42) | Cambio de responsable no registrado en el tablero |
| HU02-T2 Pantalla de detalle | 8 | Fredy | Sebastián (#42) y Eduard (estado de error en #46) | 1 nov., 5:21 p. m. (#46) | Cambio de responsable no registrado en el tablero |
| HU02-T3 Pruebas de la HU02 | 4 | Sebastián | Fredy | 1 nov., 9:06 p. m. (#48) | Cambio de responsable no registrado en el tablero |
| **Total** | **42** | | | | |

**Esfuerzo real.** A alto nivel, el equipo estima que el tiempo invertido fue cerca de un 10 % mayor al planeado (unas 46 h frente a las 42 estimadas para las tareas del backlog). La diferencia se debe a la curva de aprendizaje con el lenguaje y las herramientas de desarrollo de Android.

## 3. Gráfica de velocidad (*burn down*)

![Burn down del Sprint 1](imagenes/burndown-sprint-1.png)

La línea punteada es el avance ideal: quemar las 42 horas (u 8 puntos) de manera pareja durante los 14 días del sprint. La línea azul es lo que realmente quedaba pendiente al final de cada día.

| Día | Ideal (horas) | Real (horas) | Ideal (puntos) | Real (puntos) | Qué pasó |
|---|---|---|---|---|---|
| 19 oct. | 42,0 | 42 | 8,0 | 8 | Planeación del Sprint 1 (reunión de la semana 3) |
| 20–24 oct. | 38,8 → 25,8 | 42 | 7,4 → 4,9 | 8 | Diseño arquitectónico y estrategia de pruebas en la wiki (fuera del backlog de horas) |
| 25 oct. | 22,6 | 42 | 4,3 | 8 | HU01-T2 y T3 subidas a ramas *feature*, sin PR integrado |
| 26–30 oct. | 19,4 → 6,5 | 42 | 3,7 → 1,2 | 8 | Reunión de la semana 4; desarrollo en ramas, sin integraciones |
| 31 oct. | 3,2 | 33 | 0,6 | 8 | Se integran #39 y #40 (HU01-T2 y T3, 9 h) |
| 1 nov. | 0 | 0 | 0 | 0 | Se integran #41, #42, #43, #46 y #48; HU01 y HU02 terminadas; release `v1.0.0` |

**Lectura de la gráfica.** La línea real se queda plana 12 días y cae casi toda el último día: el 79 % de las horas del backlog (33 de 42) y el 100 % de los puntos se cerraron el 1 de noviembre. Es la forma típica de «palo de hockey»: el trabajo sí se hacía (había commits en ramas *feature* desde el 25 de octubre), pero no se integraba ni se movía en el tablero, así que el avance no era visible y los riesgos (por ejemplo, el permiso de red local de Android 17 o la excepción de Glide) aparecieron al final.

## 4. Reflexión sobre la estimación y el comportamiento del equipo

**Sobre la estimación.** Estimamos bien el **alcance**: comprometimos 8 puntos y entregamos 8, con más escenarios de prueba de los pedidos. Lo que no estimamos bien fue el **esfuerzo oculto** de trabajar con Android por primera vez: configurar emuladores (API 22 y 37), el permiso `ACCESS_LOCAL_NETWORK` de Android 17, la excepción de Glide al destruirse la actividad, los certificados HTTPS de Android 5.1 y la falta de memoria al tener dos emuladores abiertos. Ninguna de esas tareas estaba en el backlog. El resultado fue que el tiempo invertido superó en cerca de un 10 % al estimado (ver sección 2), por la curva de aprendizaje en el lenguaje y las herramientas de Android. Para el Sprint 2 esperamos que la estimación sea más ajustada, porque el equipo ya tiene ese conocimiento.

**Sobre el ritmo.** El trabajo se concentró en el último día (ver *burn down*) y el equipo lo reconoció en la estrella de mar: la nota más votada de «Hacer menos» (4 votos) fue *realizar la entrega principalmente los fines de semana*, y otra nota del mismo grupo pide *priorizar las entregas para no dejarlas para última hora*. Según las notas del equipo, las causas fueron que se dejó código terminado en ramas sin abrir el pull request, que se ejecutaron actividades sin alineación previa y que las dependencias entre tareas se resolvieron tarde («avisar y resolver temprano las dependencias entre tareas»).

**Sobre las reuniones.** La nota más votada de «Dejar de hacer» (4 votos, todo el equipo) fue *acordar reuniones y no hacerlas al final*. Al mismo tiempo, la *reunión semanal para alinearnos*, las *sesiones de alineación* y la *comunicación continua* aparecen como cosas que valoramos. El problema no es hacer reuniones, sino coordinarlas con anticipación y llegar preparados.

**Sobre la distribución.** Tres tareas las terminó alguien distinto al responsable planeado (HU02-T1, T2 y T3) y varias se cerraron entre dos personas. Esto ayudó a entregar a tiempo, pero no quedó registrado en el tablero ni en la wiki. En el tablero de Miro, la nota *dividir una HU y cada uno hacer una parte* quedó en «Dejar de hacer», y por eso en el Sprint 2 cada integrante se encarga de una historia completa (decisión del [Acta W5](Acta-semana-5)). También salieron dos notas sobre el tablero de tareas: *actualización de los estados de las tareas* y *actualizar los estados para saber en qué parte va el desarrollo de cada HU*, en «Hacer más».

**Sobre la calidad y los pull requests.** El equipo quiere conservar la verificación de los entregables mediante pruebas (dos notas en «Seguir haciendo»), los pull requests con descripción, pruebas y notas para quien depende del código (2 votos) y la revisión cruzada entre integrantes (dos notas en «Comenzar a hacer»). Esto coincide con los datos: usamos `main`, `develop`, ramas *feature* y *release* y todos los integrantes abrieron al menos un PR, pero ningún PR se integró con *squash and merge* (todos con *merge commit*) y algunos los integró su propio autor (#48, #49, #50 y #52).

**Qué cambiamos para el Sprint 2.** Quedaron tres compromisos de todo el equipo (entregar durante la semana, mantener el tablero actualizado y participar en los espacios de alineación) y acciones concretas para los dos problemas más votados: reuniones al final y entregas en fin de semana (ver sección 8).

## 5. Seguimiento de las acciones del Inception

| N.º | Acción acordada | ¿Se cumplió? | Evidencia | Qué hacemos ahora |
|---|---|---|---|---|
| 1 | Mover cada tarjeta del tablero al cambiar de estado | Parcial; por eso persiste en esta retrospectiva | Las tareas de HU02 no reflejaban el cambio de responsable; se movieron a *Done* al cierre. En Miro, el equipo puso *actualizar los estados de las tareas* en «Hacer más» y lo convirtió en compromiso | Compromiso 2 y acción de mejora sobre el tablero (sección 7) |
| 2 | Declarar cada lunes las horas disponibles | Cumplida | Confirmado por el equipo en la retrospectiva | Se mantiene como práctica de la planeación semanal |
| 3 | Integrar a `develop` un día antes de la entrega | No; se vuelve a considerar | 6 de 8 tareas se integraron el 1 de noviembre. En Miro, *realizar la entrega principalmente los fines de semana* fue la nota más votada de «Hacer menos» (4 votos) | Compromiso 1 y acciones sobre entregas durante la semana (sección 7) |
| 4 | PR pequeños, revisados en máximo 12 h, con *squash and merge* | Parcial: se tuvo un PR por HU | Hubo PR para cada historia y revisor en la mayoría, pero #39/#40 esperaron 6 días, ninguno usó *squash* y #48, #49, #50 y #52 los integró su autor. En Miro, *dejar código terminado en ramas sin abrir el PR* quedó en «Dejar de hacer» (2 votos) | *Squash and merge* y no integrar el propio PR, decididos en el [Acta W5](Acta-semana-5) |
| 5 | Responder en 8 h y reunión corta los jueves | Parcial: la reunión del jueves de la última semana no se dio | En Miro, *comunicación continua* y *reunión semanal para alinearnos* quedaron en «Hacer más» y «Seguir haciendo»; salió la acción *respuestas oportunas a las solicitudes de la semana* | Acción de respuestas oportunas (sección 7) |
| 6 | Repartir la escritura de la wiki | Parcial: las partes no relacionadas con el desarrollo siguieron centralizadas en una sola persona | Commits de la wiki: Eduard 24, Sebastián 10, Fredy 5, Javier 4 | Cada quien documenta su historia en la wiki del Sprint 2 ([Acta W5](Acta-semana-5)) |

## 6. Estrella de mar del Sprint 1

La hicimos en Miro con las mismas cinco categorías del Inception (en el tablero aparecen en inglés). Cada integrante escribió sus notas en un color y después las leímos, las agrupamos y votamos. Los votos son los círculos de colores y no identifican a una persona.

| Categoría en la wiki | Categoría en Miro |
|---|---|
| Comenzar a hacer | Start |
| Hacer más | More of |
| Seguir haciendo | Keep doing |
| Hacer menos | Less of |
| Dejar de hacer | Stop |

![Estrella de mar del Sprint 1](imagenes/estrella-de-mar-sprint-1.png)

*Cada color de nota es un integrante: verde, Eduard; rosado, Sebastián; amarillo, Fredy; azul, Felipe.*

### Notas por integrante

**Comenzar a hacer**

| Integrante | Nota | Votos |
|---|---|---|
| Felipe (@jframirezp) | Revisión cruzada | 1 |
| Eduard (@EduardVillamilUA) | Revisión cruzada o verificación de equipo | 0 |
| Sebastián (@sguerrero3) | Realizar la documentación a medida que se realiza el trabajo, no todo al final | 2 |
| Fredy (@fredy-alberto-varonguzman) | Sin notas en esta categoría | – |

**Hacer más**

| Integrante | Nota | Votos |
|---|---|---|
| Eduard (@EduardVillamilUA) | Sesiones de alineación | 0 |
| Eduard (@EduardVillamilUA) | Comunicación continua | 2 |
| Felipe (@jframirezp) | Comunicación continua en caso de estancamientos | 0 |
| Sebastián (@sguerrero3) | Actualización de los estados de las tareas | 0 |
| Felipe (@jframirezp) | Actualizar los estados para saber en qué parte va el desarrollo de cada HU | 0 |
| Fredy (@fredy-alberto-varonguzman) | Avisar y resolver temprano las dependencias entre tareas | 2 |

**Seguir haciendo**

| Integrante | Nota | Votos |
|---|---|---|
| Fredy (@fredy-alberto-varonguzman) | PR con descripción, pruebas y notas para quien depende del código | 2 |
| Sebastián (@sguerrero3) | Reunión semanal para alinearnos | 2 |
| Eduard (@EduardVillamilUA) | Calidad de los entregables y verificación | 0 |
| Felipe (@jframirezp) | Calidad de los trabajos entregados verificados mediante pruebas | 0 |

**Hacer menos**

| Integrante | Nota | Votos |
|---|---|---|
| Sebastián (@sguerrero3) | Realizar la entrega principalmente los fines de semana | 4 |
| Eduard (@EduardVillamilUA) | Diseños o especificaciones preliminares muy elaboradas | 0 |
| Felipe (@jframirezp) | Priorizar las entregas para no dejarlas para última hora (tal como se escribió en el tablero; se entiende como dejar menos las entregas para última hora) | 0 |
| Fredy (@fredy-alberto-varonguzman) | Sin notas en esta categoría | – |

**Dejar de hacer**

| Integrante | Nota | Votos |
|---|---|---|
| Sebastián (@sguerrero3) | Acordar reuniones y no hacerlas al final | 4 |
| Fredy (@fredy-alberto-varonguzman) | Dejar código terminado en ramas sin abrir el PR | 2 |
| Felipe (@jframirezp) | Dividir una HU y cada uno hacer una parte | 0 |
| Eduard (@EduardVillamilUA) | Ejecutar actividades sin alineación previa | 0 |

### Lo que más votó el equipo

| Votos | Nota | Categoría |
|---|---|---|
| 4 | Acordar reuniones y no hacerlas al final | Dejar de hacer |
| 4 | Realizar la entrega principalmente los fines de semana | Hacer menos |
| 2 | Dejar código terminado en ramas sin abrir el PR | Dejar de hacer |
| 2 | Reunión semanal para alinearnos | Seguir haciendo |
| 2 | PR con descripción, pruebas y notas para quien depende del código | Seguir haciendo |
| 2 | Comunicación continua | Hacer más |
| 2 | Avisar y resolver temprano las dependencias entre tareas | Hacer más |
| 2 | Realizar la documentación a medida que se realiza el trabajo, no todo al final | Comenzar a hacer |
| 1 | Revisión cruzada | Comenzar a hacer |

Los dos temas con más votos (4 cada uno) fueron el uso de las reuniones y las entregas concentradas en el fin de semana. Sobre esos dos temas trabajamos las acciones de la sección 7.

## 7. Acciones de mejora para el Sprint 2

En el tablero de Miro, la sección «Decisiones» separa dos cosas: los **compromisos**, que son de voluntad de cada integrante y no requieren coordinar acciones, y las **acciones de mejora**, que se implementan en el siguiente sprint.

### Compromisos de todo el equipo

| N.º | Compromiso |
|---|---|
| C1 | Priorizar la ejecución de las actividades de los entregables durante la semana y no el fin de semana. |
| C2 | Mantener actualizadas las tareas e historias de usuario. |
| C3 | Cumplir con la participación en los espacios de alineación y trabajo. |

### Acciones de mejora

Las acciones salieron de los dos temas más votados (4 votos cada uno). En Miro no se asignó responsable ni plazo; las acciones aplican a todo el equipo durante el Sprint 2, y el indicador es el que usaremos para revisarlas.

| N.º | Problema (votos) | Acción acordada | Responsable | Plazo | Cómo sabremos que funcionó |
|---|---|---|---|---|---|
| 1 | Acordar reuniones y no hacerlas al final (4) | Involucrar a todos los integrantes en la organización de los espacios | Todos | Sprint 2 | Cada reunión la propone o agenda un integrante distinto |
| 2 | Ídem | Programar y confirmar con anticipación la participación en los espacios | Todos | Sprint 2 | Cada reunión se agenda y se confirma antes de realizarse, no el mismo día |
| 3 | Ídem | Revisar antes de cada sesión las actividades y los objetivos | Todos | Sprint 2 | Cada acta registra los objetivos de la reunión y quién los revisó antes |
| 4 | Realizar la entrega principalmente los fines de semana (4) | Dar prioridad a la ejecución de los entregables durante la semana | Todos | Sprint 2 | La gráfica de velocidad del Sprint 2 baja en varios días distintos, no solo el último |
| 5 | Ídem | Compartir avances continuamente durante la semana | Todos | Sprint 2 | Hay avances visibles (commits, PR o tablero) en cada semana del sprint |
| 6 | Ídem | Revisión integral de los entregables por parte de todos los integrantes | Todos | Sprint 2 | Cada entregable tiene la revisión de al menos otro integrante antes de entregarse |
| 7 | (Sin votos) | Respuestas oportunas a las solicitudes o actividades solicitadas en la semana | Todos | Sprint 2 | Las solicitudes en el grupo se responden dentro de lo acordado en el contrato (8 horas) |

> Las columnas «Responsable», «Plazo» y el indicador de la acción 7 no están en el tablero de Miro; son la forma en que proponemos hacer seguimiento y se pueden ajustar. El tablero ubica la acción 7 junto al grupo de entregas de fin de semana.

### Decisiones ya tomadas en la planeación del Sprint 2

Estas decisiones del [Acta W5](Acta-semana-5) responden a lo que mostraron los datos del Sprint 1 y complementan las acciones anteriores:

| Decisión | Responde a |
|---|---|
| Cada integrante hace una historia completa (datos, pantalla y pruebas) en una rama *feature* | *Dividir una HU y cada uno hacer una parte* (Dejar de hacer) y las entregas concentradas al final |
| Pull requests con *squash and merge* y nadie integra su propio PR | Acción 4 del Inception (PR sin *squash* y PR integrados por su autor) |
| Las pruebas de una historia las revisa alguien distinto a quien hizo la pantalla | *Revisión cruzada* (Comenzar a hacer) |
| Control de avances e impedimentos el sábado 7 de noviembre y planeación el lunes 9 | *Avisar y resolver temprano las dependencias entre tareas* |
| Cada quien documenta su historia en la wiki | *Realizar la documentación a medida que se realiza el trabajo* |

### Propuestas pendientes de confirmar

Salen de los datos del Sprint 1, pero no estaban en el tablero; el equipo decide si las adopta.

| Propuesta | Para qué |
|---|---|
| Revisar los PR en máximo 24 h y avisar en el grupo si nadie lo revisa | #39 y #40 esperaron 6 días |
| Reasignar la tarea en el tablero el mismo día que cambia el responsable | HU02-T1, T2 y T3 las cerró otra persona |
| Incluir en la estimación una tarea de «configuración y entorno» cuando haya tecnología nueva (perfilador, celulares físicos) | El esfuerzo oculto de Android del Sprint 1 |

## 8. Cómo se generó la gráfica

La imagen se hizo con Python y Matplotlib a partir de la tabla de la sección 3. Para regenerarla, cambiar las listas `real_h` y `real_p` (valores al final de cada día, del 19 de octubre al 1 de noviembre):

```python
real_h = [42]*12 + [33, 0]   # horas restantes
real_p = [8]*13 + [0]        # puntos restantes
```
