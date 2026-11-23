# Estrategia de pruebas · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3 (Sprint 3)**
**Responsable de esta página:** Eduard (consolidación); cada responsable, el inventario de su historia · **Última actualización:** 22 de noviembre de 2026

Esta estrategia continúa la del [Sprint 2](Estrategia-de-Pruebas-Sprint-2) y conserva su estructura. En este sprint hay cinco frentes:

1. **Probar las funcionalidades nuevas** (HU07 a HU11).
2. **Asegurar que no se inyectan daños colaterales** en lo que ya funciona (regresión de HU01 a HU06, rol y navegación).
3. **Perfilar el desempeño** de la app en diferentes dispositivos (detalle en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)).
4. **Pruebas de reconocimiento**, aleatorias y de exploración sistemática (detalle en [Pruebas de reconocimiento](Pruebas-de-Reconocimiento)).
5. **Revisión de accesibilidad** (detalle en [Accesibilidad](Accesibilidad)).

---

## 1. Aplicación bajo pruebas

### 1.1 Nombre y versión

| Dato | Valor |
|---|---|
| Aplicación | Vinilos (app móvil Android) |
| Versión | 3.0.0 (se publica al cerrar el Sprint 3). Versión anterior: 2.0.0 |
| Sistema con el que se conecta | Backend REST BackVynils, en el computador de cada integrante |
| Versión mínima de Android | 5.0 Lollipop (API 21) |

### 1.2 Funcionalidades a probar

**Criterio de prioridad:** *Alta* si la historia es nueva o si la pantalla escribe datos o muestra lo que otras historias escriben (un fallo ahí daña otras funciones); *Media* si es una consulta con un cambio puntual en el sprint (un botón o un aviso); *Baja* si es una consulta sin cambios de lógica (solo accesibilidad).

Las historias nuevas (F7 a F11) se prueban con E2E y aceptación; las de consulta (F1 a F6) y F12 con regresión. Todas pasan además por desempeño, reconocimiento y accesibilidad.

| ID | Funcionalidad | Qué permite | Prioridad | Tipo de prueba en el sprint |
|---|---|---|---|---|
| F1 | HU01 – Catálogo de álbumes | Ver la lista de álbumes y sus estados | Media (botón «Agregar álbum» y recarga al crear) | Regresión; desempeño, reconocimiento y accesibilidad |
| F2 | HU02 – Detalle de un álbum | Ver la información completa de un álbum | Alta (tres botones nuevos y avisos; muestra tracks y comentarios que escriben HU08 y HU09) | Regresión; desempeño, reconocimiento y accesibilidad |
| F3 | HU03 – Listado de artistas | Ver músicos y bandas | Baja | Regresión; desempeño, reconocimiento y accesibilidad |
| F4 | HU04 – Detalle de un artista | Ver la información y los álbumes de un artista | Media (botón «Agregar a favoritos» y aviso) | Regresión; desempeño, reconocimiento y accesibilidad |
| F5 | HU05 – Listado de coleccionistas | Ver los coleccionistas | Baja | Regresión; desempeño, reconocimiento y accesibilidad |
| F6 | HU06 – Detalle de un coleccionista | Ver colección, favoritos y comentarios | Alta (muestra lo que registran HU10 y HU11) | Regresión; desempeño, reconocimiento y accesibilidad |
| F7 | HU07 – Crear un álbum | Agregar un álbum al catálogo | Alta | E2E y aceptación, con unitarias; desempeño, reconocimiento y accesibilidad |
| F8 | HU08 – Asociar tracks a un álbum | Agregar un track a un álbum | Alta | E2E y aceptación, con unitarias; desempeño, reconocimiento y accesibilidad |
| F9 | HU09 – Comentar un álbum | Publicar un comentario con calificación | Alta | E2E y aceptación, con unitarias; desempeño, reconocimiento y accesibilidad |
| F10 | HU10 – Agregar artistas favoritos | Agregar un artista a los favoritos de un coleccionista | Alta | E2E y aceptación, con unitarias; desempeño, reconocimiento y accesibilidad |
| F11 | HU11 – Agregar álbum a coleccionista | Agregar un álbum a la colección con precio y estado | Alta | E2E y aceptación, con unitarias; desempeño, reconocimiento y accesibilidad |
| F12 | Selección de rol y navegación | Entrar como visitante o coleccionista y moverse entre secciones | Alta (de ella dependen los permisos de las cinco acciones) | Regresión; desempeño, reconocimiento y accesibilidad |

### 1.3 Arquitectura

Ver [Diseño arquitectónico · Sprint 3](Diseno-Arquitectonico-Sprint-3).

### 1.4 Diagrama de contexto

```mermaid
flowchart LR
    usuario(["Usuario<br/>visitante o coleccionista"])
    subgraph dispositivos["Emuladores y dispositivos"]
        emu22["Emulador API 22<br/>Lollipop-22"]
        emu37["Emulador API 37<br/>Reciente-GPS"]
        dev["D1 (físico), D2 y D3 (emuladores)"]
    end
    app["App Vinilos<br/>Android, minSdk 21"]
    backend["Backend REST BackVynils<br/>NestJS y PostgreSQL 16 en Docker<br/>localhost:3000, 10.0.2.2:3000 desde el emulador"]
    imagenes["Servidores de imágenes<br/>portadas y fotos"]
    pruebas["Herramientas de prueba<br/>Espresso, ATF, Monkey, Droidbot,<br/>Profiler, LeakCanary y Lint"]

    usuario --> app
    app -->|corre en| dispositivos
    app -->|HTTP JSON| backend
    app -->|HTTP| imagenes
    pruebas -.ejercitan.-> app
    pruebas -.BackendFixtures y datos por defecto.-> backend
```

### 1.5 Modelo de datos usado en el sprint

Entidades del backend (BackVynils) que usan las historias del sprint:

```mermaid
erDiagram
    ALBUM ||--o{ TRACK : "tiene (HU08)"
    ALBUM ||--o{ COMMENT : "recibe (HU09)"
    COLLECTOR ||--o{ COMMENT : "escribe (HU09)"
    ALBUM ||--o{ COLLECTOR_ALBUM : "está en"
    COLLECTOR ||--o{ COLLECTOR_ALBUM : "colecciona (HU11)"
    PERFORMER }o--o{ ALBUM : "interpreta"
    COLLECTOR }o--o{ PERFORMER : "favoritos (HU10)"
    PERFORMER ||--o| MUSICIAN : "es"
    PERFORMER ||--o| BAND : "es"
    BAND ||--o{ MUSICIAN : "integrantes"

    ALBUM {
        int id
        string name
        string cover
        date releaseDate
        string description
        enum genre
        enum recordLabel
    }
    TRACK {
        int id
        string name
        string duration
    }
    COMMENT {
        int id
        string description
        int rating
    }
    COLLECTOR {
        int id
        string name
        string telephone
        string email
    }
    COLLECTOR_ALBUM {
        int id
        int price
        enum status
    }
    PERFORMER {
        int id
        string name
        string image
        string description
    }
    MUSICIAN {
        date birthDate
    }
    BAND {
        date creationDate
    }
```

El género acepta Classical, Salsa, Rock y Folk; el sello, Sony Music, EMI, Discos Fuentes, Elektra y Fania Records; el estado de una colección, Active e Inactive. El backend no valida duplicados: se puede agregar dos veces el mismo álbum a una colección o el mismo artista a los favoritos, por eso la app lo comprueba antes de enviar (HU10 y HU11). Tampoco restringe la calificación a 1 a 5 (acepta de 0 a 5), pero la app sí.

### 1.6 Modelo de la interfaz

Grafo de navegación real (`res/navigation/nav_graph.xml`). Las secciones de la barra inferior son Álbumes, Artistas y Coleccionistas; las pantallas de formulario ocultan la barra inferior y muestran la «X».

