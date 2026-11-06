# Retrospectiva del Sprint 1 (iteración 1)

**Fecha de la sesión:** ✏️ (reunión de la semana 5, ver [Acta W5](Acta-semana-5))
**Técnica:** estrella de mar (la misma del [Inception](Retrospectiva-Inception), para poder comparar)
**Sprint evaluado:** Sprint 1, del 19 de octubre al 1 de noviembre de 2026 · HU01 y HU02 (8 puntos)
**Participantes:** ✏️ los cuatro integrantes

En esta página comparamos lo que estimamos para el Sprint 1 con lo que realmente pasó, mostramos la gráfica de velocidad (*burn down*), escribimos la reflexión del equipo y revisamos si cumplimos las acciones de mejora que acordamos en la retrospectiva del Inception.

> **Fuente de los datos.** Los datos que ya aparecen en esta página salen del historial del repositorio (fechas de integración de cada pull request a `develop`) y de la [revisión final del Sprint 1](Sprint-1). Lo marcado con ✏️ lo completa el equipo (horas reales, opiniones, coevaluación). Antes de publicar, alguien compara las fechas con el tablero de GitHub Projects.

---

## 1. Lo planeado frente a lo entregado

| Aspecto | Planeado | Real | Diferencia |
|---|---|---|---|
| Historias | HU01 y HU02 | HU01 y HU02 terminadas e integradas | Ninguna |
| Puntos | 8 | 8 | 0 (velocidad del Sprint 1 = **8 puntos**) |
| Horas de tareas del backlog | 42 (8 tareas) | ✏️ suma de horas reales | ✏️ |
| Horas totales del sprint (backlog + otras tareas) | 53 | ✏️ | ✏️ |
| Escenarios Espresso | Mínimo 3 por historia (6) | 16 (9 de HU01 y 7 de HU02) | +10 |
| Ejecución en Android 5.1 y reciente | Sí | Sí: 17 de 17 en API 22 y 17 de 17 en API 37 | – |
| Defectos encontrados | – | 3 (#44, #45 y #51), todos cerrados al cierre | – |
| Release `v1.0.0` y APK | 1 de noviembre | 1 de noviembre a las 10:30 p. m. (PR #49 y #50) | Se entregó con hora y media de margen |
| Fecha interna (acción 3: integrar un día antes) | 31 de octubre | 2 de 8 tareas integradas el 31 de octubre; 6 de 8 el 1 de noviembre | No se cumplió |

## 2. Estimación por tarea

Una tarea cuenta como terminada cuando su pull request se integra a `develop`.

| Tarea | Horas estimadas | Horas reales | Responsable planeado | Quién la cerró (según el PR) | Integrada a `develop` | Comentario |
|---|---|---|---|---|---|---|
| HU01-T1 Configuración base | 4 | ✏️ | Fredy | Fredy (base, 15 oct.) y Eduard (cierre de configuración en #43) | 1 nov., 3:22 p. m. (#43) | La base se subió antes del sprint; minSdk 21, `.idea` y la configuración final se cerraron el último día |
| HU01-T2 Navegación y estilos | 4 | ✏️ | Javier | Javier | 31 oct., 1:06 p. m. (#39) | El código estaba en su rama desde el 25 oct.; el PR esperó revisión 6 días |
| HU01-T3 Capa de datos del catálogo | 5 | ✏️ | Javier | Javier | 31 oct., 1:06 p. m. (#40) | Igual que T2 |
| HU01-T4 Pantalla del catálogo | 8 | ✏️ | Sebastián | Sebastián (#41) y Eduard (estados en #43) | 1 nov., 9:01 a. m. (#41) | |
| HU01-T5 Pruebas de la HU01 | 5 | ✏️ | Eduard | Eduard | 1 nov., 3:22 p. m. (#43) | |
| HU02-T1 Capa de datos del detalle | 4 | ✏️ | Eduard | Sebastián | 1 nov., 11:20 a. m. (#42) | Cambio de responsable no registrado en el tablero |
| HU02-T2 Pantalla de detalle | 8 | ✏️ | Fredy | Sebastián (#42) y Eduard (estado de error en #46) | 1 nov., 5:21 p. m. (#46) | Cambio de responsable no registrado en el tablero |
| HU02-T3 Pruebas de la HU02 | 4 | ✏️ | Sebastián | Fredy | 1 nov., 9:06 p. m. (#48) | Cambio de responsable no registrado en el tablero |
| **Total** | **42** | ✏️ | | | | |

> ✏️ **Cada integrante** escribe sus horas reales en la columna correspondiente (si una tarea la hicieron dos personas, se suman). Si no se llevó registro, se pone una estimación honesta y se aclara.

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

> ✏️ Si el tablero registra fechas distintas para el paso a *Done*, ajustar la tabla y regenerar la imagen (el script está en la sección 9).

## 4. Reflexión sobre la estimación y el comportamiento del equipo

> ✏️ **Texto retrospectivo del equipo.** A continuación hay un borrador con los hechos que muestran los datos; cada integrante lo revisa y lo complementa con su punto de vista.

**Sobre la estimación.** Estimamos bien el **alcance**: comprometimos 8 puntos y entregamos 8, con más escenarios de prueba de los pedidos. Lo que no estimamos bien fue el **esfuerzo oculto** de trabajar con Android por primera vez: configurar emuladores (API 22 y 37), el permiso `ACCESS_LOCAL_NETWORK` de Android 17, la excepción de Glide al destruirse la actividad, los certificados HTTPS de Android 5.1 y la falta de memoria al tener dos emuladores abiertos. Ninguna de esas tareas estaba en el backlog. ✏️ Comparar las horas reales con las 42 estimadas y decir en qué tareas nos equivocamos más.

**Sobre el ritmo.** El trabajo se concentró en el último día (ver *burn down*). Las causas que identificamos: ✏️ (por ejemplo: PR abiertos sin revisor durante días, dependencia de la base del proyecto para empezar las pantallas, poco tiempo disponible entre semana, la reunión de mitad de semana no se hizo…).

**Sobre la distribución.** Tres tareas las terminó alguien distinto al responsable planeado (HU02-T1, T2 y T3) y varias tareas se cerraron entre dos personas. Esto ayudó a entregar a tiempo, pero no quedó registrado en el tablero ni en la wiki. ✏️ Comentar si la carga final quedó equilibrada.

**Sobre GitFlow.** Usamos `main`, `develop`, ramas *feature* y *release* y todos los integrantes abrieron al menos un PR. Pero ningún PR se integró con *squash and merge* (todos con *merge commit*) y algunos los integró su propio autor (#48, #49, #50 y #52).

**Qué cambiamos para el Sprint 2.** ✏️ Resumen de las acciones de la sección 7.

## 5. Seguimiento de las acciones del Inception

| N.º | Acción acordada | ¿Se cumplió? | Evidencia | Qué hacemos ahora |
|---|---|---|---|---|
| 1 | Mover cada tarjeta del tablero al cambiar de estado | ✏️ Parcial | Las tareas de HU02 no reflejaban el cambio de responsable; se movieron a *Done* al cierre | ✏️ |
| 2 | Declarar cada lunes las horas disponibles | ✏️ | ✏️ | ✏️ |
| 3 | Integrar a `develop` un día antes de la entrega | No | 6 de 8 tareas se integraron el 1 de noviembre | ✏️ |
| 4 | PR pequeños, revisados en máximo 12 h, con *squash and merge* | Parcial | Hubo un PR por tarea y revisor en la mayoría, pero #39/#40 esperaron 6 días, ninguno usó *squash* y #48, #49, #50 y #52 los integró su autor | ✏️ |
| 5 | Responder en 8 h y reunión corta los jueves | ✏️ | ✏️ | ✏️ |
| 6 | Repartir la escritura de la wiki | Parcial | Commits de la wiki: Eduard 24, Sebastián 10, Fredy 5, Javier 4 | ✏️ |

## 6. Estrella de mar del Sprint 1

![Estrella de mar del Sprint 1](imagenes/estrella-de-mar-sprint-1.png)

> ✏️ Subir la imagen del tablero a `imagenes/estrella-de-mar-sprint-1.png`.

| Categoría | Sebastián (@sguerrero3) | Javier (@jframirezp) | Fredy (@fredy-alberto-varonguzman) | Eduard (@EduardVillamilUA) |
|---|---|---|---|---|
| Comenzar a hacer | ✏️ | ✏️ | ✏️ | ✏️ |
| Hacer más | ✏️ | ✏️ | ✏️ | ✏️ |
| Seguir haciendo | ✏️ | ✏️ | ✏️ | ✏️ |
| Hacer menos | ✏️ | ✏️ | ✏️ | ✏️ |
| Dejar de hacer | ✏️ | ✏️ | ✏️ | ✏️ |

### Valoración del proceso (1 a 5)

| Aspecto | Sebastián | Javier | Fredy | Eduard | Promedio | Inception |
|---|---|---|---|---|---|---|
| Claridad del alcance y del backlog | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | 4,50 |
| Colaboración entre integrantes | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | 4,75 |
| Gestión del tiempo y de las fechas | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | 3,25 |
| Calidad de los entregables | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | 4,25 |
| Satisfacción general con el proceso | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | 4,25 |

## 7. Coevaluación

Cada integrante diligencia el formulario anónimo de Uniandes evaluando a cada compañero (compromiso, uso de herramientas tecnológicas, comunicación, solidaridad, ética y capacidad técnica). Como en el Inception, no publicamos puntajes individuales; solo las observaciones generales.

| Integrante | Diligenció la coevaluación | Fecha |
|---|---|---|
| @fredy-alberto-varonguzman | ✏️ | ✏️ |
| @jframirezp | ✏️ | ✏️ |
| @sguerrero3 | ✏️ | ✏️ |
| @EduardVillamilUA | ✏️ | ✏️ |

| Aspecto | Lo que comentamos | Qué vamos a hacer |
|---|---|---|
| Compromiso | ✏️ | ✏️ |
| Uso de herramientas tecnológicas | ✏️ | ✏️ |
| Comunicación | ✏️ | ✏️ |
| Solidaridad | ✏️ | ✏️ |
| Ética | ✏️ | ✏️ |
| Capacidad técnica | ✏️ | ✏️ |

## 8. Acciones de mejora para el Sprint 2

> ✏️ Propuesta inicial basada en los datos; confirmar o cambiar en la retrospectiva.

| N.º | Acción | Responsable | Plazo | Cómo sabremos que funcionó |
|---|---|---|---|---|
| 1 | Fechas internas por semana (ver cronograma del [Sprint 2](Sprint-2)): las capas de datos se integran a `develop` a mitad de la semana 5 | Todos | Desde la semana 5 | La gráfica del Sprint 2 baja en al menos tres días distintos |
| 2 | Todo PR se integra con **squash and merge** y lo aprueba e integra otra persona. Activar en GitHub la regla de rama que lo exige | ✏️ | Semana 5 | 0 PR con *merge commit* o integrados por su autor |
| 3 | Revisar los PR en máximo 24 h; si nadie lo revisa, se avisa en el grupo | Todos | Sprint 2 | Ningún PR abierto más de 24 h sin revisión |
| 4 | Si cambia el responsable de una tarea, se reasigna en el tablero ese mismo día | Todos | Sprint 2 | Responsable del issue = autor del PR |
| 5 | Registrar las horas reales en cada issue al cerrarlo | Todos | Sprint 2 | La tabla de estimación del Sprint 2 queda completa sin reconstruirla |
| 6 | Incluir en la estimación una tarea de «configuración y entorno» cuando haya tecnología nueva (perfilador, celulares físicos) | ✏️ | Planeación del Sprint 2 | El esfuerzo no planeado se ve en el backlog |

## 9. Cómo se generó la gráfica

La imagen se hizo con Python y Matplotlib a partir de la tabla de la sección 3. Para regenerarla, cambiar las listas `real_h` y `real_p` (valores al final de cada día, del 19 de octubre al 1 de noviembre):

```python
real_h = [42]*12 + [33, 0]   # horas restantes
real_p = [8]*13 + [0]        # puntos restantes
```
