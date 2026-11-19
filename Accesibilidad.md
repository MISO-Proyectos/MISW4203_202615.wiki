# Accesibilidad · Análisis de la app

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 18/11/2026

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

## 3. Resultados del Accessibility Scanner por vista

Las vistas se revisaron con el rol **Coleccionista**, porque el visitante ve las mismas pantallas con menos opciones (sin *Agregar álbum* ni *Agregar track*). Se usaron los datos de prueba del backend local (4 álbumes, 2 artistas y 2 coleccionistas). Las capturas *antes* son del Accessibility Scanner (los recuadros naranja marcan los elementos con sugerencias); las de *después* son de la app con las correcciones. Haz clic en una captura para verla en tamaño completo.

| Vista | Historia | Responsable | Sugerencias antes | Corregidas | Pendientes (justificadas) | Captura antes | Captura después | Issue |
|---|---|---|---|---|---|---|---|---|
| Selección de rol | – | Sebastián Guerrero Ríos | 0 | – | – | <a href="imagenes/a11y-scanner-00-seleccion-rol.png"><img src="imagenes/a11y-scanner-00-seleccion-rol.png" alt="Selección de rol, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-00-seleccion-rol.png"><img src="imagenes/a11y-scanner-despues-00-seleccion-rol.png" alt="Selección de rol, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Catálogo de álbumes (visitante y coleccionista) | HU01 | Sebastián Guerrero Ríos | 2 | 2 (A11Y-01, A11Y-03) | 0 | <a href="imagenes/a11y-scanner-01-catalogo-albumes.png"><img src="imagenes/a11y-scanner-01-catalogo-albumes.png" alt="Catálogo de álbumes, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-01-catalogo-albumes.png"><img src="imagenes/a11y-scanner-despues-01-catalogo-albumes.png" alt="Catálogo de álbumes, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Detalle de álbum (visitante y coleccionista) | HU02 | Sebastián Guerrero Ríos | 2 | 2 (A11Y-01, A11Y-02) | 0 | <a href="imagenes/a11y-scanner-02-detalle-album.png"><img src="imagenes/a11y-scanner-02-detalle-album.png" alt="Detalle de álbum, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-02-detalle-album.png"><img src="imagenes/a11y-scanner-despues-02-detalle-album.png" alt="Detalle de álbum, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Listado de artistas | HU03 | Sebastián Guerrero Ríos | 2 | 2 (A11Y-01, A11Y-03) | 0 | <a href="imagenes/a11y-scanner-03-listado-artistas.png"><img src="imagenes/a11y-scanner-03-listado-artistas.png" alt="Listado de artistas, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-03-listado-artistas.png"><img src="imagenes/a11y-scanner-despues-03-listado-artistas.png" alt="Listado de artistas, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Detalle de artista | HU04 | Sebastián Guerrero Ríos | 2 | 2 (A11Y-01, A11Y-02) | 0 | <a href="imagenes/a11y-scanner-04-detalle-artista.png"><img src="imagenes/a11y-scanner-04-detalle-artista.png" alt="Detalle de artista, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-04-detalle-artista.png"><img src="imagenes/a11y-scanner-despues-04-detalle-artista.png" alt="Detalle de artista, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Listado de coleccionistas | HU05 | Sebastián Guerrero Ríos | 4 | 4 (A11Y-01, A11Y-03 y A11Y-08 en los dos avatares) | 0 | <a href="imagenes/a11y-scanner-05-listado-coleccionistas.png"><img src="imagenes/a11y-scanner-05-listado-coleccionistas.png" alt="Listado de coleccionistas, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-05-listado-coleccionistas.png"><img src="imagenes/a11y-scanner-despues-05-listado-coleccionistas.png" alt="Listado de coleccionistas, después" width="140"></a><br><sub>1 falso positivo, ver nota</sub> | |
| Detalle de coleccionista | HU06 | Sebastián Guerrero Ríos | 4 | 4 (A11Y-01, A11Y-02, A11Y-09, A11Y-10) | 0 | <a href="imagenes/a11y-scanner-06-detalle-coleccionista.png"><img src="imagenes/a11y-scanner-06-detalle-coleccionista.png" alt="Detalle de coleccionista, antes" width="140"></a> | <a href="imagenes/a11y-scanner-despues-06-detalle-coleccionista.png"><img src="imagenes/a11y-scanner-despues-06-detalle-coleccionista.png" alt="Detalle de coleccionista, después" width="140"></a><br><sub>0 sugerencias</sub> | |
| Crear álbum | HU07 | Sebastián Guerrero Ríos | 6 (5 con el formulario vacío y 1 más con errores de validación) | 5 (A11Y-01, A11Y-02, A11Y-05, A11Y-06, A11Y-07) | 1 (A11Y-04, falso positivo de contraste) | <a href="imagenes/a11y-scanner-07-crear-album-vacio.png"><img src="imagenes/a11y-scanner-07-crear-album-vacio.png" alt="Crear álbum (vacío), antes" width="140"></a><br><sub>Vacío</sub><br><a href="imagenes/a11y-scanner-07-crear-album-errores.png"><img src="imagenes/a11y-scanner-07-crear-album-errores.png" alt="Crear álbum (con errores), antes" width="140"></a><br><sub>Con errores</sub> | <a href="imagenes/a11y-scanner-despues-07-crear-album-vacio.png"><img src="imagenes/a11y-scanner-despues-07-crear-album-vacio.png" alt="Crear álbum (vacío), después" width="140"></a><br><sub>Vacío</sub><br><a href="imagenes/a11y-scanner-despues-07-crear-album-errores.png"><img src="imagenes/a11y-scanner-despues-07-crear-album-errores.png" alt="Crear álbum (con errores), después" width="140"></a><br><sub>Con errores</sub><br><sub>solo falsos positivos, ver nota</sub> | |
| Agregar track | HU08 |  | – (aún no hay pantalla) | | | – | | |
| Comentar álbum | HU09 |  | – (aún no hay pantalla) | | | – | | |
| Agregar a favoritos | HU10 |  | – (aún no hay pantalla) | | | – | | |
| Agregar a colección | HU11 |  | – (aún no hay pantalla) | | | – | | |
| **Total** | | | **22** (10 hallazgos distintos, ver sección 4) | **21** | **1** (justificada) | | **0** sugerencias reales | |

