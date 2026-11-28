# Diseño arquitectónico · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 28 de noviembre de 2026

Esta página continúa el [diseño del Sprint 2](Diseno-Arquitectonico-Sprint-2) y lo amplía a las historias de creación y registro del coleccionista (HU07 a HU11), para cubrir las once historias de la app.

> **Estado del diseño.** Las 11 historias (HU01 a HU11) están implementadas en `develop` (commit `e2fee65`) y los diagramas de esta página salen de ese código, no de la wiki anterior. Al cierre (28 de noviembre) se revisó otra vez contra `develop` en `e9d98d2`, que tiene el mismo código del release `v3.0.0`: las capas no cambiaron y lo nuevo es `navigateOnce` en `ui.common` (#182). La revisión está en la [sección 11](#11-coherencia-entre-el-diseño-y-el-código). La regresión, el perfilamiento y las pruebas de reconocimiento están en [Estrategia de pruebas · Sprint 3](Estrategia-de-Pruebas-Sprint-3).

## 1. Decisiones principales

Se mantienen todas las decisiones del [Sprint 1](Diseno-Arquitectonico) y del [Sprint 2](Diseno-Arquitectonico-Sprint-2#1-decisiones-principales). Se agregan:

| Tema | Qué elegimos | Por qué | Estado |
|---|---|---|---|
| Identificación del coleccionista | Sin inicio de sesión: en HU09, HU10 y HU11 el coleccionista se elige en un campo del formulario (lista de `GET /collectors`) | El enunciado pide no incluir login y el backend no maneja autenticación | Base común en el PR #119 |
| Campo de coleccionista reutilizable | `include_collector_field.xml` y `CollectorFieldBinder` (lista sin filtro, error de carga con reintentar) | HU09, HU10 y HU11 piden el mismo campo; así se escribe una sola vez y se ve igual | Base común en el PR #119 |
| Datos de prueba E2E | `BackendFixtures`: cada prueba crea por la API su propio álbum y coleccionista con nombre único | No cambiar los datos por defecto que usan las pruebas de HU02, HU05 y HU06 | Base común en el PR #119 |
| Acciones del coleccionista | `UserRole` (enum) con un permiso por acción: `canAddAlbums`, `canAddTracks`, `canAddComments`, `canAddFavorites` y `canAddToCollection`. `SessionViewModel` (compartido con `activityViewModels`) guarda el rol y lo conserva en `SavedStateHandle`. Cada fragment pregunta `role?.canAdd…` y muestra u oculta su botón | Las pantallas preguntan por el permiso y no por el rol; un rol nuevo solo se agrega en `UserRole`. El visitante no ve ningún botón de crear o registrar | `UserRole` y `SessionViewModel` desde la HU01-T2; `canAddFavorites` y `canAddToCollection` en el PR #119 |
| Envío de datos | Un DTO de creación por ruta (`AlbumCreateDto`, `TrackCreateDto`, `CommentCreateDto`, `CollectorAlbumCreateDto`) y un `suspend fun` por ruta en `BackendApi` (`createAlbum`, `addTrack`, `addComment`, `addAlbumToCollector`, `addFavoriteMusician` y `addFavoriteBand`). La pantalla arma un modelo `New…` y el adaptador lo convierte en el DTO | El JSON del backend queda en `data.dto`; el repositorio y los ViewModel no conocen los nombres de los campos del backend. Al ser `suspend`, la llamada nunca corre en el hilo principal | PR #80 (HU07), #116 (HU08), #117 y #121 (HU09), #120 (HU11) y #123 (HU10) |
| Validación de formularios | Un validador `object` por formulario, sin clases de Android (`AlbumFormValidator`, `TrackFormValidator`, `CommentFormValidator`, `CollectionFormValidator`, `FavoriteFormValidator`), que devuelve un mapa de campo a error. El ViewModel guarda lo escrito en `SavedStateHandle`. El resultado de guardar sale por un `Channel` expuesto como `Flow` (`events`) que el fragment atiende una sola vez | El validador se prueba con JVM puro; `SavedStateHandle` conserva el formulario si Android cierra el proceso o se rota la pantalla; el `Channel` evita que el aviso de éxito o de error se repita al rotar | PR #80, #116, #121, #120 y #124 |
| Caché después de crear o registrar | Solo `AlbumRepository.createAlbum` llama a `clearCache()`, cuando el POST sale bien, para que el catálogo vuelva a pedirse a la red. `addTrack` y `addComment` no invalidan nada porque el detalle del álbum no se cachea. `CollectorRepository.addAlbumToCollector` y `addFavoriteArtist` tampoco: el detalle del coleccionista no se cachea y no tocan la caché del listado | Que lo recién creado se vea al volver a la pantalla anterior sin mostrar datos viejos | PR #80 (HU07); sin cambios de caché en #116, #121, #120 y #124 |
| Resultado a la pantalla de origen | El formulario deja el resultado en `previousBackStackEntry.savedStateHandle`, hace `popBackStack()` y la pantalla de origen lo lee, lo borra y muestra un `Snackbar` (`showMessage()` en el detalle del álbum) | La pantalla de origen es la dueña de su aviso y no hay que pasar callbacks entre fragments | PR #80, #116, #121, #120 y #124; el aviso se cierra al salir (#141) y se lee completo con TalkBack (#144 y #149) |
| Accesibilidad de los formularios | Título de la barra superior marcado como encabezado, etiquetas con `labelFor` y errores por campo; el aviso de errores como *live region*; el indicador de envío anunciado; al guardar solo se desactivan los botones y los campos siguen habilitados | Que el formulario se pueda usar con lector de pantalla y con fuente grande, y que los errores se anuncien | PR #118, #135, #142, #144, #148 y #149 |

## 2. Las capas

| Capa | Para qué sirve | Clases (Sprint 1 a Sprint 3) |
|---|---|---|
| **View** | Dibuja la pantalla y avisa lo que hace el usuario | `MainActivity`; `RoleSelectionFragment`; `AlbumListFragment` con `AlbumAdapter` y `AlbumCountAdapter`; `AlbumDetailFragment`; `CreateAlbumFragment`; `AddTrackFragment`; `AddCommentFragment`; `AddToCollectionFragment`; `ArtistListFragment` con `ArtistAdapter` y `ArtistCountAdapter`; `ArtistDetailFragment`; `AddFavoriteArtistFragment`; `CollectorListFragment` con `CollectorAdapter` y `CollectorCountAdapter`; `CollectorDetailFragment`; `CollectorFieldBinder` (campo de coleccionista común) |
| **ViewModel** | Guarda el estado de la pantalla, valida y pide los datos | `SessionViewModel` y `UserRole`; `AlbumListViewModel`, `AlbumDetailViewModel`, `CreateAlbumViewModel`, `AddTrackViewModel`, `AddCommentViewModel`, `AddToCollectionViewModel`; `ArtistListViewModel`, `ArtistDetailViewModel`, `AddFavoriteArtistViewModel`; `CollectorListViewModel`, `CollectorDetailViewModel`. Cada uno con su `…UiState`; los validadores `AlbumFormValidator`, `TrackFormValidator`, `CommentFormValidator`, `CollectionFormValidator` y `FavoriteFormValidator`; y los `…Formatter` de texto (`AlbumDetailFormatter`, `CreateAlbumFormatter`, `ArtistDetailFormatter`, `CollectorDetailFormatter`) |
| **Repository** | Único lugar al que los ViewModel piden datos; caché en memoria; traduce errores | `AlbumRepository`, `ArtistRepository`, `CollectorRepository`, `RepositoryException` y `safeCall` |
| **Service Adapter** | Llama a la API REST y convierte el JSON en modelos | `AlbumServiceAdapter`, `ArtistServiceAdapter`, `CollectorServiceAdapter`; Retrofit con `BackendApi` (`core.network`) |
| **Model** | Los objetos que usa toda la app | Modelos: `Album`, `Track`, `Comment`, `Performer`, `Artist`, `ArtistDetail`, `Collector`, `CollectorAlbum`, `ReleaseDate`; de creación: `NewAlbum` (con `AlbumGenre` y `RecordLabel`), `NewTrack`, `NewComment`; de resultado: `CollectionResult`, `FavoriteResult`, `CollectorAlbumStatus`. DTO del backend: `AlbumDto`, `TrackDto`, `CommentDto`, `PerformerDto`, `MusicianDto`, `BandDto`, `CollectorDto`, `CollectorAlbumDto`, `AlbumCreateDto`, `TrackCreateDto`, `CommentCreateDto`, `CollectorAlbumCreateDto` |
| **Configuración** | Arma las piezas y las comparte | `VinilosApplication` (StrictMode en *debug*, `onTrimMemory`) y `AppContainer` (OkHttp, Retrofit, adaptadores y repositorios) |

Cada capa solo conoce a la que tiene debajo: **View → ViewModel → Repository → Service Adapter → API**.

## 3. Diagrama de paquetes

```mermaid
flowchart TB
    subgraph raiz["co.edu.uniandes.misw4203.vinilos"]
        app["MainActivity y VinilosApplication"]
        di["di<br/>AppContainer"]
        subgraph ui["ui (View y ViewModel)"]
            ui_role["ui.role"]
            ui_common["ui.common"]
            ui_albums["ui.albums<br/>ui.albums.detail"]
            ui_forms_albums["ui.albums.create<br/>ui.albums.tracks<br/>ui.albums.comments<br/>ui.albums.collection"]
            ui_artists["ui.artists<br/>ui.artists.detail"]
            ui_fav["ui.artists.favorite"]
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
    ui_forms_albums --> data_repository
    ui_artists --> data_repository
    ui_fav --> data_repository
    ui_collectors --> data_repository
    ui_albums --> data_model
    ui_forms_albums --> data_model
    ui_artists --> data_model
    ui_fav --> data_model
    ui_collectors --> data_model
    ui_forms_albums --> ui_common
    ui_fav --> ui_common
    ui_albums --> ui_common
    ui_artists --> ui_common
    ui_collectors --> ui_common
    ui_albums --> ui_role
    ui_forms_albums --> ui_role
    ui_artists --> ui_role
    ui_albums -.navega a.-> ui_forms_albums
    ui_artists -.navega a.-> ui_albums
    ui_artists -.navega a.-> ui_fav
    ui_collectors -.navega a.-> ui_albums
    data_repository --> data_adapter
    data_repository --> data_model
    data_adapter --> core_network
    data_adapter --> data_dto
    data_adapter --> data_model
    core_network --> data_dto
```

| Paquete | Qué contiene | Historia |
|---|---|---|
| `ui.role` | `RoleSelectionFragment`, `SessionViewModel`, `UserRole` | Base (HU01-T2) |
| `ui.common` | `CollectorFieldBinder`: el campo de coleccionista que comparten los formularios. `navigateOnce` (`NavControllerExtensions.kt`, #182): navega solo si el destino actual todavía tiene la acción, así dos toques seguidos no cierran la app | `CollectorFieldBinder`: HU09, HU10, HU11. `navigateOnce`: listados y detalles de HU01 a HU06 y los botones de agregar de los detalles |
| `ui.albums`, `ui.albums.detail` | Catálogo, detalle y sus ViewModel | HU01, HU02 |
| `ui.albums.create` | Formulario de crear álbum | HU07 |
| `ui.albums.tracks` | Formulario de agregar track | HU08 |
| `ui.albums.comments` | Formulario de comentar | HU09 |
| `ui.albums.collection` | Formulario de agregar a la colección | HU11 |
| `ui.artists`, `ui.artists.detail` | Listado y detalle de artistas | HU03, HU04 |
| `ui.artists.favorite` | Formulario de agregar a favoritos | HU10 |
| `ui.collectors`, `ui.collectors.detail` | Listado y detalle de coleccionistas | HU05, HU06 |
| `data.repository` | `AlbumRepository`, `ArtistRepository`, `CollectorRepository`, `RepositoryException`, `safeCall` | Todas |
| `data.adapter` | `AlbumServiceAdapter`, `ArtistServiceAdapter`, `CollectorServiceAdapter` y las funciones `toModel()` y `toDto()` | Todas |
| `data.dto` | DTO de lectura (`AlbumDto`, `TrackDto`, `CommentDto`, `PerformerDto`, `MusicianDto`, `BandDto`, `CollectorDto`, `CollectorAlbumDto`) y de creación (`AlbumCreateDto`, `TrackCreateDto`, `CommentCreateDto`, `CollectorAlbumCreateDto`) | Todas |
| `data.model` | Modelos de la app, modelos `New…` de los formularios y resultados (`CollectionResult`, `FavoriteResult`) | Todas |
| `core.network` | `BackendApi` con las rutas de la API | Todas |
| `di` | `AppContainer` | Todas |

## 4. Diagrama de componentes

```mermaid
flowchart LR
    usuario(["Usuario<br/>visitante o coleccionista"])
    subgraph app["Aplicación Android Vinilos"]
        act["MainActivity<br/>barra superior e inferior"]
        nav["Navigation Component<br/>nav_graph.xml"]
        vista["Fragments, Adapters y layouts XML<br/>consulta y formularios"]
        sesion["SessionViewModel y UserRole<br/>qué botones se ven"]
        vm["ViewModels<br/>StateFlow con el estado y Channel con los eventos"]
        val["Validadores<br/>object sin Android"]
        repo["Repositories<br/>caché en memoria y safeCall"]
        sa["Service Adapters<br/>DTO ↔ modelo en Dispatchers.Default"]
        red["Retrofit, OkHttp y Gson<br/>BackendApi"]
        img["Glide<br/>caché de memoria y disco"]
        di["AppContainer"]
    end
    api["Backend REST BackVynils<br/>/albums, /musicians, /bands, /collectors"]
    imagenes["Servidores de imágenes"]

    usuario --> act
    act --> nav
    nav --> vista
    vista -->|lee el rol| sesion
    vista -->|observa StateFlow y Flow| vm
    vm -.valida.-> val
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

| Historia | Ruta | Cuerpo que se envía | Respuesta usada |
|---|---|---|---|
| HU01 | `GET /albums` | – | Lista de `AlbumDto` (`id`, `name`, `cover`, `releaseDate`, `genre`, `recordLabel`, `description`, `tracks` y `performers`); se descartan los álbumes sin `id` |
| HU02 | `GET /albums/{id}` | – | `AlbumDto` completo: los mismos campos más `comments` (`id`, `description` y `rating`) |
| HU03 | `GET /musicians` y `GET /bands` | – | `MusicianDto` (`id`, `name`, `image`, `description`, `birthDate`, `albums`) y `BandDto` (igual, con `creationDate` en vez de `birthDate`); el listado usa `id`, `name` e `image` |
| HU04 | `GET /musicians/{id}` o `GET /bands/{id}` | – | `MusicianDto` o `BandDto` con su `description`, la fecha (`birthDate` o `creationDate`) y los `albums` |
| HU05 | `GET /collectors` | – | Lista de `CollectorDto`; se usan `id`, `name`, `telephone` y `email` |
| HU06 | `GET /collectors/{id}` y `GET /collectors/{id}/albums` | – | `CollectorDto` con `comments` (`CommentDto`) y `favoritePerformers` (`PerformerDto`: `id`, `name` e `image`); y la lista de `CollectorAlbumDto` (`id`, `price`, `status` y `album`) |
| HU07 | `POST /albums` | `{"name": "Buscando América", "cover": "https://…/portada.jpg", "releaseDate": "1984-08-01T00:00:00.000Z", "description": "…", "genre": "Salsa", "recordLabel": "Fania Records"}` (`AlbumCreateDto`). `genre` es `Classical`, `Salsa`, `Rock` o `Folk`; `recordLabel` es `Sony Music`, `EMI`, `Discos Fuentes`, `Elektra` o `Fania Records` | El álbum creado (`AlbumDto`, ya con `id`); la app usa el `id` para dar por bueno el guardado y el `name` para el aviso «Álbum «…» creado». Sin `id` se toma como respuesta inválida |
| HU08 | `POST /albums/{id}/tracks` | `{"name": "Decisiones", "duration": "05:05"}` (`TrackCreateDto`; la duración va como `MM:SS`) | La canción creada (`TrackDto`: `id`, `name` y `duration`); la app usa el `id` para resaltarla en el detalle y el `name` para el aviso. El backend responde 404 si no existe el álbum |
| HU09 | `GET /collectors` y `POST /albums/{id}/comments` | `{"description": "...", "rating": 4, "collector": {"id": 100}}` (la app exige `rating` de 1 a 5; el backend acepta de 0 a 5) | Comentario creado (`id`, `description`, `rating`, `collector`...); la app solo usa `id`, `description` y `rating`. El backend responde 404 si no existe el álbum o el coleccionista |
| HU10 | `GET /collectors`, `GET /collectors/{id}/performers` (revisa si el artista ya es favorito) y `POST /collectors/{id}/musicians/{id}` o `POST /collectors/{id}/bands/{id}` | Ninguno: el id del coleccionista y el del artista van en la ruta | El artista guardado (200); la app solo comprueba que sea 2xx y el favorito se ve después en el detalle del coleccionista (HU06). Las dos rutas llaman al mismo método del backend, que responde 404 si no existe el coleccionista o el artista y no valida el duplicado |
| HU11 | `GET /collectors`, `GET /collectors/{id}/albums` (revisa si el álbum ya está) y `POST /collectors/{id}/albums/{id}` | `{"price": 35000, "status": "Active"}` (`status` es `Active` o `Inactive`) | Relación guardada (`id`, `price`, `status`, `album`, `collector`); la app solo comprueba que sea 2xx. El backend responde 404 si no existe el coleccionista o el álbum |

## 5. Diagramas de clases

### 5.1 HU01 a HU06 – Consultas (implementadas)

Los diagramas están en el [diseño del Sprint 1](Diseno-Arquitectonico#5-diagrama-de-clases) y en el [diseño del Sprint 2](Diseno-Arquitectonico-Sprint-2#5-diagramas-de-clases). Cambios en este sprint:

- **Detalle del álbum (HU02).** `AlbumDetailFragment` ahora tiene tres botones que solo ve el coleccionista: «Agregar track» (`canAddTracks`, HU08), «Comentar» (`canAddComments`, HU09) y «Agregar a colección» (`canAddToCollection`, HU11). Recibe el resultado de cada formulario (`observeAddedTrack()`, `observeAddedComment()` y `observeAddedToCollection()`) y lo muestra con `showMessage()`. `AlbumDetailViewModel.onTrackAdded()` guarda el id del track nuevo para resaltarlo en la lista. PR #116, #117, #120 y #121.
- **`showMessage()` del detalle del álbum.** Guarda el `Snackbar` y lo cierra en `onDestroyView()`, para que no se quede sobre la barra inferior del catálogo (issue #140, PR #141). Con TalkBack encendido, el aviso dura según el largo del texto y lleva el foco al aviso (A11Y-29, PR #144 y #149).
- **Catálogo (HU01).** `AlbumListFragment` muestra el botón «Agregar álbum» según `canAddAlbums` y recibe el nombre del álbum creado para mostrar el aviso sobre ese botón (PR #80). Al crear un álbum, `AlbumRepository.createAlbum` borra la caché del catálogo.
- **Detalle del artista (HU04).** `ArtistDetailFragment` tiene el botón «Agregar a favoritos» según `canAddFavorites`, abre el formulario con el id, el tipo, el nombre y la cantidad de álbumes, y muestra la confirmación con un `Snackbar` (PR #124).
- **Listado de coleccionistas (HU05).** El estado vacío y el de error se anuncian con TalkBack y las tarjetas no cortan el nombre ni el correo con fuente grande (PR #135; hallazgos A11Y-19 y A11Y-20 de la revisión de accesibilidad de la historia).
- **Detalle del coleccionista (HU06).** Los favoritos se dibujan con `item_favorite_performer.xml` y los encabezados se marcan para TalkBack con `markHeadings()` (PR #147, accesibilidad).
- **Barra superior (`MainActivity`).** `onFormScreen` incluye los destinos de los formularios, que muestran la «X» en vez de la flecha; en las secciones principales el título se anuncia como «Sección …» con TalkBack (PR #118 y #124).

### 5.2 HU07 – Crear un álbum (responsable: `@sguerrero3` · estado: Implementada (PR #80))

El botón «Agregar álbum» está en el catálogo (HU01) y solo se ve con el rol de coleccionista (`UserRole.canAddAlbums`). `CreateAlbumFragment` pide nombre, portada (un enlace), fecha de lanzamiento (calendario de Material), género, sello y descripción. Al guardar, `CreateAlbumViewModel` valida con `AlbumFormValidator` (campos obligatorios, portada con formato de enlace y fecha que no sea futura) y, si no hay errores, le pide al repositorio crear el álbum. El adaptador convierte `NewAlbum` en `AlbumCreateDto` (la fecha va en ISO 8601 a medianoche UTC y el género y el sello con el texto exacto que acepta el backend) y llama a `POST /albums`. Si sale bien, `AlbumRepository.createAlbum` borra la caché del catálogo, el formulario deja el nombre en el `savedStateHandle` de la pantalla anterior, vuelve al catálogo y este muestra el aviso «Álbum «…» creado» y trae la lista de nuevo con el álbum. El formulario no usa el campo de coleccionista: el backend no relaciona el álbum con quien lo crea.

```mermaid
classDiagram
    direction LR
    class AlbumListFragment {
        +addAlbumButton
        +observeCreatedAlbum()
    }
    class UserRole {
        <<enum>>
        +canAddAlbums
    }
    class CreateAlbumFragment {
        +render(CreateAlbumUiState)
        +handleEvent(CreateAlbumEvent)
    }
    class CreateAlbumViewModel {
        +StateFlow~CreateAlbumUiState~ uiState
        +Flow~CreateAlbumEvent~ events
        +onNameChanged(value)
        +onCoverChanged(value)
        +onReleaseDateSelected(date)
        +onGenreSelected(genre)
        +onRecordLabelSelected(label)
        +onDescriptionChanged(value)
        +save()
    }
    class CreateAlbumUiState {
        +ReleaseDate releaseDate
        +AlbumGenre genre
        +RecordLabel recordLabel
        +Map errors
        +Boolean isSaving
    }
    class CreateAlbumEvent {
        <<sealed>>
        Created(albumName)
        Failed(message)
    }
    class AlbumFormValidator {
        <<object>>
        +validate(name, cover, releaseDate, genre, recordLabel, description, today) Map
        +isValidUrl(value) Boolean
    }
    class CreateAlbumFormatter {
        <<object>>
        +formatDate(date) String
        +fromUtcMillis(millis) ReleaseDate
        +toUtcMillis(date) Long
    }
    class AlbumRepository {
        +getAlbums() Result
        +createAlbum(NewAlbum) Result~Album~
        +clearCache()
    }
    class AlbumServiceAdapter {
        +createAlbum(NewAlbum) Album
    }
    class BackendApi {
        <<interface>>
        +createAlbum(AlbumCreateDto) AlbumDto
    }
    class AlbumCreateDto {
        +String name
        +String cover
        +String releaseDate
        +String description
        +String genre
        +String recordLabel
    }
    class NewAlbum {
        +String name
        +String cover
        +ReleaseDate releaseDate
        +AlbumGenre genre
        +RecordLabel recordLabel
        +String description
    }
    class AlbumGenre {
        <<enum>>
        CLASSICAL
        SALSA
        ROCK
        FOLK
    }
    class RecordLabel {
        <<enum>>
        SONY
        EMI
        DISCOS_FUENTES
        ELEKTRA
        FANIA
    }
    AlbumListFragment ..> UserRole : canAddAlbums
    AlbumListFragment ..> CreateAlbumFragment : navega
    CreateAlbumFragment --> CreateAlbumViewModel
    CreateAlbumFragment ..> CreateAlbumFormatter
    CreateAlbumViewModel --> CreateAlbumUiState
    CreateAlbumViewModel --> CreateAlbumEvent
    CreateAlbumViewModel ..> AlbumFormValidator
    CreateAlbumViewModel --> AlbumRepository
    AlbumRepository --> AlbumServiceAdapter
    AlbumRepository ..> NewAlbum
    AlbumServiceAdapter --> BackendApi
    AlbumServiceAdapter ..> AlbumCreateDto
    NewAlbum ..> AlbumGenre
    NewAlbum ..> RecordLabel
```

Casos que maneja el diseño: sin datos o con la portada que no es un enlace se muestran los errores por campo y no se envía nada; una fecha futura se rechaza; un segundo toque en «Guardar» se ignora mientras se envía (`isSaving`); lo escrito sobrevive a la rotación con `SavedStateHandle`; sin conexión o error del servidor se muestra un aviso y se conservan los datos.

### 5.3 HU08 – Asociar tracks a un álbum (responsable: `@sguerrero3` · estado: Implementada (PR #116))

El botón «Agregar track» está en el detalle del álbum (HU02) y solo se ve con el rol de coleccionista (`UserRole.canAddTracks`). `AddTrackFragment` muestra la tarjeta del álbum, que `AddTrackViewModel` carga con `AlbumRepository.getAlbum`, y pide el nombre y la duración. `TrackFormValidator` exige el nombre y una duración con formato `MM:SS` (acepta `5:03` y la guarda como `05:03`; `00:00` no vale). Al guardar, el repositorio llama al adaptador, que convierte `NewTrack` en `TrackCreateDto` y llama a `POST /albums/{id}/tracks`. El formulario deja el id y el nombre del track en el `savedStateHandle` del detalle y vuelve atrás; el detalle muestra el aviso «Track «…» agregado», vuelve a pedir el álbum y resalta el track nuevo. El detalle del álbum no se cachea, así que `addTrack` no invalida nada.

```mermaid
classDiagram
    direction LR
    class AlbumDetailFragment {
        +addTrackButton
        +observeAddedTrack()
        +showMessage(message)
    }
    class AlbumDetailViewModel {
        +onTrackAdded(trackId)
    }
    class UserRole {
        <<enum>>
        +canAddTracks
    }
    class AddTrackFragment {
        +render(AddTrackUiState)
        +handleEvent(AddTrackEvent)
    }
    class AddTrackViewModel {
        +StateFlow~AddTrackUiState~ uiState
        +Flow~AddTrackEvent~ events
        +onNameChanged(value)
        +onDurationChanged(value)
        +save()
    }
    class AddTrackUiState {
        +Album album
        +Map errors
        +Boolean isSaving
        +showErrorBanner
    }
    class AddTrackEvent {
        <<sealed>>
        Added(trackId, trackName)
        Failed(message)
    }
    class TrackFormValidator {
        <<object>>
        +validate(name, duration) Map
        +normalizeDuration(duration) String
    }
    class AlbumRepository {
        +getAlbum(albumId) Result~Album~
        +addTrack(albumId, NewTrack) Result~Track~
    }
    class AlbumServiceAdapter {
        +addTrack(albumId, NewTrack) Track
    }
    class BackendApi {
        <<interface>>
        +addTrack(albumId, TrackCreateDto) TrackDto
    }
    class TrackCreateDto {
        +String name
        +String duration
    }
    class NewTrack {
        +String name
        +String duration
    }
    AlbumDetailFragment ..> UserRole : canAddTracks
    AlbumDetailFragment ..> AddTrackFragment : navega (albumId)
    AlbumDetailFragment --> AlbumDetailViewModel : onTrackAdded
    AddTrackFragment --> AddTrackViewModel
    AddTrackViewModel --> AddTrackUiState
    AddTrackViewModel --> AddTrackEvent
    AddTrackViewModel ..> TrackFormValidator
    AddTrackViewModel --> AlbumRepository
    AlbumRepository --> AlbumServiceAdapter
    AlbumRepository ..> NewTrack
    AlbumServiceAdapter --> BackendApi
    AlbumServiceAdapter ..> TrackCreateDto
```

Casos que maneja el diseño: nombre vacío o duración con otro formato muestran sus errores («Este campo es obligatorio» y «Usa el formato MM:SS») y el aviso de campos obligatorios, sin enviar nada; si el álbum no existe, `POST` responde 404 y `safeCall` lo traduce a `NotFound`; el doble envío se bloquea con `isSaving`; lo escrito sobrevive a la rotación.

### 5.4 HU09 – Comentar un álbum (responsable: `@fredy-alberto-varonguzman` · estado: Implementada (PR #121))

En la primera versión (PR #117) el detalle comentaba con un diálogo; en el PR #121 se rehízo como pantalla propia (`@EduardVillamilUA`), igual que HU08 y HU11. El detalle no se cachea, así que `AlbumRepository.addComment` no invalida nada: el detalle vuelve a pedir el álbum con `loadAlbum()` y ya trae el comentario. El campo Coleccionista es el común de la base (`include_collector_field.xml` y `CollectorFieldBinder`, PR #119).

```mermaid
classDiagram
    class AlbumDetailFragment {
        +addCommentButton
        +observeAddedComment()
    }
    class AddCommentFragment {
        -CollectorFieldBinder collectorField
        +render(AddCommentUiState)
        +handleEvent(AddCommentEvent)
    }
    class AddCommentViewModel {
        +StateFlow~AddCommentUiState~ uiState
        +Flow~AddCommentEvent~ events
        +retryCollectors()
        +onCollectorSelected(id)
        +onRatingChanged(value)
        +onDescriptionChanged(value)
        +save()
    }
    class AddCommentUiState {
        +Album album
        +List~Collector~ collectors
        +Int selectedCollectorId
        +Int rating
        +Map errors
        +Boolean isSaving
        +showErrorBanner
    }
    class AddCommentEvent {
        <<sealed>>
        Published
        Failed(message)
    }
    class CommentFormValidator {
        <<object>>
        +validate(collectorId, rating, description)
    }
    class AlbumRepository {
        +getAlbum(albumId) Result~Album~
        +addComment(albumId, NewComment) Result~Comment~
    }
    class CollectorRepository {
        +getCollectors() Result
    }
    class AlbumServiceAdapter {
        +addComment(albumId, NewComment) Comment
    }
    class BackendApi {
        <<interface>>
        +addComment(albumId, CommentCreateDto) CommentDto
    }
    class CommentCreateDto {
        +String description
        +Int rating
        +CollectorRefDto collector
    }
    class NewComment {
        +Int collectorId
        +Int rating
        +String description
    }
    AlbumDetailFragment ..> AddCommentFragment : navega (albumId)
    AddCommentFragment --> AddCommentViewModel
    AddCommentViewModel --> AddCommentUiState
    AddCommentViewModel --> AddCommentEvent
    AddCommentViewModel ..> CommentFormValidator
    AddCommentViewModel --> AlbumRepository
    AddCommentViewModel --> CollectorRepository
    AlbumRepository --> AlbumServiceAdapter
    AlbumRepository ..> NewComment
    AlbumServiceAdapter --> BackendApi
    AlbumServiceAdapter ..> CommentCreateDto
```

### 5.5 HU10 – Agregar artistas favoritos (responsable: @jframirezp · estado: Implementada (PR #123, #124 y #146))

La HU10 está implementada en tres ramas con sus pull request integrados (#123, #124, #146 y #148): la capa de datos (`feature/HU10-T1-capa-datos-favoritos`), el formulario (`feature/HU10-T2-formulario-favoritos`) y las pruebas (`feature/HU10-T3-pruebas`). Usa la base común de los formularios que ya está en `develop` (PR #119, sección 1): `include_collector_field.xml`, `CollectorFieldBinder` y `UserRole.canAddFavorites`. La pantalla está en el paquete `ui/artists/favorite`: `AddFavoriteArtistFragment`, `AddFavoriteArtistViewModel`, `AddFavoriteArtistUiState` y `FavoriteFormValidator`.

El modelo de la HU10 es la HU11 (sección 5.6), que ya está en `develop`: un fragment de formulario con el campo de coleccionista común, un resultado de dos valores en el repositorio y la confirmación que se muestra en la pantalla de origen. `AddFavoriteArtistFragment` es el equivalente de `AddToCollectionFragment`, y `FavoriteResult` (agregado o ya era favorito) es el equivalente de `CollectionResult`.

El botón «Agregar a favoritos» está en el detalle del artista (HU04) y solo se ve con el rol de coleccionista (`UserRole.canAddFavorites`). El formulario muestra el artista y pide el coleccionista, que se elige en una lista de `GET /collectors` porque la app no tiene inicio de sesión. Al guardar, el ViewModel valida con `FavoriteFormValidator` y le pide al repositorio registrar el favorito y el repositorio llama al Service Adapter, que usa Retrofit. Cuando se registra, el formulario deja el resultado en el `savedStateHandle` de la entrada anterior de la pila (el detalle del artista), vuelve atrás y el detalle muestra un `Snackbar` de confirmación, igual que el detalle del álbum con la HU11.

El backend (verificado contra BackVynils) tiene las dos rutas, `POST /collectors/{id}/musicians/{id}` para un músico y `POST /collectors/{id}/bands/{id}` para una banda, y ambas llaman al mismo método. Responde 200 con el artista guardado y 404 si no existe el coleccionista o el artista. **No valida el duplicado**: si se envía dos veces el mismo artista, lo registra otra vez. Por eso la app lo evita, igual que en la HU11: antes de enviar, el repositorio pide `GET /collectors/{id}/performers` (solo los favoritos del coleccionista elegido, sin caché, para que el dato esté fresco) y compara el id del artista; si ya está, devuelve `ALREADY_FAVORITE` sin hacer el POST. En el backend los músicos y las bandas comparten la secuencia de id, así que basta comparar el id. Ese GET responde 404 si el coleccionista no existe, de modo que ese caso se detecta antes del envío. El listado `GET /collectors` no se toca: solo se usa para el selector del campo Coleccionista.

**Decisión: los datos del artista llegan como argumentos de navegación.** El detalle del artista ya tiene cargado el artista, así que al abrir el formulario le pasa el id, el tipo, el nombre y la cantidad de álbumes como argumentos (`artistId`, `artistType`, `artistName`, `albumCount`). El ViewModel los copia en el `SavedStateHandle` y dibuja la tarjeta del artista con ellos, sin una segunda carga. La HU11 hace distinto: `AddToCollectionFragment` recibe solo el id del álbum y lo vuelve a cargar, porque la tarjeta del álbum necesita la portada, los intérpretes y los tracks, que son demasiados datos para pasarlos como argumentos. La tarjeta del artista solo usa tres datos simples, de modo que pasarlos evita una llamada que podría fallar y deja siempre disponible el nombre para el mensaje de éxito. Por eso el ViewModel de la HU10 no usa `ArtistRepository`: solo le pide al backend los coleccionistas del campo desplegable.

```mermaid
classDiagram
    direction LR
    class ArtistDetailFragment {
        +addFavoriteButton
        +openAddFavorite()
        +observeAddedFavorite()
    }
    class UserRole {
        <<enum>>
        +canAddFavorites
    }
    class AddFavoriteArtistFragment {
        -CollectorFieldBinder collectorField
        +render(AddFavoriteArtistUiState)
        +handleEvent(AddFavoriteArtistEvent)
    }
    class CollectorFieldBinder {
        <<existente, PR #119>>
        +render(collectors, selectedId, loadFailed, error)
    }
    class AddFavoriteArtistViewModel {
        +StateFlow~AddFavoriteArtistUiState~ uiState
        +Flow~AddFavoriteArtistEvent~ events
        +retryCollectors()
        +onCollectorSelected(id)
        +save()
    }
    class AddFavoriteArtistUiState {
        +String artistName
        +ArtistType artistType
        +Int albumCount
        +List~Collector~ collectors
        +Boolean collectorsLoadFailed
        +Int selectedCollectorId
        +Map errors
        +String duplicateCollectorName
        +Boolean isSaving
    }
    class AddFavoriteArtistEvent {
        <<sealed>>
        Added(artistName, collectorName)
        Failed(message)
    }
    class FavoriteFormValidator {
        <<object>>
        +validate(collectorId) Map
    }
    class CollectorRepository {
        +getCollectors() Result
        +addFavoriteArtist(collectorId, artistId, type) Result~FavoriteResult~
    }
    class FavoriteResult {
        <<enum>>
        ADDED
        ALREADY_FAVORITE
    }
    class CollectorServiceAdapter {
        +getFavoriteArtistIds(collectorId) Set~Int~
        +addFavoriteArtist(collectorId, artistId, type)
    }
    class BackendApi {
        <<interface>>
        +getCollectorPerformers(id) List
        +addFavoriteMusician(collectorId, musicianId)
        +addFavoriteBand(collectorId, bandId)
    }
    class safeCall {
        <<función compartida>>
    }
    class ArtistType {
        <<enum>>
        MUSICIAN
        BAND
    }
    ArtistDetailFragment ..> UserRole : canAddFavorites
    ArtistDetailFragment ..> AddFavoriteArtistFragment : navega (artistId, artistType, artistName, albumCount)
    AddFavoriteArtistFragment --> AddFavoriteArtistViewModel
    AddFavoriteArtistFragment --> CollectorFieldBinder
    AddFavoriteArtistViewModel --> AddFavoriteArtistUiState
    AddFavoriteArtistViewModel --> AddFavoriteArtistEvent
    AddFavoriteArtistViewModel ..> FavoriteFormValidator
    AddFavoriteArtistViewModel --> CollectorRepository
    CollectorRepository --> CollectorServiceAdapter
    CollectorRepository ..> safeCall
    CollectorRepository ..> FavoriteResult
    CollectorServiceAdapter --> BackendApi
    CollectorServiceAdapter ..> ArtistType : elige la ruta
```

Clases por capa:

| Capa | Clases | Qué hace en la HU10 |
|---|---|---|
| View | `ArtistDetailFragment` (cambia: botón y confirmación), `AddFavoriteArtistFragment` (nueva), `fragment_add_favorite_artist.xml`, `strings_add_favorite.xml` e `ic_favorite.xml` (nuevos); `include_collector_field.xml` y `CollectorFieldBinder` (existentes, PR #119) | Muestra el botón solo al coleccionista, dibuja el formulario y, al recibir el resultado en el `savedStateHandle`, muestra el `Snackbar` de confirmación. `MainActivity` agrega el destino a los formularios que muestran la «X» en la barra superior |
| ViewModel | `AddFavoriteArtistViewModel`, `AddFavoriteArtistUiState` (con `AddFavoriteArtistEvent`) y `FavoriteFormValidator` (nuevos); `SessionViewModel` y `UserRole.canAddFavorites` (existentes) | Toma el artista de los argumentos de navegación, carga los coleccionistas, valida que haya uno elegido, evita el doble envío y guarda lo elegido para que sobreviva a la rotación |
| Repository | `CollectorRepository.addFavoriteArtist` (nuevo); `getCollectors` (existente) | Comprueba el duplicado con los favoritos del coleccionista (sin caché), registra el favorito y traduce los errores con `safeCall` |
| Service Adapter | `CollectorServiceAdapter.getFavoriteArtistIds` y `addFavoriteArtist` (nuevos) | `getFavoriteArtistIds` es el equivalente de `getCollectorAlbumIds` de la HU11: devuelve los id de los favoritos del coleccionista. `addFavoriteArtist` elige `musicians` o `bands` según `ArtistType` y llama a `BackendApi` |
| API | `BackendApi.getCollectorPerformers` (`@GET`), `addFavoriteMusician` y `addFavoriteBand` (`@POST`), todas `suspend` y nuevas | Una función por ruta; de cada artista de la respuesta solo se usa el id |
| Model | `FavoriteResult` (nuevo); `ArtistType` (existente) | `FavoriteResult` dice si se agregó o ya era favorito; `ArtistType` sirve para elegir la ruta |
| Navegación | `nav_graph.xml`: destino `addFavoriteArtistFragment` y acción `action_artistDetail_to_addFavorite` con `artistId`, `artistType`, `artistName` y `albumCount` | Del detalle del artista al formulario |

`addFavoriteArtist` devuelve `Result<FavoriteResult>` con dos valores: **agregado** (`ADDED`) o **ya era favorito** (`ALREADY_FAVORITE`). Así el duplicado no es un error técnico y no se agrega una clase nueva a `RepositoryException`. `CollectorRepository` no guarda en caché el detalle de un coleccionista (HU06), por eso al registrar un favorito no hay nada que invalidar; el favorito aparece la próxima vez que se abre el detalle.

Qué pasa desde el detalle del artista hasta la confirmación:

```mermaid
sequenceDiagram
    actor U as Coleccionista
    participant AD as ArtistDetailFragment
    participant F as AddFavoriteArtistFragment
    participant VM as AddFavoriteArtistViewModel
    participant CR as CollectorRepository
    participant SA as CollectorServiceAdapter
    participant API as BackendApi
    participant B as Backend REST
    U->>AD: Toca «Agregar a favoritos» (solo se ve con el rol de coleccionista)
    AD->>F: navega con artistId, artistType, artistName y albumCount
    F->>VM: observa uiState (la tarjeta del artista sale de los argumentos)
    VM->>CR: getCollectors()
    CR->>SA: getCollectors()
    SA->>API: GET /collectors
    API->>B: GET /collectors
    B-->>VM: lista de coleccionistas
    VM-->>F: uiState con los coleccionistas
    U->>F: Elige el coleccionista y toca «Guardar»
    F->>VM: save()
    VM->>VM: FavoriteFormValidator.validate(collectorId)
    alt No eligió coleccionista
        VM-->>F: error en el campo y aviso, no se envía nada
    else Eligió coleccionista
        VM->>CR: addFavoriteArtist(collectorId, artistId, type)
        CR->>SA: getFavoriteArtistIds(collectorId)
        SA->>API: GET /collectors/{id}/performers (sin caché)
        alt El id del artista ya está entre los favoritos
            CR-->>VM: Success(ALREADY_FAVORITE), no se envía el POST
            VM-->>F: error en el campo Coleccionista (ya es favorito)
        else No es favorito todavía
            CR->>SA: addFavoriteArtist(collectorId, artistId, type)
            SA->>API: POST /collectors/{id}/musicians/{id} o /bands/{id}
            API->>B: POST
            B-->>CR: 200 con el artista guardado
            CR-->>VM: Success(ADDED)
            VM-->>F: evento Added(artistName, collectorName)
            F->>AD: deja el resultado en el savedStateHandle y vuelve atrás
            AD-->>U: Snackbar de confirmación
        end
    end
```

Casos que maneja el diseño:

| Situación | Qué hace la app |
|---|---|
| Visitante | No se ve el botón: `UserRole.VISITOR.canAddFavorites` es `false` |
| Formulario sin coleccionista | `FavoriteFormValidator` marca el campo como obligatorio: se ve el aviso «Completa los campos obligatorios para guardar.» y el error en el campo Coleccionista, y no se envía nada |
| Artista ya favorito del coleccionista | El campo Coleccionista muestra que ya es favorito (como en la HU11), no se envía el POST y el formulario sigue abierto |
| El coleccionista ya no existe | `GET /collectors/{id}/performers` responde 404 antes del envío; `safeCall` lo traduce a `NotFound` y se muestra el mensaje |
| El artista ya no existe | El `POST` responde 404; `safeCall` lo traduce a `NotFound` y se muestra el mensaje |
| Sin conexión o error del servidor | Mensaje de `RepositoryException` en un aviso, se conserva lo elegido y el botón se habilita otra vez |
| Falla la carga de coleccionistas | El campo muestra el error con la opción de reintentar (`CollectorFieldBinder`) |
| Cancelar, volver o cerrar con la «X» | Vuelve al detalle del artista sin registrar nada |
| Rotación | El coleccionista elegido se guarda en `SavedStateHandle` y no se envía dos veces |
| Doble toque en «Guardar» | `isSaving` bloquea el segundo envío, igual que en `AddToCollectionViewModel` |

Diferencias con el prototipo de Figma (HU10):

| Elemento | Figma | En la app | Por qué |
|---|---|---|---|
| Botón «Agregar a favoritos» del detalle del artista | Alto de 40 dp | Alto mínimo de 48 dp (`minHeight`) | Área táctil mínima recomendada para accesibilidad |
| Flecha del campo Coleccionista y estilo del error | Un chevron en el campo; en error, un ícono de alerta dentro del campo y el texto en rosado | La flecha de Material y el error sin ícono, como los define la base común de los formularios (`include_collector_field.xml`, PR #119) | Que HU09, HU10 y HU11 se vean y se comporten igual |
| Confirmación al guardar | `Snackbar` con ícono de check | `Snackbar` estándar, sin ícono | Es el componente que ya usan los demás formularios |
| Artista que ya es favorito | No está diseñado | Error en el campo Coleccionista, igual que en la HU11 | Figma no lo cubre; se resuelve igual que el formulario que sirve de modelo |
| Estados de carga | No están diseñados | Como en la HU11: formulario y botones bloqueados con barra de progreso al guardar, y reintento si no cargan los coleccionistas | Figma no los cubre |

### 5.6 HU11 – Agregar álbum a coleccionista (responsable: `@EduardVillamilUA` · estado: Implementada (PR #119 y #120))

El backend no impide repetir un álbum en la colección, por eso `CollectorRepository.addAlbumToCollector` consulta antes `GET /collectors/{id}/albums` y, si el álbum ya está, devuelve `ALREADY_IN_COLLECTION` sin hacer el `POST`. El campo Coleccionista es el común de la base (`include_collector_field.xml` y `CollectorFieldBinder`, PR #119).

```mermaid
classDiagram
    class AlbumDetailFragment {
        +addToCollectionButton
        +observeAddedToCollection()
    }
    class AddToCollectionFragment {
        -CollectorFieldBinder collectorField
        +render(AddToCollectionUiState)
        +handleEvent(AddToCollectionEvent)
    }
    class AddToCollectionViewModel {
        +StateFlow~AddToCollectionUiState~ uiState
        +Flow~AddToCollectionEvent~ events
        +retryCollectors()
        +onCollectorSelected(id)
        +onPriceChanged(text)
        +onStatusSelected(status)
        +save()
    }
    class AddToCollectionUiState {
        +Album album
        +List~Collector~ collectors
        +Int selectedCollectorId
        +CollectorAlbumStatus status
        +Map errors
        +String duplicateCollectorName
        +Boolean isSaving
        +showErrorBanner
    }
    class AddToCollectionEvent {
        <<sealed>>
        Added(albumName, collectorName)
        Failed(message)
    }
    class CollectionFormValidator {
        <<object>>
        +validate(collectorId, price, status)
        +parsePrice(price) Int
    }
    class CollectorRepository {
        +getCollectors() Result
        +addAlbumToCollector(collectorId, albumId, price, status) Result~CollectionResult~
    }
    class CollectorServiceAdapter {
        +getCollectorAlbumIds(collectorId) Set~Int~
        +addAlbumToCollector(collectorId, albumId, price, status)
    }
    class BackendApi {
        <<interface>>
        +getCollectorAlbums(id)
        +addAlbumToCollector(collectorId, albumId, body) CollectorAlbumDto
    }
    class CollectorAlbumCreateDto {
        +Int price
        +String status
    }
    class CollectorAlbumStatus {
        <<enum>>
        ACTIVE
        INACTIVE
        +apiValue
    }
    class CollectionResult {
        <<enum>>
        ADDED
        ALREADY_IN_COLLECTION
    }
    AlbumDetailFragment ..> AddToCollectionFragment : navega (albumId)
    AddToCollectionFragment --> AddToCollectionViewModel
    AddToCollectionViewModel --> AddToCollectionUiState
    AddToCollectionViewModel --> AddToCollectionEvent
    AddToCollectionViewModel ..> CollectionFormValidator
    AddToCollectionViewModel --> CollectorRepository
    CollectorRepository --> CollectorServiceAdapter
    CollectorRepository ..> CollectionResult
    CollectorServiceAdapter --> BackendApi
    CollectorServiceAdapter ..> CollectorAlbumCreateDto
    CollectorAlbumCreateDto ..> CollectorAlbumStatus : apiValue
```

## 6. Qué pasa cuando se guarda un formulario

Todos los formularios (HU07 a HU11) guardan igual. Se explica con la HU11, que es el caso completo: valida, comprueba el duplicado y devuelve el resultado a la pantalla de origen.

```mermaid
sequenceDiagram
    actor U as Coleccionista
    participant F as AddToCollectionFragment
    participant VM as AddToCollectionViewModel
    participant V as CollectionFormValidator
    participant R as CollectorRepository
    participant SC as safeCall
    participant SA as CollectorServiceAdapter
    participant API as BackendApi (Retrofit)
    participant B as Backend REST
    participant D as AlbumDetailFragment
    U->>F: Elige coleccionista, precio y estado y toca «Agregar»
    F->>VM: save()
    VM->>V: validate(collectorId, price, status)
    alt Hay errores
        V-->>VM: mapa de campo a error
        VM-->>F: uiState con errores, no se envía nada
    else Formulario válido
        VM->>VM: isSaving = true (se bloquea el segundo envío)
        VM->>R: addAlbumToCollector(...) dentro de viewModelScope.launch
        R->>SC: safeCall con el despachador inyectado
        SC->>SA: getCollectorAlbumIds(collectorId)
        SA->>API: GET /collectors/{id}/albums
        API->>B: GET
        B-->>SA: colección actual
        alt El álbum ya está
            SC-->>R: Success(ALREADY_IN_COLLECTION)
            R-->>VM: Result.success
            VM-->>F: error en el campo Coleccionista
        else No está todavía
            SC->>SA: addAlbumToCollector(collectorId, albumId, price, status)
            SA->>API: POST /collectors/{id}/albums/{id} con CollectorAlbumCreateDto
            API->>B: POST
            B-->>SA: relación guardada (2xx)
            SC-->>R: Success(ADDED)
            R-->>VM: Result.success
            VM-->>F: evento Added(albumName, collectorName) por el Channel
            F->>D: previousBackStackEntry.savedStateHandle y popBackStack()
            D-->>U: showMessage() con el aviso «<álbum> se agregó a la colección de <coleccionista>»
        end
    end
    Note over SC,VM: Si falla, safeCall devuelve NoConnection, NotFound, Server o Unexpected. El ViewModel emite Failed(message), muestra el aviso, conserva lo escrito y habilita los botones
```

En las otras historias cambia poco:

- **HU07, HU08 y HU09** no comprueban duplicados: el repositorio hace un solo `POST` (`createAlbum`, `addTrack` y `addComment`). Solo `createAlbum` borra la caché del catálogo al terminar. El resultado vuelve al catálogo (HU07) o al detalle del álbum (HU08 y HU09), que se recarga con `getAlbum`.
- **HU10** es igual a la HU11 (consulta `GET /collectors/{id}/performers` antes del `POST`), pero elige la ruta `musicians` o `bands` según `ArtistType` y vuelve al detalle del artista, que no se recarga: el favorito se ve después en el detalle del coleccionista (HU06).

## 7. Qué clases hacen cada historia

| Historia | Pantalla | Clases principales | Ruta de la API | Responsable | Estado |
|---|---|---|---|---|---|
| HU01 – Catálogo de álbumes | Catálogo | `AlbumListFragment`, `AlbumAdapter`, `AlbumListViewModel`, `AlbumRepository`, `AlbumServiceAdapter` | `GET /albums` | Sprint 1 | Implementada |
| HU02 – Detalle de álbum | Detalle | `AlbumDetailFragment`, `AlbumDetailViewModel` y `getAlbum(id)` | `GET /albums/{id}` | Sprint 1 | Implementada |
| HU03 – Listado de artistas | Artistas | `ArtistListFragment`, `ArtistAdapter`, `ArtistCountAdapter`, `ArtistListViewModel`, `ArtistRepository`, `ArtistServiceAdapter` | `GET /musicians`, `GET /bands` | @sguerrero3 | Implementada |
| HU04 – Detalle de artista | Detalle de artista | `ArtistDetailFragment`, `ArtistDetailViewModel`, `ArtistDetailFormatter` y `getArtistDetail(id, type)` | `GET /musicians/{id}`, `GET /bands/{id}` | @fredy-alberto-varonguzman | Implementada |
| HU05 – Listado de coleccionistas | Coleccionistas | `CollectorListFragment`, `CollectorAdapter`, `CollectorCountAdapter`, `CollectorListViewModel`, `CollectorRepository`, `CollectorServiceAdapter` | `GET /collectors` | @EduardVillamilUA | Implementada |
| HU06 – Detalle de coleccionista | Detalle de coleccionista | `CollectorDetailFragment`, `CollectorDetailViewModel`, `CollectorDetailFormatter` y `getCollector(id)` | `GET /collectors/{id}`, `GET /collectors/{id}/albums` | @jframirezp | Implementada |
| HU07 – Crear un álbum | Agregar álbum (se abre desde el catálogo) | `CreateAlbumFragment`, `CreateAlbumViewModel`, `CreateAlbumUiState`, `AlbumFormValidator`, `CreateAlbumFormatter`, `AlbumListFragment` (botón y aviso), `AlbumRepository.createAlbum`, `AlbumServiceAdapter.createAlbum`, `AlbumCreateDto`, `NewAlbum` (con `AlbumGenre` y `RecordLabel`) | `POST /albums` | @sguerrero3 | Implementada (PR #80) |
| HU08 – Asociar tracks a un álbum | Agregar track (se abre desde el detalle del álbum) | `AddTrackFragment`, `AddTrackViewModel`, `AddTrackUiState`, `TrackFormValidator`, `AlbumDetailFragment` y `AlbumDetailViewModel.onTrackAdded` (aviso y resaltado), `AlbumRepository.addTrack`, `AlbumServiceAdapter.addTrack`, `TrackCreateDto`, `NewTrack` | `POST /albums/{id}/tracks` | @sguerrero3 | Implementada (PR #116) |
| HU09 – Comentar un álbum | Comentar álbum (se abre desde el detalle del álbum) | `AddCommentFragment`, `AddCommentViewModel`, `AddCommentUiState`, `CommentFormValidator`, `CollectorFieldBinder`, `AlbumRepository.addComment`, `AlbumServiceAdapter.addComment`, `CommentCreateDto`, `NewComment` | `GET /collectors`, `POST /albums/{id}/comments` | @fredy-alberto-varonguzman (la pantalla actual la rehízo @EduardVillamilUA) | Implementada (PR #121) |
| HU10 – Agregar artistas favoritos | Agregar a favoritos (desde el detalle del artista) | `ArtistDetailFragment`, `AddFavoriteArtistFragment`, `AddFavoriteArtistViewModel`, `AddFavoriteArtistUiState`, `FavoriteFormValidator`, `CollectorFieldBinder` (existente), `CollectorRepository.addFavoriteArtist`, `CollectorServiceAdapter` (`getFavoriteArtistIds` y `addFavoriteArtist`), `FavoriteResult` | `GET /collectors/{id}/performers`, `POST /collectors/{id}/musicians/{id}`, `POST /collectors/{id}/bands/{id}` | @jframirezp | Implementada (PR #123, #124 y #146) |
| HU11 – Agregar álbum a coleccionista | Agregar a colección (se abre desde el detalle del álbum) | `AddToCollectionFragment`, `AddToCollectionViewModel`, `AddToCollectionUiState`, `CollectionFormValidator`, `CollectorFieldBinder`, `CollectorRepository.addAlbumToCollector`, `CollectorServiceAdapter`, `CollectorAlbumCreateDto`, `CollectorAlbumStatus`, `CollectionResult` | `GET /collectors/{id}/albums`, `POST /collectors/{id}/albums/{id}` | @EduardVillamilUA | Implementada (PR #119 y #120) |

## 8. Estados de las pantallas

Los estados de las pantallas de consulta (HU01 a HU06) están en el [diseño del Sprint 2](Diseno-Arquitectonico-Sprint-2#8-estados-de-las-pantallas). Los formularios tienen estos estados:

| Pantalla | Editando | Error de validación | Guardando | Éxito | Error al guardar |
|---|---|---|---|---|---|
| Crear álbum (HU07) | Campos Nombre, URL de la portada, Fecha de lanzamiento (calendario), Género, Sello discográfico y Descripción | Errores en cada campo: «El nombre es obligatorio.», «La URL de la portada es obligatoria.», «La fecha de lanzamiento es obligatoria.», «El género es obligatorio.», «El sello discográfico es obligatorio.» y «La descripción es obligatoria.»; portada que no es enlace: «Ingresa un enlace válido que empiece por http:// o https://.»; fecha futura: «La fecha no puede ser posterior a hoy.». No hay aviso general | Campos y botones bloqueados y barra de progreso («Guardando álbum») | Vuelve al catálogo, que se recarga con el álbum nuevo, y muestra el aviso «Álbum «<nombre>» creado» sobre el botón «Agregar álbum» | Aviso con el error del repositorio, o «No se pudo guardar el álbum. Inténtalo de nuevo.», y se conservan los datos |
| Agregar track (HU08) | Tarjeta del álbum y campos Nombre del track y Duración (`MM:SS`, con la ayuda «Minutos y segundos, por ejemplo 05:03.») | Aviso «Completa los campos obligatorios para guardar.» y errores «Este campo es obligatorio» (nombre) y «Usa el formato MM:SS» (duración vacía, con otro formato o `00:00`) | Campos y botones bloqueados y barra de progreso («Guardando track») | Vuelve al detalle, que se recarga, resalta el track nuevo y muestra el aviso «Track «<nombre>» agregado» | Aviso con el error del repositorio, o «No se pudo guardar el track. Inténtalo de nuevo.», y se conservan los datos |
| Comentar álbum (HU09) | Tarjeta del álbum y campos Coleccionista, Calificación (estrellas) y Comentario con contador | Aviso «Completa los campos obligatorios para guardar.» y errores «Selecciona un coleccionista», «Elige una calificación» y «Escribe tu comentario» | Solo se desactivan los botones y se ve la barra de progreso; los campos siguen habilitados (PR #149) | Vuelve al detalle, que se recarga con el comentario nuevo, y muestra el aviso «Comentario publicado» | Aviso con el error y se conservan los datos; si no cargan los coleccionistas, el campo lo dice y deja reintentar |
| Agregar a favoritos (HU10) | Tarjeta del artista y campo Coleccionista; «Agregar a favoritos» habilitado | Aviso «Completa los campos obligatorios para guardar.» y error en el campo Coleccionista; no se envía | Campo y botones bloqueados y barra de progreso | Vuelve al detalle del artista y este muestra el aviso «<artista> ahora es favorito de <coleccionista>» | Ya es favorito: error en el campo Coleccionista y no se envía; sin red o error del servidor: aviso y se conserva lo elegido; si no cargan los coleccionistas, el campo lo dice y deja reintentar |
| Agregar a colección (HU11) | Tarjeta del álbum y campos Coleccionista, Precio y Estado | Aviso «Completa los campos obligatorios para guardar.» y errores en cada campo; si el álbum ya está, error en Coleccionista | Solo se desactivan los botones y se ve la barra de progreso; los campos siguen habilitados (PR #149) | Vuelve al detalle con el aviso «<álbum> se agregó a la colección de <coleccionista>» | Aviso con el error y se conservan los datos; si no cargan los coleccionistas, el campo lo dice y deja reintentar |

## 9. Diseño para el desempeño y la accesibilidad

Lo implementado se detalla con evidencia en [Micro-optimizaciones y buenas prácticas · Sprint 3](Micro-optimizaciones-Sprint-3), se mide en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) y la accesibilidad se revisa en [Accesibilidad](Accesibilidad).

### 9.1 Hilos y corrutinas (evitar ANR)

| Práctica | Dónde | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Las llamadas de red son `suspend` | `BackendApi` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Las corrutinas se lanzan en `viewModelScope` | ViewModels | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| La conversión DTO → modelo se hace con `withContext(dispatcher)` | Service Adapters | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ (1) | ✅ (1) |
| `safeCall` corre en el despachador inyectado | Repositories | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `CancellationException` se vuelve a lanzar | `safeCall` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| La UI se recolecta con `repeatOnLifecycle(STARTED)` | Fragments | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| El botón de guardar se deshabilita mientras se envía (sin envíos dobles) | Formularios | – | – | – | – | – | – | ✅ | ✅ | ✅ | ✅ | ✅ |
| `StrictMode` en *debug* no reporta violaciones en el hilo principal | `VinilosApplication` | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento |

(1) En HU10 y HU11 solo la consulta del duplicado (`getFavoriteArtistIds` y `getCollectorAlbumIds`) pasa por `withContext(dispatcher)`: el `POST` no devuelve nada que convertir. `StrictMode` está activado en *debug* en `VinilosApplication` (`detectAll()` con `penaltyLog()`); que no reporte violaciones se comprueba con el perfilamiento.

### 9.2 Memoria

| Práctica | Dónde | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ListAdapter` con `DiffUtil` | Adapters de los listados | ✅ | – | ✅ | – | ✅ | – | – | – | – | – | – |
| `_binding = null` en `onDestroyView` | Fragments | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Glide con tamaño ajustado y `clear` al reciclar | Adapters y fragments | ✅ | ✅ | ✅ | ✅ | – | ✅ | – | ✅ | ✅ | – | ✅ |
| Sin referencias a `Context` de actividad en ViewModels o repositorios | Todas | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| El estado del formulario sobrevive a la rotación sin duplicar datos | ViewModels de los formularios | – | – | – | – | – | – | ✅ | ✅ | ✅ | ✅ | ✅ |
| Caché invalidada después de crear o registrar | Repositories | – | – | – | – | – | – | ✅ | – | – | – | – |
| Sin fugas tras el recorrido | *debug* | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento | Ver Perfilamiento |

HU05, HU07 y HU10 no cargan imágenes, por eso van con «–» en Glide. En HU08, HU09, HU10 y HU11 la caché no se invalida porque ni el detalle del álbum ni el del coleccionista se cachean (ver la sección 1).

### 9.3 Accesibilidad

| Práctica | Dónde | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Imágenes con `contentDescription` o marcadas como decorativas | Layouts y adapters | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Campos con etiqueta y errores anunciados | Formularios | – | – | – | – | – | – | ✅ | ✅ | ✅ | ✅ | ✅ |
| Áreas táctiles de mínimo 48 dp | Layouts | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | ✅ | Ver Accesibilidad | ✅ | ✅ | ✅ |
| Contraste de mínimo 4.5:1 | `colors.xml` y temas | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad | Ver Accesibilidad |
| Títulos marcados como encabezado | Layouts | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Estados anunciados (live region) | Fragments | – | – | – | – | ✅ | ✅ | – | ✅ | ✅ | ✅ | ✅ |

Los títulos son encabezado porque `topBarTitle` de `activity_main.xml` tiene `accessibilityHeading="true"`. En los formularios los campos se ligan a su etiqueta con `labelFor` (HU10 y HU11 desde `include_collector_field.xml`). Las áreas de 48 dp van con ✅ donde el layout fija una altura mínima de 48 o 56 dp (`minHeight`); en las demás se confirman con el Accessibility Scanner en [Accesibilidad](Accesibilidad).

## 10. Configuración

- `BASE_URL`: se lee de `vinilos.baseUrl` en `local.properties` (no versionado); sin esa línea se usa `http://10.0.2.2:3000/`. El procedimiento está en el README.
- `minSdk = 21`, `targetSdk = 37`.
- `versionName = "2.0.0"` y `versionCode = 2` (en `app/build.gradle.kts`). Pasan a `3.0.0` en la rama `release/v3.0.0`.
- LeakCanary 2.14 solo en *debug* (`debugImplementation`): detecta fugas al recorrer la app.
- `espresso-accessibility` 3.7.0 (`libs.androidx.espresso.accessibility`, en `androidTestImplementation`): las E2E de accesibilidad usan `revisarAccesibilidad()` con el mismo motor del Accessibility Scanner.
- `BuildConfig.BASE_URL`: se arma en `build.gradle.kts` con `buildConfigField` a partir de `vinilos.baseUrl`; las pruebas E2E y `BackendFixtures` la usan para llamar al backend.
- Pruebas unitarias: JUnit 4.13.2 y `kotlinx-coroutines-test` 1.10.2, con un doble escrito a mano (`FakeBackendApi`); no se usa MockK ni Mockito.
- Librerías: Retrofit y Gson 3.0.0, OkHttp `logging-interceptor` 4.12.0 (nivel `BASIC` solo en *debug*), Glide 4.16.0, Navigation 2.8.9 y Material 1.12.0.

## 11. Coherencia entre el diseño y el código

| Elemento del diseño | Clase o archivo en el código | Verificado por | Commit o PR | Fecha |
|---|---|---|---|---|
| Diagrama de paquetes | Paquetes de `app/src/main/java/co/edu/uniandes/misw4203/vinilos/`: `ui.*`, `ui.common`, `data.repository`, `data.adapter`, `data.dto`, `data.model`, `core.network` y `di` | Lectura del árbol de `develop` (`e2fee65`) y `grep` de los `import`: ningún archivo de `ui` importa `data.adapter`, `data.dto` ni `core.network`; `data.repository` y `data.adapter` no importan `ui` | `develop` (`e2fee65`) | 2026-11-20 |
| Diagrama de componentes | `MainActivity` y `nav_graph.xml`, fragments, `SessionViewModel`, ViewModels, validadores, repositorios, adaptadores, `BackendApi` (Retrofit y OkHttp en `AppContainer`), Glide y `VinilosApplication` | Lectura de `AppContainer`, `VinilosApplication` y `res/navigation/nav_graph.xml` | `develop` (`e2fee65`) | 2026-11-20 |
| Clases de HU07 | `ui/albums/create/` (`CreateAlbumFragment`, `CreateAlbumViewModel`, `CreateAlbumUiState`, `AlbumFormValidator`, `CreateAlbumFormatter`), `AlbumListFragment`, `AlbumRepository.createAlbum`, `AlbumServiceAdapter.createAlbum`, `AlbumCreateDto`, `NewAlbum` | `testDebugUnitTest` (`AlbumFormValidatorTest`, `CreateAlbumViewModelTest`, `CreateAlbumFormatterTest` y `AlbumCreateTest`) y `CreateAlbumE2ETest` | PR #80 | 2026-11-17 |
| Clases de HU08 | `ui/albums/tracks/` (`AddTrackFragment`, `AddTrackViewModel`, `AddTrackUiState`, `TrackFormValidator`), `AlbumDetailFragment`, `AlbumDetailViewModel.onTrackAdded`, `AlbumRepository.addTrack`, `AlbumServiceAdapter.addTrack`, `TrackCreateDto`, `NewTrack` | `testDebugUnitTest` (`TrackFormValidatorTest`, `AddTrackViewModelTest` y `AlbumAddTrackTest`) y `AddTrackE2ETest` | PR #116 | 2026-11-18 |
| Clases de HU09 | `ui/albums/comments/` (`AddCommentFragment`, `AddCommentViewModel`, `AddCommentUiState`, `CommentFormValidator`), `AlbumRepository.addComment`, `AlbumServiceAdapter.addComment`, `CommentCreateDto`, `NewComment` | `testDebugUnitTest` (`AddCommentViewModelTest`, `CommentFormValidatorTest`, `AlbumAddCommentTest`) y `AddCommentE2ETest` | PR #121 | 2026-11-18 |
| Clases de HU10 | `ui/artists/favorite/` (`AddFavoriteArtistFragment`, `AddFavoriteArtistViewModel`, `AddFavoriteArtistUiState`, `FavoriteFormValidator`), `ArtistDetailFragment`, `CollectorRepository`, `CollectorServiceAdapter`, `BackendApi`, `FavoriteResult` | Lectura del código de `develop`; `testDebugUnitTest` (`AddFavoriteArtistViewModelTest`, `FavoriteFormValidatorTest`, `CollectorRepositoryTest`, `CollectorServiceAdapterTest`) y `AddFavoriteArtistE2ETest` | PR #123, #124 y #146 | 2026-11-20 |
| Clases de HU11 | `ui/albums/collection/` (`AddToCollectionFragment`, `AddToCollectionViewModel`, `AddToCollectionUiState`, `CollectionFormValidator`), `CollectorRepository`, `CollectorServiceAdapter`, `CollectorAlbumCreateDto`, `CollectorAlbumStatus`, `CollectionResult` | `testDebugUnitTest` (`AddToCollectionViewModelTest`, `CollectionFormValidatorTest`, `CollectorRepositoryTest`, `CollectorServiceAdapterTest`) y `AddToCollectionE2ETest` | PR #119 y #120 | 2026-11-18 |
| MVVM + Repository + Service Adapter | Ningún fragment, adaptador de lista ni la actividad llaman a un repositorio ni a un adaptador de servicio: solo los 11 ViewModel importan `data.repository` | `grep -rnE "Repository\|ServiceAdapter\|appContainer\|BackendApi" ui --include=*Fragment.kt --include=*Adapter.kt MainActivity.kt` dio 0 resultados; `grep -rnE "import .*(data.adapter\|core.network\|data.dto)" ui MainActivity.kt` dio 0 resultados | `develop` (`e2fee65`) | 2026-11-20 |
| Revisión al cierre | Código de `develop` en `e9d98d2` (igual al de `v3.0.0`). Desde `e2fee65` cambiaron fragments y layouts existentes (#152, #153, #154, #174, #180, #184 y #185) y se agregó `ui/common/NavControllerExtensions.kt` (`navigateOnce`, #182), que usan 6 fragments de listados y detalles | Los mismos `grep` de la fila anterior dan 0 resultados; solo los 11 ViewModel importan `data.repository`; ningún archivo de `data` importa `ui` | `develop` (`e9d98d2`) | 2026-11-28 |
