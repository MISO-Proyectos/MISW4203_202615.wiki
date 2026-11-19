# Diseño arquitectónico · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** ✏️

Esta página continúa el [diseño del Sprint 2](Diseno-Arquitectonico-Sprint-2) y lo amplía a las historias de creación y registro del coleccionista (HU07 a HU11), para cubrir las once historias de la app.

> **Estado del diseño.** ✏️

## 1. Decisiones principales

Se mantienen todas las decisiones del [Sprint 1](Diseno-Arquitectonico) y del [Sprint 2](Diseno-Arquitectonico-Sprint-2#1-decisiones-principales). Se agregan:

| Tema | Qué elegimos | Por qué | Estado |
|---|---|---|---|
| Identificación del coleccionista | Sin inicio de sesión: en HU09, HU10 y HU11 el coleccionista se elige en un campo del formulario (lista de `GET /collectors`) | El enunciado pide no incluir login y el backend no maneja autenticación | Base común en el PR #119 |
| Campo de coleccionista reutilizable | `include_collector_field.xml` y `CollectorFieldBinder` (lista sin filtro, error de carga con reintentar) | HU09, HU10 y HU11 piden el mismo campo; así se escribe una sola vez y se ve igual | Base común en el PR #119 |
| Datos de prueba E2E | `BackendFixtures`: cada prueba crea por la API su propio álbum y coleccionista con nombre único | No cambiar los datos por defecto que usan las pruebas de HU02, HU05 y HU06 | Base común en el PR #119 |
| Acciones del coleccionista | ✏️ | ✏️ | ✏️ |
| Envío de datos | ✏️ | ✏️ | ✏️ |
| Validación de formularios | ✏️ | ✏️ | ✏️ |
| Caché después de crear o registrar | ✏️ | ✏️ | ✏️ |
| Accesibilidad | ✏️ | ✏️ | ✏️ |
| ✏️ | ✏️ | ✏️ | ✏️ |

## 2. Las capas

| Capa | Para qué sirve | Clases (Sprint 1 a Sprint 3) |
|---|---|---|
| **View** | Dibuja la pantalla y avisa lo que hace el usuario | ✏️ |
| **ViewModel** | Guarda el estado de la pantalla, valida y pide los datos | ✏️ |
| **Repository** | Único lugar al que los ViewModel piden datos; caché en memoria; traduce errores | ✏️ |
| **Service Adapter** | Llama a la API REST y convierte el JSON en modelos | ✏️ |
| **Model** | Los objetos que usa toda la app | ✏️ |
| **Configuración** | Arma las piezas y las comparte | ✏️ |

Cada capa solo conoce a la que tiene debajo: **View → ViewModel → Repository → Service Adapter → API**.

## 3. Diagrama de paquetes

✏️

## 4. Diagrama de componentes

✏️

### Rutas de la API por historia

| Historia | Ruta | Cuerpo que se envía | Respuesta usada |
|---|---|---|---|
| HU01 | `GET /albums` | – | ✏️ |
| HU02 | `GET /albums/{id}` | – | ✏️ |
| HU03 | `GET /musicians` y `GET /bands` | – | ✏️ |
| HU04 | `GET /musicians/{id}` o `GET /bands/{id}` | – | ✏️ |
| HU05 | `GET /collectors` | – | ✏️ |
| HU06 | `GET /collectors/{id}` y `GET /collectors/{id}/albums` | – | ✏️ |
| HU07 | `POST /albums` | ✏️ | ✏️ |
| HU08 | `POST /albums/{id}/tracks` | ✏️ | ✏️ |
| HU09 | `GET /collectors` y `POST /albums/{id}/comments` | `{"description": "...", "rating": 4, "collector": {"id": 100}}` (la app exige `rating` de 1 a 5; el backend acepta de 0 a 5) | Comentario creado (`id`, `description`, `rating`, `collector`...); la app solo usa `id`, `description` y `rating`. El backend responde 404 si no existe el álbum o el coleccionista |
| HU10 | `GET /collectors`, `GET /collectors/{id}/performers` (revisa si el artista ya es favorito) y `POST /collectors/{id}/musicians/{id}` o `POST /collectors/{id}/bands/{id}` | Ninguno: el id del coleccionista y el del artista van en la ruta | El artista guardado (200); la app solo comprueba que sea 2xx y el favorito se ve después en el detalle del coleccionista (HU06). Las dos rutas llaman al mismo método del backend, que responde 404 si no existe el coleccionista o el artista y no valida el duplicado |
| HU11 | `GET /collectors`, `GET /collectors/{id}/albums` (revisa si el álbum ya está) y `POST /collectors/{id}/albums/{id}` | `{"price": 35000, "status": "Active"}` (`status` es `Active` o `Inactive`) | Relación guardada (`id`, `price`, `status`, `album`, `collector`); la app solo comprueba que sea 2xx. El backend responde 404 si no existe el coleccionista o el álbum |

## 5. Diagramas de clases

### 5.1 HU01 a HU06 – Consultas (implementadas)

Los diagramas están en el [diseño del Sprint 1](Diseno-Arquitectonico#5-diagrama-de-clases) y en el [diseño del Sprint 2](Diseno-Arquitectonico-Sprint-2#5-diagramas-de-clases). Cambios en este sprint:

✏️

### 5.2 HU07 – Crear un álbum (responsable: ✏️ · estado: ✏️)

✏️

### 5.3 HU08 – Asociar tracks a un álbum (responsable: ✏️ · estado: ✏️)

✏️

### 5.4 HU09 – Comentar un álbum (responsable: `EduardVillamilUA` · estado: En PR #121)

Antes de este sprint el detalle comentaba con un diálogo (PR #117); ahora es una pantalla propia, igual que HU08 y HU11. El detalle no se cachea, así que `AlbumRepository.addComment` no invalida nada: el detalle vuelve a pedir el álbum con `loadAlbum()` y ya trae el comentario. El campo Coleccionista es el común de la base (`include_collector_field.xml` y `CollectorFieldBinder`, PR #119).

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

### 5.5 HU10 – Agregar artistas favoritos (responsable: @jframirezp · estado: Implementada, en revisión)

La HU10 está implementada en tres ramas con su pull request abierto: la capa de datos (`feature/HU10-T1-capa-datos-favoritos`), el formulario (`feature/HU10-T2-formulario-favoritos`) y las pruebas (`feature/HU10-T3-pruebas`). Usa la base común de los formularios que ya está en `develop` (PR #119, sección 1): `include_collector_field.xml`, `CollectorFieldBinder` y `UserRole.canAddFavorites`. La pantalla está en el paquete `ui/artists/favorite`: `AddFavoriteArtistFragment`, `AddFavoriteArtistViewModel`, `AddFavoriteArtistUiState` y `FavoriteFormValidator`.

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

### 5.6 HU11 – Agregar álbum a coleccionista (responsable: `EduardVillamilUA` · estado: En PR #120)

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

✏️

## 7. Qué clases hacen cada historia

| Historia | Pantalla | Clases principales | Ruta de la API | Responsable | Estado |
|---|---|---|---|---|---|
| HU01 – Catálogo de álbumes | Catálogo | `AlbumListFragment`, `AlbumAdapter`, `AlbumListViewModel`, `AlbumRepository`, `AlbumServiceAdapter` | `GET /albums` | Sprint 1 | Implementada |
| HU02 – Detalle de álbum | Detalle | `AlbumDetailFragment`, `AlbumDetailViewModel` y `getAlbum(id)` | `GET /albums/{id}` | Sprint 1 | Implementada |
| HU03 – Listado de artistas | Artistas | `ArtistListFragment`, `ArtistAdapter`, `ArtistCountAdapter`, `ArtistListViewModel`, `ArtistRepository`, `ArtistServiceAdapter` | `GET /musicians`, `GET /bands` | @sguerrero3 | Implementada |
| HU04 – Detalle de artista | Detalle de artista | `ArtistDetailFragment`, `ArtistDetailViewModel`, `ArtistDetailFormatter` y `getArtistDetail(id, type)` | `GET /musicians/{id}`, `GET /bands/{id}` | @fredy-alberto-varonguzman | Implementada |
| HU05 – Listado de coleccionistas | Coleccionistas | `CollectorListFragment`, `CollectorAdapter`, `CollectorCountAdapter`, `CollectorListViewModel`, `CollectorRepository`, `CollectorServiceAdapter` | `GET /collectors` | @EduardVillamilUA | Implementada |
| HU06 – Detalle de coleccionista | Detalle de coleccionista | `CollectorDetailFragment`, `CollectorDetailViewModel`, `CollectorDetailFormatter` y `getCollector(id)` | `GET /collectors/{id}`, `GET /collectors/{id}/albums` | @jframirezp | Implementada |
| HU07 – Crear un álbum | ✏️ | ✏️ | `POST /albums` | ✏️ | ✏️ |
| HU08 – Asociar tracks a un álbum | ✏️ | ✏️ | `POST /albums/{id}/tracks` | ✏️ | ✏️ |
| HU09 – Comentar un álbum | Comentar álbum (se abre desde el detalle del álbum) | `AddCommentFragment`, `AddCommentViewModel`, `AddCommentUiState`, `CommentFormValidator`, `CollectorFieldBinder`, `AlbumRepository.addComment`, `AlbumServiceAdapter.addComment`, `CommentCreateDto`, `NewComment` | `GET /collectors`, `POST /albums/{id}/comments` | @EduardVillamilUA | En PR #121 |
| HU10 – Agregar artistas favoritos | Agregar a favoritos (desde el detalle del artista) | `ArtistDetailFragment`, `AddFavoriteArtistFragment`, `AddFavoriteArtistViewModel`, `AddFavoriteArtistUiState`, `FavoriteFormValidator`, `CollectorFieldBinder` (existente), `CollectorRepository.addFavoriteArtist`, `CollectorServiceAdapter` (`getFavoriteArtistIds` y `addFavoriteArtist`), `FavoriteResult` | `GET /collectors/{id}/performers`, `POST /collectors/{id}/musicians/{id}`, `POST /collectors/{id}/bands/{id}` | @jframirezp | Implementada, en revisión |
| HU11 – Agregar álbum a coleccionista | Agregar a colección (se abre desde el detalle del álbum) | `AddToCollectionFragment`, `AddToCollectionViewModel`, `AddToCollectionUiState`, `CollectionFormValidator`, `CollectorFieldBinder`, `CollectorRepository.addAlbumToCollector`, `CollectorServiceAdapter`, `CollectorAlbumCreateDto`, `CollectorAlbumStatus`, `CollectionResult` | `GET /collectors/{id}/albums`, `POST /collectors/{id}/albums/{id}` | @EduardVillamilUA | En PR #120 |

## 8. Estados de las pantallas

Los estados de las pantallas de consulta (HU01 a HU06) están en el [diseño del Sprint 2](Diseno-Arquitectonico-Sprint-2#8-estados-de-las-pantallas). Los formularios tienen estos estados:

| Pantalla | Editando | Error de validación | Guardando | Éxito | Error al guardar |
|---|---|---|---|---|---|
| Crear álbum (HU07) | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| Agregar track (HU08) | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| Comentar álbum (HU09) | Tarjeta del álbum y campos Coleccionista, Calificación (estrellas) y Comentario con contador | Aviso «Completa los campos obligatorios para guardar.» y errores «Selecciona un coleccionista», «Elige una calificación» y «Escribe tu comentario» | Campos y botones bloqueados y barra de progreso | Vuelve al detalle, que se recarga con el comentario nuevo, y muestra el aviso «Comentario publicado» | Aviso con el error y se conservan los datos; si no cargan los coleccionistas, el campo lo dice y deja reintentar |
| Agregar a favoritos (HU10) | Tarjeta del artista y campo Coleccionista; «Agregar a favoritos» habilitado | Aviso «Completa los campos obligatorios para guardar.» y error en el campo Coleccionista; no se envía | Campo y botones bloqueados y barra de progreso | Vuelve al detalle del artista y este muestra el aviso «<artista> ahora es favorito de <coleccionista>» | Ya es favorito: error en el campo Coleccionista y no se envía; sin red o error del servidor: aviso y se conserva lo elegido; si no cargan los coleccionistas, el campo lo dice y deja reintentar |
| Agregar a colección (HU11) | Tarjeta del álbum y campos Coleccionista, Precio y Estado | Aviso «Completa los campos obligatorios para guardar.» y errores en cada campo; si el álbum ya está, error en Coleccionista | Campos y botones bloqueados y barra de progreso | Vuelve al detalle con el aviso «<álbum> se agregó a la colección de <coleccionista>» | Aviso con el error y se conservan los datos; si no cargan los coleccionistas, el campo lo dice y deja reintentar |

## 9. Diseño para el desempeño y la accesibilidad

Lo implementado se detalla con evidencia en [Micro-optimizaciones y buenas prácticas · Sprint 3](Micro-optimizaciones-Sprint-3), se mide en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) y la accesibilidad se revisa en [Accesibilidad](Accesibilidad).

### 9.1 Hilos y corrutinas (evitar ANR)

| Práctica | Dónde | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Las llamadas de red son `suspend` | `BackendApi` | | | | | | | | | ✅ | | ✅ |
| Las corrutinas se lanzan en `viewModelScope` | ViewModels | | | | | | | | | ✅ | | ✅ |
| La conversión DTO → modelo se hace con `withContext(dispatcher)` | Service Adapters | | | | | | | | | ✅ | | ✅ |
| `safeCall` corre en el despachador inyectado | Repositories | | | | | | | | | ✅ | | ✅ |
| `CancellationException` se vuelve a lanzar | `safeCall` | | | | | | | | | ✅ | | ✅ |
| La UI se recolecta con `repeatOnLifecycle(STARTED)` | Fragments | | | | | | | | | ✅ | | ✅ |
| El botón de guardar se deshabilita mientras se envía (sin envíos dobles) | Formularios | – | – | – | – | – | – | | | ✅ | | ✅ |
| `StrictMode` en *debug* no reporta violaciones en el hilo principal | `VinilosApplication` | | | | | | | | | | | |
| ✏️ | | | | | | | | | | | | |

### 9.2 Memoria

| Práctica | Dónde | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ListAdapter` con `DiffUtil` | Adapters de los listados | | | | | | | | | | | |
| `_binding = null` en `onDestroyView` | Fragments | | | | | | | | | ✅ | | ✅ |
| Glide con tamaño ajustado y `clear` al reciclar | Adapters y fragments | | | | | | | | | ✅ | | ✅ |
| Sin referencias a `Context` de actividad en ViewModels o repositorios | Todas | | | | | | | | | ✅ | | ✅ |
| El estado del formulario sobrevive a la rotación sin duplicar datos | ViewModels de los formularios | – | – | – | – | – | – | | | ✅ | | ✅ |
| Caché invalidada después de crear o registrar | Repositories | | | | | | | | | – | | |
| Sin fugas tras el recorrido | *debug* | | | | | | | | | | | |
| ✏️ | | | | | | | | | | | | |

### 9.3 Accesibilidad

| Práctica | Dónde | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Imágenes con `contentDescription` o marcadas como decorativas | Layouts y adapters | | | | | | | | | ✅ | | ✅ |
| Campos con etiqueta y errores anunciados | Formularios | – | – | – | – | – | – | | | ✅ | | ✅ |
| Áreas táctiles de mínimo 48 dp | Layouts | | | | | | | | | ✅ | | |
| Contraste de mínimo 4.5:1 | `colors.xml` y temas | | | | | | | | | | | |
| Títulos marcados como encabezado | Layouts | | | | | | | | | ✅ | | ✅ |
| Estados anunciados (live region) | Fragments | | | | | | | | | ✅ | | ✅ |
| ✏️ | | | | | | | | | | | | |

## 10. Configuración

- `BASE_URL`: se lee de `vinilos.baseUrl` en `local.properties` (no versionado); sin esa línea se usa `http://10.0.2.2:3000/`. El procedimiento está en el README.
- `minSdk = 21`, `targetSdk = 37`.
- ✏️

## 11. Coherencia entre el diseño y el código

| Elemento del diseño | Clase o archivo en el código | Verificado por | Commit o PR | Fecha |
|---|---|---|---|---|
| Diagrama de paquetes | ✏️ | ✏️ | ✏️ | ✏️ |
| Diagrama de componentes | ✏️ | ✏️ | ✏️ | ✏️ |
| Clases de HU07 | ✏️ | ✏️ | ✏️ | ✏️ |
| Clases de HU08 | ✏️ | ✏️ | ✏️ | ✏️ |
| Clases de HU09 | `ui/albums/comments/` (`AddCommentFragment`, `AddCommentViewModel`, `AddCommentUiState`, `CommentFormValidator`), `AlbumRepository.addComment`, `AlbumServiceAdapter.addComment`, `CommentCreateDto`, `NewComment` | `testDebugUnitTest` (`AddCommentViewModelTest`, `CommentFormValidatorTest`, `AlbumAddCommentTest`) | PR #121 | 2026-11-18 |
| Clases de HU10 | `ui/artists/favorite/` (`AddFavoriteArtistFragment`, `AddFavoriteArtistViewModel`, `AddFavoriteArtistUiState`, `FavoriteFormValidator`), `ArtistDetailFragment`, `CollectorRepository`, `CollectorServiceAdapter`, `BackendApi`, `FavoriteResult` | Lectura del código de `feature/HU10-T3-pruebas`; `testDebugUnitTest` (`AddFavoriteArtistViewModelTest`, `FavoriteFormValidatorTest`, `CollectorRepositoryTest`, `CollectorServiceAdapterTest`) y `AddFavoriteArtistE2ETest` | ✏️ | 2026-11-19 |
| Clases de HU11 | `ui/albums/collection/` (`AddToCollectionFragment`, `AddToCollectionViewModel`, `AddToCollectionUiState`, `CollectionFormValidator`), `CollectorRepository`, `CollectorServiceAdapter`, `CollectorAlbumCreateDto`, `CollectorAlbumStatus`, `CollectionResult` | `testDebugUnitTest` (`AddToCollectionViewModelTest`, `CollectionFormValidatorTest`, `CollectorRepositoryTest`, `CollectorServiceAdapterTest`) | PR #120 | 2026-11-18 |
