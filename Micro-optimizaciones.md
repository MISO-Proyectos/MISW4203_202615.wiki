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
| MO-03 | HU01 | ✏️ p. ej. `Overdraw`: fondo repetido en layout y tema | ✏️ | ✏️ | ✏️ | ✏️ | #__ |
| MO-04 | HU02 | ✏️ p. ej. `UselessParent` / layouts anidados | `fragment_album_detail.xml` ✏️ | ✏️ | ✏️ | ✏️ | #__ |
| MO-05 | HU03 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | #__ |
| MO-06 | HU04 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | #__ |
| MO-07 | HU05 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | #__ |
| MO-08 | HU06 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | #__ |
| MO-09 | Todas | Activar R8 y `shrinkResources` en *release* | `app/build.gradle.kts` | Desactivado | ✏️ Tamaño del APK antes/después | ✏️ | #__ |
| MO-10 | Todas | Borrar plantillas sin uso (`ExampleUnitTest`, `ExampleInstrumentedTest`) | `app/src/test`, `app/src/androidTest` | Existen | ✏️ | ✏️ | #__ |
| ✏️ | | | | | | | |

Otras micro-optimizaciones de código (no necesariamente marcadas por Lint):

| N.º | Historia | Cambio | Por qué mejora | Responsable | PR |
|---|---|---|---|---|---|
| MO-11 | Todas | `setHasFixedSize(true)` en los `RecyclerView` de tamaño fijo | Evita recalcular el layout completo en cada cambio | ✏️ | #__ |
| MO-12 | HU02 | ✏️ Tracks y comentarios con `ListAdapter`/`DiffUtil` (si no lo tienen) | Actualiza solo las filas que cambian | ✏️ | #__ |
| MO-13 | Todas | `const val` y `companion object` para constantes; evitar crear objetos en `onBindViewHolder` (formateadores de fecha reutilizados) | Menos asignaciones al desplazar | ✏️ | #__ |
| MO-14 | Todas | Cadenas en `strings.xml` con marcadores en lugar de concatenar en código | Lint `SetTextI18n`; menos objetos temporales | ✏️ | #__ |
| ✏️ | | | | | |

## 4. Hilos y corrutinas (evitar ANR)

Android muestra un ANR si el hilo principal no responde a un evento de entrada en 5 segundos. La regla del equipo: **en el hilo principal solo se dibuja**; red, lectura de JSON, conversión de datos y ordenamientos van en corrutinas fuera de él.

| N.º | Historia | Cambio | Dónde | Cómo se verificó | Responsable | PR |
|---|---|---|---|---|---|---|
| AN-01 | Todas | `safeCall` corre con `withContext(dispatcher)`, con `Dispatchers.IO` inyectado | `data.repository` | Prueba unitaria con `StandardTestDispatcher`; StrictMode sin violaciones | ✏️ | #__ |
| AN-02 | Todas | Conversión DTO → modelo y ordenamiento con `withContext(Dispatchers.Default)` | Service Adapters | Perfil de CPU: el hilo `main` no aparece en la conversión | ✏️ | #__ |
| AN-03 | HU03 | `/musicians` y `/bands` en paralelo con `async`/`awaitAll` dentro de `coroutineScope` | `ArtistServiceAdapter` | Tiempo de carga en [Perfilamiento](Perfilamiento) (antes/después) | ✏️ | #__ |
| AN-04 | HU06 | ✏️ Si se piden el coleccionista y sus álbumes por separado, hacerlo en paralelo | `CollectorServiceAdapter` | ✏️ | ✏️ | #__ |
| AN-05 | Todas | StrictMode (`detectDiskReads`, `detectDiskWrites`, `detectNetwork`, `penaltyLog`) en *debug* | `VinilosApplication` | Logcat sin violaciones en el hilo principal al correr la suite de Espresso en API 36 (12 nov.) | ✏️ | #__ |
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
| ME-04 | HU01, HU03, HU05 | Caché en memoria de la última lista en el repositorio (una sola referencia, se reemplaza al recargar) | Repositories | ✏️ Llamadas de red evitadas al volver a la pantalla | ✏️ | #__ |
| ME-05 | Todas | `_binding = null` en `onDestroyView` y `adapter = null` del `RecyclerView` en los fragments nuevos | `ui.artists`, `ui.collectors` | LeakCanary sin fugas | ✏️ | #__ |
| ME-06 | Todas | Ningún ViewModel ni repositorio guarda un `Context` de actividad, una vista o un *binding* | Todas | Revisión de código + LeakCanary | ✏️ | #__ |
| ME-07 | Todas | LeakCanary en *debug*: navegar todas las pantallas y rotar | – | ✏️ Fugas encontradas: __ | ✏️ | #__ |
| ME-08 | Todas | R8 / `shrinkResources` (MO-09) | `build.gradle.kts` | ✏️ Tamaño del APK y memoria de código (*Code*) | ✏️ | #__ |
| ✏️ | | | | | | |