```mermaid
flowchart TB
    rol["Selección de rol<br/>(inicio)"]
    subgraph albumes["Álbumes"]
        catalogo["Catálogo<br/>HU01"]
        detalle["Detalle del álbum<br/>HU02"]
        crear["Agregar álbum<br/>HU07"]
        track["Agregar track<br/>HU08"]
        comentar["Comentar álbum<br/>HU09"]
        coleccion["Agregar a colección<br/>HU11"]
    end
    subgraph artistas["Artistas"]
        listaArt["Listado de artistas<br/>HU03"]
        detalleArt["Detalle del artista<br/>HU04"]
        favorito["Agregar a favoritos<br/>HU10"]
    end
    subgraph coleccionistas["Coleccionistas"]
        listaCol["Listado de coleccionistas<br/>HU05"]
        detalleCol["Detalle del coleccionista<br/>HU06"]
    end
    rol -->|elige rol| catalogo
    catalogo --> detalle
    catalogo -->|solo coleccionista| crear
    detalle -->|solo coleccionista| track
    detalle -->|solo coleccionista| comentar
    detalle -->|solo coleccionista| coleccion
    listaArt --> detalleArt
    detalleArt --> detalle
    detalleArt -->|solo coleccionista| favorito
    listaCol --> detalleCol
    detalleCol --> detalle
    catalogo <-.barra inferior.-> listaArt
    listaArt <-.barra inferior.-> listaCol
    catalogo <-.barra inferior.-> listaCol
    crear -.vuelve con aviso.-> catalogo
    track -.vuelve con aviso.-> detalle
    comentar -.vuelve con aviso.-> detalle
    coleccion -.vuelve con aviso.-> detalle
    favorito -.vuelve con aviso.-> detalleArt
```

Desde cualquier pantalla se puede volver a elegir el rol (acción global `action_global_roleSelection`, que borra la pila).

## 2. Contexto de la estrategia

### 2.1 Objetivos