En Crear álbum con el formulario vacío el scanner reportó 7 sugerencias, pero 2 son falsos positivos: el scanner leyó como *Unexposed Text* el texto de su propio menú flotante ("Record", "Turn off") encima de los campos *Nombre* y *URL de la portada*. No se cuentan.

**Segunda pasada (después de las correcciones).** Se volvió a revisar cada vista con la app de la rama `feature/accesibilidad`. Las únicas sugerencias que quedan son del mismo tipo de falso positivo: el OCR del scanner lee como *Unexposed Text* las palabras de su propio menú flotante ("Record", "Snapshot", "Turn off", "Collapse") que quedan encima de la vista al tomar el *Snapshot*. Pasa en Crear álbum y en el primer coleccionista del listado, que quedan debajo del menú. Además, en Crear álbum con el formulario vacío el scanner vuelve a marcar el contraste de *Guardar álbum* (A11Y-04), pero solo cuando el botón está cortado en el borde inferior de la pantalla; con el botón completo a la vista (formulario con errores, desplazado hasta abajo) no aparece.

### Resultados de Android Lint

| Rama | Comando | Advertencias totales | Categoría *Accessibility* | Otras categorías |
|---|---|---|---|---|
| `develop` (antes) | `./gradlew lintDebug` | 35 | **0** | 18 *Correctness* (versiones de dependencias y del AGP, 2 `UnusedAttribute`, 1 `Typos`), 16 *Productivity* (`UseTomlInstead`), 1 *Security* (`InsecureBaseConfiguration`) |
| `feature/accesibilidad` (después) | `./gradlew lintDebug` | 35 | **0** | Las mismas 35 advertencias; las correcciones no agregan ni quitan ninguna |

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

