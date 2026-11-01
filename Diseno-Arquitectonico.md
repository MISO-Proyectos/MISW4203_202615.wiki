# Diseño arquitectónico

**Proyecto Vinilos · Grupo 4 · Sprint 1** · **Última actualización:** 24 de octubre de 2026

En esta página explicamos cómo está armada la aplicación Android de Vinilos: el patrón que seguimos, las capas, los paquetes, los componentes y las clases que usamos para las historias del Sprint 1 (HU01 y HU02). La actualizamos al final de cada sprint.

## 1. Decisiones principales

| Tema | Qué elegimos | Por qué |
|---|---|---|
| Patrón de la app | **MVVM** (Model, View, ViewModel) | Separa lo que se ve en pantalla (View) de la lógica que prepara los datos para mostrar (ViewModel). Además, el ViewModel conserva los datos cuando se rota el celular |
| Cómo se piden los datos | Patrón **Repository** | La pantalla no sabe de dónde vienen los datos; solo se los pide al repositorio |
| Cómo se llama a la API | Patrón **Service Adapter** | Es una clase que se encarga de llamar a la API REST y de convertir la respuesta (el JSON) en los objetos que usa la app. Así, si cambia la librería de red, solo se toca esa clase |
| Lenguaje | Kotlin | Es el lenguaje oficial de Android |
| Pantallas | Layouts en XML con View Binding y Material Design 3, con los colores, las fuentes (Syne y Hanken Grotesk) y los íconos del prototipo | Así la app se ve igual que el diseño |
| Navegación | Navigation Component: una sola actividad, varias pantallas (`Fragment`) y una barra de navegación abajo | Es lo recomendado por Android y evita manejar las pantallas a mano |
| Conexión con el backend | Retrofit, OkHttp y Gson | Es la combinación más usada en Android para consumir una API REST |
| Estado de cada pantalla | `StateFlow` y una clase con los estados posibles (cargando, éxito, vacío, error) | La pantalla siempre se dibuja según el estado actual, lo que la hace fácil de probar |
| Imágenes | Glide | Descarga las carátulas y las guarda para no pedirlas otra vez |
| Rol del usuario | `SessionViewModel` compartido por toda la app | La pantalla de rol y la barra de arriba leen el mismo rol sin pasarse datos entre ellas |
| Versión mínima | Android 5.0 Lollipop (API 21) | Es la versión desde la que Uniandes prueba la app |
| Crear las dependencias | Una clase propia, `AppContainer`, que arma las piezas a mano | Para el tamaño del proyecto no necesitamos una librería adicional |

## 2. Las capas

| Capa | Para qué sirve | Clases del Sprint 1 |
|---|---|---|
| **View** | Dibuja la pantalla y avisa lo que hace el usuario | `MainActivity`, `RoleSelectionFragment`, `AlbumListFragment`, `AlbumAdapter`, `PlaceholderFragment` y los layouts XML |
| **ViewModel** | Guarda el estado de la pantalla y pide los datos | `AlbumListViewModel` (con su `Factory`), `AlbumListUiState`, `SessionViewModel` |
| **Repository** | Es el único lugar al que los ViewModel piden datos; convierte los errores técnicos en mensajes entendibles | `AlbumRepository` |
| **Service Adapter** | Llama a la API REST y convierte la respuesta en objetos de la app | `AlbumServiceAdapter`, `BackendApi`, `AlbumDto` |
| **Model** | Los objetos que usa toda la app | `Album`, `Performer`, `Track`, `UserRole` |
| **Configuración** | Arma las piezas y las comparte | `AppContainer`, `VinilosApplication` |

Cada capa solo conoce a la que tiene debajo: **View → ViewModel → Repository → Service Adapter → API**. Nunca al revés.

## 3. Diagrama de paquetes

El paquete principal es `co.edu.uniandes.misw4203.vinilos`.

```mermaid
flowchart TB
    subgraph raiz["co.edu.uniandes.misw4203.vinilos"]
        app["MainActivity y VinilosApplication"]
        di["di<br/>AppContainer"]
        subgraph ui["ui (View y ViewModel)"]
            ui_albums["ui.albums"]
            ui_placeholder["ui.placeholder"]
            ui_role["ui.role"]
        end
        subgraph data["data"]
            data_repository["data.repository"]
            data_adapter["data.adapter"]
            data_dto["data.dto"]
            data_model["data.model"]
        end
        core_network["core.network<br/>BackendApi"]
    end
    app --> ui_albums
    app --> ui_placeholder
    app --> ui_role
    app --> di
    di --> data_repository
    di --> data_adapter
    di --> core_network
    ui_albums --> data_repository
    ui_albums --> data_model
    data_repository --> data_adapter
    data_repository --> data_model
    data_adapter --> core_network
    data_adapter --> data_dto
    data_adapter --> data_model
    core_network --> data_dto
```

