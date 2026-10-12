# Inception – Backlog de producto y planeación (HU01–HU08)

## Equipo y responsables

| Alias | Integrante | Usuario GitHub |
|---|---|---|
| M1 | Fredy Alberto Varón Guzmán | [@fredy-alberto-varonguzman](https://github.com/fredy-alberto-varonguzman) |
| M2 | Javier Felipe Ramírez Páez | [@jframirezp](https://github.com/jframirezp) |
| M3 | Sebastián Guerrero Díaz | [@sguerrero3](https://github.com/sguerrero3) |
| M4 | Eduard Alonso Villamil Avellaneda | [@EduardVillamiUA](https://github.com/EduardVillamiUA) |

## Convenciones de estimación

- **Historias de usuario:** puntos de historia en escala Fibonacci (1, 2, 3, 5, 8), estimados por el equipo de forma relativa según complejidad, esfuerzo e incertidumbre.
- **Tareas:** horas estimadas de trabajo. No se suman para obtener los puntos de la historia; sirven para equilibrar la carga entre integrantes en cada sprint.
- Cada tarea se registra como un issue, asociado como *sub-issue* a la historia de usuario correspondiente, con milestone (sprint), etiqueta y responsable.

## Resumen del backlog

| Id | Historia de usuario | Puntos | Sprint |
|---|---|---|---|
| HU01 | Consultar catálogo de álbumes | 5 | Sprint 1 |
| HU02 | Consultar la información detallada de un álbum | 3 | Sprint 1 |
| HU03 | Consultar el listado de artistas | 3 | Sprint 2 |
| HU04 | Consultar la información detallada de un artista | 3 | Sprint 2 |
| HU05 | Consultar el listado de coleccionistas | 3 | Sprint 2 |
| HU06 | Consultar la información detallada de un coleccionista | 3 | Sprint 2 |
| HU07 | Crear un álbum | 8 | Sprint 3 |
| HU08 | Asociar tracks a un álbum | 5 | Sprint 3 |
| | **Total** | **33** | |

## Planeación por sprint

| Sprint (milestone) | Fecha de cierre | Historias | Puntos | Historias acumuladas |
|---|---|---|---|---|
| Sprint 1 | 1 de noviembre de 2026 | HU01, HU02 | 8 | 2 |
| Sprint 2 | 15 de noviembre de 2026 | HU03, HU04, HU05, HU06 | 12 | 6 |
| Sprint 3 | 29 de noviembre de 2026 | HU07, HU08 | 13 | 8 |

El sprint 1 incluye además la configuración base del proyecto. Las historias de consulta se concentran en los sprints 1 y 2, y el sprint 3 se reserva para las historias de creación (HU07 y HU08), que dependen de las anteriores y tienen mayor incertidumbre.

### Carga por integrante (horas estimadas)

| Integrante | Sprint 1 | Sprint 2 | Sprint 3 | Total |
|---|---|---|---|---|
| M1 – @fredy-alberto-varonguzman | 12 | 15 | 11 | 38 |
| M2 – @jframirezp | 9 | 15 | 11 | 35 |
| M3 – @sguerrero3 | 12 | 14 | 9 | 35 |
| M4 – @EduardVillamiUA | 9 | 14 | 9 | 32 |

Criterios de distribución: la carga por sprint es similar entre integrantes, cada uno participa en tareas de datos, interfaz y pruebas, y quien realiza las pruebas de una historia es distinto a quien construyó su pantalla. La distribución se revisa en la reunión de los lunes.

## Flujo de cada tarea en el tablero

Todas las tareas pasan por todas las columnas:

`TO-DO → Diseño → Implementación → Integración → Pruebas → Done`

| Columna | Qué se hace con la tarea en esa etapa |
|---|---|
| TO-DO | Tarea creada, estimada, asignada y con milestone |
| Diseño | Se revisa el wireframe y se define la solución técnica de la tarea |
| Implementación | Se desarrolla en una rama `feature/HUxx-descripcion` |
| Integración | Pull request a `develop` con revisión de un compañero y *squash and merge* |
| Pruebas | Se verifica la tarea sobre `develop` según las pruebas definidas para el sprint |
| Done | Cumple los criterios de aceptación de la historia y las pruebas pasan |

---

## Tareas por historia de usuario

### Sprint 1

#### HU01 – Consultar catálogo de álbumes · 5 pts
*Como usuario visitante quiero navegar el catálogo de los álbumes para escoger los que más me interesan.*

| ID | Tarea | Responsable | Horas |
|---|---|---|---|
| HU01-T1 | Configuración base del proyecto Android (arquitectura, dependencias y conexión con el backend) | @fredy-alberto-varonguzman | 4 |
| HU01-T2 | Navegación principal y estilos generales de la app | @jframirezp | 4 |
| HU01-T3 | Capa de datos del catálogo de álbumes | @jframirezp | 5 |
| HU01-T4 | Pantalla del catálogo de álbumes, con estados de carga, vacío y error | @sguerrero3 | 8 |
| HU01-T5 | Pruebas de la HU01 | @EduardVillamiUA | 5 |

#### HU02 – Consultar la información detallada de un álbum · 3 pts
*Como usuario visitante quiero ver el detalle de un álbum para ampliar la información sobre él.*

| ID | Tarea | Responsable | Horas |
|---|---|---|---|
| HU02-T1 | Capa de datos del detalle de un álbum | @EduardVillamiUA | 4 |
| HU02-T2 | Pantalla de detalle del álbum y navegación desde el catálogo, con estados de carga y error | @fredy-alberto-varonguzman | 8 |
| HU02-T3 | Pruebas de la HU02 | @sguerrero3 | 4 |

### Sprint 2

#### HU03 – Consultar el listado de artistas · 3 pts
*Como usuario visitante quiero ver el listado de artistas para escoger los que más me interesan.*

| ID | Tarea | Responsable | Horas |
|---|---|---|---|
| HU03-T1 | Capa de datos del listado de artistas (músicos y bandas) | @fredy-alberto-varonguzman | 5 |
| HU03-T2 | Pantalla del listado de artistas, con estados de carga, vacío y error | @jframirezp | 6 |
| HU03-T3 | Pruebas de la HU03 | @EduardVillamiUA | 4 |

#### HU04 – Consultar la información detallada de un artista · 3 pts
*Como usuario visitante quiero ver el detalle de un artista para ampliar la información sobre él.*

| ID | Tarea | Responsable | Horas |
|---|---|---|---|
| HU04-T1 | Capa de datos del detalle de un artista | @sguerrero3 | 5 |
| HU04-T2 | Pantalla de detalle del artista, navegación desde el listado y hacia sus álbumes | @fredy-alberto-varonguzman | 7 |
| HU04-T3 | Pruebas de la HU04 | @jframirezp | 4 |

#### HU05 – Consultar el listado de coleccionistas · 3 pts
*Como usuario visitante quiero consultar el listado de coleccionistas para seleccionar el que más me interese.*

| ID | Tarea | Responsable | Horas |
|---|---|---|---|
| HU05-T1 | Capa de datos del listado de coleccionistas | @EduardVillamiUA | 3 |
| HU05-T2 | Pantalla del listado de coleccionistas, con estados de carga, vacío y error | @sguerrero3 | 5 |
| HU05-T3 | Pruebas de la HU05 | @fredy-alberto-varonguzman | 3 |

#### HU06 – Consultar la información detallada de un coleccionista · 3 pts
*Como usuario visitante quiero ver el detalle de un coleccionista para conocer sus gustos musicales.*

| ID | Tarea | Responsable | Horas |
|---|---|---|---|
| HU06-T1 | Capa de datos del detalle de un coleccionista y sus álbumes | @jframirezp | 5 |
| HU06-T2 | Pantalla de detalle del coleccionista y navegación desde el listado, con estados de carga y error | @EduardVillamiUA | 7 |
| HU06-T3 | Pruebas de la HU06 | @sguerrero3 | 4 |

### Sprint 3

#### HU07 – Crear un álbum · 8 pts
*Como coleccionista quiero agregar un álbum al listado.*

| ID | Tarea | Responsable | Horas |
|---|---|---|---|
| HU07-T1 | Selección de rol (visitante o coleccionista) para habilitar las acciones del coleccionista | @sguerrero3 | 4 |
| HU07-T2 | Capa de datos para la creación de un álbum | @fredy-alberto-varonguzman | 4 |
| HU07-T3 | Pantalla del formulario de creación de álbum | @jframirezp | 8 |
| HU07-T4 | Validación de campos, mensajes de éxito o error y actualización del catálogo | @EduardVillamiUA | 5 |
| HU07-T5 | Pruebas de la HU07 | @sguerrero3 | 5 |

#### HU08 – Asociar tracks a un álbum · 5 pts
*Como coleccionista quiero agregar tracks a un álbum para actualizar el catálogo.* (Depende de HU02 y HU07.)

| ID | Tarea | Responsable | Horas |
|---|---|---|---|
| HU08-T1 | Capa de datos para asociar un track a un álbum | @jframirezp | 3 |
| HU08-T2 | Formulario para agregar un track desde el detalle del álbum, con validaciones y actualización del detalle | @fredy-alberto-varonguzman | 7 |
| HU08-T3 | Pruebas de la HU08 | @EduardVillamiUA | 4 |

---

## Diseño de UX/UI

Prototipo de media fidelidad en Figma, basado en Material Design 3 y en formato Android compacto (412 × 917).

- **Prototipo navegable:** [Abrir prototipo en Figma](https://www.figma.com/proto/2SB7UOJsutnaDdyNXuaLYA/Vinilos?node-id=27-2&t=Kmreia54UmgwcOWJ-1&scaling=scale-down&content-scaling=fixed&page-id=0%3A1&starting-point-node-id=27%3A2)
- **Archivo de diseño:** [Vinilos en Figma](https://www.figma.com/design/2SB7UOJsutnaDdyNXuaLYA/Vinilos)

### Pantallas por historia de usuario

| Historia | Pantallas y estados | Transiciones principales |
|---|---|---|
| Inicio | Selección de rol (visitante / coleccionista) | Inicio → catálogo de álbumes |
| HU01 | Catálogo de álbumes; cargando, vacío y error | Barra inferior; álbum → detalle (HU02) |
| HU02 | Detalle de álbum; cargando y error | Volver al catálogo; agregar track (HU08, coleccionista) |
| HU03 | Listado de artistas; cargando, vacío y error | Barra inferior; artista → detalle (HU04) |
| HU04 | Detalle de artista; cargando y error | Álbum del artista → detalle de álbum (HU02) |
| HU05 | Listado de coleccionistas; cargando, vacío y error | Barra inferior; coleccionista → detalle (HU06) |
| HU06 | Detalle de coleccionista; cargando y error | Volver al listado |
| HU07 | Formulario de álbum; diligenciado, errores de validación y éxito | Catálogo → crear álbum → catálogo actualizado |
| HU08 | Formulario de track; diligenciado, errores de validación y éxito | Detalle de álbum → agregar track → detalle actualizado |
