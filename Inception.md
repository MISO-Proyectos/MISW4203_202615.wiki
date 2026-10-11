# Backlog de Producto – Vinilos (HU01–HU08)

> Puntos en escala Fibonacci (propuesta inicial, a ajustar en planning poker). Responsables: `@M1`–`@M4` (reemplazar por usuarios de GitHub).

## Flujo de cada tarea en el tablero

**Todas las tareas pasan por todas las columnas:**

`TO-DO → Diseño → Implementación → Integración → Pruebas → Done`

| Columna | Qué se hace con la tarea en esa etapa |
|---|---|
| TO-DO | Tarea creada, estimada, asignada y con milestone |
| Diseño | Se revisa/ajusta el diseño (wireframe) y la solución técnica de la tarea |
| Implementación | Se desarrolla en una rama `feature/HUxx-descripcion` |
| Integración | PR a `develop` con revisión de un compañero, pruebas locales y *squash and merge* |
| Pruebas | Pruebas unitarias y de UI de la tarea sobre `develop` |
| Done | Cumple los criterios de aceptación de la HU y las pruebas pasan |

## Resumen

| Id | Historia | Puntos | Sprint |
|---|---|---|---|
| HU01 | Consultar catálogo de álbumes | 5 | 1 |
| HU02 | Consultar la información detallada de un álbum | 3 | 1 |
| HU03 | Consultar el listado de artistas | 3 | 2 |
| HU04 | Consultar la información detallada de un artista | 3 | 2 |
| HU05 | Consultar listado de coleccionistas | 3 | 2 |
| HU06 | Consultar la información detallada de un coleccionista | 3 | 3 |
| HU07 | Crear un álbum | 8 | 3 |
| HU08 | Asociar tracks con un álbum | 5 | 3 |

---

## HU01 – Consultar catálogo de álbumes · 5 pts · Sprint 1
*Como usuario visitante quiero navegar el catálogo de los álbumes para escoger los que más me interesan.*

| ID | Tarea | Resp. | Est. |
|---|---|---|---|
| HU01-T1 | Capa de datos del listado: modelo `Album`, consumo del endpoint, Repository y `AlbumsViewModel` | @M2 | 2 |
| HU01-T2 | Pantalla de listado de álbumes (RecyclerView, tarjetas con portada, nombre y artista) | @M3 | 3 |
| HU01-T3 | Manejo de estados: cargando, vacío y error de red | @M4 | 1 |

## HU02 – Consultar detalle de un álbum · 3 pts · Sprint 1
*Como usuario visitante quiero ver el detalle de un álbum para ampliar la información sobre él.*

| ID | Tarea | Resp. | Est. |
|---|---|---|---|
| HU02-T1 | Capa de datos del detalle: endpoint (tracks, comentarios, artistas, género, sello, fecha), Repository y ViewModel | @M1 | 2 |
| HU02-T2 | Pantalla de detalle de álbum y navegación desde el listado (HU01) | @M4 | 3 |
| HU02-T3 | Manejo de estados (cargando / error) y datos faltantes | @M1 | 1 |

## HU03 – Consultar listado de artistas · 3 pts · Sprint 2
*Como usuario visitante quiero ver el listado de artistas para escoger lo que más me interesan.*

| ID | Tarea | Resp. | Est. |
|---|---|---|---|
| HU03-T1 | Capa de datos del listado: modelo `Artist`, consumo del endpoint, Repository y ViewModel | @M2 | 2 |
| HU03-T2 | Pantalla de listado de artistas (RecyclerView, foto y nombre) | @M3 | 2 |
| HU03-T3 | Manejo de estados: cargando, vacío y error | @M4 | 1 |

## HU04 – Consultar detalle de un artista · 3 pts · Sprint 2
*Como usuario visitante quiero ver el detalle de un artista para ampliar la información sobre él.*

| ID | Tarea | Resp. | Est. |
|---|---|---|---|
| HU04-T1 | Capa de datos del detalle: endpoint (biografía, fecha, álbumes asociados), Repository y ViewModel | @M1 | 2 |
| HU04-T2 | Pantalla de detalle de artista y navegación desde el listado (HU03) y hacia álbumes (HU02) | @M4 | 3 |
| HU04-T3 | Manejo de errores y datos opcionales | @M1 | 1 |

## HU05 – Consultar listado de coleccionistas · 3 pts · Sprint 2
*Como usuario visitante quiero consultar el listado de coleccionistas para seleccionar el que más me interese.*

| ID | Tarea | Resp. | Est. |
|---|---|---|---|
| HU05-T1 | Capa de datos del listado: modelo `Collector`, consumo del endpoint, Repository y ViewModel | @M3 | 2 |
| HU05-T2 | Pantalla de listado de coleccionistas (RecyclerView, nombre y datos de contacto) | @M2 | 2 |
| HU05-T3 | Manejo de estados: cargando, vacío y error | @M1 | 1 |

## HU06 – Consultar detalle de un coleccionista · 3 pts · Sprint 3
*Como usuario visitante quiero ver el detalle de un coleccionista para conocer sus gustos musicales.*

| ID | Tarea | Resp. | Est. |
|---|---|---|---|
| HU06-T1 | Capa de datos del detalle: endpoint (álbumes, artistas favoritos, comentarios), Repository y ViewModel | @M3 | 2 |
| HU06-T2 | Pantalla de detalle de coleccionista y navegación desde el listado (HU05) | @M2 | 3 |
| HU06-T3 | Manejo de errores y listas vacías | @M3 | 1 |

## HU07 – Crear un álbum · 8 pts · Sprint 3
*Como coleccionista quiero agregar un álbum al listado.*

| ID | Tarea | Resp. | Est. |
|---|---|---|---|
| HU07-T1 | Petición `POST` de creación de álbum en el Repository y ViewModel | @M1 | 3 |
| HU07-T2 | Pantalla del formulario (nombre, portada, fecha, descripción, género, sello) | @M4 | 3 |
| HU07-T3 | Validación de campos y mensajes de error | @M4 | 2 |
| HU07-T4 | Retroalimentación de éxito/error y actualización del listado (HU01) | @M1 | 2 |

## HU08 – Asociar tracks con un álbum · 5 pts · Sprint 3
*Como coleccionista quiero agregar tracks a un álbum para actualizar el catálogo.* (Depende de HU02 y HU07.)

| ID | Tarea | Resp. | Est. |
|---|---|---|---|
| HU08-T1 | Petición `POST` de asociación de track a un álbum en el Repository y ViewModel | @M2 | 2 |
| HU08-T2 | Pantalla del formulario (nombre y duración del track) con validaciones, accesible desde el detalle de álbum | @M3 | 3 |
| HU08-T3 | Actualización del detalle del álbum al agregar el track | @M2 | 2 |
