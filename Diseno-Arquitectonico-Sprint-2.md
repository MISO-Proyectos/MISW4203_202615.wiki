# Diseño arquitectónico · Sprint 2

**Proyecto Vinilos · Grupo 4 · Iteración 2** · **Última actualización:** 15 de noviembre de 2026

Esta página continúa el [diseño del Sprint 1](Diseno-Arquitectonico) y lo amplía a las seis historias implementadas al cierre de la iteración 2 (HU01 a HU06). Además documenta las decisiones de diseño para el **desempeño**: hilos y corrutinas para evitar ANR, uso de memoria y micro-optimizaciones.

> **Estado del diseño.** Las seis historias están implementadas: HU01 y HU02 en `v1.0.0`, HU03 a HU06 en `v1.1.0`, y las optimizaciones de desempeño en los PR #68 a #71 (ya en `develop`) y #72 a #76 (pendientes de aprobación al 15 de noviembre). Los diagramas de clases los revisamos contra el código de `develop` (nombres reales de clases, métodos y estados), porque el diseño y el código tienen que coincidir.

## 1. Decisiones principales

Se mantienen todas las del Sprint 1 (MVVM, Repository, Service Adapter, Kotlin, View Binding, Navigation Component, Retrofit + OkHttp + Gson, `StateFlow`, Glide, `AppContainer`, minSdk 21). Se agregan:

| Tema | Qué elegimos | Por qué | Estado |
|---|---|---|---|
| Artistas | Un solo modelo `Artist` con un tipo (`MUSICIAN` o `BAND`) | La API separa `/musicians` y `/bands`, pero la pantalla los muestra juntos. El Service Adapter une las dos respuestas | Implementado (HU03, PR #56) |
| Llamadas en paralelo | `coroutineScope { async {...}; async {...} }` para pedir músicos y bandas a la vez | El tiempo de carga es el de la llamada más lenta, no la suma de las dos | Implementado (HU03, PR #56; HU06, PR #58) |
| Hilos | Red con las funciones `suspend` de Retrofit; conversión de DTO a modelo dentro de `withContext(dispatcher)` en los Service Adapters (por defecto `Dispatchers.Default`); nada de red, disco ni JSON en el hilo principal | Evitar ANR (el sistema lo lanza si el hilo principal se bloquea 5 s) | Implementado (PR #68) |
| Inyección del despachador | Cada repositorio recibe el `CoroutineDispatcher` por el constructor (por defecto `Dispatchers.IO`) y cada Service Adapter recibe el suyo (por defecto `Dispatchers.Default`). `AppContainer` los recibe y se los pasa | Permite probar con un despachador de prueba (`InjectedDispatcherTest`) | Implementado (PR #68) |
| Caché en memoria | Los repositorios de álbumes, artistas y coleccionistas guardan la última lista descargada y la devuelven al volver a la pantalla; `forceRefresh` (Reintentar y, en artistas, deslizar para recargar) fuerza la red. Los detalles (HU02, HU04 y HU06) no se cachean | Menos llamadas de red, menos objetos creados y menos tiempo de carga | Implementado (PR #68) |
| Errores comunes | `RepositoryException` y `safeCall` (`data/repository/SafeCall.kt`) compartidos por los tres repositorios. Reemplazan a `AlbumRepositoryException`, `ArtistRepositoryException` y `CollectorRepositoryException`, que se borraron | Evitar código repetido en 3 repositorios | Implementado (PR #68) |
| Imágenes | Glide con `override` al tamaño de la vista (un solo recurso `dimen` por pantalla), formato `RGB_565` en miniaturas, caché en disco y `clear` al reciclar | Bajar memoria por imagen (una imagen de 800 px en ARGB_8888 ocupa ~2,5 MB) | Implementado (#69, #70 y #71; HU03 en #72) |
| Ciclo de vida | `repeatOnLifecycle(STARTED)` con `viewLifecycleOwner` y `_binding = null` en `onDestroyView` en todos los fragments | Evitar fugas de vistas y trabajo con la pantalla oculta (ya se usa en HU01 y HU02) | Implementado en las seis historias |
| Detección en desarrollo | `StrictMode` en la variante *debug* y LeakCanary como `debugImplementation` | Detectar trabajo en el hilo principal y fugas de memoria antes del perfilamiento | StrictMode implementado (PR #68). LeakCanary 2.14 en el PR #73 (pendiente de aprobación) |
| Build de release | Activar R8 (`isMinifyEnabled` y `isShrinkResources`) en `release` | APK más pequeño y menos clases cargadas en memoria | No aplicado en esta iteración: el APK que se entrega es *debug*, donde R8 no actúa, y activarlo exige reglas *keep* para Gson |
| Liberación de memoria | `onTrimMemory` y `onLowMemory` en `VinilosApplication`: Glide libera sus cachés y, desde `TRIM_MEMORY_BACKGROUND`, los repositorios borran la lista guardada con `clearCache()`. No crea el `AppContainer` si todavía no existe | La app reacciona cuando el sistema pide memoria, en vez de esperar a que mate el proceso | Implementado en el PR #73 (pendiente de aprobación) |
| Dirección del backend | `BASE_URL` se lee de `vinilos.baseUrl` en `local.properties` (no versionado); sin esa línea se usa `http://10.0.2.2:3000/` | Probar en celulares físicos sin editar ni subir archivos del repositorio | Implementado en el PR #74 (pendiente de aprobación) |

## 2. Las capas

| Capa | Para qué sirve | Clases (Sprint 1 + Sprint 2) |
|---|---|---|
| **View** | Dibuja la pantalla y avisa lo que hace el usuario | `MainActivity`, `RoleSelectionFragment`, `AlbumListFragment`, `AlbumAdapter`, `AlbumDetailFragment`, `ArtistListFragment`, `ArtistAdapter`, `ArtistCountAdapter`, `ArtistDetailFragment`, `CollectorListFragment`, `CollectorAdapter`, `CollectorCountAdapter`, `CollectorDetailFragment` |
| **ViewModel** | Guarda el estado de la pantalla y pide los datos | `AlbumListViewModel`, `AlbumDetailViewModel`, `SessionViewModel`, `ArtistListViewModel`, `ArtistDetailViewModel`, `CollectorListViewModel`, `CollectorDetailViewModel` (cada uno con su `UiState`) |
| **Repository** | Único lugar al que los ViewModel piden datos; caché en memoria; traduce errores | `AlbumRepository`, `ArtistRepository`, `CollectorRepository`, con `RepositoryException` y `safeCall` compartidos |
| **Service Adapter** | Llama a la API REST y convierte el JSON en modelos | `AlbumServiceAdapter`, `ArtistServiceAdapter`, `CollectorServiceAdapter`, `BackendApi` |
| **Model** | Los objetos que usa toda la app | `Album`, `Performer`, `Track`, `Comment`, `ReleaseDate`, `UserRole`, `Artist`, `ArtistDetail`, `ArtistType`, `Collector`, `CollectorAlbum` |
| **Configuración** | Arma las piezas y las comparte | `AppContainer`, `VinilosApplication` |

Cada capa solo conoce a la que tiene debajo: **View → ViewModel → Repository → Service Adapter → API**.

## 3. Diagrama de paquetes

```mermaid
flowchart TB
    subgraph raiz["co.edu.uniandes.misw4203.vinilos"]
        app["MainActivity y VinilosApplication"]
        di["di<br/>AppContainer"]
        subgraph ui["ui (View y ViewModel)"]
            ui_role["ui.role"]
            ui_albums["ui.albums<br/>ui.albums.detail"]
            ui_artists["ui.artists<br/>ui.artists.detail"]
            ui_collectors["ui.collectors<br/>ui.collectors.detail"]
        end
        subgraph data["data"]
            data_repository["data.repository"]
            data_adapter["data.adapter"]
            data_dto["data.dto"]
            data_model["data.model"]
        end
        core_network["core.network<br/>BackendApi"]
    end
    app --> ui_role
    app --> ui_albums
    app --> ui_artists
    app --> ui_collectors
    app --> di
    di --> data_repository
    di --> data_adapter
    di --> core_network
    ui_albums --> data_repository
    ui_artists --> data_repository
    ui_collectors --> data_repository
    ui_albums --> data_model
    ui_artists --> data_model
    ui_collectors --> data_model
    ui_artists -.navega a.-> ui_albums
    data_repository --> data_adapter
    data_repository --> data_model
    data_adapter --> core_network
    data_adapter --> data_dto
    data_adapter --> data_model
    core_network --> data_dto
```

| Paquete | Qué contiene | Historia |
|---|---|---|
| `ui.role` | Selección de rol y `SessionViewModel` | Base |
| `ui.albums`, `ui.albums.detail` | Catálogo y detalle de álbumes | HU01, HU02 |
| `ui.artists`, `ui.artists.detail` | Listado y detalle de artistas | HU03, HU04 |
| `ui.collectors`, `ui.collectors.detail` | Listado y detalle de coleccionistas | HU05, HU06 |
| `data.repository` | `AlbumRepository`, `ArtistRepository`, `CollectorRepository`, `RepositoryException` | Todas |
| `data.adapter` | Service Adapters y funciones `toModel()` | Todas |
| `data.dto` | `AlbumDto`, `PerformerDto`, `TrackDto`, `CommentDto`, `MusicianDto`, `BandDto`, `CollectorDto`, `CollectorAlbumDto` | Todas |
| `data.model` | Modelos de la app | Todas |
| `core.network` | `BackendApi` con las rutas de la API | Todas |
| `di` | `AppContainer` | Todas |

## 4. Diagrama de componentes

```mermaid
flowchart LR
    usuario(["Usuario"])
    subgraph app["Aplicación Android Vinilos"]
        nav["Navigation Component<br/>rol, barra superior e inferior"]
        vista["Vista<br/>Fragments, Adapters y layouts XML"]
        vm["ViewModels<br/>StateFlow con el estado"]
        repo["Repositories<br/>caché en memoria"]
        sa["Service Adapters<br/>DTO → modelo en Dispatchers.Default"]
        red["Retrofit, OkHttp y Gson"]
        img["Glide<br/>caché de memoria y disco"]
        di["AppContainer"]
    end
    api["Backend REST BackVynils<br/>/albums, /musicians, /bands, /collectors"]
    imagenes["Servidores de imágenes"]

    usuario --> nav
    nav --> vista
    vista -->|observa StateFlow| vm
    vm -->|viewModelScope + suspend| repo
    repo --> sa
    sa --> red
    red -->|HTTP JSON, hilo de OkHttp| api
    vista --> img
    img -->|HTTP| imagenes
    di -.crea.-> repo
    di -.crea.-> sa
    di -.crea.-> red
```

### Rutas de la API por historia

| Historia | Ruta | Respuesta usada |
|---|---|---|
| HU01 | `GET /albums` | Lista de álbumes |
| HU02 | `GET /albums/{id}` | Álbum con tracks, intérpretes y comentarios |
| HU03 | `GET /musicians` y `GET /bands` | Listas de músicos y bandas |
| HU04 | `GET /musicians/{id}` o `GET /bands/{id}` | Artista con sus álbumes (y miembros si es banda) |
| HU05 | `GET /collectors` | Lista de coleccionistas |
| HU06 | `GET /collectors/{id}` y `GET /collectors/{id}/albums` (se piden en paralelo) | La primera trae el coleccionista con comentarios y artistas favoritos; la segunda, su colección con el nombre y la carátula de cada álbum |

## 5. Diagramas de clases

### 5.1 HU01 y HU02 – Álbumes (implementadas)

Los diagramas completos están en el [diseño del Sprint 1](Diseno-Arquitectonico#5-diagrama-de-clases). Cambios previstos en este sprint para desempeño:

```mermaid
classDiagram
    direction LR
    class AlbumRepository {
        -serviceAdapter
        -dispatcher
        -cachedAlbums
        +getAlbums(forceRefresh) Result
        +getAlbum(id) Result
    }
    class RepositoryException {
        <<sealed>>
        NoConnection
        NotFound
        Server
        Unexpected
    }
    class SafeCall {
        <<función>>
        +safeCall(dispatcher, notFoundMessage, unexpectedMessage, call) Result
    }
    class AlbumServiceAdapter {
        +getAlbums() List
        +getAlbum(id) Album
    }
    AlbumRepository --> AlbumServiceAdapter : usa
    AlbumRepository ..> SafeCall : usa
    SafeCall ..> RepositoryException : produce
```

### 5.2 HU03 – Listado de artistas (responsable: @sguerrero3 · estado: Implementada)

```mermaid
classDiagram
    direction LR
    class ArtistListFragment {
        -viewModel
        -countAdapter
        -artistAdapter
        -setUpSwipeRefresh()
        -openArtist(artist)
        -render(state)
    }
    class ArtistCountAdapter {
        <<RecyclerView.Adapter>>
        +count
    }
    class ArtistAdapter {
        <<ListAdapter>>
        +onBindViewHolder()
        +onViewRecycled()
    }
    class ArtistListViewModel {
        +uiState
        +loadArtists(forceRefresh)
        +refresh()
        +refreshErrorShown()
        +Factory
    }
    class ArtistListUiState {
        <<sealed interface>>
        Loading
        Success
        Empty
        Error
    }
    class ArtistRepository {
        -cachedArtists
        +getArtists(forceRefresh) Result
        +clearCache()
    }
    class ArtistServiceAdapter {
        +getArtists() List
    }
    class BackendApi {
        <<interface>>
        +getMusicians() List
        +getBands() List
    }
    class MusicianDto {
        id
        name
        image
        description
        birthDate
        albums
    }
    class BandDto {
        id
        name
        image
        description
        creationDate
        albums
    }
    class Artist {
        id
        name
        image
        type
    }
    class ArtistType {
        <<enumeration>>
        MUSICIAN
        BAND
    }
    ArtistListFragment --> ArtistListViewModel : observa
    ArtistListFragment --> ArtistCountAdapter : usa
    ArtistListFragment --> ArtistAdapter : usa
    ArtistListViewModel --> ArtistListUiState : emite
    ArtistListViewModel --> ArtistRepository : usa
    ArtistRepository --> ArtistServiceAdapter : usa
    ArtistServiceAdapter --> BackendApi : usa
    ArtistServiceAdapter ..> MusicianDto : convierte
    ArtistServiceAdapter ..> BandDto : convierte
    ArtistServiceAdapter ..> Artist : produce
    Artist --> ArtistType
    ArtistAdapter ..> Artist : muestra
```

### 5.3 HU04 – Detalle de un artista (responsable: @fredy-alberto-varonguzman · estado: Implementada)

```mermaid
classDiagram
    direction LR
    class ArtistDetailFragment {
        -viewModel
        -render(state)
        -showArtist(artist)
        -showAlbums(albums)
        -openAlbumDetail(albumId)
    }
    class ArtistDetailViewModel {
        +uiState
        +loadArtistDetail()
        +Factory
    }
    class ArtistDetailUiState {
        <<sealed interface>>
        Loading
        Success
        Error
    }
    class ArtistDetailFormatter {
        <<object>>
        +formatDate(date, monthsShort)
    }
    class ArtistRepository {
        +getArtistDetail(id, type) Result
    }
    class ArtistServiceAdapter {
        +getArtistDetail(id, type) ArtistDetail
    }
    class BackendApi {
        <<interface>>
        +getMusician(id) MusicianDto
        +getBand(id) BandDto
    }
    class ArtistDetail {
        id
        name
        image
        type
        description
        date
        albums
    }
    class ArtistListFragment
    class AlbumDetailFragment
    ArtistListFragment ..> ArtistDetailFragment : navega con id y tipo
    ArtistDetailFragment ..> AlbumDetailFragment : navega con el id del álbum (HU02)
    ArtistDetailFragment --> ArtistDetailViewModel : observa
    ArtistDetailFragment --> ArtistDetailFormatter : usa
    ArtistDetailViewModel --> ArtistDetailUiState : emite
    ArtistDetailViewModel --> ArtistRepository : usa
    ArtistRepository --> ArtistServiceAdapter : usa
    ArtistServiceAdapter --> BackendApi : usa
    ArtistServiceAdapter ..> ArtistDetail : produce
```

### 5.4 HU05 – Listado de coleccionistas (responsable: @EduardVillamilUA · estado: Implementada)

La HU05 sigue el mismo camino de la HU01. El fragment le pide el estado al ViewModel, el ViewModel le pide los datos al repositorio, el repositorio llama al Service Adapter y este usa Retrofit para hacer `GET /collectors`. Estas son las clases que quedaron en el código:

```mermaid
classDiagram
    direction LR
    class CollectorListFragment {
        -viewModel
        -countAdapter
        -collectorAdapter
        -render(state)
    }
    class CollectorAdapter {
        <<ListAdapter>>
        +onBindViewHolder()
    }
    class CollectorCountAdapter {
        +count
    }
    class CollectorListViewModel {
        +uiState
        +loadCollectors()
        +Factory
    }
    class CollectorListUiState {
        <<sealed interface>>
        Loading
        Success
        Empty
        Error
    }
    class CollectorRepository {
        +getCollectors() Result
    }
    class CollectorRepositoryException {
        <<sealed>>
        NoConnection
        Server
        Unexpected
    }
    class CollectorServiceAdapter {
        +getCollectors() List
    }
    class BackendApi {
        <<interface>>
        +getCollectors() List
    }
    class CollectorDto {
        id
        name
        telephone
        email
    }
    class Collector {
        id
        name
        telephone
        email
        initials
    }
    CollectorListFragment --> CollectorListViewModel : observa
    CollectorListFragment --> CollectorAdapter : usa
    CollectorListFragment --> CollectorCountAdapter : usa
    CollectorListViewModel --> CollectorListUiState : emite
    CollectorListViewModel --> CollectorRepository : usa
    CollectorRepository --> CollectorServiceAdapter : usa
    CollectorRepository ..> CollectorRepositoryException : produce
    CollectorServiceAdapter --> BackendApi : usa
    CollectorServiceAdapter ..> CollectorDto : convierte
    CollectorServiceAdapter ..> Collector : produce
    CollectorAdapter ..> Collector : muestra
```

Qué pasa cuando se abre la sección Coleccionistas:

```mermaid
sequenceDiagram
    actor U as Usuario
    participant F as CollectorListFragment
    participant VM as CollectorListViewModel
    participant R as CollectorRepository
    participant SA as CollectorServiceAdapter
    participant API as BackendApi
    participant B as Backend REST
    U->>F: Toca Coleccionistas en la barra inferior
    F->>VM: observa uiState
    VM->>VM: uiState = Loading
    VM->>R: getCollectors()
    R->>SA: getCollectors()
    SA->>API: getCollectors()
    API->>B: GET /collectors
    B-->>API: JSON con los coleccionistas
    API-->>SA: lista de CollectorDto
    SA-->>R: lista de Collector (sin los que no traen id)
    R-->>VM: Result.success o Result.failure
    VM-->>F: uiState = Success, Empty o Error
    F-->>U: lista con contador, mensaje de vacío o error con Reintentar
```

Cosas que quedaron distintas a la propuesta con la que empezó el sprint:

- **`CollectorDto` es más corto.** Solo trae `id`, `name`, `telephone` y `email`, que es lo que se ve en la lista. El backend también manda los comentarios, los artistas favoritos y los álbumes, pero Gson ignora lo que no esté declarado. Esos campos los agrega la HU06 cuando los necesite.
- **Las iniciales se calculan en el modelo.** `Collector.initials` convierte «Manolo Bellon» en «MB» para el avatar. Lo dejamos en el modelo y no en el adapter de la lista porque así se prueba con una prueba unitaria sencilla, sin emulador.
- **El contador es un adapter aparte.** `CollectorCountAdapter` dibuja «2 coleccionistas» y se une a la lista con `ConcatAdapter`, igual que en álbumes, para que se mueva junto con las tarjetas.
- **Errores propios (ya no).** Al principio `CollectorRepositoryException` era una copia de la de álbumes. Con el refactor común (S2-T5, PR #68) se borró y ahora usa `RepositoryException` y `safeCall`, igual que los otros repositorios.
- **Caché y `forceRefresh` (ya están).** Estaban en la propuesta y entraron con el refactor común (S2-T5, PR #68). Ahora `getCollectors()` devuelve la última lista guardada y solo va a la red si es la primera vez o si se pide `forceRefresh` (por ejemplo, con Reintentar).
- **Tocar una tarjeta muestra un aviso.** Dice que el detalle estará disponible pronto. Cuando exista la HU06 se cambia por la navegación al detalle usando el id del coleccionista.
- **No depende del rol.** La pantalla es igual para el visitante y para el coleccionista.

### 5.5 HU06 – Detalle de un coleccionista (responsable: @jframirezp · estado: Implementada)

La HU06 sigue el mismo camino de la HU02 y la HU05. El fragment le pide el estado al ViewModel, el ViewModel le pide el coleccionista al repositorio, el repositorio llama al Service Adapter y este usa Retrofit para pedir **dos rutas a la vez**: `GET /collectors/{id}` y `GET /collectors/{id}/albums`. El id llega por la navegación desde el listado (HU05). Estas son las clases que quedaron en el código:

```mermaid
classDiagram
    direction LR
    class CollectorDetailFragment {
        -viewModel
        -render(state)
        -showCollector(collector)
        -showAlbums(albums)
        -showPerformers(performers)
        -showComments(comments)
        -openAlbumDetail(albumId)
    }
    class CollectorDetailFormatter {
        <<object>>
        +formatPrice(price) String
        +formatCount(count) String
        +isActive(status) Boolean
    }
    class CollectorDetailViewModel {
        +uiState
        +loadCollector()
        +ARG_COLLECTOR_ID
        +Factory
    }
    class CollectorDetailUiState {
        <<sealed interface>>
        Loading
        Success
        Error
    }
    class CollectorRepository {
        +getCollector(id) Result
    }
    class safeCall {
        <<función compartida>>
    }
    class RepositoryException {
        <<sealed>>
        NoConnection
        NotFound
        Server
        Unexpected
    }
    class CollectorServiceAdapter {
        +getCollector(id) Collector
    }
    class BackendApi {
        <<interface>>
        +getCollector(id) CollectorDto
        +getCollectorAlbums(id) List
    }
    class CollectorDto {
        id
        name
        telephone
        email
        comments
        favoritePerformers
    }
    class CollectorAlbumDto {
        id
        price
        status
        album
    }
    class Collector {
        id
        name
        telephone
        email
        albums
        favoritePerformers
        comments
        initials
    }
    class CollectorAlbum {
        id
        price
        status
        album
    }
    class Album
    class Performer
    class Comment
    class CollectorListFragment
    class AlbumDetailFragment
    CollectorListFragment ..> CollectorDetailFragment : navega con collectorId
    CollectorDetailFragment ..> AlbumDetailFragment : navega con el id del álbum (HU02)
    CollectorDetailFragment --> CollectorDetailViewModel : observa
    CollectorDetailFragment ..> CollectorDetailFormatter : usa
    CollectorDetailViewModel --> CollectorDetailUiState : emite
    CollectorDetailViewModel --> CollectorRepository : usa
    CollectorRepository --> CollectorServiceAdapter : usa
    CollectorRepository ..> safeCall : usa
    safeCall ..> RepositoryException : produce
    CollectorServiceAdapter --> BackendApi : usa
    CollectorServiceAdapter ..> CollectorDto : convierte
    CollectorServiceAdapter ..> CollectorAlbumDto : convierte
    CollectorServiceAdapter ..> Collector : produce
    Collector *-- CollectorAlbum
    Collector --> Performer
    Collector --> Comment
    CollectorAlbum --> Album
```

Qué pasa cuando se toca un coleccionista del listado:

```mermaid
sequenceDiagram
    actor U as Usuario
    participant F as CollectorDetailFragment
    participant VM as CollectorDetailViewModel
    participant R as CollectorRepository
    participant SA as CollectorServiceAdapter
    participant API as BackendApi
    participant B as Backend REST
    U->>F: Toca un coleccionista del listado
    F->>VM: observa uiState (el id llega por SavedStateHandle)
    VM->>VM: uiState = Loading
    VM->>R: getCollector(id)
    R->>SA: getCollector(id)
    par en paralelo (async)
        SA->>API: getCollector(id)
        API->>B: GET /collectors/{id}
    and
        SA->>API: getCollectorAlbums(id)
        API->>B: GET /collectors/{id}/albums
    end
    B-->>API: JSON del coleccionista y JSON de su colección
    API-->>SA: CollectorDto y lista de CollectorAlbumDto
    SA->>SA: une los dos en un Collector (sin los álbumes que no traen id)
    alt las dos rutas responden
        SA-->>R: Collector
        R-->>VM: Result.success
        VM-->>F: uiState = Success
        F-->>U: datos, colección, favoritos y comentarios
    else una falla (HTTP 404, sin red u otro error)
        SA-->>R: excepción
        R-->>VM: Result.failure (NotFound, NoConnection, Server o Unexpected)
        VM-->>F: uiState = Error con el mensaje
        F-->>U: mensaje con Reintentar
    end
    U->>F: Toca un álbum de la colección
    F->>F: navega a AlbumDetailFragment con el id del álbum (HU02)
```

Cosas que quedaron distintas a la propuesta con la que empezó el sprint:

- **Dos rutas en paralelo.** La propuesta decía `GET /collectors/{id}` y dejaba la segunda ruta «si hace falta». Hizo falta: `getCollector(id)` del Service Adapter pide `GET /collectors/{id}` y `GET /collectors/{id}/albums` con `coroutineScope { async {...}; async {...} }`, así que el tiempo de carga es el de la llamada más lenta. Si una de las dos falla, falla todo el detalle (no se muestra un coleccionista a medias).
- **`CollectorAlbumDto` es un DTO aparte.** En `GET /collectors/{id}` la colección llega solo con `id`, `price` y `status`, sin el nombre ni la carátula del álbum. `GET /collectors/{id}/albums` sí trae el álbum completo, por eso tiene su propio DTO y se convierte en `CollectorAlbum`. Gson ignora el campo `collectorAlbums` que sí llega en `CollectorDto`.
- **`CollectorDto` y `Collector` crecen.** `CollectorDto` agrega `comments` y `favoritePerformers` con `null` por defecto (el listado de la HU05 no los trae) y reutiliza `CommentDto` y `PerformerDto` de la HU02. `Collector` agrega `albums`, `favoritePerformers` y `comments`, vacías por defecto, para que la HU05 siga igual.
- **Existe `CollectorDetailFormatter`.** No estaba en la propuesta. Es un objeto sin dependencias de Android con `formatPrice` (el diseño muestra «Precio: 35», sin signo), `formatCount` (los contadores de sección, con los dígitos del idioma del dispositivo) e `isActive` (el backend manda «Active» o «Inactive»; cualquier otro valor se trata como inactivo). Así se prueba con una prueba unitaria sencilla.
- **Hay un error `NotFound`.** Un `HTTP 404` en el detalle se traduce a `RepositoryException.NotFound`, con el mensaje «No encontramos este coleccionista. Puede que haya sido eliminado.». Es el error que la HU05 dejó pendiente. `RepositoryException` es la clase común a todos los repositorios y la traducción la hace el `safeCall` compartido (`data/repository/SafeCall.kt`), que recibe el despachador y los mensajes de «no encontrado» e «inesperado» de este repositorio.
- **`loadCollector()` no recibe el id.** La propuesta tenía `loadCollector(id)`. El id llega como argumento `collectorId` del `nav_graph` y el ViewModel lo lee de `SavedStateHandle`, por eso sobrevive a la rotación sin volver a cargar. `loadCollector()` también lo usa el botón Reintentar.
- **Las secciones se dibujan inflando filas a mano, sin `RecyclerView`.** La pantalla es un solo `NestedScrollView`. La colección y los comentarios se arman con `ItemCollectorAlbumBinding` e `ItemCommentBinding` dentro de un `LinearLayout` (con `removeAllViews` antes de dibujar), los artistas favoritos son `Chip` dentro de un `ChipGroup` y las estrellas se pintan con `showStars`. Por eso no hay `ListAdapter` ni `DiffUtil` en esta pantalla.
- **Navegación solo en los álbumes.** Tocar un álbum de la colección abre su detalle (HU02) con la acción `action_collectorDetail_to_albumDetail`. Los artistas favoritos son chips sin acción, porque el backend no dice si cada uno es músico o banda y el detalle de artista (HU04) necesita ese tipo.
- **El detalle no se cachea, por diseño.** `getCollector(id)` siempre pide a la red. La caché en memoria (con `forceRefresh`) solo existe en los listados, incluido `getCollectors()` de la HU05.

## 6. Qué pasa cuando se abre el listado de artistas (HU03)

El diagrama muestra en qué hilo corre cada paso: ninguno bloquea el hilo principal.

```mermaid
sequenceDiagram
    actor U as Usuario
    participant F as ArtistListFragment (main)
    participant VM as ArtistListViewModel (viewModelScope, main)
    participant R as ArtistRepository (Dispatchers.IO)
    participant SA as ArtistServiceAdapter
    participant B as Backend REST
    U->>F: Toca «Artistas» en la barra inferior
    F->>VM: observa uiState (repeatOnLifecycle STARTED)
    VM->>VM: uiState = Loading
    VM->>R: getArtists(forceRefresh = false)
    alt hay caché en memoria
        R-->>VM: Result.success(cachedArtists)
    else sin caché
        R->>SA: getArtists()
        par en paralelo (async)
            SA->>B: GET /musicians
        and
            SA->>B: GET /bands
        end
        B-->>SA: JSON de músicos y de bandas
        SA->>SA: DTO → Artist y orden por nombre (Dispatchers.Default)
        SA-->>R: List<Artist>
        R->>R: guarda en caché
        R-->>VM: Result.success
    end
    VM-->>F: Success, Empty o Error
    F-->>U: Lista (submitList con DiffUtil), mensaje de vacío o error con Reintentar
```

## 7. Qué clases hacen cada historia

| Historia | Pantalla | Clases principales | Ruta de la API | Responsable | Estado |
|---|---|---|---|---|---|
| HU01 – Catálogo de álbumes | Catálogo | `AlbumListFragment`, `AlbumAdapter`, `AlbumListViewModel`, `AlbumRepository`, `AlbumServiceAdapter` | `GET /albums` | Sprint 1 | Implementada |
| HU02 – Detalle de álbum | Detalle | `AlbumDetailFragment`, `AlbumDetailViewModel` y `getAlbum(id)` | `GET /albums/{id}` | Sprint 1 | Implementada |
| HU03 – Listado de artistas | Artistas | `ArtistListFragment`, `ArtistAdapter`, `ArtistCountAdapter`, `ArtistListViewModel`, `ArtistRepository`, `ArtistServiceAdapter` | `GET /musicians`, `GET /bands` | @sguerrero3 | Implementada |
| HU04 – Detalle de artista | Detalle de artista | `ArtistDetailFragment`, `ArtistDetailViewModel`, `ArtistDetailFormatter` y `getArtistDetail(id, type)` | `GET /musicians/{id}`, `GET /bands/{id}` | @fredy-alberto-varonguzman | Implementada |
| HU05 – Listado de coleccionistas | Coleccionistas | `CollectorListFragment`, `CollectorAdapter`, `CollectorCountAdapter`, `CollectorListViewModel`, `CollectorRepository`, `CollectorServiceAdapter` | `GET /collectors` | @EduardVillamilUA | Implementada |
| HU06 – Detalle de coleccionista | Detalle de coleccionista | `CollectorDetailFragment`, `CollectorDetailViewModel`, `CollectorDetailFormatter` y `getCollector(id)` | `GET /collectors/{id}`, `GET /collectors/{id}/albums` | @jframirezp | Implementada |

## 8. Estados de las pantallas

Todas las pantallas nuevas usan los mismos estados que las de álbumes.

| Pantalla | Loading | Success | Empty | Error |
|---|---|---|---|---|
| Listado de artistas (HU03) | Tarjetas grises | Lista | «Aún no hay artistas» | «No pudimos cargar los artistas» + Reintentar |
| Detalle de artista (HU04) | Indicador | Datos y álbumes | No aplica (sin álbumes: mensaje en la sección) | «No pudimos cargar el artista» + Reintentar |
| Listado de coleccionistas (HU05) | Indicador circular (como en HU01) | Lista con contador | «Aún no hay coleccionistas» | «No pudimos cargar los coleccionistas» + Reintentar |
| Detalle de coleccionista (HU06) | Indicador circular | Datos, álbumes, favoritos y comentarios (cada sección con su contador y su mensaje si está vacía: «Sin álbumes en su colección», «Sin artistas favoritos», «Todavía no hay comentarios.») | No aplica | «No pudimos cargar el coleccionista» + el mensaje del error (por ejemplo «No encontramos este coleccionista. Puede que haya sido eliminado.») + Reintentar |

✏️ Confirmar los textos con el prototipo de Figma.

## 9. Diseño para el desempeño

Esta sección explica cómo la arquitectura evita ANR y reduce el consumo de memoria. Lo implementado se detalla con evidencia en [Micro-optimizaciones](Micro-optimizaciones) y se mide en [Perfilamiento](Perfilamiento).

### 9.1 Hilos y corrutinas (evitar ANR)

| Práctica | Dónde | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 |
|---|---|---|---|---|---|---|---|
| Las llamadas de red son `suspend` (Retrofit las hace fuera del hilo principal) | `BackendApi` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Las corrutinas se lanzan en `viewModelScope` y se cancelan al cerrar la pantalla | ViewModels | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| La conversión DTO → modelo y el ordenamiento se hacen con `withContext(dispatcher)` (por defecto `Dispatchers.Default`) | Service Adapters | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `safeCall` corre en el despachador inyectado (por defecto `Dispatchers.IO`) | Repositories | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llamadas independientes en paralelo con `async` | `ArtistServiceAdapter` y `CollectorServiceAdapter` | – | – | ✅ | – | – | ✅ |
| `CancellationException` se vuelve a lanzar (no se trata como error) | `safeCall` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| La UI se recolecta con `repeatOnLifecycle(STARTED)` | Fragments | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `StrictMode` en *debug* no reporta violaciones en el hilo principal | `VinilosApplication` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

### 9.2 Memoria

| Práctica | Dónde | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 |
|---|---|---|---|---|---|---|---|
| `ListAdapter` con `DiffUtil` (no `notifyDataSetChanged`) | Adapters de los listados | ✅ | No aplica (tracks y comentarios son filas de un `LinearLayout`) | ✅ | No aplica (álbumes en filas) | ✅ | No aplica |
| `RecyclerView.setHasFixedSize(true)` cuando el tamaño no cambia | Fragments de los listados | ✅ (#70) | No aplica | ✅ (#72) | No aplica | ✅ (#70) | No aplica |
| `_binding = null` en `onDestroyView` | Fragments | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Glide: `clear` al reciclar la vista | Adapters | ✅ | – | ✅ | – | – | – |
| Glide: tamaño ajustado (`override`) y `RGB_565` en miniaturas | Adapters y fragments | ✅ (#70) | ✅ `override` sin `RGB_565`, por ser imagen grande (#70) | ✅ (#72) | ✅ (#71) | – | ✅ (#69) |
| `onTrimMemory` llama a `Glide.get(this).trimMemory(level)` y `onLowMemory` a `clearMemory()` (global, no por historia) | `VinilosApplication` | ✅ (#73) | ✅ (#73) | ✅ (#73) | ✅ (#73) | ✅ (#73) | ✅ (#73) |
| Caché en memoria acotada a la última lista (no se acumula); se borra con `clearCache()` al pedir memoria el sistema (#73) | Repositories | ✅ | – | ✅ | – | ✅ | – |
| Sin referencias a `Context` de actividad en ViewModels o repositorios | Todas | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| LeakCanary 2.14 incluido en *debug* (#73); recorrido sin fugas | *debug* | Pendiente (PERF-09) | Pendiente (PERF-09) | Pendiente (PERF-09) | Pendiente (PERF-09) | Pendiente (PERF-09) | Pendiente (PERF-09) |
| Recursos sin usar eliminados (Lint `UnusedResources` en 0) | Proyecto | ✅ | | | | | |
| R8 en *release* | Proyecto | No aplicado en esta iteración (ver MO-09 en [Micro-optimizaciones](Micro-optimizaciones)) | | | | | |

✅ = ya está en el código de `develop` (HU01 y HU02 desde `v1.0.0`; HU03 a HU06 desde `v1.1.0`, con las optimizaciones de #68 a #71). Los cambios marcados #72 a #76 están en sus ramas y se integran a `develop` al aprobarse los PR. Cada cambio con su PR está en [Micro-optimizaciones](Micro-optimizaciones).

**Limitación conocida: caché de los listados.** Los listados de álbumes (HU01) y de coleccionistas (HU05) se sirven de memoria hasta que se reinicia la app, porque solo el listado de artistas tiene deslizar para recargar; en los otros dos solo el botón Reintentar de la pantalla de error vuelve a la red. Esto es aceptable mientras la app solo lee datos. Cuando en el Sprint 3 se puedan crear álbumes, habrá que invalidar la caché de `AlbumRepository` (por ejemplo, con `forceRefresh = true` al volver al catálogo).

## 10. Configuración

- `BASE_URL`: se lee de `vinilos.baseUrl` en `local.properties` (archivo en la raíz del proyecto que git ignora; PR #74). Sin esa línea se usa `http://10.0.2.2:3000/` (emulador). Para un celular físico: `vinilos.baseUrl=http://<IP-del-computador>:3000/`. Si no termina en `/`, el build la agrega. El procedimiento está en el README.
- `minSdk = 21`, `targetSdk = 37`.

## 11. Qué viene después

| Sprint | Cambios en la arquitectura |
|---|---|
| Sprint 3 | `POST` para crear un álbum y agregar tracks, formularios con validación en el ViewModel y acciones habilitadas por el rol de coleccionista. Al crear, se invalida la caché del repositorio de álbumes |