## 6. Resumen por historia

| Historia | Micro-optimizaciones | ANR | Memoria | Perfilada en 3 celulares | Responsable |
|---|---|---|---|---|---|
| HU01 – Catálogo de álbumes | ✏️ MO-xx | ✏️ AN-xx | ✏️ ME-xx | ✏️ | ✏️ |
| HU02 – Detalle de álbum | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU03 – Listado de artistas | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU04 – Detalle de artista | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU05 – Listado de coleccionistas | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU06 – Detalle de coleccionista | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |

## 7. Ejemplos de código de referencia

Fragmentos para que todos implementen igual. ✏️ Reemplazar por el código real con enlace al archivo cuando esté integrado.

```kotlin
// data/repository/SafeCall.kt — AN-01
suspend fun <T> safeCall(
    dispatcher: CoroutineDispatcher,
    call: suspend () -> T
): Result<T> = withContext(dispatcher) {
    try {
        Result.success(call())
    } catch (e: CancellationException) {
        throw e
    } catch (e: IOException) {
        Result.failure(RepositoryException.NoConnection(e))
    } catch (e: HttpException) {
        Result.failure(
            if (e.code() == 404) RepositoryException.NotFound(e)
            else RepositoryException.Server(e.code(), e)
        )
    } catch (e: Exception) {
        Result.failure(RepositoryException.Unexpected(e))
    }
}
```

```kotlin
// data/adapter/ArtistServiceAdapter.kt — AN-02 y AN-03
suspend fun getArtists(): List<Artist> = coroutineScope {
    val musicians = async { api.getMusicians() }
    val bands = async { api.getBands() }
    val dtos = musicians.await() to bands.await()
    withContext(Dispatchers.Default) {
        (dtos.first.mapNotNull { it.toModel() } + dtos.second.mapNotNull { it.toModel() })
            .sortedBy { it.name }
    }
}
```

```kotlin
// data/repository/ArtistRepository.kt — ME-04
class ArtistRepository(
    private val serviceAdapter: ArtistServiceAdapter,
    private val dispatcher: CoroutineDispatcher = Dispatchers.IO
) {
    @Volatile private var cachedArtists: List<Artist>? = null

    suspend fun getArtists(forceRefresh: Boolean = false): Result<List<Artist>> {
        if (!forceRefresh) cachedArtists?.let { return Result.success(it) }
        return safeCall(dispatcher) { serviceAdapter.getArtists() }
            .onSuccess { cachedArtists = it }
    }
}
```

```kotlin
// VinilosApplication.kt — AN-05 y ME-03
override fun onCreate() {
    super.onCreate()
    if (BuildConfig.DEBUG) {
        StrictMode.setThreadPolicy(
            StrictMode.ThreadPolicy.Builder().detectAll().penaltyLog().build()
        )
        StrictMode.setVmPolicy(
            StrictMode.VmPolicy.Builder().detectLeakedClosableObjects()
                .detectActivityLeaks().penaltyLog().build()
        )
    }
}

override fun onTrimMemory(level: Int) {
    super.onTrimMemory(level)
    Glide.get(this).trimMemory(level)
}
```

```kotlin
// Adapter — ME-01
Glide.with(binding.artistImage)
    .load(artist.image.ifBlank { null })
    .override(thumbSizePx, thumbSizePx)
    .format(DecodeFormat.PREFER_RGB_565)
    .placeholder(R.drawable.ic_artist)
    .error(R.drawable.ic_artist)
    .diskCacheStrategy(DiskCacheStrategy.ALL)
    .into(binding.artistImage)
```