| Paquete | Qué contiene |
|---|---|
| `ui.role` | La pantalla de selección de rol (`RoleSelectionFragment`), el rol (`UserRole`) y el `SessionViewModel` que lo guarda |
| `ui.albums` | Las pantallas del catálogo (HU01) y del detalle (HU02): fragments, el adapter de la lista, los ViewModel y los estados |
| `ui.placeholder` | La pantalla provisional de Artistas y Coleccionistas, que se hacen en el Sprint 2 |
| `data.repository` | `AlbumRepository` |
| `data.adapter` | `AlbumServiceAdapter`, que también convierte el DTO en modelo |
| `data.dto` | Los objetos que copian el JSON de la API (`AlbumDto`, `PerformerDto`, `TrackDto`) |
| `data.model` | Los modelos de la app (`Album`, `Performer`, `Track`) |
| `core.network` | `BackendApi`: la interfaz de Retrofit con las rutas de la API |
| `di` | `AppContainer`: crea Retrofit, el adapter y los repositorios |

## 4. Diagrama de componentes

```mermaid
flowchart LR
    usuario(["Usuario"])
    subgraph app["Aplicación Android Vinilos"]
        nav["Navigation Component<br/>pantalla de rol, barra superior e inferior"]
        vista["Vista<br/>Fragments, Adapter y layouts XML"]
        vm["ViewModels<br/>estado de la interfaz"]
        repo["Repositories"]
        sa["Service Adapters"]
        red["Retrofit, OkHttp y Gson"]
        img["Glide<br/>carga de carátulas"]
        di["AppContainer<br/>ensambla las dependencias"]
    end
    api["Backend REST API<br/>GET /albums y GET /albums/id"]
    imagenes["Servidor de imágenes<br/>URL de cada carátula"]

    usuario --> nav
    nav --> vista
    vista -->|observa StateFlow| vm
    vm -->|suspend fun| repo
    repo --> sa
    sa --> red
    red -->|HTTP JSON| api
    vista --> img
    img -->|HTTP| imagenes
    di -.crea.-> repo
    di -.crea.-> sa
    di -.crea.-> red
```

## 5. Diagrama de clases

### 5.1 HU01 – Consultar el catálogo de álbumes (ya implementada)

En el diagrama también aparece la pantalla de selección de rol, que es la primera que se abre. En este sprint el rol solo se elige y se muestra en la barra de arriba; todavía no cambia lo que el usuario puede hacer.

```mermaid
classDiagram
    direction LR
    class VinilosApplication {
        +appContainer
    }
    class AppContainer {
        +albumRepository
    }
    class MainActivity {
        +onCreate()
    }
    class RoleSelectionFragment {
        -session
        -chooseRole(role)
    }
    class SessionViewModel {
        +role
        +selectRole(role)
    }
    class UserRole {
        <<enumeration>>
        VISITOR
        COLLECTOR
    }
    class AlbumListFragment {
        -viewModel
        -adapter
        -render(state)
    }
    class AlbumAdapter {
        +onCreateViewHolder()
        +onBindViewHolder()
    }
    class AlbumListViewModel {
        +uiState
        +loadAlbums()
        +Factory
    }
    class AlbumListUiState {
        <<sealed interface>>
        Loading
        Success
        Empty
        Error
    }
    class AlbumRepository {
        +getAlbums() Result
    }
    class AlbumServiceAdapter {
        +getAlbums() List
    }
    class BackendApi {
        <<interface>>
        +getAlbums() List
    }
    class AlbumDto {
        id
        name
        cover
        releaseDate
        genre
        recordLabel
        description
    }
    class Album {
        id
        name
        cover
        releaseDate
        releaseYear
        genre
        recordLabel
        description
        performerNames
        comments
    }
    class ReleaseDate {
        year
        month
        day
    }
    class Comment {
        id
        description
        rating
    }
    class Performer {
        id
        name
        image
    }
    class Track {
        id
        name
        duration
    }
    VinilosApplication --> AppContainer
    AppContainer --> AlbumRepository : crea
    AppContainer --> AlbumServiceAdapter : crea
    MainActivity ..> RoleSelectionFragment : NavHost (pantalla inicial)
    MainActivity ..> AlbumListFragment : NavHost
    MainActivity --> SessionViewModel : muestra el rol
    RoleSelectionFragment --> SessionViewModel : guarda el rol
    SessionViewModel --> UserRole : usa
    AlbumListFragment --> AlbumListViewModel : observa
    AlbumListFragment --> AlbumAdapter : usa
    AlbumListViewModel --> AlbumListUiState : emite
    AlbumListViewModel --> AlbumRepository : usa
    AlbumRepository --> AlbumServiceAdapter : usa
    AlbumServiceAdapter --> BackendApi : usa
    AlbumServiceAdapter ..> AlbumDto : convierte
    AlbumServiceAdapter ..> Album : produce
    AlbumDto ..> Album
    Album --> ReleaseDate
    Album --> Comment
    Album *-- Performer
    Album *-- Track
    AlbumAdapter ..> Album : muestra
```

