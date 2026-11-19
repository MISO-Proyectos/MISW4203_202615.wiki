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
| HU10 | `GET /collectors` y `POST /collectors/{id}/musicians/{id}` o `POST /collectors/{id}/bands/{id}` | ✏️ | ✏️ |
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

### 5.5 HU10 – Agregar artistas favoritos (responsable: ✏️ · estado: ✏️)

✏️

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
| HU10 – Agregar artistas favoritos | ✏️ | ✏️ | `POST /collectors/{id}/musicians/{id}`, `POST /collectors/{id}/bands/{id}` | ✏️ | ✏️ |
| HU11 – Agregar álbum a coleccionista | Agregar a colección (se abre desde el detalle del álbum) | `AddToCollectionFragment`, `AddToCollectionViewModel`, `AddToCollectionUiState`, `CollectionFormValidator`, `CollectorFieldBinder`, `CollectorRepository.addAlbumToCollector`, `CollectorServiceAdapter`, `CollectorAlbumCreateDto`, `CollectorAlbumStatus`, `CollectionResult` | `GET /collectors/{id}/albums`, `POST /collectors/{id}/albums/{id}` | @EduardVillamilUA | En PR #120 |

## 8. Estados de las pantallas

Los estados de las pantallas de consulta (HU01 a HU06) están en el [diseño del Sprint 2](Diseno-Arquitectonico-Sprint-2#8-estados-de-las-pantallas). Los formularios tienen estos estados:

| Pantalla | Editando | Error de validación | Guardando | Éxito | Error al guardar |
|---|---|---|---|---|---|
| Crear álbum (HU07) | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| Agregar track (HU08) | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| Comentar álbum (HU09) | Tarjeta del álbum y campos Coleccionista, Calificación (estrellas) y Comentario con contador | Aviso «Completa los campos obligatorios para guardar.» y errores «Selecciona un coleccionista», «Elige una calificación» y «Escribe tu comentario» | Campos y botones bloqueados y barra de progreso | Vuelve al detalle, que se recarga con el comentario nuevo, y muestra el aviso «Comentario publicado» | Aviso con el error y se conservan los datos; si no cargan los coleccionistas, el campo lo dice y deja reintentar |
| Agregar a favoritos (HU10) | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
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
| Clases de HU10 | ✏️ | ✏️ | ✏️ | ✏️ |
| Clases de HU11 | `ui/albums/collection/` (`AddToCollectionFragment`, `AddToCollectionViewModel`, `AddToCollectionUiState`, `CollectionFormValidator`), `CollectorRepository`, `CollectorServiceAdapter`, `CollectorAlbumCreateDto`, `CollectorAlbumStatus`, `CollectionResult` | `testDebugUnitTest` (`AddToCollectionViewModelTest`, `CollectionFormValidatorTest`, `CollectorRepositoryTest`, `CollectorServiceAdapterTest`) | PR #120 | 2026-11-18 |
