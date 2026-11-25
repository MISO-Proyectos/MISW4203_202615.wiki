# Micro-optimizaciones y buenas prácticas · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 24 de noviembre de 2026

En esta página documentamos las micro-optimizaciones de la iteración 3 y las buenas prácticas que usa la app para mejorar el consumo de memoria, evitar ANR y mejorar la accesibilidad. Continúa la página de [micro-optimizaciones del Sprint 2](Micro-optimizaciones), donde están las de HU01 a HU06. El efecto se mide en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) y la accesibilidad se reporta en [Accesibilidad](Accesibilidad).

**PR de la iteración:**

| PR | Qué incluye | Estado |
|---|---|---|
| ✏️ | | |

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

Se corrió `.\gradlew.bat lintDebug` el 24 de noviembre de 2026 sobre la etiqueta `v2.0.0` y sobre `develop`, en un clon limpio. `develop` queda como punto de comparación mientras no exista `v3.0.0`.

| Fecha | Rama / commit | Errores | Advertencias | De ellas, de *Performance* | De ellas, de *Accessibility* | Reporte |
|---|---|---|---|---|---|---|
| 24 nov. 2026 | `v2.0.0` (`26b3e56`) | 0 | 34 | 0 | 0 | Salida de `lintDebug` de esa fecha, sin archivo adjunto |
| 24 nov. 2026 | `develop` (`1621ffc`, comparación) | 0 | 35 | 1 | 0 | Salida de `lintDebug` de esa fecha, sin archivo adjunto |
| ✏️ | `v3.0.0` | | | | | |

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