### 5.2 HU02 – Detalle de un álbum (diseño para la semana 4)

La HU02 usa las mismas capas y solo agrega una ruta de la API, un método en cada capa de datos y una pantalla.

```mermaid
classDiagram
    direction LR
    class AlbumDetailFragment {
        -viewModel
        -render(state)
    }
    class AlbumDetailViewModel {
        +uiState
        +loadAlbum(id)
    }
    class AlbumDetailUiState {
        <<sealed interface>>
        Loading
        Success
        Error
    }
    class AlbumRepository {
        +getAlbum(id) Result
    }
    class AlbumServiceAdapter {
        +getAlbum(id) Album
    }
    class BackendApi {
        <<interface>>
        +getAlbum(id) AlbumDto
    }
    class AlbumListFragment
    AlbumListFragment ..> AlbumDetailFragment : navega con el id del álbum
    AlbumDetailFragment --> AlbumDetailViewModel : observa
    AlbumDetailViewModel --> AlbumDetailUiState : emite
    AlbumDetailViewModel --> AlbumRepository : usa
    AlbumRepository --> AlbumServiceAdapter : usa
    AlbumServiceAdapter --> BackendApi : usa
```

## 6. Qué pasa cuando se abre el catálogo

```mermaid
sequenceDiagram
    actor U as Usuario
    participant F as AlbumListFragment
    participant VM as AlbumListViewModel
    participant R as AlbumRepository
    participant SA as AlbumServiceAdapter
    participant API as BackendApi
    participant B as Backend REST
    U->>F: Elige Visitante y entra al catálogo (sección Álbumes)
    F->>VM: observa uiState
    VM->>VM: uiState = Loading
    VM->>R: getAlbums()
    R->>SA: getAlbums()
    SA->>API: getAlbums()
    API->>B: GET /albums
    B-->>API: JSON con los álbumes
    API-->>SA: lista de AlbumDto
    SA-->>R: lista de Album
    R-->>VM: Result.success
    VM-->>F: uiState = Success, Empty o Error
    F-->>U: lista de álbumes, mensaje de vacío o error con Reintentar
```

Si la red falla, `AlbumRepository` captura el error y devuelve `Result.failure` con un mensaje claro. El ViewModel lo convierte en el estado `Error` y la pantalla muestra el botón Reintentar.

## 7. Qué clases hacen cada historia

| Historia | Pantalla | Clases principales | Ruta de la API | Estado |
|---|---|---|---|---|
| HU01 – Consultar el catálogo de álbumes | Catálogo de álbumes (cargando, vacío, error y lista) | `AlbumListFragment`, `AlbumAdapter`, `AlbumListViewModel`, `AlbumRepository`, `AlbumServiceAdapter` | `GET /albums` | Implementada |
| HU02 – Detalle de un álbum | Detalle del álbum (cargando, error y datos) | `AlbumDetailFragment`, `AlbumDetailViewModel` y el método `getAlbum(id)` de cada capa | `GET /albums/{id}` | Semana 4 |
| Configuración base | Selección de rol | `RoleSelectionFragment`, `SessionViewModel`, `UserRole` | No usa la API | Implementada |

## 8. Estados de las pantallas

Cada pantalla de datos tiene una lista cerrada de estados. Así sabemos exactamente qué puede mostrar y es más fácil probarla.

| Estado | Cuándo ocurre | Qué se ve |
|---|---|---|
| `Loading` | Al abrir la pantalla o al pulsar Reintentar | Tarjetas grises de carga |
| `Success` | La API responde con al menos un álbum | La lista de álbumes |
| `Empty` | La API responde con una lista vacía | El mensaje «Aún no hay álbumes» |
| `Error` | No hay conexión o el servidor falla | El mensaje «No pudimos cargar los álbumes» y el botón Reintentar |

## 9. Configuración

- La dirección del backend (`BASE_URL`) está en `app/build.gradle.kts` y se usa en el código como `BuildConfig.BASE_URL`. Para el emulador es `http://10.0.2.2:3000/`. En un celular físico se usa la IP del computador donde corre el backend.
- La app permite conexiones HTTP sin cifrar solo para el backend de desarrollo (archivo `network_security_config.xml`).
- La versión mínima de Android es la 21 (`minSdk = 21`). Las demás versiones están en `app/build.gradle.kts`.

## 10. Qué viene después

| Sprint | Cambios en la arquitectura |
|---|---|
| Sprint 2 | Repositories y adapters de artistas y coleccionistas. Sus pantallas de listado y detalle siguen el mismo patrón que los álbumes |
| Sprint 3 | Las operaciones `POST` para crear un álbum y agregar tracks, con los formularios y sus validaciones en el ViewModel. El rol de coleccionista empezará a habilitar esas acciones |
