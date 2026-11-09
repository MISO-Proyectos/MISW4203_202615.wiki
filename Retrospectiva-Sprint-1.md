# Retrospectiva del Sprint 1 (iteración 1)

**Fecha:** jueves 5 de noviembre de 2026, 17:30 (ver [Acta W5](Acta-semana-5))  
**Técnica:** estrella de mar en Miro, la misma del [Inception](Retrospectiva-Inception)  
**Sprint evaluado:** Sprint 1, del 19 de octubre al 1 de noviembre de 2026 (HU01 y HU02, 8 puntos)  
**Participantes:** Sebastián, Felipe, Fredy y Eduard  
**Tablero:** [Retrospectiva-Móviles-Iteración-1 en Miro](https://miro.com/app/board/uXjVERU8FLI=/?share_link_id=845484552674)

Aquí comparamos lo que estimamos para el Sprint 1 con lo que pasó de verdad, mostramos la gráfica de velocidad, contamos cómo nos fue como equipo, revisamos las acciones que nos pusimos en el Inception y dejamos lo que acordamos para el Sprint 2.

## 1. Lo planeado frente a lo entregado

| Aspecto | Planeado | Real | Diferencia |
|---|---|---|---|
| Historias | HU01 y HU02 | HU01 y HU02 terminadas e integradas | Ninguna |
| Puntos | 8 | 8 | 0 (velocidad del Sprint 1: **8 puntos**) |
| Horas de las tareas del backlog | 42 (8 tareas) | cerca de 46 | cerca de 10 % más |
| Horas totales del sprint | 53 | cerca de 58 | cerca de 10 % más |
| Escenarios Espresso | mínimo 3 por historia (6) | 16 (9 de HU01 y 7 de HU02) | 10 más |
| Pruebas en Android 5.1 y en uno reciente | Sí | 17 de 17 en API 22 y 17 de 17 en API 37 | – |
| Defectos encontrados | – | 3 (#44, #45 y #51), todos cerrados | – |
| Release `v1.0.0` y APK | 1 de noviembre | 1 de noviembre, 10:30 p. m. (PR #49 y #50) | Con hora y media de margen |
| Integrar un día antes (acción 3 del Inception) | 31 de octubre | 2 de 8 tareas el 31 de octubre y 6 de 8 el 1 de noviembre | No se cumplió |

Las horas reales son un cálculo a grandes rasgos del equipo: trabajamos cerca de un 10 % más de lo que planeamos.

## 2. Estimación por tarea

Una tarea la damos por terminada cuando su pull request se integra a `develop`.

| Tarea | Horas estimadas | Responsable planeado | Quién la cerró | Integrada a `develop` | Comentario |
|---|---|---|---|---|---|
| HU01-T1 Configuración base | 4 | Fredy | Fredy (base, 15 oct.) y Eduard (cierre en #43) | 1 nov., 3:22 p. m. (#43) | La base se subió antes del sprint, pero la configuración final se cerró el último día |
| HU01-T2 Navegación y estilos | 4 | Felipe | Felipe | 31 oct., 1:06 p. m. (#39) | El código estaba en su rama desde el 25 oct.; el PR esperó revisión 6 días |
| HU01-T3 Capa de datos del catálogo | 5 | Felipe | Felipe | 31 oct., 1:06 p. m. (#40) | Igual que T2 |
| HU01-T4 Pantalla del catálogo | 8 | Sebastián | Sebastián (#41) y Eduard (estados en #43) | 1 nov., 9:01 a. m. (#41) | |
| HU01-T5 Pruebas de la HU01 | 5 | Eduard | Eduard | 1 nov., 3:22 p. m. (#43) | |
| HU02-T1 Capa de datos del detalle | 4 | Eduard | Sebastián | 1 nov., 11:20 a. m. (#42) | Cambió el responsable y no lo registramos en el tablero |
| HU02-T2 Pantalla de detalle | 8 | Fredy | Sebastián (#42) y Eduard (error en #46) | 1 nov., 5:21 p. m. (#46) | Cambió el responsable y no lo registramos en el tablero |
| HU02-T3 Pruebas de la HU02 | 4 | Sebastián | Fredy | 1 nov., 9:06 p. m. (#48) | Cambió el responsable y no lo registramos en el tablero |
| **Total** | **42** | | | | |

Gastamos más tiempo del estimado porque era la primera vez que trabajábamos con el lenguaje y las herramientas de Android, y nos tocó aprender sobre la marcha.

## 3. Gráfica de velocidad (*burn down*)

![Burn down del Sprint 1](imagenes/burndown-sprint-1.png)

La línea punteada es lo ideal: bajar las 42 horas (8 puntos) parejo durante los 14 días del sprint. La línea azul es lo que realmente nos quedaba pendiente al final de cada día.

| Día | Ideal (horas) | Real (horas) | Ideal (puntos) | Real (puntos) | Qué pasó |
|---|---|---|---|---|---|
| 19 oct. | 42,0 | 42 | 8,0 | 8 | Planeación del Sprint 1 |
| 20–24 oct. | 38,8 → 25,8 | 42 | 7,4 → 4,9 | 8 | Diseño arquitectónico y estrategia de pruebas en la wiki (no están en el backlog de horas) |
| 25 oct. | 22,6 | 42 | 4,3 | 8 | HU01-T2 y T3 subidas a ramas *feature*, sin PR integrado |
| 26–30 oct. | 19,4 → 6,5 | 42 | 3,7 → 1,2 | 8 | Reunión de la semana 4; desarrollo en ramas, sin integrar nada |
| 31 oct. | 3,2 | 33 | 0,6 | 8 | Se integran #39 y #40 (HU01-T2 y T3, 9 h) |
| 1 nov. | 0 | 0 | 0 | 0 | Se integran #41, #42, #43, #46 y #48; HU01 y HU02 terminadas; release `v1.0.0` |

La línea real se queda plana 12 días y cae casi toda el último día: el 79 % de las horas (33 de 42) y todos los puntos se cerraron el 1 de noviembre. Es la forma típica de «palo de hockey». Sí estábamos trabajando (hay commits en ramas *feature* desde el 25 de octubre), pero no integrábamos ni movíamos el tablero, así que el avance no se veía y los problemas, como el permiso de red local de Android 17 o la excepción de Glide, nos aparecieron al final.

## 4. Cómo nos fue

**La estimación.** El alcance lo estimamos bien: nos comprometimos con 8 puntos y entregamos 8, con más pruebas de las que pedían. Lo que no calculamos bien fue todo lo que implicaba trabajar con Android por primera vez: configurar los emuladores (API 22 y 37), el permiso `ACCESS_LOCAL_NETWORK` de Android 17, la excepción de Glide cuando se destruye la actividad, los certificados HTTPS de Android 5.1 y la falta de memoria con dos emuladores abiertos. Nada de eso estaba en el backlog y por eso terminamos gastando cerca de un 10 % más de tiempo. Para el Sprint 2 esperamos estimar mejor, porque ya conocemos más las herramientas.

**El ritmo.** Dejamos el trabajo para el final. En la estrella de mar lo dijimos claro: lo más votado de «Hacer menos» (4 votos) fue *realizar la entrega principalmente los fines de semana*. Entre las causas que nombramos están dejar código terminado en ramas sin abrir el pull request, hacer actividades sin habernos alineado antes y enterarnos tarde de las dependencias entre tareas.

**Las reuniones.** Lo más votado de «Dejar de hacer» (4 votos, todo el equipo) fue *acordar reuniones y no hacerlas al final*. Pero la reunión semanal, las sesiones de alineación y la comunicación continua nos parecen importantes. El problema no son las reuniones sino que las acordamos tarde y llegamos sin preparar.

**Quién hizo qué.** Tres tareas (HU02-T1, T2 y T3) las terminó alguien distinto al responsable y varias las cerraron dos personas. Eso nos ayudó a entregar, pero no lo anotamos en el tablero ni en la wiki. Además, *dividir una HU y cada uno hacer una parte* quedó en «Dejar de hacer», por eso en el Sprint 2 cada uno hace una historia completa (lo decidimos en el [Acta W5](Acta-semana-5)). También pedimos tener los estados de las tareas al día para saber en qué va cada historia.

**Calidad y pull requests.** Queremos mantener la verificación de los entregables con pruebas, los PR con descripción, pruebas y notas para quien depende del código, y empezar a hacer revisión cruzada. Aun así, ningún PR se integró con *squash and merge* (todos con *merge commit*) y algunos los integró quien los escribió (#48, #49, #50 y #52).

**Qué cambiamos para el Sprint 2.** Quedamos con tres compromisos de todo el equipo (entregar durante la semana, mantener las tareas al día y participar en las reuniones) y acciones para los dos problemas más votados: las reuniones al final y las entregas de fin de semana. Están en la sección 7.

## 5. Seguimiento de las acciones del Inception

| N.º | Acción | ¿Se cumplió? | Qué pasó | Qué hacemos ahora |
|---|---|---|---|---|
| 1 | Mover cada tarjeta del tablero al cambiar de estado | Parcialmente | Las tareas de HU02 no mostraban el cambio de responsable y se movieron a *Done* al final. Volvió a salir en la estrella de mar | Compromiso 2 de esta retrospectiva |
| 2 | Decir cada lunes cuántas horas tenemos disponibles | Sí | Lo hicimos en las reuniones de planeación | Lo seguimos haciendo |
| 3 | Integrar a `develop` un día antes de la entrega | No | 6 de 8 tareas se integraron el 1 de noviembre y las entregas de fin de semana fueron lo más votado en «Hacer menos» | Lo retomamos con el compromiso 1 y las acciones 4, 5 y 6 |
| 4 | PR pequeños, revisados en máximo 12 h y con *squash and merge* | Parcialmente | Tuvimos PR por historia, pero #39 y #40 esperaron 6 días, ninguno usó *squash* y #48, #49, #50 y #52 los integró su autor | *Squash and merge* y que nadie integre su propio PR (ver [Acta W5](Acta-semana-5)) |
| 5 | Responder en 8 h y hacer una reunión corta los jueves | Parcialmente | La reunión del jueves de la última semana no se hizo | Acción 7 (respuestas oportunas) y compromiso 3 |
| 6 | Repartir la escritura de la wiki | Parcialmente | Las partes que no son de desarrollo siguieron en una sola persona (commits en la wiki: Eduard 24, Sebastián 10, Fredy 5, Felipe 4) | Cada uno documenta su propia historia en la wiki del Sprint 2 |

## 6. Estrella de mar

La hicimos en Miro. Cada uno escribió sus notas en un color, las leímos juntos y después votamos. Los votos son los círculos de colores y no se asocian a ninguna persona. En el tablero las categorías están en inglés: *Start* es «Comenzar a hacer», *More of* es «Hacer más», *Keep doing* es «Seguir haciendo», *Less of* es «Hacer menos» y *Stop* es «Dejar de hacer».

![Estrella de mar del Sprint 1](imagenes/estrella-de-mar-sprint-1.png)

*Verde, Eduard; rosado, Sebastián; amarillo, Fredy; azul, Felipe.*

**Comenzar a hacer**

| Integrante | Nota | Votos |
|---|---|---|
| Felipe | Revisión cruzada | 1 |
| Eduard | Revisión cruzada o verificación de equipo | 0 |
| Sebastián | Realizar la documentación a medida que se realiza el trabajo, no todo al final | 2 |

**Hacer más**

| Integrante | Nota | Votos |
|---|---|---|
| Eduard | Sesiones de alineación | 0 |
| Eduard | Comunicación continua | 2 |
| Felipe | Comunicación continua en caso de estancamientos | 0 |
| Sebastián | Actualización de los estados de las tareas | 0 |
| Felipe | Actualizar los estados para saber en qué parte va el desarrollo de cada HU | 0 |
| Fredy | Avisar y resolver temprano las dependencias entre tareas | 2 |

**Seguir haciendo**

| Integrante | Nota | Votos |
|---|---|---|
| Fredy | PR con descripción, pruebas y notas para quien depende del código | 2 |
| Sebastián | Reunión semanal para alinearnos | 2 |
| Eduard | Calidad de los entregables y verificación | 0 |
| Felipe | Calidad de los trabajos entregados verificados mediante pruebas | 0 |

**Hacer menos**

| Integrante | Nota | Votos |
|---|---|---|
| Sebastián | Realizar la entrega principalmente los fines de semana | 4 |
| Eduard | Diseños o especificaciones preliminares muy elaboradas | 0 |
| Felipe | Priorizar las entregas para no dejarlas para última hora | 0 |

**Dejar de hacer**

| Integrante | Nota | Votos |
|---|---|---|
| Sebastián | Acordar reuniones y no hacerlas al final | 4 |
| Fredy | Dejar código terminado en ramas sin abrir el PR | 2 |
| Felipe | Dividir una HU y cada uno hacer una parte | 0 |
| Eduard | Ejecutar actividades sin alineación previa | 0 |

Lo que más votamos fue acordar reuniones y no hacerlas al final, y las entregas de fin de semana (4 votos cada una). Con 2 votos quedaron dejar código en ramas sin PR, la reunión semanal, los PR con descripción y pruebas, la comunicación continua, avisar temprano las dependencias y documentar a medida que se trabaja. Con 1 voto, la revisión cruzada.

## 7. Compromisos y acciones de mejora para el Sprint 2

En la parte de decisiones del tablero separamos los **compromisos**, que dependen de la voluntad de cada uno, de las **acciones de mejora**, que sí hay que organizar durante el sprint. Las acciones salieron de los dos temas más votados.

**Compromisos de todo el equipo**

| N.º | Compromiso |
|---|---|
| 1 | Priorizar la ejecución de las actividades de los entregables durante la semana y no el fin de semana |
| 2 | Mantener actualizadas las tareas e historias de usuario |
| 3 | Cumplir con la participación en los espacios de alineación y trabajo |

**Acciones de mejora**

| N.º | Problema | Acción | Responsable | Plazo | Cómo sabremos que funcionó |
|---|---|---|---|---|---|
| 1 | Acordar reuniones y no hacerlas al final | Que todos participemos en la organización de las reuniones | Todos | Sprint 2 | Cada reunión la agenda alguien distinto |
| 2 | Acordar reuniones y no hacerlas al final | Programar y confirmar con tiempo la participación en las reuniones | Todos | Sprint 2 | Las reuniones se agendan y confirman antes del mismo día |
| 3 | Acordar reuniones y no hacerlas al final | Revisar antes de cada reunión las actividades y los objetivos | Todos | Sprint 2 | Cada acta dice cuáles eran los objetivos de la reunión |
| 4 | Entregar los fines de semana | Dar prioridad a los entregables durante la semana | Todos | Sprint 2 | La gráfica del Sprint 2 baja en varios días y no solo el último |
| 5 | Entregar los fines de semana | Compartir los avances durante toda la semana | Todos | Sprint 2 | Hay avances visibles (commits, PR o tablero) cada semana |
| 6 | Entregar los fines de semana | Que todos revisemos los entregables | Todos | Sprint 2 | Cada entregable lo revisa al menos otra persona antes de entregarlo |
| 7 | Respuestas lentas | Responder a tiempo lo que se pida en la semana | Todos | Sprint 2 | Respondemos en el grupo dentro de las 8 horas del contrato |

**Decisiones que ya tomamos al planear el Sprint 2** (ver [Acta W5](Acta-semana-5))

- Cada uno hace una historia completa (datos, pantalla y pruebas) en su propia rama *feature*, para no depender tanto de los demás ni dejar la integración para el final.
- Los pull requests se integran con *squash and merge* y nadie integra el suyo.
- Las pruebas de una historia las revisa alguien distinto a quien hizo la pantalla.
- Hacemos un control de avances e impedimentos el sábado 7 de noviembre y planeamos la semana 7 el lunes 9, para enterarnos temprano de los problemas.
- Cada uno documenta en la wiki su propia historia.