Lo que cambia entre las dos versiones es una advertencia: el texto `R.string.cancel` quedó sin usar en `develop`. No hay errores en ninguna de las dos y ninguna advertencia es de *Accessibility*. El valor de `develop` (35 advertencias y 0 de *Accessibility*) coincide con el que registró la verificación del [PR #155](https://github.com/MISO-Proyectos/MISW4203_202615/pull/155). El resto de las advertencias son de versiones de dependencias y del catálogo de versiones, no de desempeño de la app.

## 3. Micro-optimizaciones realizadas

HU11 sale del historial de Git de `ui/albums/collection` y de los PR [#119](https://github.com/MISO-Proyectos/MISW4203_202615/pull/119), [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120), [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135), [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141), [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) y [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149). Los números #91 a #94 son los issues de la historia y sus tareas, no PR. El efecto que se dice aquí es el que explican el PR y el código; el efecto medido está en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3).

| N.º | Historia | Regla o hallazgo | Archivo | Antes | Después | Responsable | PR |
|---|---|---|---|---|---|---|---|
| MO-S3-01 | HU11 (también HU08 y HU09: código compartido) | **Memoria / UI.** El aviso de éxito del detalle del álbum (`Snackbar`) seguía visible después de salir de la pantalla y tapaba la barra inferior: el aviso, creado sobre la vista del fragmento, sobrevivía a la navegación (issue #140) | `ui/albums/detail/AlbumDetailFragment.kt` (`showMessage`, `onDestroyView`) | `Snackbar.make(binding.root, …, LENGTH_LONG).show()` en tres lugares, sin guardar el aviso | `showMessage()` guarda el aviso en `snackbar`, cierra el anterior antes de mostrar otro y lo cierra en `onDestroyView()` (`snackbar?.dismiss(); snackbar = null`) | Eduard | [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141) |
| MO-S3-02 | HU11 (también HU09) | **Accesibilidad.** Al guardar se desactivaban cinco controles; TalkBack anunciaba cada campo como «inhabilitado» y esos avisos tapaban el de éxito | `ui/albums/collection/AddToCollectionFragment.kt` (`render`) | `collectorLayout`, `priceLayout`, `statusGroup`, `statusActiveButton` y `statusInactiveButton` pasaban a `isEnabled = enabled`, además de los dos botones | Solo `saveButton` y `cancelButton` usan `isEnabled`; `save()` del ViewModel ignora toques mientras `isSaving` y envía los valores del momento del toque. Se hacen menos cambios de estado en la vista en cada actualización | Eduard | [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149) |
| MO-S3-03 | HU11 | **Accesibilidad.** El aviso de errores con foco de teclado (`requestFocus`) no movía el foco de TalkBack | `fragment_add_to_collection.xml` y `AddToCollectionFragment.kt` | `focusable` y `focusableInTouchMode` en el aviso, y `errorBanner.requestFocus()` | `accessibilityLiveRegion="polite"` en el aviso y `ViewCompat.performAccessibilityAction(it, ACTION_ACCESSIBILITY_FOCUS, null)`. Las etiquetas Coleccionista y Precio conservan `labelFor` | Eduard | [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) |
| MO-S3-04 | HU11 | **Accesibilidad.** Con fuente grande el botón y los botones Activo e Inactivo no crecían y se cortaba el texto (A11Y-11, A11Y-12, A11Y-18) | `fragment_add_to_collection.xml` | `saveButton` con `layout_height="56dp"`; Activo e Inactivo con `48dp`; `albumInfo` con `maxLines="1"` | `wrap_content` con `minHeight` de 56 dp y 48 dp (se mantiene el tamaño mínimo de toque); `albumInfo` admite `maxLines="2"` | Eduard | [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135) |
| MO-S3-05 | HU07 a HU10 | ✏️ | | | | ✏️ | |

## 4. Buenas prácticas para evitar ANR

Cada práctica está en el código de `develop` (`1621ffc`). Las pruebas unitarias que se citan están en `app/src/test`; en la verificación del [PR #155](https://github.com/MISO-Proyectos/MISW4203_202615/pull/155) pasaron 286 de 286 sobre el commit base `4403969`. No se volvieron a correr para esta tabla.

| N.º | Historia | Práctica | Dónde | Cómo se verificó | Responsable | PR |
|---|---|---|---|---|---|---|
| AN-S3-01 | HU07 a HU11 | Toda llamada de red pasa por `safeCall`, que cambia al `dispatcher` inyectado (`Dispatchers.IO` por defecto) con `withContext` y relanza `CancellationException`, así la red no corre en el hilo principal | `data/repository/SafeCall.kt` (`safeCall`, líneas 18 a 26); `AlbumRepository.call`; `CollectorRepository.addAlbumToCollector` y `addFavoriteArtist` | Pruebas unitarias `SafeCallTest` («la llamada corre en el dispatcher recibido», «la cancelacion se vuelve a lanzar…») e `InjectedDispatcherTest` | Transversal | [#68](https://github.com/MISO-Proyectos/MISW4203_202615/pull/68) (Sprint 2) |
| AN-S3-02 | HU07 a HU11 | El guardado se lanza en `viewModelScope.launch` y el ViewModel ignora los toques mientras `isSaving` | `ui/albums/collection/AddToCollectionViewModel.kt` (`save`, líneas 121 a 123) y los demás `…ViewModel` de los formularios | Prueba unitaria `AddToCollectionViewModelTest`: «tocar guardar dos veces seguidas envia una sola vez» | Transversal | [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120) |
| AN-S3-03 | HU11 | La tarjeta del álbum y la lista de coleccionistas se piden en dos `launch` independientes desde `init`, así una no espera a la otra | `ui/albums/collection/AddToCollectionViewModel.kt` (`init`, `loadAlbum`, `loadCollectors`) | Revisión del código y prueba unitaria «carga el album y los coleccionistas» | Eduard | [#120](https://github.com/MISO-Proyectos/MISW4203_202615/pull/120) |
| AN-S3-04 | HU07 a HU11 | La conversión de DTO a modelo corre en `Dispatchers.Default` con `withContext` | `data/adapter/AlbumServiceAdapter.kt` (líneas 33 a 52) | `InjectedDispatcherTest` («el adapter convierte los DTO en su dispatcher») | Transversal | [#68](https://github.com/MISO-Proyectos/MISW4203_202615/pull/68) (Sprint 2) |
| AN-S3-05 | Todas | StrictMode en *debug* avisa en Logcat (etiqueta `StrictMode`) de trabajo en el hilo principal | `VinilosApplication.kt` (`enableStrictMode`, línea 17) | Se revisa en Logcat durante el perfilamiento: ✏️ | Transversal | [#68](https://github.com/MISO-Proyectos/MISW4203_202615/pull/68) (Sprint 2) |

## 5. Buenas prácticas de consumo de memoria

| N.º | Historia | Práctica | Dónde | Efecto medido | Responsable | PR |
|---|---|---|---|---|---|---|
| ME-S3-01 | HU07 a HU11 | Cada fragmento suelta su `binding` en `onDestroyView` (`_binding = null`) para no retener las vistas | `CreateAlbumFragment.kt` (línea 209), `AddTrackFragment.kt` (146), `AddCommentFragment.kt` (170), `AddFavoriteArtistFragment.kt` (152), `AddToCollectionFragment.kt` (218) | ✏️ (PERF-12 y PERF-14 al terminar el perfilamiento) | Transversal | – |
| ME-S3-02 | HU08, HU09, HU11 | El aviso del detalle se guarda y se cierra en `onDestroyView` | `AlbumDetailFragment.kt` (campo `snackbar`, línea 57; `onDestroyView`, líneas 319 a 324) | ✏️ | Eduard | [#141](https://github.com/MISO-Proyectos/MISW4203_202615/pull/141) |
| ME-S3-03 | HU07 a HU11 | El `StateFlow` del estado se recoge con `repeatOnLifecycle(STARTED)` del ciclo de vida de la vista; deja de recogerse cuando la pantalla no está visible | `AddToCollectionFragment.kt` (líneas 78 a 83) y los demás fragmentos de formulario | ✏️ | Transversal | – |
| ME-S3-04 | HU01, HU03 | Glide cancela la descarga de la carátula cuando la tarjeta se recicla (`onViewRecycled` con `Glide.with(applicationContext).clear(…)`) | `ui/albums/AlbumAdapter.kt` (línea 30), `ui/artists/ArtistAdapter.kt` (línea 31) | ✏️ | Transversal | – |
| ME-S3-05 | HU07 | Guardar un álbum borra la caché del catálogo para que la próxima consulta traiga la lista nueva, sin mantener una copia vieja | `AlbumRepository.createAlbum` (línea 58) y `clearCache` (línea 28) | ✏️ (PERF-13) | Transversal | – |
| ME-S3-06 | Todas | Caché de listados con `clearCache()`; con `onTrimMemory` (nivel de segundo plano) y `onLowMemory` se liberan Glide y las cachés de los repositorios | `VinilosApplication.kt` (`onTrimMemory`, línea 40; `onLowMemory`, 48; `clearRepositoryCaches`, 55) | ✏️ | Transversal | [#73](https://github.com/MISO-Proyectos/MISW4203_202615/pull/73) (Sprint 2) |
| ME-S3-07 | HU09, HU10, HU11 | Los ViewModel piden la lista con `getCollectors()`, que usa la caché; el campo Coleccionista solo vuelve a poner el adaptador, el texto o el error cuando el valor cambió | `ui/common/CollectorFieldBinder.kt` (`render`, líneas 50 a 61) | ✏️ | Eduard | [#119](https://github.com/MISO-Proyectos/MISW4203_202615/pull/119) |

## 6. Buenas prácticas de accesibilidad

| N.º | Historia | Práctica | Dónde | Cómo se verificó | Responsable | PR |
|---|---|---|---|---|---|---|
| AC-S3-01 | HU07 a HU11 | Etiquetas conectadas con su campo (`labelFor`): Nombre y Duración del track, Calificación y Comentario, Coleccionista y Precio | `fragment_add_track.xml` (líneas 127 y 150), `fragment_add_comment.xml` (133 y 177), `include_collector_field.xml` (línea 16), `fragment_add_to_collection.xml` (línea 133) | ATF en `AccesibilidadColeccionistasE2ETest`, `AccesibilidadFavoritosE2ETest` y `AccesibilidadCatalogoE2ETest`; TalkBack en el emulador (ver [Accesibilidad](Accesibilidad)) | Transversal | [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) |
| AC-S3-02 | HU07 a HU11 | El aviso de errores es una *live region* `polite` y se lee como un solo elemento (`setScreenReaderFocusable`); el foco de TalkBack se lleva al aviso con `performAccessibilityAction` | `fragment_add_to_collection.xml` (línea 31); `AddToCollectionFragment.kt` (líneas 66 a 68 y 118 a 124) | ATF (`AccesibilidadColeccionistasE2ETest`) y TalkBack | Eduard | [#142](https://github.com/MISO-Proyectos/MISW4203_202615/pull/142) |
| AC-S3-03 | HU11 (también HU09) | Al guardar solo se desactivan los botones, no los campos, para que TalkBack no anuncie «inhabilitado» sobre el aviso de éxito | `AddToCollectionFragment.kt` (líneas 148 a 153) | TalkBack (PR #149) | Eduard | [#149](https://github.com/MISO-Proyectos/MISW4203_202615/pull/149) |
| AC-S3-04 | HU08, HU09, HU11 | El aviso de éxito del detalle dura según el largo del texto cuando hay lector de pantalla (4 s más 80 ms por carácter) y recibe el foco de accesibilidad | `AlbumDetailFragment.kt` (`showMessage`, `configureForScreenReader`, líneas 279 a 316) | TalkBack (PR #144) | Eduard | [#144](https://github.com/MISO-Proyectos/MISW4203_202615/pull/144) |
| AC-S3-05 | HU07 a HU11 | Tamaños mínimos de toque de 48 dp y 56 dp con `minHeight` y alto `wrap_content`, para que crezcan con la fuente grande | `fragment_add_to_collection.xml` (líneas 174, 183 y 213), `fragment_add_favorite_artist.xml` (línea 130), `fragment_add_comment.xml` (línea 141) | ATF (`AccesibilidadColeccionistasE2ETest`, `AccesibilidadFavoritosE2ETest`) y prueba con `font_scale` | Transversal | [#135](https://github.com/MISO-Proyectos/MISW4203_202615/pull/135) |
| AC-S3-06 | Todas | Títulos largos con `maxLines="2"` y `ellipsize`, y marcados como encabezado (`accessibilityHeading`), para fuente grande y lectura por encabezados | `activity_main.xml` (líneas 54 a 56); `CollectorDetailFragment.kt` (línea 80, `setAccessibilityHeading`) | ATF y TalkBack; prueba con `font_scale` 2.0 (A11Y-30) | Transversal | [#153](https://github.com/MISO-Proyectos/MISW4203_202615/pull/153) |
| AC-S3-07 | HU07 a HU11 | Íconos decorativos con `importantForAccessibility="no"` y el indicador de guardado con `contentDescription` | `fragment_add_comment.xml` (líneas 43, 74 y 210), `fragment_add_to_collection.xml` (líneas 42 y 73 y 224) | ATF | Transversal | – |

Las pruebas de ATF son las clases `AccesibilidadCatalogoE2ETest`, `AccesibilidadColeccionistasE2ETest` y `AccesibilidadFavoritosE2ETest` (paquete `…vinilos.accesibilidad`) y `CollectorDetailAccessibilityTest` (paquete `…vinilos.collectors`).

## 7. Resumen por historia

| Historia | Micro-optimizaciones | ANR | Memoria | Accesibilidad | Perfilada en 3 dispositivos | Responsable |
|---|---|---|---|---|---|---|
| HU01 | | | | | | |
| HU02 | | | | | | |
| HU03 | | | | | | |
| HU04 | | | | | | |
| HU05 | | | | | | |
| HU06 | | | | | | |
| HU07 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU08 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU09 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU10 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU11 | MO-S3-01 a MO-S3-04 | AN-S3-02, AN-S3-03 | ME-S3-02, ME-S3-07 | AC-S3-02 a AC-S3-05 | ✏️ (PERF-11 sin medir) | Eduard |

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

Efecto: el aviso ya no sobrevive a la vista que lo creó. Medido con la prueba E2E CP-HU11-08, que fue la que mostró la falla; ✏️ efecto en memoria.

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

HU07 a HU10: ✏️
