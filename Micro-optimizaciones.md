# Micro-optimizaciones, memoria y ANR · Sprint 2

**Proyecto Vinilos · Grupo 4 · Iteración 2** · **Última actualización:** ✏️

En esta página documentamos qué optimizamos en las historias de las iteraciones 1 y 2 (HU01 a HU06), con qué herramienta lo encontramos, qué cambiamos y dónde está el cambio en el código. Cubre los tres frentes que pide la iteración:

1. **Micro-optimizaciones** detectadas con Android Lint (y ✏️ SonarQube/SonarLint, si el equipo lo usa).
2. **Hilos y corrutinas** para evitar ANR (*Application Not Responding*).
3. **Reducción del consumo de memoria.**

El efecto de los cambios se mide en [Perfilamiento](Perfilamiento). El diseño que hay detrás está en [Diseño arquitectónico · Sprint 2](Diseno-Arquitectonico-Sprint-2#9-diseño-para-el-desempeño).

> Cada fila de las tablas debe terminar con el enlace al PR que hizo el cambio. ✏️ = lo completa quien hizo el cambio.

---

## 1. Herramientas y cómo se ejecutan

| Herramienta | Comando o lugar | Reporte |
|---|---|---|
| Android Lint | `.\gradlew.bat lintDebug` o **Code → Inspect Code** en Android Studio | `app/build/reports/lint-results-debug.html` |
| ✏️ SonarQube / SonarLint | ✏️ (por ejemplo, plugin SonarLint de Android Studio o `sonar-scanner` contra un SonarQube local en Docker) | ✏️ |
| StrictMode (*debug*) | Se activa en `VinilosApplication` y reporta en Logcat con la etiqueta `StrictMode` | Logcat |
| LeakCanary (*debug*) | `debugImplementation("com.squareup.leakcanary:leakcanary-android:...")` ✏️ versión | Notificación en el celular |
| Android Studio Profiler | **View → Tool Windows → Profiler** | Ver [Perfilamiento](Perfilamiento) |

Las categorías de Lint que más interesan para desempeño son **Performance** (por ejemplo `Overdraw`, `UselessParent`, `UnusedResources`, `ObsoleteSdkInt`, `NotifyDataSetChanged`, `DrawAllocation`, `UseCompoundDrawables`, `VectorPath`) y **Correctness**.

## 2. Línea base (versión `v1.0.0`)

Antes de cambiar nada se corre Lint sobre `main` (`v1.0.0`) para tener un punto de comparación.

| Fecha | Rama / commit | Errores | Advertencias | De ellas, de *Performance* | Reporte |
|---|---|---|---|---|---|
| ✏️ | `main` (`v1.0.0`) | ✏️ | ✏️ | ✏️ | ✏️ (subir el HTML o una captura a `imagenes/lint-v1.0.0.png`) |
| ✏️ | `develop` al cierre (`v2.0.0`) | ✏️ | ✏️ | ✏️ | ✏️ |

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

## 3. Micro-optimizaciones (Lint / SonarQube)

| N.º | Historia | Regla o hallazgo | Archivo | Antes | Después | Responsable | PR |
|---|---|---|---|---|---|---|---|
| MO-01 | Todas | ✏️ p. ej. `UnusedResources`: recursos de la plantilla sin usar | ✏️ | ✏️ | Eliminados | ✏️ | #__ |
| MO-02 | Todas | ✏️ p. ej. `ObsoleteSdkInt` / `-v21` innecesario | ✏️ | ✏️ | ✏️ | ✏️ | #__ |
| MO-03 | HU01 | `Overdraw` | `res/layout/fragment_album_list.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque el tema pinta el mismo color (`#1A1110`) | ✏️ | #__ |
| MO-04 | HU02 | `Overdraw` | `res/layout/fragment_album_detail.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque el tema pinta el mismo color (`#1A1110`) | ✏️ | #__ |
| MO-05 | HU03 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | #__ |
| MO-06 | HU04 | `Overdraw` | `res/layout/fragment_artist_detail.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; lo pinta el tema | Fredy | #22 |
| MO-07 | HU05 | `Overdraw` | `res/layout/fragment_collector_list.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque el tema pinta el mismo color (`#1A1110`) | ✏️ | #__ |
| MO-08 | HU06 | `Overdraw` | `res/layout/fragment_collector_detail.xml` | La raíz tenía `android:background="?attr/colorSurface"`, que repite el fondo que ya pinta el tema | Se quitó el fondo de la raíz; se ve igual porque lo pinta el tema | Felipe | #__ |
| MO-09 | Todas | Activar R8 y `shrinkResources` en *release* | `app/build.gradle.kts` | Desactivado | ✏️ Tamaño del APK antes/después | ✏️ | #__ |
| MO-10 | Todas | Borrar plantillas sin uso (`ExampleUnitTest`, `ExampleInstrumentedTest`) | `app/src/test`, `app/src/androidTest` | Existen | ✏️ | ✏️ | #__ |
| MO-18 | HU02 | `SetTextI18n` (1 aviso) | `AlbumDetailFragment.kt` | El contador de comentarios usaba `size.toString()` | Usa `AlbumDetailFormatter.formatCount()`, que formatea con `NumberFormat` | ✏️ | #__ |
| MO-15 | HU06 | `SetTextI18n` (3 avisos) | `CollectorDetailFragment.kt` | Los contadores de álbumes, artistas favoritos y comentarios usaban `size.toString()` | Usan `CollectorDetailFormatter.formatCount()`, que formatea con `NumberFormat` | Felipe | #__ |
| ✏️ | | | | | | | |

Lint sobre la rama `feature/S2-T6-microopt-HU06` (`lintDebug`): de 46 a 42 advertencias y 0 errores. Las de la HU06 pasan de 4 a 0 (1 `Overdraw` y 3 `SetTextI18n`). Las que quedan son de otras historias o transversales.

Lint sobre la rama `feature/S2-T6-microopt-HU01-HU02-HU05` (`lintDebug`, partiendo de `develop` con el PR #69): de 36 a 32 advertencias y 0 errores. Las de HU01, HU02 y HU05 pasan de 4 a 0 (3 `Overdraw` y 1 `SetTextI18n`). Las 32 que quedan son de otras historias o transversales (versiones de dependencias, `UseTomlInstead`, `Overdraw` de HU03, HU04 y de las pantallas de rol y principal, y la configuración de red).

Otras micro-optimizaciones de código (no necesariamente marcadas por Lint):

| N.º | Historia | Cambio | Por qué mejora | Responsable | PR |
|---|---|---|---|---|---|
| MO-11 | Todas | `setHasFixedSize(true)` en los `RecyclerView` de tamaño fijo | Evita recalcular el layout completo en cada cambio | ✏️ | #__ |
| MO-12 | HU02 | ✏️ Tracks y comentarios con `ListAdapter`/`DiffUtil` (si no lo tienen) | Actualiza solo las filas que cambian | ✏️ | #__ |
| MO-13 | Todas | `const val` y `companion object` para constantes; evitar crear objetos en `onBindViewHolder` (formateadores de fecha reutilizados) | Menos asignaciones al desplazar | ✏️ | #__ |
| MO-14 | Todas | Cadenas en `strings.xml` con marcadores en lugar de concatenar en código | Lint `SetTextI18n`; menos objetos temporales | ✏️ | #__ |
| MO-16 | HU06 | Los colores y las medidas de las estrellas se calculan una vez por render (clase privada `StarStyle` en `CollectorDetailFragment`) y no una vez por comentario | Menos consultas de tema y de recursos al dibujar los comentarios | Felipe | #__ |
| MO-19 | HU01, HU05 | `setHasFixedSize(true)` en el `RecyclerView` de los listados (el `RecyclerView` ocupa toda la pantalla, así que su tamaño no depende de los datos) | Evita recalcular el layout completo cuando llegan o cambian los datos | ✏️ | #__ |
| MO-20 | HU02 | Los colores y las medidas de las estrellas se calculan una vez por render (clase privada `StarStyle` en `AlbumDetailFragment`) y no una vez por comentario | Menos consultas de tema y de recursos al dibujar los comentarios | ✏️ | #__ |
| MO-21 | HU01, HU02 | El tamaño de la carátula sale de un solo recurso por pantalla (`@dimen/album_cover_size`, 76 dp, y `@dimen/album_detail_cover_size`, 232 dp), que usan los layouts y Glide | Un solo valor para la vista y para el tamaño que Glide decodifica; en el adapter se lee una vez por tarjeta y no en cada `bind` | ✏️ | #__ |
| MO-17 | HU06 | El tamaño de la carátula sale de un solo recurso (`@dimen/collector_album_cover_size`, 56 dp), que usan el layout `item_collector_album.xml` y Glide | Un solo valor para la vista y para el tamaño que Glide decodifica | Felipe | #__ |
| ✏️ | | | | | |

## 4. Hilos y corrutinas (evitar ANR)

Android muestra un ANR si el hilo principal no responde a un evento de entrada en 5 segundos. La regla del equipo: **en el hilo principal solo se dibuja**; red, lectura de JSON, conversión de datos y ordenamientos van en corrutinas fuera de él.

| N.º | Historia | Cambio | Dónde | Cómo se verificó | Responsable | PR |
|---|---|---|---|---|---|---|
| AN-01 | Todas | `safeCall` corre con `withContext(dispatcher)`, con `Dispatchers.IO` inyectado | `data.repository` (`SafeCall.kt`) | `SafeCallTest` e `InjectedDispatcherTest` (la llamada corre en el despachador recibido); StrictMode sin violaciones | Felipe | #68 |
| AN-02 | Todas | Conversión DTO → modelo con `withContext(dispatcher)`, con `Dispatchers.Default` inyectado en los Service Adapters | Service Adapters | `InjectedDispatcherTest` (el adapter convierte en su despachador). ✏️ Perfil de CPU: el hilo `main` no aparece en la conversión | Felipe | #68 |
| AN-03 | HU03 | `/musicians` y `/bands` en paralelo con `async`/`awaitAll` dentro de `coroutineScope` | `ArtistServiceAdapter` | Tiempo de carga en [Perfilamiento](Perfilamiento) (antes/después) | ✏️ | #__ |
| AN-04 | HU06 | El coleccionista (`GET /collectors/{id}`) y su colección (`GET /collectors/{id}/albums`) se piden en paralelo con `async` dentro de `coroutineScope`. Ya estaba implementado desde el PR #58 | `CollectorServiceAdapter` | `CollectorServiceAdapterTest` (`getCollector une el detalle con los álbumes de su colección`) | Felipe | #58 |
| AN-05 | Todas | StrictMode (`detectAll` y `penaltyLog`, en el hilo y en la VM) en *debug* | `VinilosApplication` | Logcat sin violaciones en el hilo principal al correr la suite de Espresso en API 36 (12 nov.) | Felipe | #68 |
| AN-06 | Todas | Recolección de `StateFlow` con `repeatOnLifecycle(STARTED)` en los fragments nuevos | `ui.artists`, `ui.collectors` | Revisión de código | ✏️ | #__ |
| AN-07 | Todas | Glide decodifica en sus propios hilos (no usar `.submit().get()` en el hilo principal) | Adapters | Revisión de código | ✏️ | #__ |
| ✏️ | | | | | | |

**Evidencia de que no hay ANR:** ✏️ captura del perfil de CPU (hilo `main`) mientras carga cada listado, y Logcat sin `ANR in co.edu.uniandes.misw4203.vinilos` en los 3 celulares. Ver [Perfilamiento](Perfilamiento), sección 6.

## 5. Consumo de memoria

| N.º | Historia | Cambio | Dónde | Efecto medido | Responsable | PR |
|---|---|---|---|---|---|---|
| ME-01 | HU01, HU03 | Glide: `override(ancho, alto)` al tamaño de la vista y `format(DecodeFormat.PREFER_RGB_565)` en miniaturas | Adapters | ✏️ MB de *Graphics* / *Native* antes y después | ✏️ | #__ |
| ME-02 | HU02, HU04 | Glide en el detalle con tamaño de la vista; `thumbnail()` si la imagen es grande | Fragments de detalle | ✏️ | ✏️ | #__ |
| ME-03 | Todas | `onTrimMemory(level)` → `Glide.get(this).trimMemory(level)`; `onLowMemory` → `clearMemory()` | `VinilosApplication` | ✏️ | ✏️ | #__ |
| ME-04 | HU01, HU03, HU05 | Caché en memoria de la última lista en el repositorio (una sola referencia, se reemplaza al recargar; `forceRefresh` fuerza la red y un fallo no se guarda). Los detalles no se cachean | `AlbumRepository`, `ArtistRepository`, `CollectorRepository` | `RepositoryCacheTest`. ✏️ Llamadas de red evitadas al volver a la pantalla | Felipe | #68 |
| ME-05 | Todas | `_binding = null` en `onDestroyView` y `adapter = null` del `RecyclerView` en los fragments nuevos | `ui.artists`, `ui.collectors` | LeakCanary sin fugas | ✏️ | #__ |
| ME-06 | Todas | Ningún ViewModel ni repositorio guarda un `Context` de actividad, una vista o un *binding* | Todas | Revisión de código + LeakCanary | ✏️ | #__ |
| ME-07 | Todas | LeakCanary en *debug*: navegar todas las pantallas y rotar | – | ✏️ Fugas encontradas: __ | ✏️ | #__ |
| ME-08 | Todas | R8 / `shrinkResources` (MO-09) | `build.gradle.kts` | ✏️ Tamaño del APK y memoria de código (*Code*) | ✏️ | #__ |
| ME-10 | HU01 | Glide de las carátulas del catálogo con `override(coverSize)` al tamaño de la vista (76 dp) y `format(DecodeFormat.PREFER_RGB_565)` | `AlbumAdapter` | ✏️ MB de *Graphics* / *Native* antes y después | ✏️ | #__ |
| ME-11 | HU02 | Glide de la carátula grande del detalle con `override` a 232 dp, sin `RGB_565` para no perder calidad en una imagen grande. La petición se ata a la vista (`Glide.with(binding.albumCover)`) y no al fragment, para que se cancele al destruir la vista | `AlbumDetailFragment` | ✏️ MB de *Graphics* / *Native* antes y después | ✏️ | #__ |
| ME-09 | HU06 | Glide de las carátulas de la colección con `override(coverSize)` al tamaño de la vista y `format(DecodeFormat.PREFER_RGB_565)` | `CollectorDetailFragment` | ✏️ MB de *Graphics* / *Native* antes y después | Felipe | #__ |
| ✏️ | | | | | | |

## 6. Resumen por historia

| Historia | Micro-optimizaciones | ANR | Memoria | Perfilada en 3 celulares | Responsable |
|---|---|---|---|---|---|
| HU01 – Catálogo de álbumes | MO-03, MO-19, MO-21 | AN-01, AN-02, AN-05 | ME-04, ME-10 | ✏️ | ✏️ |
| HU02 – Detalle de álbum | MO-04, MO-18, MO-20, MO-21 | AN-01, AN-02, AN-05 | ME-11 | ✏️ | ✏️ |
| HU03 – Listado de artistas | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU04 – Detalle de artista | MO-06, MO-13, MO-14 | AN-01, AN-02, AN-06 | ME-02, ME-05, ME-06 | Sí | Fredy |
| HU05 – Listado de coleccionistas | MO-07, MO-19 | AN-01, AN-02, AN-05, AN-06 | ME-04, ME-05 | ✏️ | ✏️ |
| HU06 – Detalle de coleccionista | MO-08, MO-15, MO-16, MO-17 | AN-01, AN-02, AN-04, AN-05, AN-06 | ME-05, ME-06, ME-09 | ✏️ | Felipe |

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