## 5. Recorrido con TalkBack

| Flujo | Historia | Dispositivo | ¿Se completa solo con TalkBack? | Observaciones | Responsable |
|---|---|---|---|---|---|
| Elegir rol y ver el catálogo | HU01 | | | | |
| Abrir el detalle de un álbum | HU02 | | | | |
| Ver artistas y abrir uno | HU03, HU04 | | | | |
| Ver coleccionistas y abrir uno | HU05, HU06 | | | | |
| Crear un álbum | HU07 | | | | |
| Agregar un track | HU08 | | | | |
| Comentar un álbum | HU09 | | | | |
| Agregar un artista a favoritos | HU10 | | | | |
| Agregar un álbum a una colección | HU11 | | | | |

## 6. Buenas prácticas aplicadas por historia

| Criterio | Rol | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A11Y-C1 Descripciones | | | | | | | | | | | | |
| A11Y-C2 Etiquetas de campos | – | – | – | – | – | – | – | | | | | |
| A11Y-C3 Áreas táctiles | | | | | | | | | | | | |
| A11Y-C4 Contraste | | | | | | | | | | | | |
| A11Y-C5 Texto escalable | | | | | | | | | | | | |
| A11Y-C6 Encabezados y orden | | | | | | | | | | | | |
| A11Y-C7 Estados anunciados | | | | | | | | | | | | |

## 7. Defectos de accesibilidad reportados

| Issue | Vista | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|
| ✏️ | | | | |

## 8. Conclusiones

El Accessibility Scanner encontró 22 sugerencias en las 8 vistas que hoy existen en la app, que corresponden a 10 hallazgos distintos. La selección de rol no tiene sugerencias. La mayoría de las sugerencias se repiten en varias vistas porque vienen de la barra superior compartida (`activity_main.xml`): el alto fijo de la fila (A11Y-01) aparece en las 7 vistas con barra, el botón de volver de 40 dp (A11Y-02) en las 4 pantallas secundarias y el título repetido con la navegación inferior (A11Y-03) en los 3 listados. Corregir esos tres puntos en un solo archivo elimina 14 de las 22 sugerencias.

La vista con más hallazgos es Crear álbum (HU07), que es la única con formulario: contraste y alto fijo del botón *Guardar álbum*, íconos de desplegable con la misma descripción y mensajes de error que no dicen a qué campo pertenecen. Las demás vistas solo tienen hallazgos de texto escalable en los avatares de coleccionistas y de contadores sin contexto.

Ningún hallazgo es de imágenes sin descripción: las carátulas y las fotos de artistas ya tienen `contentDescription`. Las historias HU08 a HU11 todavía no tienen pantalla, así que se deben revisar cuando se implementen.

**Correcciones.** En la rama `feature/accesibilidad` se corrigieron 9 de los 10 hallazgos (21 de las 22 sugerencias). El décimo, el contraste de *Guardar álbum* (A11Y-04), es un falso positivo: el contraste real es de ≈ 7.9:1 y el scanner solo lo marca cuando el botón está cortado en el borde de la pantalla. En la segunda pasada del scanner ninguna vista tiene sugerencias reales; solo quedan lecturas del OCR sobre el menú flotante del propio scanner. Los cambios no alteran cómo se ve la app con el tamaño de fuente normal.

**Pruebas.** Después de las correcciones pasan las 169 pruebas unitarias y las 47 pruebas E2E (Espresso) en el emulador *Medium Phone API 37* con el backend local. La única prueba que hubo que ajustar fue la de Crear álbum (CP-HU07-03 y CP-HU07-05), porque ahora cada campo tiene su propio mensaje de obligatorio.

**Android Lint.** La categoría *Accessibility* no tiene advertencias ni antes ni después de las correcciones (0 de 35 advertencias en total), sin chequeos desactivados ni suprimidos. El análisis estático confirma que las imágenes tienen descripción y los campos tienen etiqueta, pero no reemplaza al scanner: ninguno de los 10 hallazgos de la sección 4 lo detecta Lint.

Falta completar el recorrido con TalkBack.