| ID | Objetivo | Cómo lo medimos | Fecha |
|---|---|---|---|
| OBJ-01 | Comprobar que HU07 a HU11 cumplen sus criterios de aceptación | Las 48 E2E de HU07 a HU11 (CP-HU07-01 a 10, CP-HU08-01 a 09, CP-HU09-01 a 08, CP-HU10-01 a 10 y CP-HU11-01 a 11) pasan en API 22 y API 37, y otra persona revisa cada historia contra sus criterios | Implementación: viernes 20 de noviembre. Corrida completa: semana 8 (antes del 29 de noviembre) |
| OBJ-02 | Que los cambios del sprint no rompan HU01 a HU06, rol ni navegación | Las 37 E2E de HU01 a HU06 y del rol siguen en verde en API 22 y API 37 con el backend recién creado (en `v2.0.0` pasaron 37 de 37) | Regresión de la semana 8 (antes del 29 de noviembre) |
| OBJ-03 | Conocer el consumo de recursos de las historias y comprobar que no hay ANR ni fugas | Cero ANR y cero fugas de LeakCanary en el recorrido de HU01 a HU11; una medición de CPU, memoria y tiempo por historia en D1, D2 y D3 ([Perfilamiento](Perfilamiento-Sprint-3)); sin violaciones de `StrictMode` en *debug* | Semana 8 (antes del 29 de noviembre) |
| OBJ-04 | La app funciona desde la versión mínima de Android y en distintos dispositivos | Suite E2E completa verde en el emulador API 22 y en el API 37, y recorrido de las 11 historias en D1, D2 y D3 | Semana 8 (antes del 29 de noviembre) |
| OBJ-05 | Encontrar fallas no previstas con pruebas de reconocimiento | Monkey: tres corridas de 5000 eventos con semillas distintas en D1, D2 y D3 (REC-01 a REC-03); ripper en API 37 y en API 22 (REC-04 y REC-05); cada cierre o ANR queda como issue `bug` | Se planea el lunes 23 de noviembre (18:00) y se ejecuta en la semana 8 |
| OBJ-06 | La app es accesible | Cero hallazgos abiertos del Accessibility Scanner y de ATF en las 11 historias, y un recorrido con TalkBack de cada flujo ([Accesibilidad](Accesibilidad)). A11Y-13 (#127, PR #152) y A11Y-30 (#136, PR #153) ya están corregidos, integrados y verificados (21/11) | Sábado 21 y domingo 22 de noviembre |
| OBJ-07 | Cubrir con pruebas unitarias la lógica nueva | 286 pruebas unitarias de JVM en verde con `testDebugUnitTest`, incluidos los validadores y ViewModels de HU07 a HU11 | Antes de cada PR; 286 de 286 el 20 de noviembre |
| OBJ-08 | Defectos controlados | Todos los issues `bug` del sprint tienen severidad, historia y PR que los corrige, y al cierre no queda ninguno de severidad Crítica o Alta abierto. Hoy hay 4 y 0 abiertos: #127 (PR #152), #136 (PR #153), #140 (PR #141) y #143 (PR #144 y #149), todos cerrados | 29 de noviembre |

### 2.2 Duración

| Dato | Valor |
|---|---|
| Inicio | 16 de noviembre de 2026 |
| Fin | 29 de noviembre de 2026 |
| Corte de la semana 7 | 22 de noviembre de 2026, 11:59 p. m. (estrategia y diseño en la wiki) |

### 2.3 Presupuesto de pruebas

#### Recursos humanos

Horas estimadas de [Sprint 3, secciones 4.1 a 4.3](Sprint-3#43-carga-del-sprint-por-integrante). Las revisiones son las registradas en GitHub en los PR del sprint (#80 y #116 en adelante).

| Integrante | Historias | Pruebas | Accesibilidad | Reconocimiento | Perfilamiento | Total estimado | Revisiones registradas en GitHub |
|---|---|---|---|---|---|---|---|
| @EduardVillamilUA | HU11 (#91; tareas #92 a #94), 13 h, y la pantalla de HU09 (PR #121) | HU11-T3 (#94), 4 h; consolidación de la estrategia, 5 h; regresión y release (S3-T10), 6 h; defectos #140 y #143 | 9 h: HU05 (#100), HU11 (#106) y el reporte (#108) | 9 h: Monkey en D1 (#110), ripper en la versión reciente (#113) y resultados (#115) | D1, 6 h | 62 h | #116 a #118, #123, #124, #137 y #145 a #147 |
| @sguerrero3 | HU07 y HU08 (#7 y #8; tareas #30 a #37), 40 h | HU07-T5 (#34), 5 h, y HU08-T3 (#37), 4 h | 12 h: HU01 (#96), HU02 (#97) y HU03 (#98), 2 h cada una; HU07 (#102) y HU08 (#103), 3 h cada una | 2 h: Monkey en D3 (#112) | D3, 6 h | 64 h | – |
| @fredy-alberto-varonguzman | HU09 (#83; tareas #84 a #86), 13 h | HU09-T3 (#86), 4 h | 5 h: HU04 (#99), 2 h, y HU09 (#104), 3 h | 2 h: Monkey en D2 (#111) | D2, 6 h | 30 h | #142, #144 a #146 y #148 a #154 |
| @jframirezp | HU10 (#87; tareas #88 a #90), 12 h | HU10-T3 (#90), 4 h | 5 h: HU06 (#101) y HU10 (#105), 3 h entre las dos, y rol y navegación (#107), 2 h | 4 h: ripper en API 22 (#114) | – | 25 h | #80, #119 a #121, #135, #139 y #141 |

El total de cada integrante incluye también la coevaluación, la retrospectiva, las actas y las micro-optimizaciones que aparecen en el detalle de las transversales de la sección 4.3 de Sprint 3.

#### Recursos computacionales

| Recurso | Para qué lo usamos |
|---|---|
| 4 computadores personales | Android Studio, backend y emuladores |
| Emulador «Lollipop» (API 22) | Versión mínima y regresión |
| Emulador reciente | Pruebas del día a día |
| 3 dispositivos (D1, D2 y D3) | Perfilamiento, compatibilidad y reconocimiento |
| Android Studio Profiler | Perfilamiento |
| Android Lint | Micro-optimizaciones y avisos de accesibilidad |
| Monkey (`adb shell monkey`) | Pruebas aleatorias |
| Droidbot (ripper) | Exploración sistemática: REC-04 en la versión reciente (#113) y REC-05 en API 22 (#114); lo dicen los dos issues |
| Accessibility Scanner | Revisión de accesibilidad |
| Accessibility Test Framework (`espresso-accessibility` 3.7.0) | `revisarAccesibilidad()` dentro de las E2E de accesibilidad: mismo motor del Scanner, sin abrir el celular |
| TalkBack | Recorrido con lector de pantalla |
| LeakCanary 2.14 (solo *debug*) | Detectar fugas de memoria durante el recorrido |
| `adb shell uiautomator events` | Ver qué anuncia TalkBack cuando algo no se lee bien (se usó en el #143) |
| Docker y PostgreSQL 16 | Backend BackVynils local, que se recrea antes de cada corrida completa |
| GitHub | Código, defectos, resultados y wiki |

#### Restricciones

- **Backend local por integrante.** Cada persona corre su propio BackVynils y los datos de las pruebas se acumulan (álbumes y coleccionistas de las E2E, comentarios, favoritos). Antes de la regresión hay que recrearlo: bajar los contenedores, borrar `pgdata`, subir con PostgreSQL 16 y fijar las secuencias en 1000 (sección 7).
- **Sin inicio de sesión.** El enunciado lo prohíbe: el coleccionista se elige en un campo del formulario. No se prueba autenticación ni permisos del backend; el rol es solo de la app.
- **Emuladores con poca RAM.** El emulador API 22 tiene 2 GB y el reciente de Eduard 3 GB; con el backend, Android Studio y Docker abiertos el sistema puede quedarse sin memoria («System UI no responde») y hay que reiniciar el emulador antes de repetir una prueba.
- **Tiempo.** El sprint dura dos semanas y la implementación termina el viernes 20; la regresión, el perfilamiento, el reconocimiento y el release caben en la semana 8.
- **La suite tarda.** En el emulador reciente, correr una sola clase de E2E con Gradle tomó de 4 a 5 minutos el 20 de noviembre; la suite completa en dos versiones de Android con el backend limpio consume buena parte de una tarde.

#### Resumen del presupuesto

| Concepto | Detalle | Costo |
|---|---|---|
| Horas del equipo | Ver la carga por integrante en [Sprint 3](Sprint-3#43-carga-del-sprint-por-integrante) | Tiempo propio |
| Recursos computacionales | Los 4 computadores de los integrantes, el celular D1, los emuladores y herramientas gratuitas (Android Studio, Docker, Droidbot, LeakCanary, ATF, GitHub) | Propios del equipo, sin costo adicional |
| Servicios externos | GitHub (código, tablero y wiki). No se usa ningún servicio de pago ni Firebase | Sin costo |

---

## 3. Técnicas, niveles y tipos de prueba (TNT)

| Nivel | Tipo | Técnica | Objetivo |
|---|---|---|---|
| Unidad | Funcional, caja blanca | JUnit 4 con `kotlinx-coroutines-test` y un doble escrito a mano (`FakeBackendApi`); no se usa MockK. Validadores, ViewModels, repositorios y adaptadores (286 pruebas) | OBJ-07 |
| Sistema | Funcional, caja negra | Pruebas E2E con Espresso de HU07 a HU11 (48 casos) | OBJ-01 |
| Sistema | Funcional, regresión | E2E de HU01 a HU06 y del rol (37 casos) en API 22 y API 37, con el backend recién creado | OBJ-02 |
| Sistema | Funcional, caja negra | Casos manuales (tipo M del inventario): CP-HU07-15, CP-HU08-13, CP-HU09-12, CP-HU10-11 y CP-HU11-12, el error de red con el backend apagado | OBJ-01 |
| Sistema | Reconocimiento, aleatoria | Monkey (`adb shell monkey`) | OBJ-05 |
| Sistema | Reconocimiento, exploración sistemática | Droidbot (ripper) | OBJ-05 |
| Sistema | No funcional, desempeño | Android Studio Profiler y LeakCanary; `StrictMode` en *debug* | OBJ-03 |
| Sistema | No funcional, compatibilidad | Suite en API 22 y API 37 y recorrido en D1, D2 y D3 | OBJ-04 |
| Sistema | No funcional, accesibilidad | Accessibility Scanner, ATF (`revisarAccesibilidad()`) y TalkBack | OBJ-06 |
| Código | Estático | Android Lint (`lintDebug`) | OBJ-03, OBJ-06 |
| Aceptación | Funcional | Revisión contra los criterios de aceptación por quien no construyó la historia | OBJ-01 |

## 4. Distribución del esfuerzo

Se calcula con las horas estimadas de la planeación del sprint ([Sprint 3, secciones 4.1 y 4.2](Sprint-3#41-tareas-por-historia)): 93 h de actividades de calidad.

| Tipo de prueba | Horas estimadas | % |
|---|---|---|
| E2E y aceptación de HU07 a HU11 (tareas #34, #37, #86, #90 y #94) | 21 | 22,6 % |
| Accesibilidad (S3-T5) | 31 | 33,3 % |
| Regresión (S3-T10, que incluye también README, APK y release) | 6 | 6,5 % |
| Perfilamiento (S3-T7) | 18 | 19,4 % |
| Reconocimiento (S3-T6) | 17 | 18,3 % |
| Unitarias | Incluidas en las tareas de capa de datos y formulario de cada historia | – |
| **Total** | **93** | **100 %** (los porcentajes se redondean a un decimal) |

### 4.1 Cronograma

| Semana | Actividad | Fecha | Responsables | TNT |
|---|---|---|---|---|
| 7 (16–22 nov.) | Implementación de HU07 a HU11 con sus pruebas unitarias y E2E | Hasta el viernes 20 de noviembre | Sebastián (HU07 y HU08), Fredy (HU09), Felipe (HU10), Eduard (HU11) | Unidad, E2E y aceptación |
| 7 (16–22 nov.) | Revisión de accesibilidad (Scanner, ATF y TalkBack) | Sábado 21 y domingo 22 de noviembre | Responsable de cada historia | Accesibilidad |
| 7 (16–22 nov.) | Estrategia de pruebas y diseño en la wiki | Corte del domingo 22, 11:59 p. m. | Eduard (consolidación); cada responsable, el inventario de su historia | – |
| 8 (23–29 nov.) | Reunión de la semana 8: se planean y se reparten las pruebas de reconocimiento | Lunes 23, 18:00 | Todos | Reconocimiento |
| 8 (23–29 nov.) | Reconocimiento: Monkey en D1, D2 y D3 y ripper en API 37 y API 22 | Se fija en la reunión del lunes 23 | Eduard (#110 y #113), Fredy (#111), Sebastián (#112) y Felipe (#114) | Reconocimiento |
| 8 (23–29 nov.) | Regresión completa con el backend limpio en API 22 y API 37 (sección 10.6) | Se fija en la reunión del lunes 23 | Eduard (S3-T10) | Regresión, compatibilidad |
| 8 (23–29 nov.) | Perfilamiento de HU01 a HU11 en D1, D2 y D3 | Se fija en la reunión del lunes 23 | Dueño de cada dispositivo: D1 Eduard, D2 Fredy y D3 Sebastián | Desempeño |
| 8 (23–29 nov.) | Release `v3.0.0` y resultados (sección 13) | Se fija en la reunión del lunes 23 | Eduard (S3-T10) | – |
| 8 (23–29 nov.) | Coevaluación de la iteración 3 | Se fija en la reunión del lunes 23 | Todos | – |

## 5. Cómo probamos durante el sprint

- **Quien implementa corre sus pruebas.** Antes de abrir el PR, cada integrante corre `testDebugUnitTest` y las E2E de su historia contra su backend recién creado.
- **Otra persona revisa e integra.** El PR va contra `develop` y lo revisa, aprueba e integra con *squash and merge* alguien distinto (nadie integra su propio PR, según el [Acta semana 7](Acta-semana-7)).
- **Accesibilidad al final de cada historia.** Se revisa con el Accessibility Scanner, ATF y TalkBack cuando la historia está terminada; lo que cada integrante encuentra en su propia historia se corrige dentro de la tarea y queda como hallazgo (A11Y-xx en [Accesibilidad](Accesibilidad)); solo es issue `bug` con la etiqueta `accessibility` lo que cumple el criterio de la sección 9.
- **Regresión completa antes del release.** Se corre toda la suite E2E (HU01 a HU11 y accesibilidad) con el backend limpio (sección 7) en API 22 y en API 37; los resultados van en la sección 13.
- **Defectos como issues.** Todo defecto se registra como se explica en la sección 9 y el PR que lo corrige lo cita.

## 6. Dispositivos

| Dispositivo | Versión de Android (API) | Para qué |
|---|---|---|
| Emulador «Lollipop» (`Lollipop-22`, Pixel 2, 2 GB de RAM) | 5.1 (API 22) | Versión mínima y regresión |
| Emulador reciente («Reciente-GPS», Pixel 10, 3 GB de RAM, de Eduard) | Android 17 (API 37) | Día a día, accesibilidad con TalkBack y regresión |
| D1 HUAWEI JLN-LX3 (físico, Eduard, 5.5 GB de RAM, gama media-baja) | Android 12 (API 31) | Perfilamiento, compatibilidad y reconocimiento (REC-01) |
| D2 Pixel 8 (emulador, Fredy, 4 GB de RAM, gama alta) | Android 17 (API 37) | Perfilamiento, compatibilidad y reconocimiento (REC-02) |
| D3 Small Phone Low-End (emulador, Sebastián, 4 GB de RAM, gama baja emulada) | Android 17 (API 37) | Perfilamiento, compatibilidad y reconocimiento (REC-03) |

## 7. Datos de prueba

Los datos que el backend carga por defecto están en la [estrategia del Sprint 2](Estrategia-de-Pruebas-Sprint-2#7-datos-de-prueba).

> **Antes de correr todas las pruebas, recrear el backend.** Los datos por defecto entran con ids fijos (100 a 103) y la secuencia de PostgreSQL arranca en 1; con la base recreada, las pruebas que crean datos chocan con esos ids después de unas pocas corridas. Hay que bajar los contenedores, borrar `pgdata`, volver a levantar con `docker compose up --build` y, cuando `http://localhost:3000/albums` responda, subir cada secuencia a 1000 con `SELECT setval(pg_get_serial_sequence('<tabla>','id'), 1000);` (`album`, `collector`, `collector_album`, `comment`, `performer`, `performer_prize`, `prize` y `track`). Los comandos para PowerShell están en el [README, sección «Preparar el backend para correr todas las pruebas»](https://github.com/MISO-Proyectos/MISW4203_202615#preparar-el-backend-para-correr-todas-las-pruebas).

| Historia | Datos que crea | Cómo se vuelve a los datos por defecto |
|---|---|---|
| HU07 | Un álbum con nombre único («Álbum E2E» y los milisegundos) que crea CP-HU07-10 desde el formulario. No toca los álbumes por defecto (100 a 103), pero el álbum queda al final del catálogo | No se borra: sigue en el backend hasta que se recrea (ver el cuadro de arriba). Las pruebas de HU01 y HU02 no dependen de él |
| HU08 | Un álbum con nombre único («Álbum HU08 E2E» y los milisegundos) que la clase crea una vez por la API (`POST /albums`, con su propio código y no con `BackendFixtures`) y las canciones que agrega CP-HU08-09. No escribe sobre los datos por defecto | No hace falta: no se tocan los álbumes 100 a 103, cuyas canciones cuenta HU02. Las canciones y el álbum de prueba solo desaparecen al recrear el backend |
| HU09 | Un álbum y un coleccionista propios por prueba, con nombre único, creados por la API con `BackendFixtures` | No hace falta: no se tocan los datos por defecto (álbumes 100 a 103, coleccionistas 100 y 101) que usan las pruebas de HU02 y HU06 |
| HU10 | Un coleccionista propio por prueba, con nombre único, creado por la API con `BackendFixtures`; solo recibe los favoritos de la prueba | No hace falta: no se tocan los favoritos de los coleccionistas por defecto (100 y 101) que revisa HU06 |
| HU11 | Un álbum y un coleccionista propios por prueba, con nombre único, creados por la API con `BackendFixtures` | No hace falta: no se tocan los datos por defecto (álbumes 100 a 103, coleccionistas 100 y 101) que usan las pruebas de HU02, HU05 y HU06 |

## 8. Criterios de entrada y salida

| Momento | Condición |
|---|---|
| Empezar a probar una tarea | El PR de la tarea está abierto contra `develop`, compila, `testDebugUnitTest` está en verde y el backend se recreó (sección 7) |
| Historia terminada | Criterios de aceptación cumplidos, E2E y unitarias en verde, Lint sin errores nuevos, accesibilidad revisada y PR integrado por otra persona |
| Release `v3.0.0` aprobado | Regresión completa en verde en API 22 y API 37 con el backend limpio; `testDebugUnitTest` y `lintDebug` sin errores nuevos; ningún `bug` de severidad Crítica o Alta abierto; accesibilidad, perfilamiento y reconocimiento registrados en la wiki; README y APK listos; `release/v3.0.0` integrado en `main` con PR y etiqueta `v3.0.0` |

## 9. Registro de defectos

Issue con etiqueta `bug`, milestone **Sprint 3**, etiqueta de la historia (`HU01`…`HU11`) y, según el origen, `transversal` (afecta todas las vistas o código compartido), `regresion`, `desempeno`, `accessibility` o `pruebas` (reconocimiento).

| Severidad | Qué significa |
|---|---|
| Crítica | La app se cierra, hay un ANR o no se puede usar la función principal |
| Alta | No se cumple un criterio de aceptación, o hay una fuga de memoria confirmada |
| Media | Funciona, pero con un problema visible, de accesibilidad o un consumo de recursos claramente alto |
| Baja | Detalle de apariencia |

### Qué se registra como defecto

**Se registra como issue `bug`** lo que se encuentra en código **ya integrado en `develop`** cuando afecta una historia de **otro** integrante o **código compartido** por varias historias, o cuando sale de una **actividad de prueba del sprint** sobre la versión integrada (regresión, revisión cruzada, reconocimiento con Monkey o ripper, perfilamiento).

**No se registra como `bug`** lo que quien implementa encuentra en **su propia historia**, ya sea mientras la desarrolla, al correr sus pruebas o en la revisión de accesibilidad de sus vistas, porque esa revisión es parte de terminar la historia (S3-T5). Eso se corrige dentro de la tarea y se documenta como **hallazgo**: A11Y-xx en [Accesibilidad](Accesibilidad) o en el PR de la tarea.

Ejemplo de defecto: #140, el aviso del detalle del álbum que seguía visible al salir y tapaba la barra inferior (`showMessage()` es código compartido por HU08, HU09 y HU11). Ejemplo que no es defecto: A11Y-11, el botón de HU11 con alto fijo, que Eduard encontró al revisar su propia historia y corrigió en la misma tarea.

El criterio aplica desde el Sprint 3. Los defectos de los Sprints 1 y 2 (#44, #45 y #51) se dejan como se registraron, porque así los citan sus retrospectivas.

Plantilla:

```
Título: [HU09] Resumen corto del defecto
Dónde ocurre: dispositivo, versión de Android, rama o commit
Pasos para reproducirlo:
1. ...
Resultado esperado:
Resultado obtenido:
Severidad: Crítica / Alta / Media / Baja
Origen: E2E / manual / reconocimiento (REC-xx) / accesibilidad / perfilamiento (PERF-xx)
Caso de prueba relacionado: CP-HU09-xx
Evidencia: captura, video, log o captura del perfilador
```

| Issue | Historia | Origen | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|---|
| #127 | HU02 (vista ya entregada en `v1.0.0`) | Accesibilidad (Scanner, *Text Scaling*; A11Y-13) | Baja | Cerrado | #152 |
| #136 | Barra superior, todas las vistas (`transversal`) | Accesibilidad (fuente grande, `font_scale` 2.0; A11Y-30) | Media | Cerrado | #153 |
| #140 | HU11 (también HU08 y HU09: el aviso del detalle, código compartido) | E2E (hallado por CP-HU11-08) | Media (clasificada aquí; el issue no trae severidad) | Cerrado | #141 |
| #143 | HU11 (también HU08 y HU09) | Accesibilidad (recorrido con TalkBack; A11Y-29) | Media | Cerrado | #144 y #149 |

Los hallazgos que cada integrante encontró y corrigió en su propia historia (A11Y-11 a A11Y-20 y la falla de CP-HU11-08) no son defectos. Están en [Accesibilidad](Accesibilidad#4-hallazgos-y-correcciones) y en los PR de cada tarea.

Son 4 issues `bug` del milestone Sprint 3, los 4 cerrados (21/11). La severidad de los de accesibilidad es la de la tabla de defectos de [Accesibilidad](Accesibilidad); la de #140 se asignó con la tabla de arriba («funciona, pero con un problema visible»). Ninguno es de severidad Crítica o Alta.

## 10. Inventario de pruebas

**Tipo:** A = automática (Espresso), M = manual, U = unitaria. **Resultado:** Pendiente, Pasó o Falló, con el dispositivo entre paréntesis.

### 10.1 HU07 – Crear un álbum (diseña: @sguerrero3 · prueba: @sguerrero3)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU07-01 | Entrar como visitante y ver el catálogo | A | No aparece el botón «Agregar álbum» | Pendiente |
| CP-HU07-02 | Entrar como coleccionista, tocar «Agregar álbum» | A | Se ve el formulario con Nombre, Portada, Fecha, Género, Sello, Descripción y «Guardar»; la barra superior muestra la «X» y la barra inferior se oculta | Pendiente |
| CP-HU07-03 | Guardar con el formulario vacío | A | Los seis campos muestran su error («El nombre es obligatorio.», «La URL de la portada es obligatoria.», «La fecha de lanzamiento es obligatoria.», «El género es obligatorio.», «El sello discográfico es obligatorio.» y «La descripción es obligatoria.»); sigue en el formulario | Pendiente |
| CP-HU07-04 | Portada «portada.jpg» (no es un enlace) | A | Error «Ingresa un enlace válido que empiece por http:// o https://.» | Pendiente |
| CP-HU07-05 | Corregir un campo después del error | A | Desaparece el error del nombre y del género (queda elegido «Clásica»); el sello sigue con su error | Pendiente |
| CP-HU07-06 | Elegir la fecha en el calendario | A | El campo muestra la fecha elegida (hoy) como DD/MM/AAAA | Pendiente |
| CP-HU07-07 | Tocar «Cancelar» | A | Vuelve al catálogo con el botón «Agregar álbum» visible | Pendiente |
| CP-HU07-08 | Cerrar con la «X» de la barra superior | A | Vuelve al catálogo | Pendiente |
| CP-HU07-09 | Atrás del sistema | A | Vuelve al catálogo | Pendiente |
| CP-HU07-10 | Crear un álbum válido (nombre único, género Salsa, sello Fania Records) | A | Vuelve al catálogo con el aviso «Álbum «<nombre>» creado» y el álbum aparece en la lista | Pendiente |
| CP-HU07-11 | Validador (`AlbumFormValidatorTest`, 7 pruebas) | U | Marca cada campo obligatorio (también los que solo tienen espacios), la portada que no es enlace (acepta http y https) y la fecha futura (la de hoy vale); el formulario completo no da errores | Pasó (suite unitaria en verde, 20 nov.) |
| CP-HU07-12 | `CreateAlbumViewModel` (10 pruebas) | U | Empieza vacío; guardar vacío da errores sin llamar al backend; portada inválida y fecha futura dan su error; corregir un campo borra solo su error; un formulario válido crea el álbum y avisa `Created`; si el backend falla avisa `Failed` y deja editar; guardar dos veces crea un solo álbum; los valores sobreviven al cierre del proceso | Pasó (suite unitaria en verde, 20 nov.) |
| CP-HU07-13 | `CreateAlbumFormatter` (4 pruebas) | U | Muestra la fecha como DD/MM/AAAA, convierte los milisegundos del calendario sin correr el día y da la medianoche UTC; la ida y vuelta devuelve la misma fecha | Pasó (suite unitaria en verde, 20 nov.) |
| CP-HU07-14 | Adaptador y repositorio, `createAlbum` (`AlbumCreateTest`, 10 pruebas) | U | La fecha va en ISO 8601 a medianoche UTC, el cuerpo usa los valores del backend, devuelve el álbum con su id, el catálogo se pide de nuevo a la red tras crear, la caché se conserva si falla, y sin conexión o error del servidor devuelve `NoConnection` o `Server` | Pasó (suite unitaria en verde, 20 nov.) |
| CP-HU07-15 | Error de red al guardar (backend apagado, con el formulario lleno) | M | Al guardar con el backend apagado se muestra el aviso «No hay conexión con el servidor. Revisa tu internet e inténtalo de nuevo.», el formulario sigue abierto con los datos escritos y el botón «Guardar álbum» se habilita otra vez (junto con «Cancelar» y los campos, que se bloquean mientras se guarda) | Pendiente (regresión de la semana 8) |

Los casos 01 a 10 son `CreateAlbumE2ETest`; los 11 a 14 son pruebas unitarias. El error de red al guardar no tiene caso E2E; lo cubre el caso manual 15, que diseña @sguerrero3 como responsable de la historia.

### 10.2 HU08 – Asociar tracks a un álbum (diseña: @sguerrero3 · prueba: @sguerrero3)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU08-01 | Entrar como visitante y abrir el detalle de un álbum | A | No aparece el botón «Agregar track» | Pendiente |
| CP-HU08-02 | Entrar como coleccionista, abrir el detalle y tocar «Agregar track» | A | Se ve la tarjeta del álbum (nombre y número de tracks), el campo Nombre, el campo Duración, «Guardar track» y la «X»; el aviso de errores está oculto | Pendiente |
| CP-HU08-03 | Guardar con el formulario vacío | A | Aviso de campos obligatorios y errores «Este campo es obligatorio» (nombre) y «Usa el formato MM:SS» (duración); sigue en el formulario | Pendiente |
| CP-HU08-04 | Nombre válido y duración «5:75» | A | Solo la duración muestra «Usa el formato MM:SS» | Pendiente |
| CP-HU08-05 | Corregir los campos | A | Desaparecen los errores y el aviso | Pendiente |
| CP-HU08-06 | Tocar «Cancelar» | A | Vuelve al detalle del álbum | Pendiente |
| CP-HU08-07 | Cerrar con la «X» de la barra superior | A | Vuelve al detalle del álbum | Pendiente |
| CP-HU08-08 | Atrás del sistema | A | Vuelve al detalle del álbum | Pendiente |
| CP-HU08-09 | Agregar un track válido (nombre único y duración «7:41») | A | Vuelve al detalle con el aviso «Track «<nombre>» agregado»; el track aparece en la lista con «07:41» | Pendiente |
| CP-HU08-10 | Validador (`TrackFormValidatorTest`, 6 pruebas) | U | Nombre obligatorio (solo espacios cuenta como vacío); rechaza las duraciones que no son `MM:SS`; normaliza «5:03» a «05:03»; cero segundos no es válido | Pasó (suite unitaria en verde, 20 nov.) |
| CP-HU08-11 | `AddTrackViewModel` (11 pruebas) | U | Carga la tarjeta del álbum (si no carga, el formulario sigue sin tarjeta); guardar vacío da errores y aviso sin llamar al backend; una duración inválida marca solo la duración; un formulario válido guarda y avisa `Added`; si el backend falla avisa `Failed` y deja editar; guardar dos veces agrega una sola canción; lo escrito sobrevive al cierre del proceso; sin el argumento `albumId` no se puede crear | Pasó (suite unitaria en verde, 20 nov.) |
| CP-HU08-12 | Adaptador y repositorio, `addTrack` (`AlbumAddTrackTest`, 7 pruebas) | U | El cuerpo lleva nombre y duración sin espacios; devuelve la canción con su id; el detalle ya trae la canción al pedirlo de nuevo; álbum inexistente da `NotFound`; sin conexión da `NoConnection`; error del servidor da `Server` | Pasó (suite unitaria en verde, 20 nov.) |
| CP-HU08-13 | Error de red al guardar (backend apagado, con nombre y duración válidos) | M | Al guardar con el backend apagado se muestra el aviso «No hay conexión con el servidor. Revisa tu internet e inténtalo de nuevo.», el formulario sigue abierto con los datos escritos y el botón «Guardar track» se habilita otra vez (junto con «Cancelar» y los campos, que se bloquean mientras se guarda) | Pendiente (regresión de la semana 8) |

Los casos 01 a 09 son `AddTrackE2ETest`; los 10 a 12 son pruebas unitarias. El error de red al guardar no tiene caso E2E; lo cubre el caso manual 13, que diseña @sguerrero3 como responsable de la historia.

### 10.3 HU09 – Comentar un álbum (diseña: @EduardVillamilUA · prueba: @EduardVillamilUA)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU09-01 | El coleccionista ve el botón «Comentar» debajo de los comentarios en el detalle del álbum | A | El botón se muestra | Pendiente |
| CP-HU09-02 | El visitante no ve el botón «Comentar» en el detalle del álbum | A | El botón no se muestra | Pendiente |
| CP-HU09-03 | El coleccionista abre el formulario | A | Se ven la tarjeta del álbum, Coleccionista, Calificación, Comentario, el botón y la X | Pendiente |
| CP-HU09-04 | Publicar con el formulario vacío | A | Aviso «Completa los campos obligatorios para guardar.» y los errores «Selecciona un coleccionista», «Elige una calificación» y «Escribe tu comentario»; no se envía nada | Pendiente |
| CP-HU09-05 | Corregir los campos | A | Desaparecen los errores y el aviso | Pendiente |
| CP-HU09-06 | Publicar con datos válidos | A | Vuelve al detalle, que muestra el comentario nuevo, y aparece el aviso «Comentario publicado» | Pendiente |
| CP-HU09-07 | Cancelar y la X de la barra superior | A | Vuelven al detalle sin publicar el comentario | Pendiente |
| CP-HU09-08 | Rotar con el formulario diligenciado | A | Se conservan coleccionista, calificación y comentario | Pendiente |
| CP-HU09-09 | Validar el formulario (`CommentFormValidator`): cada error, el caso válido y el límite de 500 caracteres | U | Los errores `REQUIRED` y `TOO_LONG` salen en el campo correcto; 500 caracteres es válido y 501 no | Aprobado en JVM con `testDebugUnitTest` (2026-11-18) |
| CP-HU09-10 | ViewModel (`AddCommentViewModel`): errores sin envío, envío válido, fallo con datos conservados, sin doble envío y restauración desde `SavedStateHandle` | U | Emite `Published` o `Failed` según el caso, `isSaving` bloquea el segundo envío y los datos sobreviven a un ViewModel nuevo | Aprobado en JVM con `testDebugUnitTest` (2026-11-18) |
| CP-HU09-11 | Repositorio y adapter (`addComment`): éxito, sin conexión, 404 y error del servidor | U | Devuelve el comentario con su id, `NoConnection`, `NotFound` o `Server` con el código | Aprobado en JVM con `testDebugUnitTest` (2026-11-18) |
| CP-HU09-12 | Error de red al guardar (backend apagado, con coleccionista, calificación y comentario) | M | Al guardar con el backend apagado se muestra el aviso «No hay conexión con el servidor. Revisa tu internet e inténtalo de nuevo.», el formulario sigue abierto con los datos escritos y el botón «Publicar comentario» se habilita otra vez (los campos no se bloquean, solo los botones) | Pendiente (regresión de la semana 8) |

El error de red al guardar no tiene caso E2E; lo cubre el caso manual 12, que diseña @fredy-alberto-varonguzman como responsable de la historia.

### 10.4 HU10 – Agregar artistas favoritos (diseña: @jframirezp · prueba: @EduardVillamilUA)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU10-01 | Entrar como visitante y abrir el detalle de un artista | A | No aparece el botón «Agregar a favoritos» | Pasó (API 36) |
| CP-HU10-02 | Entrar como coleccionista, abrir el detalle de un artista y tocar «Agregar a favoritos» | A | Se abre el formulario con la tarjeta del artista (nombre, tipo y cantidad de álbumes), el campo Coleccionista, los botones Agregar y Cancelar y la «X» en la barra superior | Pasó (API 36) |
| CP-HU10-03 | Guardar sin elegir coleccionista | A | Se ven el aviso «Completa los campos obligatorios para guardar.» y el error «Selecciona un coleccionista»; no se envía nada y el formulario sigue abierto | Pasó (API 36) |
| CP-HU10-04 | Corregir los campos: elegir el coleccionista después del error | A | Desaparecen el error del campo y el aviso | Pasó (API 36) |
| CP-HU10-05 | Registrar un músico con un coleccionista de prueba | A | Se vuelve al detalle del artista, que muestra el `Snackbar` «<artista> ahora es favorito de <coleccionista>» | Pasó (API 36) |
| CP-HU10-06 | Verificar el músico en el detalle del coleccionista de prueba (HU06) | A | En los favoritos del coleccionista aparece el músico | Pasó (API 36) |
| CP-HU10-07 | Registrar una banda (ruta `/bands`) con un coleccionista de prueba | A | Se vuelve al detalle de la banda con el `Snackbar` de éxito y la banda aparece en los favoritos del coleccionista | Pasó (API 36) |
| CP-HU10-08 | Repetir el registro con el mismo coleccionista | A | El campo Coleccionista muestra «Este artista ya es favorito de <coleccionista>», no se envía el POST y no se vuelve al detalle | Pasó (API 36) |
| CP-HU10-09 | Cancelar y cerrar con la «X» de la barra superior | A | En los dos casos se vuelve al detalle del artista y no se registra nada | Pasó (API 36) |
| CP-HU10-10 | Rotar la pantalla con un coleccionista elegido | A | Se conservan el coleccionista elegido y la tarjeta del artista | Pasó (API 36) |
| CP-HU10-11 | Error de red al guardar (backend apagado) | M | Se muestra un mensaje de error, se conserva el coleccionista elegido y «Agregar a favoritos» se habilita otra vez | Pasó (API 36, manual) |
| CP-HU10-12 | `FavoriteFormValidator` | U | Sin coleccionista el campo es `REQUIRED`; con coleccionista el formulario es válido; el id 0 también cuenta como elegido (`FavoriteFormValidatorTest`) | Pasó (3 de 3, suite unitaria en verde) |
| CP-HU10-13 | `AddFavoriteArtistViewModel` y sus estados | U | La tarjeta sale de los argumentos y se cargan los coleccionistas; un tipo desconocido se toma como músico; sin coleccionista da error sin llamar al backend; elegir uno quita el error; un duplicado llena `duplicateCollectorName` sin enviar y cambiar de coleccionista lo quita; con éxito emite `Added` (músico por su ruta y banda por la suya); un fallo emite `Failed` y conserva la selección; un segundo `save()` mientras se envía se ignora; si no cargan los coleccionistas se puede reintentar; la selección se restaura desde el `SavedStateHandle` (`AddFavoriteArtistViewModelTest`) | Pasó (12 de 12, suite unitaria en verde) |
| CP-HU10-14 | `CollectorServiceAdapter.getFavoriteArtistIds` y `addFavoriteArtist` | U | `getFavoriteArtistIds` devuelve los id de `GET /collectors/<built-in function id>/performers`, un conjunto vacío si no tiene favoritos y propaga el 404; `addFavoriteArtist` usa `POST /collectors/<built-in function id>/musicians/<built-in function id>` para un músico y `POST /collectors/<built-in function id>/bands/<built-in function id>` para una banda (`CollectorServiceAdapterTest`) | Pasó (5 de 5, suite unitaria en verde) |
| CP-HU10-15 | `CollectorRepository.addFavoriteArtist` | U | Consulta `GET /collectors/<built-in function id>/performers` antes de enviar: si el id del artista ya está devuelve `FavoriteResult.ALREADY_FAVORITE` sin llamar al POST (y solo para el coleccionista que lo tiene); si no, lo registra y devuelve `FavoriteResult.ADDED`. Un 404 (coleccionista inexistente en el GET o artista inexistente en el POST) da `NotFound`, sin conexión da `NoConnection`, un 500 da `Server` y un JSON inválido da `Unexpected` (`CollectorRepositoryTest`) | Pasó (11 de 11, suite unitaria en verde) |
| CP-HU10-16 | `UserRole.canAddFavorites` | U | Es `false` para el visitante y `true` para el coleccionista (ya existe en `UserRoleTest`) | Pasó (suite unitaria en verde) |

Los casos 01 a 10 se automatizan con Espresso en `AddFavoriteArtistE2ETest`, con el mismo esquema de `AddToCollectionE2ETest`; el caso 11 se hace a mano con el backend, como en la HU06. Las pruebas unitarias son `FavoriteFormValidatorTest` y `AddFavoriteArtistViewModelTest` (nuevas) y `CollectorServiceAdapterTest` y `CollectorRepositoryTest` (ya existían y se ampliaron); `UserRoleTest` ya cubre `canAddFavorites`. Como el backend no valida el duplicado, los casos 05 a 08 usan un coleccionista creado para la prueba con `BackendFixtures.crearColeccionista`, para no ensuciar los favoritos de los datos por defecto.

**Estado:** las 10 pruebas E2E pasaron en el emulador API 36 (10 de 10) y las pruebas unitarias (casos 12 a 16) pasaron dentro de la suite unitaria en verde. El caso manual (11) sigue pendiente de registrar.

### 10.5 HU11 – Agregar álbum a coleccionista (diseña: @EduardVillamilUA · prueba: @EduardVillamilUA)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU11-01 | El visitante no ve el botón «Agregar a colección» en el detalle del álbum | A | El botón no se muestra | Pendiente |
| CP-HU11-02 | El coleccionista abre el formulario | A | Se ven la tarjeta del álbum, Coleccionista, Precio, Estado, el botón y la X | Pendiente |
| CP-HU11-03 | Agregar con el formulario vacío | A | Aviso «Completa los campos obligatorios para guardar.» y los errores «Selecciona un coleccionista», «Ingresa un precio válido» y «Selecciona el estado» | Pendiente |
| CP-HU11-04 | Precio «0» | A | Error «Ingresa un precio válido» solo en el precio; no se envía | Pendiente |
| CP-HU11-05 | Corregir los campos | A | Desaparecen los errores y el aviso | Pendiente |
| CP-HU11-06 | Agregar con datos válidos | A | Vuelve al detalle con el aviso «<álbum> se agregó a la colección de <coleccionista>» | Pendiente |
| CP-HU11-07 | Repetir con el mismo coleccionista | A | Error «Este álbum ya está en la colección de <coleccionista>»; no vuelve al detalle | Pendiente |
| CP-HU11-08 | Ver el detalle del coleccionista de prueba (HU06) | A | Muestra el álbum con «Precio: 35000» y «Activo» | Pendiente |
| CP-HU11-09 | Cancelar y la X de la barra superior | A | Vuelven al detalle del álbum | Pendiente |
| CP-HU11-10 | Rotar con el formulario diligenciado | A | Se conservan coleccionista, precio y estado | Pendiente |
| CP-HU11-11 | Agregar con datos válidos y volver de inmediato al catálogo | A | El aviso se ve en el detalle y se cierra al salir: no queda sobre la barra inferior del catálogo (issue #140) | Pendiente |
| CP-HU11-12 | Error de red al guardar (backend apagado, con coleccionista, precio y estado) | M | Al guardar con el backend apagado se muestra el aviso «No hay conexión con el servidor. Revisa tu internet e inténtalo de nuevo.», el formulario sigue abierto con los datos escritos y el botón «Agregar a la colección» se habilita otra vez (los campos no se bloquean, solo los botones; la comprobación del duplicado también falla con el mismo aviso) | Pendiente (regresión de la semana 8) |

El error de red al guardar no tiene caso E2E; lo cubre el caso manual 12, que diseña @EduardVillamilUA como responsable de la historia.

### 10.6 Regresión (HU01 a HU06, rol y navegación)

| Momento | Rama / commit | Suite | API 22 | Versión reciente | Responsable |
|---|---|---|---|---|---|
| Regresión de la semana 8 | Pendiente (semana 8, backend limpio, API 22 y API 37) | Pendiente | Pendiente | Pendiente | Eduard (S3-T10) |
| Cierre (`release/v3.0.0`) | | | | | |

### 10.7 Desempeño

Los casos de perfilamiento (PERF-xx) y sus resultados están en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3).

### 10.8 Reconocimiento

Las corridas (REC-xx) y sus resultados están en [Pruebas de reconocimiento](Pruebas-de-Reconocimiento).

### 10.9 Accesibilidad

La revisión por vista y sus resultados están en [Accesibilidad](Accesibilidad).

### 10.10 Trazabilidad

| Funcionalidad | Casos | Objetivo |
|---|---|---|
| F1–F6 y F12 (Sprints 1 y 2) | CP-HU01-01 a 05 y 11, CP-HU01-12 a 14 (rol), CP-HU02-01 a 04, 06 y 07, CP-HU03-01 a 06, CP-HU04-01 a 04, CP-HU05-01 a 04 y 09 y CP-HU06-01 a 05 (37 E2E en total) | OBJ-02, OBJ-04 |
| F7 – HU07 | CP-HU07-01 a 15 (10 E2E en `CreateAlbumE2ETest`, 31 unitarias y 1 manual) | OBJ-01, OBJ-07 |
| F8 – HU08 | CP-HU08-01 a 13 (9 E2E en `AddTrackE2ETest`, 24 unitarias y 1 manual) | OBJ-01, OBJ-07 |
| F9 – HU09 | CP-HU09-01 a 12 (CP-HU09-01 en `AlbumDetailE2ETest`, 02 a 08 en `AddCommentE2ETest`, 09 a 11 unitarias y 12 manual) | OBJ-01, OBJ-07 |
| F10 – HU10 | CP-HU10-01 a 16 | OBJ-01, OBJ-07 |
| F11 – HU11 | CP-HU11-01 a 12 (11 E2E en `AddToCollectionE2ETest` y 1 manual) y las unitarias de `CollectionFormValidatorTest`, `AddToCollectionViewModelTest`, `CollectorRepositoryTest` y `CollectorServiceAdapterTest` | OBJ-01, OBJ-07 |
| Desempeño | PERF-xx | OBJ-03 |
| Reconocimiento | REC-01 a REC-05 | OBJ-05 |
| Accesibilidad | A11Y-01 a A11Y-32 (ver [Accesibilidad](Accesibilidad)); revisión automática con ATF (`revisarAccesibilidad()`) en `AccesibilidadColeccionistasE2ETest` (HU05 y HU11) y `AccesibilidadFavoritosE2ETest` (HU10; 7 casos: 4 con ATF —detalle del artista, formulario vacío, con error y con coleccionista elegido— y 3 directos —A11Y-27, A11Y-28 y A11Y-31—; suprime un solo chequeo de ATF para el botón de guardar, A11Y-32), más `CollectorDetailAccessibilityTest` (A11Y-21 a A11Y-26, HU06) | OBJ-06 |

## 11. Convenciones de Espresso

Salen del código de `app/src/androidTest` y se aplican en todas las E2E:

- **Nombres en español con guion bajo**, que dicen lo que pasa: `visitante_no_ve_el_boton_agregar_track`, `guardar_vacio_muestra_el_aviso_y_los_tres_errores`.
- **Un comentario `// CP-HUxx-nn` encima de cada `@Test`**, con el id del inventario. Así cada caso se rastrea de la tabla a la clase y de la clase al resultado.
- **Una clase por pantalla o flujo**, con `ActivityScenarioRule(MainActivity::class.java)` y `grantLocalNetworkAccess()` (el permiso de red local de Android 17) como primera regla.
- **`waitFor { ... }`** (de `TestUtils`, 10 s de plazo por defecto) para esperar la red y las transiciones, en vez de `Thread.sleep`.
- **`clicDirecto()`** para tocar la «X» y el botón de volver de la barra superior, cuyo toque no siempre pasa por el clic normal de Espresso.
- **`conError(mensaje)` y `sinError()`** para revisar el error de un `TextInputLayout`.
- **Datos propios con nombre único.** Los álbumes y coleccionistas de prueba se crean por la API con `BackendFixtures` (`crearAlbum` y `crearColeccionista`, con milisegundos o `nanoTime` en el nombre y datos únicos). **Nunca se escribe sobre los datos por defecto** (álbumes 100 a 103 y coleccionistas 100 y 101). La excepción de forma es `AddTrackE2ETest`, que crea su álbum con su propio código HTTP y también con nombre único.
- **`revisarAccesibilidad()`** (de `AccessibilityTestUtils`) revisa la vista raíz con ATF solo cuando la prueba la pide; no se usa `AccessibilityChecks.enable()` porque dejaría la revisión activa para todo el proceso.
- **Animaciones desactivadas** en el emulador (`window_animation_scale`, `transition_animation_scale` y `animator_duration_scale` en 0) y backend recién creado, como dice el README.

## 12. Riesgos

| Riesgo | Qué hacemos |
|---|---|
| Datos del backend contaminados (ids fijos 100 a 103, secuencia en 1, álbumes y comentarios de corridas viejas) | Recrear el backend antes de cada corrida completa (sección 7); las E2E crean sus datos con `BackendFixtures` y no escriben sobre los datos por defecto. La aserción de HU02 sobre el número de comentarios (CP-HU02-07) se restauró para detectar una contaminación así (PR #151) |
| Emulador sin memoria («System UI no responde») o dormido: las pruebas fallan con `NoActivityResumedException` sin ser un defecto de la app | Cerrar lo que no se use, reiniciar el emulador, dejar la pantalla encendida y repetir antes de abrir un issue; un fallo se confirma en dos corridas |
| Falsos positivos del Accessibility Scanner y de ATF (por ejemplo el botón de volver, que mide 48 dp aunque ATF lo marque de 36 dp) | Comprobar con el tamaño real y con TalkBack; suprimir solo ese chequeo para ese id en `AccessibilityTestUtils` y dejarlo escrito en [Accesibilidad](Accesibilidad) |
| Poco tiempo para la regresión en API 22: el emulador es lento y la suite tarda | Correr la suite completa en la semana 8 con el backend limpio y empezar con las clases de las historias nuevas |
| Un PR integrado en la rama equivocada (el #137 entró a `main` en vez de `develop`, se corrigió con el revert #145 y el #146) | Los PR de tarea van siempre contra `develop`; `main` solo recibe `release/*` (ver [Sprint 3, reglas de integración](Sprint-3#7-reglas-de-integración-gitflow)); quien aprueba revisa la rama base antes de integrar |
| Diferencias entre el backend y la app: `rating` de 0 a 5 en el backend y de 1 a 5 en la app; el backend no impide duplicados (álbum en una colección, artista en favoritos) | La app valida antes de enviar (calificación de 1 a 5) y comprueba el duplicado con un `GET` antes del `POST`; hay casos E2E de duplicado (CP-HU10-08 y CP-HU11-07) |
| Falla de red al guardar: HU07, HU08, HU09 y HU11 no tienen caso E2E | Cada historia tiene un caso manual M con el backend apagado (CP-HU07-15, CP-HU08-13, CP-HU09-12, CP-HU10-11 y CP-HU11-12); los de HU07, HU08, HU09 y HU11 se ejecutan en la regresión de la semana 8 |
| Datos de prueba que se acumulan en el catálogo (CP-HU07-10 deja un álbum nuevo en cada corrida) | Contarlos como ruido esperado; las pruebas de HU01 usan `hasMinimumChildCount` y no dependen del total; recrear el backend al cerrar el ciclo |

## 13. Resultados

> **Pendiente.** Esta sección se llena después de la regresión de la semana 8, con el backend limpio, en API 22 y en la versión reciente. Hoy no hay resultados de ciclo que registrar.

### 13.1 Resumen por ciclo

**Pruebas unitarias:** ✏️

**Análisis estático (`lintDebug`):** ✏️

| Fecha | Dispositivo | Casos ejecutados | Pasaron | Fallaron | Defectos (issues) |
|---|---|---|---|---|---|
| ✏️ | | | | | |

### 13.2 Resultado de cada prueba de Espresso

| Clase | Prueba | Caso | API 22 | Versión reciente |
|---|---|---|---|---|
| RoleSelectionE2ETest | ✏️ | | | |
| AlbumCatalogE2ETest | ✏️ | | | |
| AlbumDetailE2ETest | ✏️ | | | |
| ArtistListE2ETest | ✏️ | | | |
| ArtistDetailE2ETest | ✏️ | | | |
| CollectorListE2ETest | ✏️ | | | |
| CollectorDetailE2ETest | ✏️ | | | |
| CreateAlbumE2ETest | ✏️ | | | |
| AddTrackE2ETest | ✏️ | | | |
| AlbumDetailE2ETest | `el_boton_comentar_aparece_para_el_coleccionista` | CP-HU09-01 | | |
| AddCommentE2ETest | `visitante_no_ve_el_boton_comentar` | CP-HU09-02 | | |
| AddCommentE2ETest | `coleccionista_abre_el_formulario_con_la_tarjeta_y_los_tres_campos` | CP-HU09-03 | | |
| AddCommentE2ETest | `publicar_vacio_muestra_el_aviso_y_los_tres_errores` | CP-HU09-04 | | |
| AddCommentE2ETest | `corregir_los_campos_quita_los_errores_y_el_aviso` | CP-HU09-05 | | |
| AddCommentE2ETest | `publicar_con_datos_validos_vuelve_al_detalle_con_el_comentario_y_el_aviso` | CP-HU09-06 | | |
| AddCommentE2ETest | `cancelar_y_la_x_vuelven_al_detalle_sin_publicar` | CP-HU09-07 | | |
| AddCommentE2ETest | `al_rotar_se_conservan_coleccionista_calificacion_y_comentario` | CP-HU09-08 | | |
| AddFavoriteArtistE2ETest | `visitante_no_ve_el_boton_agregar_a_favoritos` | CP-HU10-01 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `coleccionista_ve_el_boton_y_abre_el_formulario_con_la_tarjeta_del_artista` | CP-HU10-02 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `guardar_sin_coleccionista_muestra_el_aviso_y_el_error_del_campo` | CP-HU10-03 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `elegir_el_coleccionista_quita_el_error_y_el_aviso` | CP-HU10-04 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `registrar_un_musico_vuelve_al_detalle_con_el_mensaje_de_exito` | CP-HU10-05 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `el_musico_registrado_aparece_en_los_favoritos_del_coleccionista` | CP-HU10-06 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `registrar_una_banda_la_deja_en_los_favoritos_del_coleccionista` | CP-HU10-07 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `repetir_con_el_mismo_coleccionista_avisa_que_ya_es_favorito` | CP-HU10-08 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `cancelar_y_la_x_vuelven_al_detalle_del_artista` | CP-HU10-09 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `al_rotar_se_conserva_el_coleccionista_elegido` | CP-HU10-10 | | Pasó (API 36, 19 nov.) |
| AddToCollectionE2ETest | `visitante_no_ve_el_boton_agregar_a_coleccion` | CP-HU11-01 | | |
| AddToCollectionE2ETest | `coleccionista_abre_el_formulario_con_la_tarjeta_y_los_tres_campos` | CP-HU11-02 | | |
| AddToCollectionE2ETest | `guardar_vacio_muestra_el_aviso_y_los_tres_errores` | CP-HU11-03 | | |
| AddToCollectionE2ETest | `un_precio_cero_muestra_ingresa_un_precio_valido` | CP-HU11-04 | | |
| AddToCollectionE2ETest | `corregir_los_campos_quita_los_errores_y_el_aviso` | CP-HU11-05 | | |
| AddToCollectionE2ETest | `agregar_con_datos_validos_vuelve_al_detalle_con_el_aviso` | CP-HU11-06 | | |
| AddToCollectionE2ETest | `repetir_con_el_mismo_coleccionista_avisa_que_ya_esta_en_la_coleccion` | CP-HU11-07 | | |
| AddToCollectionE2ETest | `el_detalle_del_coleccionista_muestra_el_album_con_su_precio_y_estado` | CP-HU11-08 | | |
| AddToCollectionE2ETest | `cancelar_y_la_x_vuelven_al_detalle` | CP-HU11-09 | | |
| AddToCollectionE2ETest | `al_rotar_se_conservan_coleccionista_precio_y_estado` | CP-HU11-10 | | |

### 13.3 Hallazgos

| Hallazgo | Issue | Qué pasaba | Qué hicimos |
|---|---|---|---|
| ✏️ | | | |

### 13.4 Capturas

✏️
