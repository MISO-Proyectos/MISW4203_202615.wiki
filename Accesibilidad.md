# Accesibilidad · Análisis de la app

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 19/11/2026

Reporte del análisis de accesibilidad de todas las vistas de la app (HU01 a HU11, selección de rol y navegación). Cada vista la revisó quien implementó la historia. Issue de la actividad: #95

## 1. Criterios revisados

| ID | Criterio | Referencia |
|---|---|---|
| A11Y-C1 | Imágenes e íconos con descripción, o marcados como decorativos | WCAG 2.1 · 1.1.1 Contenido no textual (A) |
| A11Y-C2 | Campos con etiqueta y errores anunciados | WCAG 2.1 · 1.3.1 Información y relaciones (A), 3.3.1 Identificación de errores (A), 3.3.2 Etiquetas o instrucciones (A) |
| A11Y-C3 | Áreas táctiles de mínimo 48 dp | Guía de accesibilidad de Android (48 × 48 dp) · WCAG 2.1 · 2.5.5 Tamaño del objetivo (AAA) |
| A11Y-C4 | Contraste de texto de mínimo 4.5:1 | WCAG 2.1 · 1.4.3 Contraste mínimo (AA) |
| A11Y-C5 | Textos en `sp` y fuente grande sin cortes | WCAG 2.1 · 1.4.4 Cambio de tamaño del texto (AA) |
| A11Y-C6 | Títulos como encabezado y orden de lectura correcto | WCAG 2.1 · 1.3.2 Secuencia significativa (A), 2.4.6 Encabezados y etiquetas (AA) |
| A11Y-C7 | Estados de carga, error y éxito anunciados | WCAG 2.1 · 4.1.3 Mensajes de estado (AA) |

## 2. Herramientas

| Herramienta | Versión | Dispositivo | Para qué |
|---|---|---|---|
| Accessibility Scanner | 2.5.1 | Emulador *Medium Phone API 37* (Android 17, API 37) | Revisar cada vista con *Snapshot*: en las vistas largas se revisó arriba y abajo, y en Crear álbum el formulario vacío y con errores de validación |
| TalkBack | ✏️ | ✏️ | ✏️ |
| Android Lint (categoría *Accessibility*) | lint 9.3.3 (AGP 9.3.3) | – | Revisión estática del código y los layouts con `./gradlew lintDebug`, sobre `develop` (antes) y `feature/accesibilidad` (después). Incluye los chequeos de la categoría *Accessibility*, como `ContentDescription`, `LabelFor`, `ClickableViewAccessibility`, `KeyboardInaccessibleWidget` y `GetContentDescriptionOverride` |
| Accessibility Test Framework (espresso-accessibility 3.7.0) | 3.7.0 (ATF 3.1.2) | Emulador *Medium Phone API 37* (Android 17) | Revisión automática en `AccesibilidadColeccionistasE2ETest`, con el mismo motor del Accessibility Scanner, sobre HU05 (lista, vacío y error) y HU11 (detalle, formulario vacío, con errores, con duplicado y con datos válidos). Es una dependencia solo de pruebas y no usa `AccessibilityChecks.enable()` |

## 3. Resultados del Accessibility Scanner por vista

Las vistas se revisaron con el rol **Coleccionista**, porque el visitante ve las mismas pantallas con menos opciones (sin *Agregar álbum* ni *Agregar track*). Se usaron los datos de prueba del backend local (4 álbumes, 2 artistas y 2 coleccionistas). Las capturas *antes* son del Accessibility Scanner (los recuadros naranja marcan los elementos con sugerencias); las de *después* son de la app con las correcciones. Haz clic en una captura para verla en tamaño completo.

