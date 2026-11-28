# Micro-optimizaciones y buenas prácticas · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 28 de noviembre de 2026

En esta página documentamos las micro-optimizaciones de la iteración 3 y las buenas prácticas que usa la app para mejorar el consumo de memoria, evitar ANR y mejorar la accesibilidad. Continúa la página de [micro-optimizaciones del Sprint 2](Micro-optimizaciones), donde están las de HU01 a HU06. El efecto se mide en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) y la accesibilidad se reporta en [Accesibilidad](Accesibilidad).

**PR de la iteración:**

| PR | Qué incluye | Estado |
|---|---|---|
| [#119](https://github.com/MISO-Proyectos/MISW4203_202615/pull/119) | S3: base común de los formularios del coleccionista | Integrado en `develop` |
| [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120) | HU11: agregar álbum a coleccionista | Integrado en `develop` |
| [#123](https://github.com/MISO-Proyectos/MISW4203_202615/pull/123) | HU10-T1: capa de datos para agregar un artista favorito | Integrado en `develop` |
| [#124](https://github.com/MISO-Proyectos/MISW4203_202615/pull/124) | HU10-T2: formulario para agregar un artista a favoritos | Integrado en `develop` |
| [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135) | Accesibilidad: verificación de HU05 y revisión de HU11 | Integrado en `develop` |
| [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141) | El aviso del detalle del álbum se cierra al salir de la pantalla | Integrado en `develop` |
| [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) | Accesibilidad HU11: aviso de errores con live region y etiquetas con labelFor | Integrado en `develop` |
| [#144](https://github.com/MISO-Proyectos/MISW4203_202615/pull/144) | Accesibilidad: el aviso de éxito del detalle se lee completo con TalkBack | Integrado en `develop` |
| [#147](https://github.com/MISO-Proyectos/MISW4203_202615/pull/147) | Accesibilidad HU06: detalle del coleccionista | Integrado en `develop` |
| [#148](https://github.com/MISO-Proyectos/MISW4203_202615/pull/148) | S3-T5: accesibilidad de agregar a favoritos (HU10) | Integrado en `develop` |
| [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149) | Accesibilidad HU11: al guardar no se desactivan los campos y el aviso de éxito se lee completo | Integrado en `develop` |
| [#152](https://github.com/MISO-Proyectos/MISW4203_202615/pull/152) | Accesibilidad HU02: el número del track ya no tiene ancho fijo (A11Y-13) | Integrado en `develop` |
| [#153](https://github.com/MISO-Proyectos/MISW4203_202615/pull/153) | Accesibilidad: el título de la barra superior usa hasta dos líneas con fuente grande (A11Y-30) | Integrado en `develop` |
| [#154](https://github.com/MISO-Proyectos/MISW4203_202615/pull/154) | Accesibilidad HU10: el campo Coleccionista queda activo al guardar | Integrado en `develop` |
| [#155](https://github.com/MISO-Proyectos/MISW4203_202615/pull/155) | Release v2.1.0: avance de la Iteración 3 (HU07 a HU11 y accesibilidad) | Integrado en `main` |
| [#174](https://github.com/MISO-Proyectos/MISW4203_202615/pull/174) | Lint: se elimina la cadena cancel sin usar | Integrado en `develop` |
| [#180](https://github.com/MISO-Proyectos/MISW4203_202615/pull/180) | Selección de rol: un segundo toque seguido ya no cierra la app | Integrado en `develop` |
| [#182](https://github.com/MISO-Proyectos/MISW4203_202615/pull/182) | Navegación: un segundo toque seguido ya no cierra la app en listados y detalles | Integrado en `develop` |
| [#184](https://github.com/MISO-Proyectos/MISW4203_202615/pull/184) | Accesibilidad: HU08 y HU09 con fuente grande (botón Guardar y tarjeta del álbum) | Integrado en `develop` |
| [#185](https://github.com/MISO-Proyectos/MISW4203_202615/pull/185) | Micro-optimizaciones HU07 y HU08: campos activos al guardar e indicador anunciado | Integrado en `develop` |

---

## 1. Herramientas y cómo se ejecutan

| Herramienta | Comando o lugar | Reporte |
|---|---|---|
| Android Lint | `.\gradlew.bat lintDebug` o **Code → Inspect Code** en Android Studio | `app/build/reports/lint-results-debug.html` (y `.xml`) |
| StrictMode (*debug*) | Se activa en `VinilosApplication.enableStrictMode()` y reporta en Logcat con la etiqueta `StrictMode` | Logcat |
| LeakCanary 2.14 (*debug*) | `debugImplementation("com.squareup.leakcanary:leakcanary-android:2.14")` en `app/build.gradle.kts`. Solo está en la variante *debug*; agrega un segundo ícono «Leaks» y gasta CPU y memoria | Notificación en el celular |
| Android Studio Profiler | **View → Tool Windows → Profiler** | Ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) |
| ATF (*Accessibility Test Framework*) | `androidTestImplementation(libs.androidx.espresso.accessibility)`; lo corren las pruebas `Accesibilidad…` y `CollectorDetailAccessibilityTest` con `.\gradlew.bat connectedDebugAndroidTest` | Reporte de las E2E: `app/build/reports/androidTests/connected/debug/index.html` |
| Accessibility Scanner y TalkBack | Revisión manual en el emulador | [Accesibilidad](Accesibilidad) |

Las categorías de Lint que más interesan son **Performance** (por ejemplo `Overdraw`, `UnusedResources`, `NotifyDataSetChanged`, `DrawAllocation`), **Correctness** y **Accessibility**.

## 2. Línea base (versión `v2.0.0`)

Se corrió `.\gradlew.bat lintDebug` el 24 de noviembre de 2026 sobre la etiqueta `v2.0.0` y sobre `develop`, en un clon limpio. `develop` sirvió como punto de comparación mientras no existía `v3.0.0`. La fila `v3.0.0` se midió el 28 de noviembre; sus categorías son las mismas de `v2.0.0` (columna `v2.0.0` de la tabla siguiente).

| Fecha | Rama / commit | Errores | Advertencias | De ellas, de *Performance* | De ellas, de *Accessibility* | Reporte |
|---|---|---|---|---|---|---|
| 24 nov. 2026 | `v2.0.0` (`26b3e56`) | 0 | 34 | 0 | 0 | Salida de `lintDebug` de esa fecha, sin archivo adjunto |
| 24 nov. 2026 | `develop` (`1621ffc`, comparación) | 0 | 35 | 1 | 0 | Salida de `lintDebug` de esa fecha, sin archivo adjunto |
| 26 nov. 2026 | `develop` (`597cddb`) | 0 | 34 | 0 | 0 | Salida de `lintDebug` de esa fecha, sin archivo adjunto |
| 28 nov. 2026 | `v3.0.0` (`8757427`) | 0 | 34 | 0 | 0 | Salida de `lintDebug` de esa fecha, sin archivo adjunto |

**Desglose por categoría**

| Categoría | `v2.0.0` | `develop` (`1621ffc`) |
|---|---|---|
| Correctness | 16 | 16 |
| Correctness:Messages | 1 | 1 |
| Performance | 0 | 1 |
| Productivity | 16 | 16 |
| Security | 1 | 1 |
| Accessibility | 0 | 0 |
| **Total de advertencias** | **34** | **35** |

**Desglose por regla**

| Regla | Categoría | `v2.0.0` | `develop` |
|---|---|---|---|
| `UseTomlInstead` | Productivity | 16 | 16 |
| `GradleDependency` | Correctness | 10 | 10 |
| `NewerVersionAvailable` | Correctness | 3 | 3 |
| `UnusedAttribute` (`networkSecurityConfig` y `usesCleartextTraffic` con `minSdk` 21) | Correctness | 2 | 2 |
| `AndroidGradlePluginVersion` | Correctness | 1 | 1 |
| `Typos` («momento», en `strings.xml`) | Correctness:Messages | 1 | 1 |
| `InsecureBaseConfiguration` (`network_security_config.xml`) | Security | 1 | 1 |
| `UnusedResources` (`R.string.cancel`, `strings.xml` línea 56) | Performance | 0 | 1 |

Entre `v2.0.0` y `develop` en `1621ffc` cambiaba una advertencia: el texto `R.string.cancel` estaba sin usar. Se corrigió en el PR [#174](https://github.com/MISO-Proyectos/MISW4203_202615/pull/174), y en `597cddb` `lintDebug` da 34 advertencias y 0 de *Performance*. No hay errores en ninguna de las dos y ninguna advertencia es de *Accessibility*. El valor de `develop` en `1621ffc` (35 advertencias y 0 de *Accessibility*) coincide con el que registró la verificación del [PR #155](https://github.com/MISO-Proyectos/MISW4203_202615/pull/155). El resto de las advertencias son de versiones de dependencias y del catálogo de versiones, no de desempeño de la app.

## 3. Micro-optimizaciones realizadas

HU11 sale del historial de Git de `ui/albums/collection` y de los PR [#119](https://github.com/MISO-Proyectos/MISW4203_202615/pull/119), [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120), [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135), [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141), [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) y [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149). Los números #91 a #94 son los issues de la historia y sus tareas, no PR. El efecto que se dice aquí es el que explican el PR y el código; el efecto medido está en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3).

| N.º | Historia | Regla o hallazgo | Archivo | Antes | Después | Responsable | PR |
|---|---|---|---|---|---|---|---|
| MO-S3-01 | HU11 (también HU08 y HU09: código compartido) | **Memoria / UI.** El aviso de éxito del detalle del álbum (`Snackbar`) seguía visible después de salir de la pantalla y tapaba la barra inferior: el aviso, creado sobre la vista del fragmento, sobrevivía a la navegación (issue #140) | `ui/albums/detail/AlbumDetailFragment.kt` (`showMessage`, `onDestroyView`) | `Snackbar.make(binding.root, …, LENGTH_LONG).show()` en tres lugares, sin guardar el aviso | `showMessage()` guarda el aviso en `snackbar`, cierra el anterior antes de mostrar otro y lo cierra en `onDestroyView()` (`snackbar?.dismiss(); snackbar = null`) | Eduard | [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141) |
| MO-S3-02 | HU11 (también HU09) | **Accesibilidad.** Al guardar se desactivaban cinco controles; TalkBack anunciaba cada campo como «inhabilitado» y esos avisos tapaban el de éxito | `ui/albums/collection/AddToCollectionFragment.kt` (`render`) | `collectorLayout`, `priceLayout`, `statusGroup`, `statusActiveButton` y `statusInactiveButton` pasaban a `isEnabled = enabled`, además de los dos botones | Solo `saveButton` y `cancelButton` usan `isEnabled`; `save()` del ViewModel ignora toques mientras `isSaving` y envía los valores del momento del toque. Se hacen menos cambios de estado en la vista en cada actualización | Eduard | [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149) |
| MO-S3-03 | HU11 | **Accesibilidad.** El aviso de errores con foco de teclado (`requestFocus`) no movía el foco de TalkBack | `fragment_add_to_collection.xml` y `AddToCollectionFragment.kt` | `focusable` y `focusableInTouchMode` en el aviso, y `errorBanner.requestFocus()` | `accessibilityLiveRegion="polite"` en el aviso y `ViewCompat.performAccessibilityAction(it, ACTION_ACCESSIBILITY_FOCUS, null)`. Las etiquetas Coleccionista y Precio conservan `labelFor` | Eduard | [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) |
| MO-S3-04 | HU11 | **Accesibilidad.** Con fuente grande el botón y los botones Activo e Inactivo no crecían y se cortaba el texto (A11Y-11, A11Y-12, A11Y-18) | `fragment_add_to_collection.xml` | `saveButton` con `layout_height="56dp"`; Activo e Inactivo con `48dp`; `albumInfo` con `maxLines="1"` | `wrap_content` con `minHeight` de 56 dp y 48 dp (se mantiene el tamaño mínimo de toque); `albumInfo` admite `maxLines="2"` | Eduard | [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135) |
| MO-S3-06 | HU10 | **Micro-optimización.** El formulario necesita nombre, tipo y cantidad de álbumes del artista para pintar la tarjeta; pedirlos otra vez al backend sería una segunda carga que puede fallar | `ui/artists/ArtistDetailFragment.kt` (`openAddFavorite`), `ui/artists/favorite/AddFavoriteArtistViewModel.kt` | (alternativa, no estaba en el repo) pasar solo `artistId` y volver a pedir el artista en `init`, como hace HU11 con el álbum | `openAddFavorite()` pasa id, tipo, nombre y cantidad de álbumes como argumentos de navegación y el ViewModel los lee del `SavedStateHandle`; solo se pide la lista de coleccionistas. Efecto: no medido de forma aislada. En PERF-10 (D1) el guardado tomó 240 ms en promedio, con 10 llamadas en el recorrido; al abrir el formulario no hay llamada para la tarjeta | Felipe | [#124](https://github.com/MISO-Proyectos/MISW4203_202615/pull/124) |
| MO-S3-07 | HU10 | **Micro-optimización.** El backend no impide repetir un favorito; el duplicado se detecta antes del `POST` con una consulta que solo trae ids | `data/repository/CollectorRepository.kt` (`addFavoriteArtist`), `data/adapter/CollectorServiceAdapter.kt` (`getFavoriteArtistIds`) | Sin comprobación previa: el `POST` se enviaba aunque el artista ya fuera favorito | `getFavoriteArtistIds` devuelve un `Set<Int>` solo con ids (mapeado en el `dispatcher` de datos) y el repositorio hace el `POST` solo si `artistId` no está en el conjunto; si está, devuelve `ALREADY_FAVORITE` sin `POST`. Cuesta un `GET` adicional en cada guardado válido. Efecto: no medido de forma aislada. En PERF-10, con esa consulta incluida, el guardado tomó 240 ms en D1 y 605 ms en D3 | Felipe | [#123](https://github.com/MISO-Proyectos/MISW4203_202615/pull/123) |
| MO-S3-08 | HU10 | **Micro-optimización.** El duplicado es un resultado normal y no una excepción | `data/repository/FavoriteResult.kt`, `CollectorRepository.kt`, `AddFavoriteArtistViewModel.kt` | (alternativa, no estaba en el repo) lanzar y capturar una excepción para el caso «ya era favorito» | `FavoriteResult { ADDED, ALREADY_FAVORITE }` dentro de `Result<FavoriteResult>`; el `fold` del ViewModel lo trata en un `when` exhaustivo, sin crear ni capturar una excepción. Es un cambio de claridad más que de velocidad | Felipe | [#123](https://github.com/MISO-Proyectos/MISW4203_202615/pull/123) |
| MO-S3-09 | HU10 | **Accesibilidad.** Al guardar se desactivaba el campo Coleccionista; TalkBack lo anunciaba como «inhabilitado» y ese aviso tapaba el de éxito (mismo patrón que MO-S3-02) | `ui/artists/favorite/AddFavoriteArtistFragment.kt` (`render`) | `collectorField.collectorLayout.isEnabled = enabled`, además de `saveButton` | Solo `saveButton` y `cancelButton` usan `isEnabled`; `save()` del ViewModel ignora toques mientras `isSaving` y envía el coleccionista del momento del toque | Felipe | [#154](https://github.com/MISO-Proyectos/MISW4203_202615/pull/154) |
| MO-S3-10 | HU10 | **Accesibilidad.** El indicador de guardado no se anunciaba (A11Y-28) | `fragment_add_favorite_artist.xml` | `LinearProgressIndicator` con `contentDescription` y sin región viva | Se agrega `android:accessibilityLiveRegion="polite"`: el lector de pantalla anuncia el guardado cuando el indicador aparece | Felipe | [#148](https://github.com/MISO-Proyectos/MISW4203_202615/pull/148) |
| MO-S3-05 | HU07 | **Memoria.** Los desplegables de género y sello y la fecha guardaban su texto en el estado de la vista, duplicando lo que ya tiene el ViewModel | `ui/albums/create/CreateAlbumFragment.kt` (líneas 86, 87 y 102) | (alternativa, sin versión anterior) el valor por defecto `isSaveEnabled = true` | `isSaveEnabled = false` en `genreInput`, `recordLabelInput` y `releaseDateInput`; `render()` pone el texto desde el estado | Sebastián | `9183e3e` |
| MO-S3-12 | HU07 | **Memoria.** Tocar dos veces la fecha podía abrir dos calendarios | `CreateAlbumFragment.kt` (`openDatePicker`, línea 113) | (sin versión anterior) se mostraba un `MaterialDatePicker` en cada toque | `if (childFragmentManager.findFragmentByTag(DATE_PICKER_TAG) != null) return` antes de crear el calendario | Sebastián | `9183e3e` |
| MO-S3-13 | HU07 y HU08 | **Memoria.** `render()` se llama en cada cambio de estado; reescribir el texto o el error sin cambios hace trabajo de vista de más | `CreateAlbumFragment.kt` (línea 166), `ui/albums/tracks/AddTrackFragment.kt` (línea 116) | (sin versión anterior) `setText(value)` y `layout.error = message` siempre | `if (text.toString() != value) setText(value, false)` y `if (layout.error?.toString() != message) layout.error = message` | Sebastián | `9183e3e`, [#116](https://github.com/MISO-Proyectos/MISW4203_202615/pull/116) |
| MO-S3-14 | HU07 | **Memoria.** Después de crear un álbum el catálogo en caché queda viejo | `data/repository/AlbumRepository.kt` (`createAlbum`, línea 58) | `createAlbum` no tocaba la caché | `call { serviceAdapter.createAlbum(album) }.onSuccess { clearCache() }`: el catálogo se vuelve a pedir una sola vez (en D3 se ven 3 llamadas en PERF-07: catálogo, `POST` y recarga) | Sebastián | `9183e3e` |
| MO-S3-15 | HU07 y HU08 | **ANR.** Un doble toque en Guardar podía enviar dos `POST`, y los avisos de una sola vez se podían perder | `ui/albums/create/CreateAlbumViewModel.kt` (líneas 54 y 105), `ui/albums/tracks/AddTrackViewModel.kt` (líneas 43 y 83) | (sin versión anterior) | `if (state.isSaving) return` al inicio de `save()` y `Channel<…Event>(Channel.BUFFERED)` para los eventos | Sebastián | `9183e3e`, [#116](https://github.com/MISO-Proyectos/MISW4203_202615/pull/116) |
| MO-S3-16 | HU07 | **Accesibilidad.** Todos los campos mostraban el mismo error y el lector de pantalla no decía cuál faltaba | `CreateAlbumFragment.kt`, `values/strings.xml` | `create_album_error_required` («Este campo es obligatorio.») en todos los campos | Un mensaje por campo: `create_album_error_required_name`, `_cover`, etc. | Sebastián | [#118](https://github.com/MISO-Proyectos/MISW4203_202615/pull/118) (`b02dcc4`) |
| MO-S3-17 | HU07 | **Accesibilidad.** Los íconos de los desplegables y del calendario no tenían descripción | `fragment_create_album.xml` (líneas 85, 110 y 131) | Sin `endIconContentDescription` | `app:endIconContentDescription` con `create_album_pick_date`, `_genre_dropdown` y `_record_label_dropdown` | Sebastián | [#118](https://github.com/MISO-Proyectos/MISW4203_202615/pull/118) (`b02dcc4`) |
| MO-S3-18 | HU08 | **Accesibilidad.** Las etiquetas del formulario no estaban asociadas a sus campos | `fragment_add_track.xml` (líneas 127 y 150) | (sin versión anterior) | `android:labelFor="@id/trackNameInput"` y `labelFor="@id/trackDurationInput"` | Sebastián | [#116](https://github.com/MISO-Proyectos/MISW4203_202615/pull/116) |
| MO-S3-19 | HU07 y HU08 | **Accesibilidad.** Al guardar se desactivaban todos los campos; TalkBack anunciaba cada uno como «inhabilitado» y esos avisos tapaban el de éxito (mismo patrón que MO-S3-02 y MO-S3-09) | `ui/albums/create/CreateAlbumFragment.kt` y `ui/albums/tracks/AddTrackFragment.kt` (`render`) | `listOf(nameLayout, coverLayout, releaseDateLayout, genreLayout, recordLabelLayout, descriptionLayout).forEach { it.isEnabled = enabled }` en HU07; `trackNameLayout.isEnabled = enabled` y `trackDurationLayout.isEnabled = enabled` en HU08 | Solo `saveButton` (o `saveTrackButton`) y `cancelButton` usan `isEnabled`. `save()` ignora toques mientras `isSaving` y arma el álbum o el track antes de la llamada, con los valores del momento del toque. También hay menos cambios de estado en la vista en cada `render()` | Sebastián | [#185](https://github.com/MISO-Proyectos/MISW4203_202615/pull/185) |
| MO-S3-20 | HU07 y HU08 | **Accesibilidad.** El indicador de guardado no se anunciaba (mismo hallazgo que MO-S3-10) | `fragment_create_album.xml`, `fragment_add_track.xml` | `LinearProgressIndicator` con `contentDescription` y sin región viva | `android:accessibilityLiveRegion="polite"` en `savingIndicator`: el lector de pantalla anuncia el guardado cuando aparece el indicador | Sebastián | [#185](https://github.com/MISO-Proyectos/MISW4203_202615/pull/185) |
| MO-S3-21 | HU07 (afecta todas las vistas) | **Accesibilidad.** Con fuente grande la barra superior de altura fija cortaba el título, y el ícono de cerrar del formulario quedaba por debajo del tamaño mínimo de toque | `activity_main.xml` (`topBar`, `topBarIcon`) | `topBar` con `layout_height="64dp"`; `topBarIcon` de 40x40 dp | `topBar` con `layout_height="wrap_content"` y `minHeight="64dp"`; `topBarIcon` de 48x48 dp | Sebastián | [#118](https://github.com/MISO-Proyectos/MISW4203_202615/pull/118) (`b02dcc4`) |
| MO-S3-22 | HU07 (afecta todas las vistas) | **Accesibilidad.** El título «Agregar álbum» no cabía en una línea con fuente grande (A11Y-30) | `activity_main.xml` (`topBarTitle`) | Título en una sola línea | `maxLines="2"` y `ellipsize="end"` | Eduard | [#153](https://github.com/MISO-Proyectos/MISW4203_202615/pull/153) |
| MO-S3-11 | HU09 | **Micro-optimización.** Regla de Lint `UnusedResources`: la cadena `cancel` no se usaba en ninguna parte | `app/src/main/res/values/strings.xml` | `<string name="cancel">Cancelar</string>` sin ningún uso, con un comentario suelto encima | Se borran la cadena y el comentario. Lint pasa de 35 a 34 advertencias | Eduard | [#174](https://github.com/MISO-Proyectos/MISW4203_202615/pull/174) |

HU07 y HU08 también se benefician de MO-S3-01 (el aviso «Track agregado» se cierra al salir del detalle, [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141)), de AC-S3-04 (con lector de pantalla el aviso dura 4 s más 80 ms por carácter, [#144](https://github.com/MISO-Proyectos/MISW4203_202615/pull/144)) y de ME-S3-01 (`_binding = null` en `CreateAlbumFragment` y `AddTrackFragment`). MO-S3-05 a MO-S3-18, MO-S3-21 y MO-S3-22 se revisaron contra `develop` en `bf3ea16`; MO-S3-19 y MO-S3-20 se integraron con el PR [#185](https://github.com/MISO-Proyectos/MISW4203_202615/pull/185) (286 pruebas unitarias sin fallas y Lint sin advertencias de *Performance* ni de *Accessibility*).

## 4. Buenas prácticas para evitar ANR

Las prácticas AN-S3-01 a AN-S3-05 están en el código de `develop` (`1621ffc`); AN-S3-06 llegó después y está en `597cddb`. Las pruebas unitarias que se citan están en `app/src/test`; pasaron 286 de 286 en la verificación de los PR [#174](https://github.com/MISO-Proyectos/MISW4203_202615/pull/174), [#180](https://github.com/MISO-Proyectos/MISW4203_202615/pull/180) y [#182](https://github.com/MISO-Proyectos/MISW4203_202615/pull/182), hechos sobre `develop`.

| N.º | Historia | Práctica | Dónde | Cómo se verificó | Responsable | PR |
|---|---|---|---|---|---|---|
| AN-S3-01 | HU07 a HU11 | Toda llamada de red pasa por `safeCall`, que cambia al `dispatcher` inyectado (`Dispatchers.IO` por defecto) con `withContext` y relanza `CancellationException`, así la red no corre en el hilo principal | `data/repository/SafeCall.kt` (`safeCall`, líneas 18 a 26); `AlbumRepository.call`; `CollectorRepository.addAlbumToCollector` y `addFavoriteArtist` | Pruebas unitarias `SafeCallTest` («la llamada corre en el dispatcher recibido», «la cancelacion se vuelve a lanzar…») e `InjectedDispatcherTest` | Transversal | [#68](https://github.com/MISO-Proyectos/MISW4203_202615/pull/68) (Sprint 2) |
| AN-S3-02 | HU07 a HU11 | El guardado se lanza en `viewModelScope.launch` y el ViewModel ignora los toques mientras `isSaving` | `ui/albums/collection/AddToCollectionViewModel.kt` (`save`, líneas 121 a 123) y los demás `…ViewModel` de los formularios | Prueba unitaria `AddToCollectionViewModelTest`: «tocar guardar dos veces seguidas envia una sola vez» | Transversal | [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120) |
| AN-S3-03 | HU11 | La tarjeta del álbum y la lista de coleccionistas se piden en dos `launch` independientes desde `init`, así una no espera a la otra | `ui/albums/collection/AddToCollectionViewModel.kt` (`init`, `loadAlbum`, `loadCollectors`) | Revisión del código y prueba unitaria «carga el album y los coleccionistas» | Eduard | [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120) |
| AN-S3-04 | HU07 a HU11 | La conversión de DTO a modelo corre en `Dispatchers.Default` con `withContext` | `data/adapter/AlbumServiceAdapter.kt` (líneas 33 a 52) | `InjectedDispatcherTest` («el adapter convierte los DTO en su dispatcher») | Transversal | [#68](https://github.com/MISO-Proyectos/MISW4203_202615/pull/68) (Sprint 2) |
| AN-S3-05 | Todas | StrictMode en *debug* avisa en Logcat (etiqueta `StrictMode`) de trabajo en el hilo principal | `VinilosApplication.kt` (`enableStrictMode`, línea 17) | En el perfilamiento de D1, StrictMode registró lecturas de disco en el hilo principal durante el arranque (13 en cada arranque); no se analizó su origen. Ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Transversal | [#68](https://github.com/MISO-Proyectos/MISW4203_202615/pull/68) (Sprint 2) |
| AN-S3-06 | Todas | Los toques repetidos no navegan dos veces: `chooseRole` comprueba que el destino sigue siendo la selección de rol y las navegaciones hacia detalles y formularios usan `navigateOnce`, que navega solo si el destino actual aún tiene la acción. Un segundo toque seguido ya no cierra la app (issues [#179](https://github.com/MISO-Proyectos/MISW4203_202615/issues/179) y [#181](https://github.com/MISO-Proyectos/MISW4203_202615/issues/181)) | `ui/role/RoleSelectionFragment.kt` (`chooseRole`); `ui/common/NavControllerExtensions.kt` (`navigateOnce`) | Pruebas E2E CP-HU01-15, CP-HU01-16, CP-HU01-17, CP-HU03-12 y CP-HU05-14 (fallan sin la corrección) y la suite completa en API 37 (122 pruebas, 0 fallas, en la rama del PR #182) | Eduard | [#180](https://github.com/MISO-Proyectos/MISW4203_202615/pull/180), [#182](https://github.com/MISO-Proyectos/MISW4203_202615/pull/182) |

## 5. Buenas prácticas de consumo de memoria

| N.º | Historia | Práctica | Dónde | Efecto medido | Responsable | PR |
|---|---|---|---|---|---|---|
| ME-S3-01 | HU07 a HU11 | Cada fragmento suelta su `binding` en `onDestroyView` (`_binding = null`) para no retener las vistas | `CreateAlbumFragment.kt` (línea 209), `AddTrackFragment.kt` (146), `AddCommentFragment.kt` (170), `AddFavoriteArtistFragment.kt` (152), `AddToCollectionFragment.kt` (218) | Medición general de D1, que no aísla esta práctica ([Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)): al rotar los listados (PERF-12) la memoria pasa de 111.3 a 115.3 MB y baja a 113.3 MB tras el GC; al final de HU01 a HU11 hay 1 `Activity` y 1 `ViewRootImpl`; en el recorrido (PERF-14) Shark no muestra fugas | Transversal | – |
| ME-S3-02 | HU08, HU09, HU11 | El aviso del detalle se guarda y se cierra en `onDestroyView` | `AlbumDetailFragment.kt` (campo `snackbar`, línea 57; `onDestroyView`, líneas 319 a 324) | No medido de forma aislada. La prueba E2E CP-HU11-11 verifica que el aviso se cierra al salir del detalle; en general, Shark no muestra fugas en el recorrido (PERF-14, [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)) | Eduard | [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141) |
| ME-S3-03 | HU07 a HU11 | El `StateFlow` del estado se recoge con `repeatOnLifecycle(STARTED)` del ciclo de vida de la vista; deja de recogerse cuando la pantalla no está visible | `AddToCollectionFragment.kt` (líneas 78 a 83) y los demás fragmentos de formulario | Medición general de D1, que no aísla esta práctica ([Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)): al rotar los listados (PERF-12) la memoria pasa de 111.3 a 115.3 MB y baja a 113.3 MB tras el GC; al final de HU01 a HU11 hay 1 `Activity` y 1 `ViewRootImpl`; en el recorrido (PERF-14) Shark no muestra fugas | Transversal | – |
| ME-S3-04 | HU01, HU03 | Glide cancela la descarga de la carátula cuando la tarjeta se recicla (`onViewRecycled` con `Glide.with(applicationContext).clear(…)`) | `ui/albums/AlbumAdapter.kt` (línea 30), `ui/artists/ArtistAdapter.kt` (línea 31) | No medido de forma aislada. Medición general en D1: memoria total de 108.9 MB en HU01 (PERF-01) y 111.2 MB en HU03 (PERF-03), en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Transversal | – |
| ME-S3-05 | HU07 | Guardar un álbum borra la caché del catálogo para que la próxima consulta traiga la lista nueva, sin mantener una copia vieja | `AlbumRepository.createAlbum` (línea 58) y `clearCache` (línea 28) | En D1 el catálogo se vuelve a pedir después de guardar un álbum en las 3 repeticiones (PERF-07) y los listados no repiten llamadas al volver, por la caché (PERF-13). Ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Transversal | – |
| ME-S3-06 | Todas | Caché de listados con `clearCache()`; con `onTrimMemory` (nivel de segundo plano) y `onLowMemory` se liberan Glide y las cachés de los repositorios | `VinilosApplication.kt` (`onTrimMemory`, línea 40; `onLowMemory`, 48; `clearRepositoryCaches`, 55) | No medido de forma aislada (`onTrimMemory` y `onLowMemory`). La caché sí se ve en PERF-13: 4 llamadas la primera vez y 0 al volver ([Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)). `RepositoryCacheTest` verifica `clearCache()` | Transversal | [#73](https://github.com/MISO-Proyectos/MISW4203_202615/pull/73) (Sprint 2) |
| ME-S3-07 | HU09, HU10, HU11 | Los ViewModel piden la lista con `getCollectors()`, que usa la caché; el campo Coleccionista solo vuelve a poner el adaptador, el texto o el error cuando el valor cambió | `ui/common/CollectorFieldBinder.kt` (`render`, líneas 50 a 61) | No medido de forma aislada. `RepositoryCacheTest` verifica que la segunda consulta de coleccionistas no va a la red; medición general de HU11 en D1: PERF-11 ([Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)) | Eduard | [#119](https://github.com/MISO-Proyectos/MISW4203_202615/pull/119) |

## 6. Buenas prácticas de accesibilidad

| N.º | Historia | Práctica | Dónde | Cómo se verificó | Responsable | PR |
|---|---|---|---|---|---|---|
| AC-S3-01 | HU07 a HU11 | Etiquetas conectadas con su campo (`labelFor`): Nombre y Duración del track, Calificación y Comentario, Coleccionista y Precio | `fragment_add_track.xml` (líneas 127 y 150), `fragment_add_comment.xml` (133 y 177), `include_collector_field.xml` (línea 16), `fragment_add_to_collection.xml` (línea 133) | ATF en `AccesibilidadColeccionistasE2ETest`, `AccesibilidadFavoritosE2ETest` y `AccesibilidadCatalogoE2ETest`; TalkBack en el emulador (ver [Accesibilidad](Accesibilidad)) | Transversal | [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) |
| AC-S3-02 | HU07 a HU11 | El aviso de errores es una *live region* `polite` y se lee como un solo elemento (`setScreenReaderFocusable`); el foco de TalkBack se lleva al aviso con `performAccessibilityAction` | `fragment_add_to_collection.xml` (línea 31); `AddToCollectionFragment.kt` (líneas 66 a 68 y 118 a 124) | ATF (`AccesibilidadColeccionistasE2ETest`) y TalkBack | Eduard | [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) |
| AC-S3-03 | HU11 (también HU09) | Al guardar solo se desactivan los botones, no los campos, para que TalkBack no anuncie «inhabilitado» sobre el aviso de éxito | `AddToCollectionFragment.kt` (líneas 148 a 153) | TalkBack (PR #149) | Eduard | [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149) |
| AC-S3-04 | HU08, HU09, HU11 | El aviso de éxito del detalle dura según el largo del texto cuando hay lector de pantalla (4 s más 80 ms por carácter) y recibe el foco de accesibilidad | `AlbumDetailFragment.kt` (`showMessage`, `configureForScreenReader`, líneas 279 a 316) | TalkBack (PR #144) | Eduard | [#144](https://github.com/MISO-Proyectos/MISW4203_202615/pull/144) |
| AC-S3-05 | HU07 a HU11 | Tamaños mínimos de toque de 48 dp y 56 dp con `minHeight` y alto `wrap_content`, para que crezcan con la fuente grande. HU07, HU10 y HU11 ya usaban `minHeight`; HU08 y HU09 se ajustaron en [#184](https://github.com/MISO-Proyectos/MISW4203_202615/pull/184) | `fragment_add_to_collection.xml` (líneas 174, 183 y 213), `fragment_add_favorite_artist.xml` (línea 130), `fragment_add_comment.xml` (línea 141) | ATF (`AccesibilidadColeccionistasE2ETest`, `AccesibilidadFavoritosE2ETest`) y prueba con `font_scale` | Transversal | [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135) |
| AC-S3-06 | Todas | Títulos largos con `maxLines="2"` y `ellipsize`, y marcados como encabezado (`accessibilityHeading`), para fuente grande y lectura por encabezados | `activity_main.xml` (líneas 54 a 56); `CollectorDetailFragment.kt` (línea 80, `setAccessibilityHeading`) | ATF y TalkBack; prueba con `font_scale` 2.0 (A11Y-30) | Transversal | [#153](https://github.com/MISO-Proyectos/MISW4203_202615/pull/153) |
| AC-S3-07 | HU07 a HU11 | Íconos decorativos con `importantForAccessibility="no"` y el indicador de guardado con `contentDescription` | `fragment_add_comment.xml` (líneas 43, 74 y 210), `fragment_add_to_collection.xml` (líneas 42 y 73 y 224) | ATF | Transversal | – |
| AC-S3-08 | HU10 | La tarjeta del artista se lee como un solo elemento (el contenedor es `focusable` y el ícono es decorativo) y el nombre admite 2 líneas con `ellipsize` | `fragment_add_favorite_artist.xml` (`artistSummary`) | ATF (`AccesibilidadFavoritosE2ETest`) y recorrido con TalkBack de HU10 del 25/11 ([Accesibilidad, sección 5](Accesibilidad#5-recorrido-con-talkback)): el flujo se completa y la tarjeta del artista se lee de una vez | Felipe | [#124](https://github.com/MISO-Proyectos/MISW4203_202615/pull/124) |
| AC-S3-09 | HU10 | El botón «Agregar a favoritos» del detalle del artista está oculto (`gone`) hasta conocer el rol y solo se muestra si `role.canAddFavorites`; el visitante no enfoca un botón que no puede usar | `fragment_artist_detail.xml`, `ArtistDetailFragment.kt` (`renderRole`) | Prueba E2E CP-HU10-01 (el visitante no ve el botón) y ATF | Felipe | [#124](https://github.com/MISO-Proyectos/MISW4203_202615/pull/124) |

Las pruebas de ATF son las clases `AccesibilidadCatalogoE2ETest`, `AccesibilidadColeccionistasE2ETest` y `AccesibilidadFavoritosE2ETest` (paquete `…vinilos.accesibilidad`) y `CollectorDetailAccessibilityTest` (paquete `…vinilos.collectors`).

## 7. Resumen por historia

| Historia | Micro-optimizaciones | ANR | Memoria | Accesibilidad | Perfilada en 3 dispositivos | Responsable |
|---|---|---|---|---|---|---|
| HU01 | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Accesibilidad](Accesibilidad) | [Perfilamiento del Sprint 2](Perfilamiento) | Sebastián |
| HU02 | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Accesibilidad](Accesibilidad) | [Perfilamiento del Sprint 2](Perfilamiento) | Sebastián |
| HU03 | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Accesibilidad](Accesibilidad) | [Perfilamiento del Sprint 2](Perfilamiento) | Sebastián |
| HU04 | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Accesibilidad](Accesibilidad) | [Perfilamiento del Sprint 2](Perfilamiento) | Fredy |
| HU05 | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Accesibilidad](Accesibilidad) | [Perfilamiento del Sprint 2](Perfilamiento) | Eduard |
| HU06 | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Micro-optimizaciones del Sprint 2](Micro-optimizaciones) | Ver [Accesibilidad](Accesibilidad) | [Perfilamiento del Sprint 2](Perfilamiento) | Felipe |
| HU07 | MO-S3-05, MO-S3-12 a MO-S3-17, MO-S3-19 a MO-S3-22 | AN-S3-01, AN-S3-02, AN-S3-04 | ME-S3-01, ME-S3-03, ME-S3-05 | AC-S3-01, AC-S3-02, AC-S3-05, AC-S3-07 | D1, D2 y D3 (PERF-07); en D2 sin CPU, cuadros lentos ni tiempos. Ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Sebastián |
| HU08 | MO-S3-01, MO-S3-13, MO-S3-15, MO-S3-18 a MO-S3-20 | AN-S3-01, AN-S3-02, AN-S3-04 | ME-S3-01 a ME-S3-03 | AC-S3-01, AC-S3-02, AC-S3-04, AC-S3-05, AC-S3-07 | D1, D2 y D3 (PERF-08); en D2 sin CPU, cuadros lentos ni tiempos. Ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Sebastián |
| HU09 | MO-S3-01, MO-S3-02, MO-S3-11 | AN-S3-01, AN-S3-02, AN-S3-04 | ME-S3-01 a ME-S3-03, ME-S3-07 | AC-S3-01 a AC-S3-05, AC-S3-07 | D1, D2 y D3 (PERF-09); en D2 sin CPU, cuadros lentos ni tiempos. Ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Fredy |
| HU10 | MO-S3-06 a MO-S3-10 | AN-S3-01, AN-S3-02, AN-S3-04 | ME-S3-01, ME-S3-03, ME-S3-07 | AC-S3-01, AC-S3-02, AC-S3-05, AC-S3-07 a AC-S3-09 | D1, D2 y D3 (PERF-10); en D2 sin CPU, cuadros lentos ni tiempos. Ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Felipe |
| HU11 | MO-S3-01 a MO-S3-04 | AN-S3-02, AN-S3-03 | ME-S3-02, ME-S3-07 | AC-S3-02 a AC-S3-05 | D1, D2 y D3 (PERF-11); en D2 sin CPU, cuadros lentos ni tiempos. Ver [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) | Eduard |

## 8. Ejemplos de código de referencia

### HU11 · El aviso del detalle se cierra al salir de la pantalla ([#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141))

Problema: el aviso de éxito seguía visible al volver y tapaba la barra inferior.

Antes (`AlbumDetailFragment.kt`):

```kotlin
Snackbar.make(binding.root, R.string.add_comment_success, Snackbar.LENGTH_LONG).show()
```

Después:

```kotlin
private var snackbar: Snackbar? = null

private fun showMessage(message: String) {
    snackbar?.dismiss()
    snackbar = Snackbar.make(binding.root, message, Snackbar.LENGTH_LONG).also { it.show() }
}

override fun onDestroyView() {
    snackbar?.dismiss()
    snackbar = null
    _binding = null
    super.onDestroyView()
}
```

Efecto: el aviso ya no sobrevive a la vista que lo creó. Medido con la prueba E2E CP-HU11-08, que fue la que mostró la falla; el efecto en memoria no se midió de forma aislada (ver ME-S3-02).

### HU11 · Al guardar solo se desactivan los botones ([#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149))

Problema: con los campos desactivados, TalkBack anunciaba cada uno como «inhabilitado» y esos avisos tapaban el de éxito.

Antes (`AddToCollectionFragment.kt`):

```kotlin
val enabled = !state.isSaving
binding.collectorField.collectorLayout.isEnabled = enabled
binding.priceLayout.isEnabled = enabled
binding.statusGroup.isEnabled = enabled
binding.statusActiveButton.isEnabled = enabled
binding.statusInactiveButton.isEnabled = enabled
binding.saveButton.isEnabled = enabled
binding.cancelButton.isEnabled = enabled
```

Después:

```kotlin
// Solo se bloquean los botones; el ViewModel ignora save() mientras guarda
// y envía los valores del momento del toque.
val enabled = !state.isSaving
binding.saveButton.isEnabled = enabled
binding.cancelButton.isEnabled = enabled
```

Efecto: TalkBack deja de anunciar los campos como inhabilitados y el aviso de éxito se lee completo (según el PR). El ViewModel protege el doble toque (`AddToCollectionViewModel.save`, prueba «tocar guardar dos veces seguidas envia una sola vez»).

### HU11 · El foco de TalkBack llega al aviso de errores ([#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142))

Antes:

```xml
<!-- fragment_add_to_collection.xml -->
android:focusable="true"
android:focusableInTouchMode="true"
```

```kotlin
binding.errorBanner.post { _binding?.errorBanner?.requestFocus() }
```

Después:

```xml
android:accessibilityLiveRegion="polite"
```

```kotlin
binding.errorBanner.post {
    _binding?.errorBanner?.let {
        ViewCompat.performAccessibilityAction(
            it, AccessibilityNodeInfoCompat.ACTION_ACCESSIBILITY_FOCUS, null
        )
    }
}
```

Efecto: `requestFocus()` movía el foco del teclado y no el de TalkBack; con la *live region* el aviso se anuncia solo y el foco de accesibilidad pasa a él. El `post` usa `_binding?` por si la vista ya se destruyó.

### HU11 · Los botones crecen con la fuente grande ([#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135))

Antes (`fragment_add_to_collection.xml`):

```xml
<MaterialButton android:id="@+id/saveButton" android:layout_height="56dp" … />
```

Después:

```xml
<MaterialButton android:id="@+id/saveButton"
    android:layout_height="wrap_content"
    android:minHeight="56dp" … />
```

Efecto: con fuente grande el texto no se corta y el área de toque no baja de 56 dp (48 dp en Activo e Inactivo).

### HU10 · El formulario no vuelve a pedir el artista ([#124](https://github.com/MISO-Proyectos/MISW4203_202615/pull/124))

Problema: la tarjeta del formulario necesita nombre, tipo y cantidad de álbumes; pedirlos otra vez al backend agrega una segunda carga que puede fallar.

Antes (alternativa, no estaba en el repo): pasar solo `artistId` y llamar de nuevo al repositorio de artistas en `init`, como hace HU11 con el álbum.

Después (`ArtistDetailFragment.kt`):

```kotlin
findNavController().navigate(
    R.id.action_artistDetail_to_addFavorite,
    bundleOf(
        AddFavoriteArtistViewModel.ARG_ARTIST_ID to artist.id,
        AddFavoriteArtistViewModel.ARG_ARTIST_TYPE to artist.type.name,
        AddFavoriteArtistViewModel.ARG_ARTIST_NAME to artist.name,
        AddFavoriteArtistViewModel.ARG_ALBUM_COUNT to artist.albums.size
    )
)
```

Efecto: una petición HTTP menos al abrir el formulario y ningún estado de carga ni de error para la tarjeta; los datos viajan en el `Bundle` y sobreviven a la rotación. Efecto medido: no se midió de forma aislada. En PERF-10 (D1), el guardado tomó 240 ms en promedio, con 10 llamadas en el recorrido; al abrir el formulario no hay llamada para la tarjeta.

### HU10 · El duplicado se detecta con una consulta de ids antes del POST ([#123](https://github.com/MISO-Proyectos/MISW4203_202615/pull/123))

Problema: el backend no impide repetir un favorito.

Antes: el `POST` se enviaba sin comprobar si el artista ya era favorito.

Después (`CollectorRepository.kt` y `CollectorServiceAdapter.kt`):

```kotlin
if (artistId in serviceAdapter.getFavoriteArtistIds(collectorId)) {
    FavoriteResult.ALREADY_FAVORITE
} else {
    serviceAdapter.addFavoriteArtist(collectorId, artistId, type)
    FavoriteResult.ADDED
}

suspend fun getFavoriteArtistIds(collectorId: Int): Set<Int> {
    val dtos = api.getCollectorPerformers(collectorId)
    return withContext(dispatcher) { dtos.mapNotNull { it.id }.toSet() }
}
```

Efecto: no se crea un favorito duplicado y `ALREADY_FAVORITE` se resuelve sin `POST`. El costo es un `GET` adicional en cada guardado válido. Efecto medido: no se midió de forma aislada. En PERF-10, el guardado completo tomó 240 ms en D1 y 605 ms en D3; en D3 la mayor parte es esa consulta previa, de unos 500 ms.

### HU10 · El campo Coleccionista no se desactiva al guardar ([#154](https://github.com/MISO-Proyectos/MISW4203_202615/pull/154))

Problema: con el campo desactivado, TalkBack lo anunciaba como «inhabilitado» y ese aviso tapaba el de éxito.

Antes (`AddFavoriteArtistFragment.kt`):

```kotlin
val enabled = !state.isSaving
binding.collectorField.collectorLayout.isEnabled = enabled
binding.saveButton.isEnabled = enabled
```

Después:

```kotlin
val enabled = !state.isSaving
binding.saveButton.isEnabled = enabled
binding.cancelButton.isEnabled = enabled
```

Efecto: TalkBack deja de anunciar el campo como inhabilitado. El ViewModel ya ignora `save()` mientras guarda y envía el coleccionista del momento del toque.

### HU10 · El indicador de guardado se anuncia ([#148](https://github.com/MISO-Proyectos/MISW4203_202615/pull/148))

Antes (`fragment_add_favorite_artist.xml`): `LinearProgressIndicator` con `contentDescription` y sin región viva.

Después:

```xml
android:accessibilityLiveRegion="polite"
```

Efecto: el lector de pantalla anuncia el guardado cuando el indicador aparece.

