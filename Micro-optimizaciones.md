# Micro-optimizaciones, memoria y ANR · Sprint 2

**Proyecto Vinilos · Grupo 4 · Iteración 2** · **Última actualización:** 15 de noviembre de 2026

En esta página documentamos qué optimizamos en las historias de las iteraciones 1 y 2 (HU01 a HU06), con qué herramienta lo encontramos, qué cambiamos y dónde está el cambio en el código. Cubre los tres frentes que pide la iteración:

1. **Micro-optimizaciones** detectadas con Android Lint (SonarQube/SonarLint no se usó en esta iteración).
2. **Hilos y corrutinas** para evitar ANR (*Application Not Responding*).
3. **Reducción del consumo de memoria.**

El efecto de los cambios se mide en [Perfilamiento](Perfilamiento). El diseño que hay detrás está en [Diseño arquitectónico · Sprint 2](Diseno-Arquitectonico-Sprint-2#9-diseño-para-el-desempeño).

Cada fila de las tablas termina con el PR que hizo el cambio. ✏️ = lo completa quien hizo el cambio.

**PR de la iteración (estado al 15 de noviembre, ya integrados todos):**

| PR | Qué incluye | Estado |
|---|---|---|
| #68 | S2-T5: refactor común e hilos (`safeCall`, `Dispatchers` inyectados, caché, StrictMode) | Integrado en `develop` |
| #69 | Micro-optimizaciones y memoria de HU06 | Integrado en `develop` |
| #70 | Micro-optimizaciones y memoria de HU01, HU02 y HU05 | Integrado en `develop` |
| #71 | Micro-optimizaciones y memoria de HU04 | Integrado en `develop` |
| #72 | Micro-optimizaciones y memoria de HU03 | Integrado en `develop` |
| #73 | `onTrimMemory`/`onLowMemory`, `clearCache()` en los repositorios y LeakCanary en *debug* | Integrado en `develop` |
| #74 | `BASE_URL` se lee de `local.properties` | Integrado en `develop` |
| #75 | Overdraw de `activity_main` y `fragment_role_selection`; plantillas de prueba eliminadas | Integrado en `develop` |
| #76 | Prueba de Espresso de artistas desactualizada desde la HU04 | Integrado en `develop` |

Los PR #68 a #76 ya están integrados en `develop`.

---

## 1. Herramientas y cómo se ejecutan

| Herramienta | Comando o lugar | Reporte |
|---|---|---|
| Android Lint | `.\gradlew.bat lintDebug` o **Code → Inspect Code** en Android Studio | `app/build/reports/lint-results-debug.html` |
| SonarQube / SonarLint | No hay configuración en el repositorio; el análisis estático de esta iteración se hizo solo con Android Lint. ✏️ Confirmar si alguien lo usó en su equipo | – |
| StrictMode (*debug*) | Se activa en `VinilosApplication` y reporta en Logcat con la etiqueta `StrictMode` | Logcat |
| LeakCanary 2.14 (*debug*) | `debugImplementation("com.squareup.leakcanary:leakcanary-android:2.14")` en `app/build.gradle.kts` (PR #73). Solo está en la variante *debug*; agrega un segundo ícono «Leaks» y gasta CPU y memoria | Notificación en el celular |
| Android Studio Profiler | **View → Tool Windows → Profiler** | Ver [Perfilamiento](Perfilamiento) |

Las categorías de Lint que más interesan para desempeño son **Performance** (por ejemplo `Overdraw`, `UselessParent`, `UnusedResources`, `ObsoleteSdkInt`, `NotifyDataSetChanged`, `DrawAllocation`, `UseCompoundDrawables`, `VectorPath`) y **Correctness**.

## 2. Línea base (versión `v1.0.0`)

Antes de cambiar nada se corre Lint sobre `main` (`v1.0.0`) para tener un punto de comparación.

| Fecha | Rama / commit | Errores | Advertencias | De ellas, de *Performance* | Reporte |
|---|---|---|---|---|---|
| – | `main` (`v1.0.0`) | – | – | – | No se midió. La línea base de esta iteración es `develop` antes de los PR #72 a #76 |
| 15 nov. 2026 | `develop` antes de #72 a #76 (`6bfa9f2`) | 0 | 36 | 3 (`Overdraw`) | Salida de `lintDebug` de esa fecha, sin archivo adjunto |
| 15 nov. 2026 | `develop` con #72 a #75 integrados (prueba local, antes de entregar) | 0 | 34 | 0 | Salida de `lintDebug` de esa fecha, sin archivo adjunto |

Lo que ya hace bien `v1.0.0` (revisado en el código):

| Práctica | Dónde |
|---|---|
| Llamadas de red `suspend` con Retrofit, lanzadas en `viewModelScope` | `BackendApi`, `AlbumListViewModel`, `AlbumDetailViewModel` |
| `CancellationException` se vuelve a lanzar | `AlbumRepository.safeCall` |
| `ListAdapter` + `DiffUtil` en el catálogo | `AlbumAdapter` |
| Glide con caché en disco, imagen de respaldo y `clear` al reciclar | `AlbumAdapter` |
| `_binding = null` en `onDestroyView` | Todos los fragments |
| Recolección con `repeatOnLifecycle(STARTED)` usando `viewLifecycleOwner` | `AlbumListFragment`, `AlbumDetailFragment`, `MainActivity` |
| `AppContainer` creado de forma perezosa (`by lazy`) y un solo `OkHttpClient`/`Retrofit` | `VinilosApplication`, `AppContainer` |
| Log de red solo en *debug* | `AppContainer` (`HttpLoggingInterceptor`) |

Lo que falta (punto de partida de este sprint): R8 desactivado en *release* (`optimization { enable = false }`), sin `Dispatchers` explícitos para la conversión de datos, sin caché en memoria, Glide sin tamaño de destino ni `RGB_565`, sin `onTrimMemory`, sin StrictMode ni LeakCanary, y plantillas sin usar (`ExampleUnitTest`, `ExampleInstrumentedTest`, recursos de la plantilla).

**Estado al 15 de noviembre.** Con los PR #68 a #76, ya integrados en `develop`, quedaron hechos: `Dispatchers` explícitos y caché en memoria (#68), Glide con tamaño y `RGB_565` (#69, #70, #71 y #72), `onTrimMemory`/`onLowMemory` y LeakCanary en *debug* (#73), StrictMode (#68) y plantillas sin uso eliminadas (#75). **R8 sigue desactivado:** no se aplicó en esta iteración porque el APK que se entrega es de tipo *debug*, donde R8 no actúa, y activarlo exige reglas *keep* para Gson (ver MO-09).

## 3. Micro-optimizaciones (Lint / SonarQube)

| N.º | Historia | Regla o hallazgo | Archivo | Antes | Después | Responsable | PR |
|---|---|---|---|---|---|---|---|
| MO-01 | Todas | `UnusedResources` | `res/values/strings.xml` | Quedaba `artist_detail_coming_soon`, que solo usaba una prueba que ya no correspondía a la app | Eliminado. Lint ya no reporta `UnusedResources` | Eduard | #76 |
| MO-02 | Todas | `ObsoleteSdkInt` | – | – | No aplica: Lint no reporta este hallazgo con `minSdk = 21` | – | – |
| MO-03 | HU01 | `Overdraw` | `res/layout/fragment_album_list.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque el tema pinta el mismo color (`#1A1110`) | Eduard | #70 |
| MO-04 | HU02 | `Overdraw` | `res/layout/fragment_album_detail.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque el tema pinta el mismo color (`#1A1110`) | Eduard | #70 |
| MO-05 | HU03 | `Overdraw` | `res/layout/fragment_artist_list.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque el tema pinta el mismo color (`#1A1110`) | Eduard (para @sguerrero3) | #72 |
| MO-06 | HU04 | `Overdraw` | `res/layout/fragment_artist_detail.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; lo pinta el tema | Fredy | #71 |
| MO-07 | HU05 | `Overdraw` | `res/layout/fragment_collector_list.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque el tema pinta el mismo color (`#1A1110`) | Eduard | #70 |
| MO-08 | HU06 | `Overdraw` | `res/layout/fragment_collector_detail.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque lo pinta el tema | Felipe | #69 |
| MO-09 | Todas | Activar R8 y `shrinkResources` en *release* | `app/build.gradle.kts` | Desactivado (`optimization { enable = false }`) | **No aplicado en esta iteración.** Se mantiene desactivado: el APK que se entrega es *debug*, donde R8 no actúa, y activarlo exige reglas *keep* para los DTO de Gson | – | – |
| MO-10 | Todas | Borrar plantillas sin uso (`ExampleUnitTest`, `ExampleInstrumentedTest`) | `app/src/test`, `app/src/androidTest` | Existían las plantillas de Android Studio | Eliminadas | Eduard | #75 |
| MO-18 | HU02 | `SetTextI18n` (1 aviso) | `AlbumDetailFragment.kt` | El contador de comentarios usaba `size.toString()` | Usa `AlbumDetailFormatter.formatCount()`, que formatea con `NumberFormat` | Eduard | #70 |
| MO-15 | HU06 | `SetTextI18n` (3 avisos) | `CollectorDetailFragment.kt` | Los contadores de álbumes, artistas favoritos y comentarios usaban `size.toString()` | Usan `CollectorDetailFormatter.formatCount()`, que formatea con `NumberFormat` | Felipe | #69 |
| MO-22 | Todas | `Overdraw` | `res/layout/activity_main.xml`, `res/layout/fragment_role_selection.xml` | La raíz repetía el fondo `colorSurface` que ya pinta el tema (`Theme.Material3.Dark`) | Se quitó el fondo de las dos raíces. No se tocó el fondo `colorSurfaceContainer` del contenedor de la barra inferior. Las pantallas de rol, álbumes, artistas y coleccionistas se compararon con `develop` y salen idénticas | Eduard | #75 |

Lint sobre la rama `feature/S2-T6-microopt-HU06` (`lintDebug`): de 46 a 42 advertencias y 0 errores. Las de la HU06 pasan de 4 a 0 (1 `Overdraw` y 3 `SetTextI18n`). Las que quedan son de otras historias o transversales.

Lint sobre la rama `feature/S2-T6-microopt-HU01-HU02-HU05` (`lintDebug`, partiendo de `develop` con el PR #69): de 36 a 32 advertencias y 0 errores. Las de HU01, HU02 y HU05 pasan de 4 a 0 (3 `Overdraw` y 1 `SetTextI18n`). Las 32 que quedan son de otras historias o transversales (versiones de dependencias, `UseTomlInstead`, `Overdraw` de HU03, HU04 y de las pantallas de rol y principal, y la configuración de red).

Lint sobre `develop` en `ae08362` con #72 a #76 integrados (`lintDebug`, 15 de noviembre): de 36 a 34 advertencias y 0 errores. `Overdraw` pasa de 3 a 0 (HU03, pantalla principal y selección de rol). El total baja 2 y no 3 porque LeakCanary agrega 1 aviso de `UseTomlInstead`. Las 34 que quedan son: 10 `GradleDependency`, 3 `NewerVersionAvailable` y 1 `AndroidGradlePluginVersion` (versiones de dependencias, que no se actualizaron para no cambiar el comportamiento), 16 `UseTomlInstead`, 2 `UnusedAttribute` (por el `minSdk`), 1 `InsecureBaseConfiguration` (el tráfico sin cifrar hace falta para llegar al backend en la red local) y 1 `Typos` (falso positivo en español). El efecto de cada rama por separado solo se midió en #75 (`Overdraw` de 3 a 1).

Otras micro-optimizaciones de código (no necesariamente marcadas por Lint):

| N.º | Historia | Cambio | Por qué mejora | Responsable | PR |
|---|---|---|---|---|---|
| MO-11 | HU01, HU03, HU05 | `setHasFixedSize(true)` en los `RecyclerView` de los listados (ocupan toda la pantalla, su tamaño no depende de los datos) | Evita recalcular el layout completo en cada cambio | Eduard | #70, #72 |
| MO-12 | HU02, HU04, HU06 | Los tres listados ya usan `ListAdapter` con `DiffUtil` (`AlbumAdapter`, `ArtistAdapter`, `CollectorAdapter`). **No aplica** a tracks, comentarios y álbumes del artista o de la colección: son pocas filas dibujadas en un `LinearLayout`, no un `RecyclerView` | Actualiza solo las filas que cambian en los listados | – | – |
| MO-13 | Todas | Constantes con `const val` en `companion object` (`MAX_RATING`, `ARG_*`) y sin objetos nuevos en `onBindViewHolder`: el tamaño de la imagen se lee una vez por tarjeta, no en cada `bind` | Menos asignaciones al desplazar | Eduard | #70, #72 |
| MO-14 | Todas | Los números se muestran con `NumberFormat` (contadores de HU02 y HU06) y el año de HU04 con `toString()` en lugar de una plantilla de texto | Lint `SetTextI18n`; menos objetos temporales | Eduard, Felipe y Fredy | #69, #70, #71 |
| MO-16 | HU06 | Los colores y las medidas de las estrellas se calculan una vez por render (clase privada `StarStyle` en `CollectorDetailFragment`) y no una vez por comentario | Menos consultas de tema y de recursos al dibujar los comentarios | Felipe | #69 |
| MO-19 | HU01, HU03, HU05 | `setHasFixedSize(true)` en el `RecyclerView` de los listados (el `RecyclerView` ocupa toda la pantalla, así que su tamaño no depende de los datos) | Evita recalcular el layout completo cuando llegan o cambian los datos | Eduard | #70, #72 |
| MO-20 | HU02 | Los colores y las medidas de las estrellas se calculan una vez por render (clase privada `StarStyle` en `AlbumDetailFragment`) y no una vez por comentario | Menos consultas de tema y de recursos al dibujar los comentarios | Eduard | #70 |
| MO-21 | HU01, HU02 | El tamaño de la carátula sale de un solo recurso por pantalla (`@dimen/album_cover_size`, 76 dp, y `@dimen/album_detail_cover_size`, 232 dp), que usan los layouts y Glide | Un solo valor para la vista y para el tamaño que Glide decodifica; en el adapter se lee una vez por tarjeta y no en cada `bind` | Eduard | #70 |
| MO-17 | HU06 | El tamaño de la carátula sale de un solo recurso (`@dimen/collector_album_cover_size`, 56 dp), que usan el layout `item_collector_album.xml` y Glide | Un solo valor para la vista y para el tamaño que Glide decodifica | Felipe | #69 |

## 4. Hilos y corrutinas (evitar ANR)

Android muestra un ANR si el hilo principal no responde a un evento de entrada en 5 segundos. La regla del equipo: **en el hilo principal solo se dibuja**; red, lectura de JSON, conversión de datos y ordenamientos van en corrutinas fuera de él.

| N.º | Historia | Cambio | Dónde | Cómo se verificó | Responsable | PR |
|---|---|---|---|---|---|---|
| AN-01 | Todas | `safeCall` corre con `withContext(dispatcher)`, con `Dispatchers.IO` inyectado | `data.repository` (`SafeCall.kt`) | `SafeCallTest` e `InjectedDispatcherTest` (la llamada corre en el despachador recibido); StrictMode sin violaciones | Felipe | #68 |
| AN-02 | Todas | Conversión DTO → modelo con `withContext(dispatcher)`, con `Dispatchers.Default` inyectado en los Service Adapters | Service Adapters | `InjectedDispatcherTest` (el adapter convierte en su despachador). ✏️ Perfil de CPU: el hilo `main` no aparece en la conversión | Felipe | #68 |
| AN-03 | HU03 | `/musicians` y `/bands` en paralelo con `async`/`awaitAll` dentro de `coroutineScope` | `ArtistServiceAdapter` | Tiempo de carga en [Perfilamiento](Perfilamiento) (antes/después) | Sebastián | #56 |
| AN-04 | HU06 | El coleccionista (`GET /collectors/{id}`) y su colección (`GET /collectors/{id}/albums`) se piden en paralelo con `async` dentro de `coroutineScope`. Ya estaba implementado desde el PR #58 | `CollectorServiceAdapter` | `CollectorServiceAdapterTest` (`getCollector une el detalle con los álbumes de su colección`) | Felipe | #58 |
| AN-05 | Todas | StrictMode (`detectAll` y `penaltyLog`, en el hilo y en la VM) en *debug* | `VinilosApplication` | Logcat sin violaciones en el hilo principal al correr la suite de Espresso en API 36 (12 nov.) | Felipe | #68 |
| AN-06 | Todas | Recolección de `StateFlow` con `repeatOnLifecycle(STARTED)` en los fragments nuevos | `ui.artists`, `ui.collectors` | Revisión de código: los cuatro fragments de artistas y coleccionistas usan `viewLifecycleOwner` con `repeatOnLifecycle(STARTED)` | Sebastián, Fredy, Eduard y Felipe | #56, #57, #54, #58 |
| AN-07 | Todas | Glide decodifica en sus propios hilos (no se usa `.submit().get()` en el hilo principal) | Adapters | Revisión de código: no hay `runBlocking`, `GlobalScope` ni `.submit().get()` en `app/src/main` | – | – |

**Evidencia de que no hay ANR:** revisión de código (AN-07) y StrictMode sin violaciones al correr la suite de Espresso (AN-05). ✏️ Pendiente: captura del perfil de CPU (hilo `main`) mientras carga cada listado y Logcat sin `ANR in co.edu.uniandes.misw4203.vinilos` en los 3 dispositivos. Ver [Perfilamiento](Perfilamiento), sección 6.

## 5. Consumo de memoria

| N.º | Historia | Cambio | Dónde | Efecto medido | Responsable | PR |
|---|---|---|---|---|---|---|
| ME-01 | HU01, HU03 | Glide: `override` al tamaño de la vista y `format(DecodeFormat.PREFER_RGB_565)` en miniaturas | `AlbumAdapter` (#70) y `ArtistAdapter` (#72, con la medida `artist_list_image_size`) | No se midió de forma aislada; el consumo por historia está en [Perfilamiento](Perfilamiento) | Eduard | #70, #72 |
| ME-02 | HU02, HU04 | Glide en el detalle con `override` al tamaño de la vista; en HU04 las carátulas de los álbumes del artista también usan `RGB_565`. No se usa `thumbnail()` | Fragments de detalle | No se midió de forma aislada | Eduard (HU02) y Fredy (HU04) | #70, #71 |
| ME-03 | Todas | `onTrimMemory(level)`: `Glide.get(this).trimMemory(level)` y, desde `TRIM_MEMORY_BACKGROUND`, `clearCache()` de los tres repositorios. `onLowMemory`: `Glide.get(this).clearMemory()` y `clearCache()`. No crea el `AppContainer` si todavía no existe | `VinilosApplication` y los tres repositorios | 3 pruebas unitarias de `clearCache` (138 unitarias en verde). Prueba manual del 15 de noviembre: en el emulador API 37 `am send-trim-memory BACKGROUND` no cierra la app. En D1 (HUAWEI, 3 repeticiones) el proceso sigue vivo y el PSS baja de ~110 a 71–76 MB (Graphics de 40.5 a 0.4 MB); al volver sube a 111–116 MB | Eduard | #73 |
| ME-04 | HU01, HU03, HU05 | Caché en memoria de la última lista en el repositorio (una sola referencia, se reemplaza al recargar; `forceRefresh` fuerza la red y un fallo no se guarda). Los detalles no se cachean. Desde #73 la caché se borra con `clearCache()` cuando el sistema pide memoria | `AlbumRepository`, `ArtistRepository`, `CollectorRepository` | `RepositoryCacheTest`. Llamadas de red evitadas: ver [Perfilamiento](Perfilamiento) (PERF-08) | Felipe | #68, #73 |
| ME-05 | Todas | `_binding = null` en `onDestroyView` en todos los fragments y `adapter = null` del `RecyclerView` en los tres listados | `ui.albums`, `ui.artists`, `ui.collectors`, `ui.role` | Revisión de código y 12 heap dumps en D1 (Shark): 1 `MainActivity`, 0 fugas. Quedan 2 fragmentos de cada listado en estado *CREATED* sin vista tras cambiar de pestaña; no es fuga según Shark, pero se deja anotado en [Perfilamiento](Perfilamiento) | Cada responsable de su historia | #54, #56, #57, #58 |
| ME-06 | Todas | Ningún ViewModel ni repositorio guarda un `Context` de actividad, una vista o un *binding* | Todas | Revisión de código: no hay referencias a `Context`, vistas ni *binding* en `ui/*ViewModel` ni en `data.repository`. Los heap dumps de D1 no muestran Activities ni vistas retenidas | – | – |
| ME-07 | Todas | LeakCanary 2.14 en *debug*: se incluye como `debugImplementation`, como apoyo en desarrollo. Se navegaron todas las pantallas y se rotó en D1 sin que avisara de fugas | `app/build.gradle.kts` | Fugas encontradas en D1: 0 (LeakCanary sin «retained» y Shark sobre 12 heap dumps). Con LeakCanary no se puede perfilar en modo *profileable* (se cierra con «LeakCanary in non-debuggable build»); ver [Perfilamiento](Perfilamiento) | Eduard | #73 |
| ME-08 | Todas | R8 / `shrinkResources` (MO-09) | – | **No aplicado en esta iteración** (ver MO-09) | – | – |
| ME-10 | HU01 | Glide de las carátulas del catálogo con `override(coverSize)` al tamaño de la vista (76 dp) y `format(DecodeFormat.PREFER_RGB_565)` | `AlbumAdapter` | No se midió de forma aislada | Eduard | #70 |
| ME-11 | HU02 | Glide de la carátula grande del detalle con `override` a 232 dp, sin `RGB_565` para no perder calidad en una imagen grande. La petición se ata a la vista (`Glide.with(binding.albumCover)`) y no al fragment, para que se cancele al destruir la vista | `AlbumDetailFragment` | No se midió de forma aislada | Eduard | #70 |
| ME-09 | HU06 | Glide de las carátulas de la colección con `override(coverSize)` al tamaño de la vista y `format(DecodeFormat.PREFER_RGB_565)` | `CollectorDetailFragment` | No se midió de forma aislada | Felipe | #69 |

## 6. Resumen por historia

| Historia | Micro-optimizaciones | ANR | Memoria | Perfilada en 3 celulares | Responsable |
|---|---|---|---|---|---|
| HU01 – Catálogo de álbumes | MO-03, MO-11, MO-13, MO-19, MO-21 | AN-01, AN-02, AN-05, AN-07 | ME-01, ME-03, ME-04, ME-10 | D1 y D2 (D3 pendiente) | Sebastián (PR #70 hecho por Eduard) |
| HU02 – Detalle de álbum | MO-04, MO-14, MO-18, MO-20, MO-21 | AN-01, AN-02, AN-05, AN-07 | ME-02, ME-03, ME-11 | D1 y D2 (D3 pendiente) | Sebastián (PR #70 hecho por Eduard) |
| HU03 – Listado de artistas | MO-05, MO-11, MO-13, MO-19 | AN-01, AN-02, AN-03, AN-06, AN-07 | ME-01, ME-03, ME-04, ME-05 | D1 y D2 (D3 pendiente) | Sebastián (PR #72 hecho por Eduard) |
| HU04 – Detalle de artista | MO-06, MO-13, MO-14 | AN-01, AN-02, AN-06, AN-07 | ME-02, ME-03, ME-05, ME-06 | Sí | Fredy |
| HU05 – Listado de coleccionistas | MO-07, MO-11, MO-19 | AN-01, AN-02, AN-05, AN-06 | ME-03, ME-04, ME-05 | D1 y D2 (D3 pendiente) | Eduard |
| HU06 – Detalle de coleccionista | MO-08, MO-13, MO-14, MO-15, MO-16, MO-17 | AN-01, AN-02, AN-04, AN-05, AN-06 | ME-03, ME-05, ME-06, ME-09 | D1 y D2 (D3 pendiente) | Felipe |

Cambios que no son de una sola historia: MO-10 y MO-22 (plantillas y overdraw transversal, #75), ME-07 (LeakCanary, #73) y la configuración de `BASE_URL` con `local.properties` (#74, ver [Perfilamiento](Perfilamiento)). MO-09 y ME-08 (R8) no se aplicaron.

## 7. Ejemplos de código de referencia

Fragmentos del código real, con la ruta del archivo (dentro de `app/src/main/java/co/edu/uniandes/misw4203/vinilos/`), para que todos implementen igual.

```kotlin
// data/repository/SafeCall.kt — AN-01
private const val HTTP_NOT_FOUND = 404

suspend fun <T> safeCall(
    dispatcher: CoroutineDispatcher,
    notFoundMessage: String,
    unexpectedMessage: String,
    call: suspend () -> T
): Result<T> = withContext(dispatcher) {
    try {
        Result.success(call())
    } catch (e: CancellationException) {
        // La corrutina se canceló (por ejemplo, se cerró la pantalla): no es un error
        throw e
    } catch (e: IOException) {
        Result.failure(RepositoryException.NoConnection(e))
    } catch (e: HttpException) {
        Result.failure(
            if (e.code() == HTTP_NOT_FOUND) {
                RepositoryException.NotFound(notFoundMessage, e)
            } else {
                RepositoryException.Server(e.code(), e)
            }
        )
    } catch (e: Exception) {
        Result.failure(RepositoryException.Unexpected(unexpectedMessage, e))
    }
}
```

```kotlin
// data/adapter/CollectorServiceAdapter.kt — AN-02 y AN-04
class CollectorServiceAdapter(
    private val api: BackendApi,
    private val dispatcher: CoroutineDispatcher = Dispatchers.Default
) {
    suspend fun getCollector(id: Int): Collector = coroutineScope {
        val detail = async { api.getCollector(id) }
        val albums = async { api.getCollectorAlbums(id) }
        val detailDto = detail.await()
        val albumDtos = albums.await()
        withContext(dispatcher) {
            detailDto.toDetailModel(albumDtos.mapNotNull { it.toModel() })
                ?: throw IllegalStateException("El backend devolvió un coleccionista sin id")
        }
    }
}
```

```kotlin
// data/repository/CollectorRepository.kt — ME-04
class CollectorRepository(
    private val serviceAdapter: CollectorServiceAdapter,
    private val dispatcher: CoroutineDispatcher = Dispatchers.IO
) {
    /** Último listado cargado con éxito. Se reemplaza entero al recargar. */
    @Volatile
    private var cachedCollectors: List<Collector>? = null

    suspend fun getCollectors(forceRefresh: Boolean = false): Result<List<Collector>> {
        if (!forceRefresh) cachedCollectors?.let { return Result.success(it) }
        return call { serviceAdapter.getCollectors() }.onSuccess { cachedCollectors = it }
    }

    /** HU06: detalle de un coleccionista (no se cachea). Si no existe devuelve NotFound. */
    suspend fun getCollector(id: Int): Result<Collector> =
        call { serviceAdapter.getCollector(id) }

    private suspend fun <T> call(block: suspend () -> T): Result<T> =
        safeCall(
            dispatcher = dispatcher,
            notFoundMessage = "No encontramos este coleccionista. Puede que haya sido eliminado.",
            unexpectedMessage = "Ocurrió un error inesperado al cargar los coleccionistas.",
            call = block
        )
}
```

```kotlin
// VinilosApplication.kt — AN-05
override fun onCreate() {
    super.onCreate()
    if (BuildConfig.DEBUG) enableStrictMode()
}

/** Solo en debug: avisa en Logcat (etiqueta StrictMode) de trabajo en el hilo principal y de fugas. */
private fun enableStrictMode() {
    StrictMode.setThreadPolicy(
        StrictMode.ThreadPolicy.Builder()
            .detectAll()
            .penaltyLog()
            .build()
    )
    StrictMode.setVmPolicy(
        StrictMode.VmPolicy.Builder()
            .detectAll()
            .penaltyLog()
            .build()
    )
}
```

```kotlin
// ui/collectors/detail/CollectorDetailFragment.kt — ME-09
val coverSize = resources.getDimensionPixelSize(R.dimen.collector_album_cover_size)
Glide.with(row.albumCover)
    .load(album.cover.ifBlank { null })
    .placeholder(R.drawable.ic_album)
    .error(R.drawable.ic_album)
    .override(coverSize)
    .format(DecodeFormat.PREFER_RGB_565)
    .diskCacheStrategy(DiskCacheStrategy.ALL)
    .centerCrop()
    .into(row.albumCover)
```

```kotlin
// VinilosApplication.kt — ME-03 (PR #73)
/** Se guarda aparte para saber si ya se creó antes de limpiar. */
private val appContainerLazy: Lazy<AppContainer> = lazy {
    AppContainer(BuildConfig.BASE_URL)
}

val appContainer: AppContainer by appContainerLazy

/** El sistema pide memoria: libera las imágenes y, si la app quedó en segundo plano, las listas. */
override fun onTrimMemory(level: Int) {
    super.onTrimMemory(level)
    Glide.get(this).trimMemory(level)
    if (level >= ComponentCallbacks2.TRIM_MEMORY_BACKGROUND) clearRepositoryCaches()
}

/** Si el contenedor no se ha creado no hay nada que limpiar, así que no lo forzamos. */
private fun clearRepositoryCaches() {
    if (!appContainerLazy.isInitialized()) return
    appContainer.albumRepository.clearCache()
    appContainer.artistRepository.clearCache()
    appContainer.collectorRepository.clearCache()
}
```

```kotlin
// app/build.gradle.kts — BASE_URL desde local.properties (PR #74)
val localProperties = Properties().apply {
    val archivo = rootProject.file("local.properties")
    if (archivo.exists()) archivo.inputStream().use { load(it) }
}
val baseUrl: String = (localProperties.getProperty("vinilos.baseUrl")?.trim()
    ?.takeIf { it.isNotEmpty() } ?: "http://10.0.2.2:3000/")
    // Retrofit exige que termine en /
    .let { if (it.endsWith("/")) it else "$it/" }
```