| Vista | Historia | Responsable | Sugerencias antes | Corregidas | Pendientes (justificadas) | Captura antes | Captura después | Issue |
|---|---|---|---|---|---|---|---|---|
| Selección de rol | – | Sebastián Guerrero Ríos | 0 | – | – | <a href="imagenes/a11y-scanner-00-seleccion-rol.png"><img src="imagenes/a11y-scanner-00-seleccion-rol.png" alt="Selección de rol, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-00-seleccion-rol.png"><img src="imagenes/a11y-scanner-despues-00-seleccion-rol.png" alt="Selección de rol, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Catálogo de álbumes (visitante y coleccionista) | HU01 | Sebastián Guerrero Ríos | 2 | 2 (A11Y-01, A11Y-03) | 0 | <a href="imagenes/a11y-scanner-01-catalogo-albumes.png"><img src="imagenes/a11y-scanner-01-catalogo-albumes.png" alt="Catálogo de álbumes, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-01-catalogo-albumes.png"><img src="imagenes/a11y-scanner-despues-01-catalogo-albumes.png" alt="Catálogo de álbumes, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Detalle de álbum (visitante y coleccionista) | HU02 | Sebastián Guerrero Ríos | 2 | 2 (A11Y-01, A11Y-02) | 0 | <a href="imagenes/a11y-scanner-02-detalle-album.png"><img src="imagenes/a11y-scanner-02-detalle-album.png" alt="Detalle de álbum, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-02-detalle-album.png"><img src="imagenes/a11y-scanner-despues-02-detalle-album.png" alt="Detalle de álbum, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Listado de artistas | HU03 | Sebastián Guerrero Ríos | 2 | 2 (A11Y-01, A11Y-03) | 0 | <a href="imagenes/a11y-scanner-03-listado-artistas.png"><img src="imagenes/a11y-scanner-03-listado-artistas.png" alt="Listado de artistas, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-03-listado-artistas.png"><img src="imagenes/a11y-scanner-despues-03-listado-artistas.png" alt="Listado de artistas, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Detalle de artista | HU04 | Sebastián Guerrero Ríos | 2 | 2 (A11Y-01, A11Y-02) | 0 | <a href="imagenes/a11y-scanner-04-detalle-artista.png"><img src="imagenes/a11y-scanner-04-detalle-artista.png" alt="Detalle de artista, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-04-detalle-artista.png"><img src="imagenes/a11y-scanner-despues-04-detalle-artista.png" alt="Detalle de artista, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Listado de coleccionistas | HU05 | Sebastián Guerrero Ríos<br>Verificación: Eduard Villamil Avellaneda | 4<br><sub>Verificación (19/11): 0 en el Scanner</sub> | 4 (A11Y-01, A11Y-03 y A11Y-08 en los dos avatares)<br><sub>Verificación: 2 hallazgos más, de código y fuente grande (A11Y-19, A11Y-20)</sub> | 0 | <a href="imagenes/a11y-scanner-05-listado-coleccionistas.png"><img src="imagenes/a11y-scanner-05-listado-coleccionistas.png" alt="Listado de coleccionistas, antes" width="140"></a><br><sub>Verificación</sub><br><a href="imagenes/a11y-scanner-verificacion-05-listado-coleccionistas.png"><img src="imagenes/a11y-scanner-verificacion-05-listado-coleccionistas.png" alt="Listado de coleccionistas, verificación antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-05-listado-coleccionistas.png"><img src="imagenes/a11y-scanner-despues-05-listado-coleccionistas.png" alt="Listado de coleccionistas, después" width="140"></a><br><sub>1 falso positivo, ver nota</sub><br><sub>Verificación</sub><br><a href="imagenes/a11y-scanner-despues-verificacion-05-listado-coleccionistas.png"><img src="imagenes/a11y-scanner-despues-verificacion-05-listado-coleccionistas.png" alt="Listado de coleccionistas, verificación después" width="140"></a> | #133, #134 |
| Detalle de coleccionista | HU06 | Sebastián Guerrero Ríos | 4 | 4 (A11Y-01, A11Y-02, A11Y-09, A11Y-10) | 0 | <a href="imagenes/a11y-scanner-06-detalle-coleccionista.png"><img src="imagenes/a11y-scanner-06-detalle-coleccionista.png" alt="Detalle de coleccionista, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-06-detalle-coleccionista.png"><img src="imagenes/a11y-scanner-despues-06-detalle-coleccionista.png" alt="Detalle de coleccionista, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Crear álbum | HU07 | Sebastián Guerrero Ríos | 6 (5 con el formulario vacío y 1 más con errores de validación) | 5 (A11Y-01, A11Y-02, A11Y-05, A11Y-06, A11Y-07) | 1 (A11Y-04, falso positivo de contraste) | <a href="imagenes/a11y-scanner-07-crear-album-vacio.png"><img src="imagenes/a11y-scanner-07-crear-album-vacio.png" alt="Crear álbum (vacío), antes" width="140"></a><br><sub>Vacío</sub><br><a href="imagenes/a11y-scanner-07-crear-album-errores.png"><img src="imagenes/a11y-scanner-07-crear-album-errores.png" alt="Crear álbum (con errores), antes" width="140"></a><br><sub>Con errores</sub> | <a href="imagenes/a11y-scanner-despues-07-crear-album-vacio.png"><img src="imagenes/a11y-scanner-despues-07-crear-album-vacio.png" alt="Crear álbum (vacío), después" width="140"></a><br><sub>Vacío</sub><br><a href="imagenes/a11y-scanner-despues-07-crear-album-errores.png"><img src="imagenes/a11y-scanner-despues-07-crear-album-errores.png" alt="Crear álbum (con errores), después" width="140"></a><br><sub>Con errores</sub><br><sub>solo falsos positivos, ver nota</sub> | |
| Agregar track | HU08 |  | – (aún no hay pantalla) | | | – | | |
| Comentar álbum | HU09 |  | – (aún no hay pantalla) | | | – | | |
| Agregar a favoritos | HU10 |  | – (aún no hay pantalla) | | | – | | |
| Agregar a colección | HU11 | Eduard Villamil Avellaneda | 7 (6 en esta vista: 2 en el formulario vacío y 4 con errores de validación; 1 más en el detalle del álbum, que es de HU02) | 6 (A11Y-11 y A11Y-12)<br><sub>Más 5 hallazgos de ATF, código y fuente grande: A11Y-14 a A11Y-18</sub> | 1 (A11Y-13, es de la fila de tracks de HU02: pendiente de su responsable, #127) | <a href="imagenes/a11y-scanner-11-detalle-boton.png"><img src="imagenes/a11y-scanner-11-detalle-boton.png" alt="Detalle con botón, antes" width="140"></a><br><sub>Detalle con botón</sub><br><a href="imagenes/a11y-scanner-11-agregar-coleccion-vacio.png"><img src="imagenes/a11y-scanner-11-agregar-coleccion-vacio.png" alt="Agregar a colección (vacío), antes" width="140"></a><br><sub>Vacío</sub><br><a href="imagenes/a11y-scanner-11-agregar-coleccion-errores.png"><img src="imagenes/a11y-scanner-11-agregar-coleccion-errores.png" alt="Agregar a colección (con errores), antes" width="140"></a><br><sub>Con errores</sub> | <a href="imagenes/a11y-scanner-despues-11-detalle-boton.png"><img src="imagenes/a11y-scanner-despues-11-detalle-boton.png" alt="Detalle con botón, después" width="140"></a><br><sub>Detalle con botón</sub><br><a href="imagenes/a11y-scanner-despues-11-agregar-coleccion-vacio.png"><img src="imagenes/a11y-scanner-despues-11-agregar-coleccion-vacio.png" alt="Agregar a colección (vacío), después" width="140"></a><br><sub>Vacío</sub><br><a href="imagenes/a11y-scanner-despues-11-agregar-coleccion-errores.png"><img src="imagenes/a11y-scanner-despues-11-agregar-coleccion-errores.png" alt="Agregar a colección (con errores), después" width="140"></a><br><sub>Con errores</sub><br><sub>capturas de pantalla de la app corregida; falta la segunda pasada del Scanner</sub> | #125, #126, #128, #129, #130, #131, #132 (y #127 de HU02) |
| **Total** | | | **29** (13 hallazgos distintos del Scanner, ver sección 4) | **27** | **2** (1 falso positivo de contraste, A11Y-04, y 1 de HU02 pendiente de su responsable, A11Y-13) | | ✏️ falta la segunda pasada del Scanner en HU05 y HU11 | |

En HU11 el Scanner reportó 7 sugerencias, todas de *Text Scaling*: 6 son del formulario (A11Y-11 y A11Y-12) y 1 es del detalle del álbum, pero de la fila de tracks de HU02 (`trackNumber`, A11Y-13), así que se reporta aparte. Además de las sugerencias del Scanner, la revisión de HU05 y HU11 encontró 7 hallazgos con ATF, el código y la fuente grande (A11Y-14 a A11Y-20). Los hallazgos de HU05 los encontró la verificación de Eduard sobre el trabajo de Sebastián: el Scanner no marcó nada en la vista.

En Crear álbum con el formulario vacío el scanner reportó 7 sugerencias, pero 2 son falsos positivos: el scanner leyó como *Unexposed Text* el texto de su propio menú flotante ("Record", "Turn off") encima de los campos *Nombre* y *URL de la portada*. No se cuentan.

**Segunda pasada (después de las correcciones).** Se volvió a revisar cada vista con la app de la rama `feature/accesibilidad`. Las únicas sugerencias que quedan son del mismo tipo de falso positivo: el OCR del scanner lee como *Unexposed Text* las palabras de su propio menú flotante ("Record", "Snapshot", "Turn off", "Collapse") que quedan encima de la vista al tomar el *Snapshot*. Pasa en Crear álbum y en el primer coleccionista del listado, que quedan debajo del menú. Además, en Crear álbum con el formulario vacío el scanner vuelve a marcar el contraste de *Guardar álbum* (A11Y-04), pero solo cuando el botón está cortado en el borde inferior de la pantalla; con el botón completo a la vista (formulario con errores, desplazado hasta abajo) no aparece.

### Resultados de Android Lint

| Rama | Comando | Advertencias totales | Categoría *Accessibility* | Otras categorías |
|---|---|---|---|---|
| `develop` (antes) | `./gradlew lintDebug` | 35 | **0** | 18 *Correctness* (versiones de dependencias y del AGP, 2 `UnusedAttribute`, 1 `Typos`), 16 *Productivity* (`UseTomlInstead`), 1 *Security* (`InsecureBaseConfiguration`) |
| `feature/A11Y-HU05-HU11` (después) | `./gradlew lintDebug` | 35 | **0** | Las mismas 35 advertencias. La dependencia de ATF (`espresso-accessibility`) se declaró primero con versión escrita en `app/build.gradle.kts` y subió Lint a 36 (`UseTomlInstead`); al pasarla al catálogo `gradle/libs.versions.toml` vuelve a 35. Las correcciones no agregan ni quitan ninguna |

Ningún chequeo de accesibilidad está desactivado o suprimido: el proyecto no tiene `lint.xml` ni bloque `lint {}` en Gradle, la sección *Disabled Checks* del reporte no incluye chequeos de la categoría *Accessibility*, y los únicos `tools:ignore` del código son `UnusedAttribute` y `UseAppTint`. Lint no encontró los problemas que sí marcó el Accessibility Scanner (A11Y-01 a A11Y-10) porque son de tamaño, texto escalable y descripciones repetidas en tiempo de ejecución, que el análisis estático no revisa. Las 35 advertencias de otras categorías no son de accesibilidad y quedan fuera de esta actividad.

## 4. Hallazgos y correcciones

| ID | Vista | Criterio | Hallazgo | Corrección | Archivo | Responsable | PR |
|---|---|---|---|---|---|---|---|
| A11Y-01 | Todas menos selección de rol | A11Y-C5 | *Text Scaling*: la fila de la barra superior tiene alto fijo de `64dp` y contiene el título con texto escalable; con fuente grande el título se puede cortar | La fila usa `wrap_content` con `minHeight="64dp"`: se ve igual y crece si el texto es grande | `app/src/main/res/layout/activity_main.xml` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-02 | Detalle de álbum, detalle de artista, detalle de coleccionista y crear álbum | A11Y-C3 | *Touch target*: el botón de volver/cerrar (`topBarIcon`) mide 40 × 40 dp, menos de los 48 dp mínimos | `topBarIcon` mide 48 × 48 dp con `padding` de 12dp (el ícono sigue en 24dp) y `marginStart` de -12dp para no mover el título | `app/src/main/res/layout/activity_main.xml` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-03 | Catálogo de álbumes, listado de artistas y listado de coleccionistas | A11Y-C1 | *Item descriptions*: el título de la barra superior (`topBarTitle`, p. ej. "Álbumes") se lee igual que la opción seleccionada de la barra de navegación inferior | El título ya era encabezado; en las secciones principales ahora tiene `contentDescription` "Sección Álbumes" (Artistas, Coleccionistas), distinto de la opción de la barra inferior. El texto visible no cambia | `MainActivity.kt`, `strings.xml` (`top_bar_section`) | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-04 | Crear álbum (formulario vacío) | A11Y-C4 | *Text contrast*: el texto del botón *Guardar álbum* no tiene suficiente contraste con su fondo | Sin cambio (justificada): falso positivo. El texto `md_on_primary` (#561F00) sobre `md_primary` (#FFB693) tiene contraste de ≈ 7.9:1. El scanner solo lo marca cuando el botón está cortado en el borde de la pantalla; con el botón completo no aparece | `app/src/main/res/values/colors.xml` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-05 | Crear álbum | A11Y-C5 | *Text Scaling*: el botón *Guardar álbum* tiene alto fijo de `56dp` con texto escalable | *Guardar álbum* usa `wrap_content` con `minHeight="56dp"` | `app/src/main/res/layout/fragment_create_album.xml` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-06 | Crear álbum | A11Y-C2 | *Item descriptions*: los íconos de desplegable de *Género* y *Sello discográfico* tienen la misma descripción ("Show dropdown menu") | `endIconContentDescription` propio: "Ver géneros" y "Ver sellos discográficos" | `fragment_create_album.xml`, `strings.xml` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-07 | Crear álbum (con errores) | A11Y-C2 | *Item descriptions*: los cinco mensajes de error dicen "Este campo es obligatorio." y no indican a qué campo pertenecen | Cada campo tiene su propio mensaje ("El nombre es obligatorio.", "La URL de la portada es obligatoria.", …). Se actualizó la prueba E2E CP-HU07-03 y CP-HU07-05 | `CreateAlbumFragment.kt`, `strings.xml`, `CreateAlbumE2ETest.kt` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-08 | Listado de coleccionistas | A11Y-C5 | *Text Scaling*: el avatar con iniciales (`collectorAvatar`) tiene tamaño fijo de 56 × 56 dp y texto escalable | El avatar usa `wrap_content` con `minWidth`/`minHeight` de 56dp: se ve igual y crece con fuente grande | `app/src/main/res/layout/item_collector.xml` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-09 | Detalle de coleccionista | A11Y-C5 | *Text Scaling*: el avatar con iniciales (`detailAvatar`) tiene tamaño fijo de 88 × 88 dp y texto escalable | El avatar usa `wrap_content` con `minWidth`/`minHeight` de 88dp | `app/src/main/res/layout/fragment_collector_detail.xml` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-10 | Detalle de coleccionista | A11Y-C1 | *Item descriptions*: los contadores de *Artistas favoritos*, *Álbumes* y *Comentarios* se leen solo como "1" | Cada contador tiene `contentDescription` con plural: "1 artista favorito", "1 álbum", "1 comentario" | `CollectorDetailFragment.kt`, `strings.xml` | Sebastián Guerrero Ríos | `feature/accesibilidad` |
| A11Y-11 | Agregar a colección (formulario) | A11Y-C5 | *Text Scaling*: el botón *Agregar a la colección* (`saveButton`) tiene alto fijo de `56dp` con texto escalable | `wrap_content` con `minHeight="56dp"`, igual que A11Y-05 | `app/src/main/res/layout/fragment_add_to_collection.xml` | Eduard Villamil Avellaneda | #135 |
| A11Y-12 | Agregar a colección (formulario) | A11Y-C5 | *Text Scaling*: los botones *Activo* e *Inactivo* tienen alto fijo de `48dp` con texto escalable | `wrap_content` con `minHeight="48dp"` | `fragment_add_to_collection.xml` | Eduard Villamil Avellaneda | #135 |
| A11Y-13 | Detalle de álbum, fila de tracks (HU02) | A11Y-C5 | *Text Scaling*: el número del track (`trackNumber`) tiene ancho fijo de `28dp` con texto escalable | Sin cambio en esta rama: es de HU02. Pendiente de su responsable (#127) | `app/src/main/res/layout/item_track.xml` | Sebastián Guerrero Ríos (pendiente) | – |
| A11Y-14 | Agregar a colección (formulario) | A11Y-C2 | La etiqueta *Estado \** usa `labelFor` apuntando a un grupo de botones; `labelFor` solo sirve para campos de texto y TalkBack no la relaciona con *Activo* e *Inactivo* | Se quita `labelFor`; la etiqueta es un elemento propio con descripción «Estado, obligatorio» y se lee justo antes de los botones | `fragment_add_to_collection.xml`, `strings_add_to_collection.xml` | Eduard Villamil Avellaneda | #135 |
| A11Y-15 | Agregar a colección (formulario) y campo común de coleccionista (HU09, HU10) | A11Y-C2 | «Precio \*» y «Coleccionista \*» se leen «asterisco» | La etiqueta conserva `labelFor` (el campo se anuncia con su nombre, WCAG 1.3.1, igual que HU07 y HU08) y su `contentDescription` sin asterisco («Precio, obligatorio», «Coleccionista, obligatorio»). El texto visible no cambia. ATF marca el texto duplicado entre etiqueta y campo (*DuplicateSpeakableTextCheck*): es el patrón de dos paradas de foco unidas por `labelFor` que el Scanner acepta, y la prueba solo suprime ese chequeo para `collectorInput` y `priceInput`. Una prueba comprueba, sin TalkBack, que `labeledBy` de cada campo sea su etiqueta | `fragment_add_to_collection.xml`, `include_collector_field.xml`, `strings_add_to_collection.xml`, `strings_collector_form.xml`, `AccessibilityTestUtils.kt`, `AccesibilidadColeccionistasE2ETest.kt` | Eduard Villamil Avellaneda | #135 |
| A11Y-16 | Agregar a colección (con errores) | A11Y-C7 | El aviso y el error de estado eran *live region* a la vez y se pisaban: TalkBack puede leer solo uno | El aviso (`errorBanner`) es la única *live region* (`polite`) y se anuncia solo; es un solo elemento para TalkBack (`setScreenReaderFocusable`, sin foco de teclado ni de toque) y, al aparecer, se le lleva el foco de TalkBack con `performAccessibilityAction(ACTION_ACCESSIBILITY_FOCUS)`, no con `requestFocus()` (que mueve el foco del teclado). El error de estado (`statusError`) no es *live region*: TalkBack lo lee al recorrer los campos | `fragment_add_to_collection.xml`, `AddToCollectionFragment.kt` | Eduard Villamil Avellaneda | #135 |
| A11Y-17 | Agregar a colección | A11Y-C6 | La tarjeta del álbum se leía en tres partes («Álbum», nombre, «artista · n tracks») | La tarjeta es un solo elemento (`setScreenReaderFocusable`) | `AddToCollectionFragment.kt` | Eduard Villamil Avellaneda | #135 |
| A11Y-18 | Agregar a colección | A11Y-C5 | Con fuente 2.0 se cortaba el artista y se perdía «· n tracks» (`albumInfo`, `maxLines=1`) | `albumInfo` admite 2 líneas; con fuente normal se ve igual | `fragment_add_to_collection.xml` | Eduard Villamil Avellaneda | #135 |
| A11Y-19 | Listado de coleccionistas (vacío y error) | A11Y-C7, A11Y-C6 | El contenedor de los estados vacío y de error no era *live region* (si falla la carga, TalkBack no lo anunciaba) y el título no era encabezado | `accessibilityLiveRegion="polite"` en `messageContainer` y `messageTitle` como encabezado | `fragment_collector_list.xml`, `CollectorListFragment.kt` | Eduard Villamil Avellaneda | #135 |
| A11Y-20 | Listado de coleccionistas | A11Y-C5 | Con fuente 2.0 se cortaban el nombre y el correo de las tarjetas (`maxLines=1`) | `collectorName` y `collectorEmail` admiten 2 líneas; con fuente normal se ve igual | `app/src/main/res/layout/item_collector.xml` | Eduard Villamil Avellaneda | #135 |

**Falso positivo de ATF.** En todas las pantallas secundarias ATF marca el botón de volver (`topBarIcon`, A11Y-02) con un ancho de 36 dp. La vista mide 48 × 48 dp; su `marginStart` de -12 dp la mete en el relleno de la barra y ATF toma como tamaño lo que el padre recorta al dibujar (`clipToPadding`), no el área táctil. El Accessibility Scanner no lo marca. En la prueba solo se suprime ese chequeo para ese id; cualquier otro hallazgo la hace fallar.

**Revisados y descartados en HU05 y HU11.** El botón *Reintentar* mide más de 48 dp (ATF no lo marca); el contador de la cabecera ya usa plural; las tarjetas del listado ya se leen como una unidad y el avatar no se lee aparte; *Agregar a la colección* y *Cancelar* anuncian «desactivado» solos mientras se guarda, porque el estado `enabled` lo expone la propia vista. **Pendiente fuera de estas vistas:** con fuente 2.0 el título de la barra superior (`activity_main.xml`, compartida) se corta con «…».

**Fuente grande (2.0) después de las correcciones.** <a href="imagenes/a11y-fuente-grande-05-listado-coleccionistas.png"><img src="imagenes/a11y-fuente-grande-05-listado-coleccionistas.png" alt="Listado de coleccionistas con fuente 2.0" width="140"></a> <a href="imagenes/a11y-fuente-grande-11-agregar-coleccion.png"><img src="imagenes/a11y-fuente-grande-11-agregar-coleccion.png" alt="Agregar a colección con fuente 2.0" width="140"></a>

## 5. Recorrido con TalkBack

| Flujo | Historia | Dispositivo | ¿Se completa solo con TalkBack? | Observaciones | Responsable |
|---|---|---|---|---|---|
| Elegir rol y ver el catálogo | HU01 | | | | |
| Abrir el detalle de un álbum | HU02 | | | | |
| Ver artistas y abrir uno | HU03, HU04 | | | | |
| Ver coleccionistas y abrir uno | HU05, HU06 | | | | ✏️ HU05: Eduard (HU06: su responsable) | |
| Crear un álbum | HU07 | | | | |
| Agregar un track | HU08 | | | | |
| Comentar un álbum | HU09 | | | | |
| Agregar un artista a favoritos | HU10 | | | | |
| Agregar un álbum a una colección | HU11 | ✏️ | ✏️ | ✏️ | Eduard Villamil Avellaneda |

## 6. Buenas prácticas aplicadas por historia

| Criterio | Rol | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A11Y-C1 Descripciones |  |  |  |  |  | ✅ |  |  |  |  |  | ✅ |
| A11Y-C2 Etiquetas de campos | – | – | – | – | – | – | – |  |  |  |  | ✅ |
| A11Y-C3 Áreas táctiles |  |  |  |  |  | ✅ |  |  |  |  |  | ✅ |
| A11Y-C4 Contraste |  |  |  |  |  | ✅ |  |  |  |  |  | ✅ |
| A11Y-C5 Texto escalable |  |  |  |  |  | ✅ |  |  |  |  |  | ✅ |
| A11Y-C6 Encabezados y orden |  |  |  |  |  | ✅ |  |  |  |  |  | ✅ |
| A11Y-C7 Estados anunciados |  |  |  |  |  | ✅ |  |  |  |  |  | ✅ |

## 7. Defectos de accesibilidad reportados

| Issue | Vista | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|
| #125 | HU11 · botón *Agregar a la colección* con alto fijo | Media | Corregido, pendiente del merge del PR | #135 |
| #126 | HU11 · botones *Activo* e *Inactivo* con alto fijo | Media | Corregido, pendiente del merge del PR | #135 |
| #127 | HU02 · `trackNumber` con ancho fijo (hallado al revisar HU11) | Baja | Abierto, asignado a Sebastián Guerrero Ríos | – |
| #128 | HU11 · etiqueta *Estado* sin relación con los botones | Media | Corregido, pendiente del merge del PR | #135 |
| #129 | HU11 · *Coleccionista* y *Precio* se leen con asterisco y repiten la etiqueta (campo común: HU09, HU10) | Media | Corregido, pendiente del merge del PR | #135 |
| #130 | HU11 · el aviso de errores no recibía el foco | Media | Corregido, pendiente del merge del PR | #135 |
| #131 | HU11 · la tarjeta del álbum se leía en tres partes | Baja | Corregido, pendiente del merge del PR | #135 |
| #132 | HU11 · con fuente grande se cortaba el artista y los tracks | Baja | Corregido, pendiente del merge del PR | #135 |
| #133 | HU05 · estados vacío y de error sin anuncio ni encabezado | Media | Corregido, pendiente del merge del PR | #135 |
| #134 | HU05 · con fuente grande se cortaban el nombre y el correo | Baja | Corregido, pendiente del merge del PR | #135 |
| #136 | Barra superior (`activity_main.xml`, todas las vistas) · con fuente 2.0 el título se corta con «…» | Media | Pendiente de su responsable (`jframirezp`, rol y navegación); no se corrige en #135 | — |

## 8. Conclusiones

El Accessibility Scanner encontró 22 sugerencias en las 8 vistas que hoy existen en la app, que corresponden a 10 hallazgos distintos. La selección de rol no tiene sugerencias. La mayoría de las sugerencias se repiten en varias vistas porque vienen de la barra superior compartida (`activity_main.xml`): el alto fijo de la fila (A11Y-01) aparece en las 7 vistas con barra, el botón de volver de 40 dp (A11Y-02) en las 4 pantallas secundarias y el título repetido con la navegación inferior (A11Y-03) en los 3 listados. Corregir esos tres puntos en un solo archivo elimina 14 de las 22 sugerencias.

La vista con más hallazgos es Crear álbum (HU07), que es la única con formulario: contraste y alto fijo del botón *Guardar álbum*, íconos de desplegable con la misma descripción y mensajes de error que no dicen a qué campo pertenecen. Las demás vistas solo tienen hallazgos de texto escalable en los avatares de coleccionistas y de contadores sin contexto.

Ningún hallazgo es de imágenes sin descripción: las carátulas y las fotos de artistas ya tienen `contentDescription`. Las historias HU08 a HU10 todavía no tienen pantalla, así que se deben revisar cuando se implementen.

**Correcciones.** En la rama `feature/accesibilidad` se corrigieron 9 de los 10 hallazgos (21 de las 22 sugerencias). El décimo, el contraste de *Guardar álbum* (A11Y-04), es un falso positivo: el contraste real es de ≈ 7.9:1 y el scanner solo lo marca cuando el botón está cortado en el borde de la pantalla. En la segunda pasada del scanner ninguna vista tiene sugerencias reales; solo quedan lecturas del OCR sobre el menú flotante del propio scanner. Los cambios no alteran cómo se ve la app con el tamaño de fuente normal.

**Pruebas.** Después de las correcciones pasan las 169 pruebas unitarias y las 47 pruebas E2E (Espresso) en el emulador *Medium Phone API 37* con el backend local. La única prueba que hubo que ajustar fue la de Crear álbum (CP-HU07-03 y CP-HU07-05), porque ahora cada campo tiene su propio mensaje de obligatorio.

**Android Lint.** La categoría *Accessibility* no tiene advertencias ni antes ni después de las correcciones (0 de 35 advertencias en total), sin chequeos desactivados ni suprimidos. El análisis estático confirma que las imágenes tienen descripción y los campos tienen etiqueta, pero no reemplaza al scanner: ninguno de los 10 hallazgos de la sección 4 lo detecta Lint.

**HU05 y HU11 (verificación de Eduard Villamil Avellaneda, 19/11/2026).** HU05 ya estaba corregida por Sebastián y el Scanner no marca nada en la vista; al verificarla con ATF, los estados vacío y de error y la fuente grande aparecieron dos mejoras más: los estados vacío y de error no se anunciaban con TalkBack (A11Y-19) y con fuente 2.0 se cortaban el nombre y el correo (A11Y-20). HU11, que nunca se había revisado, tenía 6 sugerencias del Scanner de *Text Scaling* en el formulario (A11Y-11 y A11Y-12) y otros 5 hallazgos de ATF, código y fuente grande: etiquetas con asterisco y duplicadas, «Estado» sin relación con sus botones, aviso de errores sin foco, tarjeta del álbum en tres partes y artista cortado con fuente grande (A11Y-14 a A11Y-18). El campo común de coleccionista se corrigió una sola vez y la mejora llega también a HU09 y HU10. La sugerencia del número de track en el detalle del álbum es de HU02 (A11Y-13) y queda pendiente de su responsable. ATF pasa en las seis situaciones de HU05 y HU11 (`AccesibilidadColeccionistasE2ETest`, 8 casos), Lint sigue en 0 de *Accessibility* y los cambios no alteran cómo se ve la app con la fuente normal.

Falta completar el recorrido con TalkBack, la segunda pasada del Scanner en HU05 y HU11 y la revisión de HU08, HU09 y HU10.
