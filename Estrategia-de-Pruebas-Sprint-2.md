# Estrategia de pruebas · Sprint 2

**Proyecto Vinilos · Grupo 4 · Iteración 2 (Sprint 2)**
**Responsable de esta página:** @EduardVillamilUA (con los datos de cada responsable) · **Última actualización:** 15 de noviembre de 2026

Esta estrategia continúa la del [Sprint 1](Estrategia-de-Pruebas) y conserva su estructura (aplicación bajo pruebas, contexto, TNT, distribución del esfuerzo, inventario, defectos y resultados). En este sprint hay tres frentes:

1. **Probar las funcionalidades nuevas** (HU03 a HU06).
2. **Asegurar que no se inyectan daños colaterales** en lo que ya funciona (regresión de HU01, HU02, rol y navegación).
3. **Perfilar el desempeño** de las seis historias en al menos tres dispositivos distintos, físicos o virtuales (el detalle está en [Perfilamiento](Perfilamiento)).

---

## 1. Aplicación bajo pruebas

### 1.1 Nombre y versión

| Dato | Valor |
|---|---|
| Aplicación | Vinilos (app móvil Android) |
| Versión | 2.0.0 (se publica al cerrar el Sprint 2). Versión anterior: 1.0.0 |
| Sistema con el que se conecta | Backend REST BackVynils, en el computador de cada integrante |
| Versión mínima de Android | 5.0 Lollipop (API 21) |

### 1.2 Funcionalidades a probar

| ID | Funcionalidad | Qué permite | Prioridad | Tipo de prueba en el sprint |
|---|---|---|---|---|
| F1 | HU01 – Catálogo de álbumes | Ver la lista de álbumes y sus estados | Alta | Regresión + desempeño |
| F2 | HU02 – Detalle de un álbum | Ver la información completa de un álbum | Alta | Regresión + desempeño |
| F3 | Selección de rol | Elegir y cambiar el rol | Media | Regresión |
| F4 | Navegación entre secciones | Moverse entre Álbumes, Artistas y Coleccionistas | Alta | Regresión (ahora con pantallas reales) |
| F5 | HU03 – Listado de artistas | Ver músicos y bandas con sus estados | Alta | Nueva + desempeño |
| F6 | HU04 – Detalle de un artista | Ver la información de un artista y navegar a sus álbumes | Alta | Nueva + desempeño |
| F7 | HU05 – Listado de coleccionistas | Ver los coleccionistas con sus estados | Alta | Nueva + desempeño |
| F8 | HU06 – Detalle de un coleccionista | Ver la información de un coleccionista, su colección, favoritos y comentarios | Alta | Nueva + desempeño |
| F9 | Desempeño general | Uso de CPU, memoria y red sin ANR ni fugas | Alta | Perfilamiento en 3 celulares |

HU07 y HU08 no se prueban en este sprint (Sprint 3).

### 1.3 Arquitectura

La app sigue MVVM con Repository y Service Adapter; los diagramas de las seis historias están en [Diseño arquitectónico · Sprint 2](Diseno-Arquitectonico-Sprint-2). Para las pruebas importa que **todo pasa por el backend real** y que, con la caché en memoria nueva, la segunda vez que se abre un listado ya no se llama a la red (hay que probarlo).

### 1.4 Diagrama de contexto

```mermaid
flowchart LR
    usuario(["Usuario"])
    subgraph pruebas["Quien prueba"]
        manual["Pruebas manuales"]
        espresso["Espresso E2E<br/>nuevas + regresión"]
        unit["Pruebas unitarias<br/>ViewModel, Repository, Adapter"]
        profiler["Android Studio Profiler<br/>3 dispositivos"]
    end
    app["App Android Vinilos 2.0.0"]
    backend["Backend REST BackVynils<br/>puerto 3000"]
    imagenes["Servidores de imágenes"]
    usuario --> app
    manual --> app
    espresso --> app
    unit --> app
    profiler --> app
    app -->|/albums, /musicians, /bands, /collectors| backend
    app -->|imágenes| imagenes
```

### 1.5 Modelo de datos usado en el sprint

```mermaid
erDiagram
    ALBUM {
        int id
        string name
        string cover
        date releaseDate
        string genre
        string recordLabel
    }
    PERFORMER {
        int id
        string name
        string image
        string description
        date birthDate
        date creationDate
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
        string status
    }
    COMMENT {
        int id
        string description
        int rating
    }
    ALBUM }o--o{ PERFORMER : interpretado_por
    PERFORMER ||--o{ PERFORMER : banda_tiene_musicos
    COLLECTOR ||--o{ COLLECTOR_ALBUM : posee
    ALBUM ||--o{ COLLECTOR_ALBUM : en
    COLLECTOR }o--o{ PERFORMER : favoritos
    COLLECTOR ||--o{ COMMENT : escribe
    ALBUM ||--o{ COMMENT : recibe
```

### 1.6 Modelo de la interfaz

| Pantalla | Estados que se prueban |
|---|---|
| Catálogo y detalle de álbumes | Los del Sprint 1 (regresión) |
| Listado de artistas (HU03) | Cargando, lista, vacío, error con reintento, rotación |
| Detalle de artista (HU04) | Cargando, datos, sin álbumes, error, navegación a un álbum |
| Listado de coleccionistas (HU05) | Cargando, lista, vacío, error con reintento, rotación |
| Detalle de coleccionista (HU06) | Cargando, datos, sin álbumes, error |

---

## 2. Contexto de la estrategia

### 2.1 Objetivos

| ID | Objetivo | Cómo lo medimos | Fecha |
|---|---|---|---|
| OBJ-01 | Comprobar que HU03 a HU06 cumplen sus criterios de aceptación | Cada criterio tiene al menos un caso; mínimo 3 escenarios Espresso por historia | 13 nov. |
| OBJ-02 | Que los cambios del sprint no rompan HU01, HU02, rol ni navegación | La suite completa del Sprint 1 pasa sobre `develop` después de cada integración y al cierre | Continuo / 15 nov. |
| OBJ-03 | Conocer el consumo de recursos de las 6 historias y comprobar que no hay ANR ni fugas | Perfilamiento de CPU, memoria y red en 3 dispositivos, con antes y después de las optimizaciones | 15 nov. |
| OBJ-04 | La app funciona desde la versión mínima de Android y en distintos fabricantes | Suite en emulador API 22, emulador reciente y los 3 dispositivos | 15 nov. |
| OBJ-05 | Defectos controlados | Todo defecto es un issue `bug`; ninguno de severidad alta o crítica abierto al cierre | 15 nov. |
| OBJ-06 | Cubrir con pruebas unitarias la lógica nueva | Cada ViewModel y cada Repository de HU03–HU06 tiene su clase de pruebas unitarias (138 de 138 pasan en el proyecto) | 13 nov. |

### 2.2 Duración

| Dato | Valor |
|---|---|
| Inicio | 2 de noviembre de 2026 |
| Fin | 15 de noviembre de 2026 |
| Corte de la semana 5 | 8 de noviembre de 2026, 11:59 p. m. (estrategia y diseño en la wiki) |

### 2.3 Presupuesto de pruebas

#### Recursos humanos

| Integrante | Historia que construye | Historia que prueba (revisión cruzada) | Tareas de desempeño | Horas de pruebas |
|---|---|---|---|---|
| @fredy-alberto-varonguzman | HU04 (Detalle de artista) | HU03 (Listado de artistas) | Micro-optimizaciones, memoria y perfilamiento de HU04 (#63, #65) | 6 |
| @jframirezp | HU06 | Ninguna en la primera semana del sprint | Refactor común e hilos (#62) y micro-optimizaciones de HU06 (#63) | 5 |
| @sguerrero3 | HU03 (Listado de artistas) | HU05 (Listado de coleccionistas) | Micro-optimizaciones de HU01 a HU03 (#63) y perfilamiento en D3 (#66) | 10 |
| @EduardVillamilUA | HU05 (Listado de coleccionistas) | HU06 (Detalle de coleccionista) | Micro-optimizaciones de HU05 (#63), perfilamiento en D1 (#64) y regresión y release (#67) | 6 |

#### Recursos computacionales

| Recurso | Para qué lo usamos |
|---|---|
| 4 computadores personales | Android Studio, backend y emuladores |
| Emulador «Lollipop» (API 22) | Versión mínima y regresión |
| Emulador «Reciente» (API 37) | Pruebas del día a día |
| **3 dispositivos** (ver [Perfilamiento](Perfilamiento)) | Perfilamiento (D1 es un celular físico; D2 y D3, emuladores) |
| Cable USB o depuración inalámbrica | Conectar los celulares al perfilador |
| Android Studio Profiler (CPU, Memory, Network, Energy) | Perfilamiento |
| Android Lint | Micro-optimizaciones |
| LeakCanary (solo *debug*) | Apoyo en desarrollo para detectar fugas; la verificación se hace con el Profiler |
| GitHub | Código, defectos, resultados y wiki |

#### Restricciones

- El celular físico y el computador del backend deben estar en la misma red wifi, y el APK se compila con la IP del computador.
- El perfilamiento se hace sobre la compilación *debug* de `develop`, desde Android Studio con *Profile 'app' with complete data* (modo *debuggable*); el modo de bajo impacto (*profileable*) no sirve porque la compilación trae LeakCanary. Los números de *debug* son más altos que los de *release*.
- Los resultados de los celulares no son comparables si se miden con cargas distintas: siempre con los datos por defecto del backend y el mismo guion (sección 7 de [Perfilamiento](Perfilamiento)).

#### Resumen del presupuesto

| Concepto | Detalle | Costo |
|---|---|---|
| Horas del equipo | Ver la carga por integrante en [Sprint 2](Sprint-2) | Tiempo propio |
| Recursos computacionales | Computadores y celulares propios, herramientas gratuitas | $0 |
| Servicios externos | Ninguno | $0 |

---

## 3. Técnicas, niveles y tipos de prueba (TNT)

| Nivel | Tipo | Técnica | Objetivo |
|---|---|---|---|
| Unidad | Funcional, caja blanca | Pruebas unitarias de ViewModels, Repositories y Service Adapters con `FakeBackendApi` y `kotlinx-coroutines-test` | OBJ-06 |
| Sistema | Funcional, caja negra | Pruebas E2E con Espresso de HU03 a HU06 | OBJ-01 |
| Sistema | Funcional, regresión | Toda la suite Espresso del Sprint 1 sobre `develop` después de cada PR y al cierre | OBJ-02 |
| Sistema | Funcional, caja negra | Casos manuales de los estados de carga, vacío, error y rotación | OBJ-01 |
| Sistema | Funcional, exploratoria | Sesión exploratoria de 30 min por historia | OBJ-01, OBJ-05 |
| Sistema | No funcional, desempeño | Perfilamiento de CPU, memoria, red y energía con Android Studio Profiler; búsqueda de ANR y fugas | OBJ-03 |
| Sistema | No funcional, compatibilidad | Suite en API 22, API 37 y 3 dispositivos de distintas marcas y versiones | OBJ-04 |
| Código | Estático | Android Lint antes y después de las micro-optimizaciones | OBJ-03 |
| Aceptación | Funcional | Revisión contra los criterios de aceptación por quien no construyó la historia | OBJ-01 |

**Novedad frente al Sprint 1:** en el Sprint 1 dejamos fuera las pruebas unitarias y las de rendimiento. En este sprint entran las dos. (Ya existen pruebas unitarias de álbumes y rol en `app/src/test`, que se mantienen.)

## 4. Distribución del esfuerzo

- **Prioridad:** primero lo nuevo de mayor uso (listados HU03 y HU05), luego los detalles (HU04 y HU06), y en paralelo la regresión de HU01 y HU02, que es lo que ya está entregado.
- **Regresión automática:** cada PR a `develop` debe pasar `testDebugUnitTest` y la suite Espresso existente; quien revisa el PR lo verifica.
- **Desempeño con antes y después:** se perfila la versión `v1.0.0` (línea base) para HU01 y HU02 y se repite después de las optimizaciones. Para HU03–HU06 se perfila la primera versión integrada y la final.

### 4.1 Cronograma

| Semana | Actividad | Responsables | TNT |
|---|---|---|---|
| 5 (2–8 nov.) | Estrategia en la wiki, inventario de casos de HU03–HU06 | Felipe | Todos |
| 5 (2–8 nov.) | Línea base: Lint y perfilamiento de `v1.0.0` (HU01 y HU02) en los 3 celulares | Dueño de cada celular | Estático, desempeño |
| 5–6 | Pruebas unitarias de las capas de datos de HU03–HU06 | Cada responsable | Unidad |
| 6 (9–15 nov.) | Espresso y casos manuales de HU03–HU06 | Revisión cruzada | Sistema |
| 6 (9–15 nov.) | Regresión completa en API 22 y API 37 | Eduard | Regresión, compatibilidad |
| 6 (9–15 nov.) | Perfilamiento final de las 6 historias en los 3 celulares | Dueño de cada celular | Desempeño |
| 6 (9–15 nov.) | Resultados, defectos como issues y release `v2.0.0` | Todos | Aceptación |

## 5. Cómo probamos durante el sprint

Se mantiene el flujo del Sprint 1 (casos escritos antes de programar, prueba manual de la rama antes del PR, revisión cruzada, defectos como issues) con dos reglas nuevas:

1. **Ningún PR se integra si rompe la suite existente** (unitarias + Espresso).
2. **Cada historia se perfila antes de darla por terminada** y el resultado queda en [Perfilamiento](Perfilamiento).

## 6. Dispositivos

| Dispositivo | Versión de Android (API) | Para qué |
|---|---|---|
| Emulador «Lollipop» (Pixel) | 5.1 (API 22) | Versión mínima, regresión |
| Emulador «Reciente» (Pixel) | 17 (API 37) | Día a día |
| D1 HUAWEI JLN-LX3 (Eduard) | Android 12 (API 31) | Perfilamiento y compatibilidad |
| D2 Pixel 8, emulador (Fredy) | Android 17 (API 37) | Perfilamiento y compatibilidad |
| D3 Small Phone Low-End, emulador (Sebastián) | Android 17 (API 37) | Perfilamiento y compatibilidad |

## 7. Datos de prueba

Se usan los datos que el backend carga por defecto (migración `DataSetup`, o `sql/data.sql` para recargarlos, igual que en el Sprint 1):

| Entidad | Datos por defecto | Uso en las pruebas |
|---|---|---|
| Álbumes | Buscando América (100), Poeta del pueblo (101), A Night at the Opera (102), A Day at the Races (103) | HU01, HU02, álbumes de artistas y coleccionistas |
| Músicos | Rubén Blades Bellido de Luna (100), nacido el 16-07-1948; álbumes 100 y 101 | HU03, HU04 |
| Bandas | Queen (101), creada el 01-01-1970; álbumes 102 y 103 | HU03, HU04 |
| Coleccionistas | Manolo Bellon (100) · 3502457896 · manollo@caracol.com.co; Jaime Monsalve (101) · 3012357936 · jmonsalve@rtvc.com.co | HU05, HU06 |
| Colección | Manolo Bellon tiene Buscando América ($35, Active); Jaime Monsalve tiene Poeta del pueblo ($25, Active) | HU06 |
| Favoritos | Manolo Bellon → Rubén Blades; Jaime Monsalve → Queen | HU06 |
| Comentarios | Manolo Bellon en Buscando América; Jaime Monsalve en A Night at the Opera | HU06 |

Estos datos se verificaron con las pruebas de Espresso, que los usan en sus aserciones y pasaron el 15 de noviembre.

- Listado vacío de artistas: con el backend en Docker, desde la carpeta `BackVynils`, primero se borran las tablas que apuntan a `performer` (`performer_albums_album`, `performer_collectors_collector` y `performer_prize`) y al final los artistas. Antes de borrar sacamos un respaldo de esas cuatro tablas:

  ```
  docker compose exec -T db psql -U postgres -d vinyls -c "BEGIN; DELETE FROM public.performer_albums_album; DELETE FROM public.performer_collectors_collector; DELETE FROM public.performer_prize; DELETE FROM public.performer; COMMIT;"
  ```

  Los álbumes, coleccionistas, premios y comentarios no se tocan. Para volver a los datos por defecto se recarga el respaldo de esas tablas (o `sql/data.sql`) y se revisan `/musicians`, `/bands` y `/collectors`. Lo ejecutamos en el caso CP-HU03-07 en los dos emuladores.
- Listado vacío de coleccionistas: con el backend en Docker, desde la carpeta `BackVynils`:

  ```
  docker compose exec db psql -U postgres -d vinyls -c "delete from public.collector_album; delete from public.performer_collectors_collector; delete from public.comment; delete from public.collector;"
  ```

  Primero se borran las tablas que apuntan a `collector` (colección, favoritos y comentarios) y al final los coleccionistas, igual que en el comienzo de `sql/data.sql`. Para volver a los datos por defecto se recarga ese archivo. Lo ejecutamos en el caso CP-HU05-07 y luego recargamos `sql/data.sql` para volver a los datos por defecto.
- La imagen de Queen está en un servidor externo; si no carga, debe verse la imagen de respaldo (no es un defecto de la app).

## 8. Criterios de entrada y salida

| Momento | Condición |
|---|---|
| Empezar a probar una tarea | Está en `develop`, compila y el backend tiene los datos por defecto |
| Historia terminada | Pasan sus Espresso y unitarias, se ejecutaron sus casos manuales, la regresión sigue en verde, está perfilada y no hay defectos altos o críticos abiertos |
| Release `v2.0.0` aprobado | Todo pasa en API 22, API 37 y los 3 dispositivos; el APK se instala y abre en un celular físico |

## 9. Registro de defectos

Igual que en el Sprint 1: issue con etiqueta `bug`, milestone **Sprint 2**, etiqueta de la historia (`HU03`…`HU06`) y la etiqueta `regresion` si rompe algo que ya funcionaba o `desempeno` si sale del perfilamiento.

| Severidad | Qué significa |
|---|---|
| Crítica | La app se cierra, hay un ANR o no se puede usar la función principal |
| Alta | No se cumple un criterio de aceptación, o hay una fuga de memoria confirmada |
| Media | Funciona, pero con un problema visible o un consumo de recursos claramente alto |
| Baja | Detalle de apariencia |

Plantilla:

```
Título: [HU03] Resumen corto del defecto
Dónde ocurre: dispositivo, versión de Android, rama o commit
Pasos para reproducirlo:
1. ...
Resultado esperado:
Resultado obtenido:
Severidad: Crítica / Alta / Media / Baja
Caso de prueba relacionado: CP-HU03-xx  (o PERF-xx)
Evidencia: captura, video o captura del perfilador
```

## 10. Inventario de pruebas

**Tipo:** A = automática (Espresso), M = manual, U = unitaria. **Resultado:** Pendiente, Pasó o Falló, con el dispositivo entre paréntesis.

### 10.1 HU03 – Listado de artistas (diseña: @sguerrero3 · prueba: @fredy-alberto-varonguzman)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU03-01 | Ir a «Artistas» desde la barra inferior | A | Se ve la lista con al menos un artista | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU03-02 | Ver un músico y una banda en la lista | A | Aparecen «Rubén Blades Bellido de Luna» y «Queen» | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU03-03 | Tocar un artista | A | Se abre su detalle (HU04) | Pasó (API 22 y API 37, 15 nov., con la prueba corregida en #76) |
| CP-HU03-04 | Título de la pantalla | A | La barra superior dice «Artistas» | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU03-05 | Estado de carga | M | Se ve el indicador mientras responde el backend | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU03-06 | Error de red y reintento | M | Mensaje de error y Reintentar; con el backend encendido se muestra la lista | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU03-07 | Listado vacío | M | Mensaje de lista vacía | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU03-08 | Rotar la pantalla | M | La lista se mantiene y no se vuelve a pedir a la red | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU03-09 | `ArtistRepository` une músicos y bandas y usa la caché | U | Devuelve 2 artistas; la segunda llamada no llama a la API | Pasó (JVM local, 15 nov.) |
| CP-HU03-10 | Contador de la lista | A | Arriba de la lista aparece el número de artistas | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU03-11 | Deslizar hacia abajo para recargar | A | La lista se recarga y se sigue viendo | Pasó (API 22 y API 37, 15 nov.) |

### 10.2 HU04 – Detalle de un artista (diseña: @fredy-alberto-varonguzman · prueba: @sguerrero3)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU04-01 | Abrir el detalle de Rubén Blades | A | Se ven nombre, descripción y fecha de nacimiento | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU04-02 | Ver los álbumes del músico | A | Aparecen «Buscando América» y «Poeta del pueblo» | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU04-03 | Abrir el detalle de Queen | A | Se ven nombre, descripción, fecha de creación y sus álbumes | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU04-04 | Tocar un álbum del artista | A | Se abre el detalle del álbum (HU02) | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU04-05 | Volver al listado | A | El botón atrás regresa a Artistas | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU04-06 | Error al cargar el detalle | M | Mensaje de error y Reintentar | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU04-07 | Rotar la pantalla | M | El detalle se mantiene | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU04-08 | `ArtistDetailViewModel` y sus estados | U | Empieza en `Loading`; después queda en `Success` con el detalle o en `Error`; Reintentar vuelve a pedir el artista | Pasó (JVM local, 15 nov.) |

### 10.3 HU05 – Listado de coleccionistas (diseña: @EduardVillamilUA · prueba: @sguerrero3)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU05-01 | Ir a «Coleccionistas» desde la barra inferior | A | Se ve la lista con al menos un coleccionista | Pasó (API 22 y API 37, 7 nov.) |
| CP-HU05-02 | Ver los datos de la lista | A | Aparecen «Manolo Bellon» y «Jaime Monsalve». En la tarjeta de Manolo se ven sus iniciales «MB», su correo y su teléfono | Pasó (API 22 y API 37, 7 nov.) |
| CP-HU05-03 | Tocar un coleccionista | A | Se abre el detalle del coleccionista (HU06). El 7 de noviembre, antes de la HU06, salía un aviso de que el detalle llegaba pronto | Pasó (API 22 y API 37, 15 nov.; con el aviso, 7 nov.) |
| CP-HU05-04 | Título de la pantalla | A | La barra superior dice «Coleccionistas» | Pasó (API 22 y API 37, 7 nov.) |
| CP-HU05-05 | Estado de carga | M | Se ve el indicador mientras responde el backend | Pasó (API 22, 7 nov.) |
| CP-HU05-06 | Error de red y reintento | M | Mensaje de error y Reintentar; con el backend encendido se muestra la lista | Pasó (API 22 y API 37, 7 nov.) |
| CP-HU05-07 | Listado vacío | M | Mensaje «Aún no hay coleccionistas» | Pasó (API 22 y API 37, 8 nov.) |
| CP-HU05-08 | Rotar la pantalla | M | La lista se mantiene | Pasó (API 22 y API 37, 7 nov.) |
| CP-HU05-09 | Contador de la lista | A | Arriba de las tarjetas dice «2 coleccionistas» | Pasó (API 22 y API 37, 7 nov.) |
| CP-HU05-10 | `Collector.initials` | U | «Manolo Bellon» da «MB»; un solo nombre da una inicial en mayúscula; los espacios de más no cuentan; sin nombre da «?» | Pasó (JVM local, 7 nov.) |
| CP-HU05-11 | `CollectorServiceAdapter` convierte el JSON en modelo | U | Copia los cuatro datos, deja vacío lo que no llega y descarta al que no trae id | Pasó (JVM local, 7 nov.) |
| CP-HU05-12 | `CollectorRepository` traduce los errores | U | Sin conexión da `NoConnection`, un HTTP 500 da `Server` con el código, un JSON inválido da `Unexpected` y una lista vacía es un resultado exitoso | Pasó (JVM local, 7 nov.) |
| CP-HU05-13 | `CollectorListViewModel` y sus estados | U | Empieza en `Loading`; después queda en `Success`, `Empty` o `Error`; Reintentar vuelve a pedir la lista | Pasó (JVM local, 7 nov.) |

Los casos 01 a 04 y 09 están en `CollectorListE2ETest`. Los casos 10 a 13 son pruebas unitarias en `CollectorTest`, `CollectorServiceAdapterTest`, `CollectorRepositoryTest` y `CollectorListViewModelTest`. El 7 de noviembre corrimos las cinco pruebas de Espresso en los dos emuladores y las 22 pruebas unitarias en el computador. Los casos manuales 05 a 08 se hacen con el backend como se explica en la sección 7; el 07 (listado vacío) se ejecutó el 8 de noviembre en los dos emuladores y después se recargaron los datos por defecto. El caso 03 ya abre el detalle del coleccionista porque la HU06 está integrada.

### 10.4 HU06 – Detalle de un coleccionista (diseña: @jframirezp · prueba: @EduardVillamilUA)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU06-01 | Abrir el detalle de Manolo Bellon | A | Se ven nombre, teléfono y correo | Pasó (API 36, 12 nov.; API 22 y API 37, 15 nov.) |
| CP-HU06-02 | Ver la colección del coleccionista | A | Aparece «Buscando América» | Pasó (API 36, 12 nov.; API 22 y API 37, 15 nov.) |
| CP-HU06-03 | Ver los artistas favoritos | A | Aparece «Rubén Blades Bellido de Luna» | Pasó (API 36, 12 nov.; API 22 y API 37, 15 nov.) |
| CP-HU06-04 | Ver los comentarios | A | Aparece «The most relevant album of Ruben Blades» | Pasó (API 36, 12 nov.; API 22 y API 37, 15 nov.) |
| CP-HU06-05 | Volver al listado | A | El botón atrás regresa a Coleccionistas | Pasó (API 36, 12 nov.; API 22 y API 37, 15 nov.) |
| CP-HU06-06 | Error al cargar el detalle | M | Mensaje de error y Reintentar | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU06-07 | Rotar la pantalla | M | El detalle se mantiene y no se vuelve a pedir a la red | Pasó (API 22 y API 37, 15 nov.) |
| CP-HU06-08 | Tocar un álbum de la colección | A | Al tocar «Buscando América» se abre el detalle del álbum (HU02) con ese nombre | Pasó (API 36, 12 nov.; API 22 y API 37, 15 nov.) |
| CP-HU06-09 | `CollectorServiceAdapter` arma el detalle | U | Convierte comentarios, favoritos y colección; `getCollector` une `GET /collectors/{id}` con `GET /collectors/{id}/albums`; descarta al que no trae id y los álbumes sin id o sin álbum; si no llegan listas quedan vacías, el precio en 0 y el estado vacío; si el coleccionista no existe propaga el error | Pasó (JVM local, 12 nov.) |
| CP-HU06-10 | `CollectorRepository.getCollector` traduce los errores | U | Devuelve el coleccionista con su colección; un HTTP 404 da `NotFound` con el mensaje «No encontramos este coleccionista»; sin conexión da `NoConnection`; un HTTP 500 da `Server` con el código; un JSON inválido da `Unexpected` | Pasó (JVM local, 12 nov.) |
| CP-HU06-11 | `CollectorDetailViewModel` y sus estados | U | Empieza en `Loading`; después queda en `Success` con el coleccionista y su colección o en `Error` (no existe, sin conexión); Reintentar vuelve a `Loading` y luego a `Success`; sin el argumento `collectorId` no se puede crear | Pasó (JVM local, 12 nov.) |
| CP-HU06-12 | `CollectorDetailFormatter` | U | El precio 35 se muestra como «35»; el contador muestra la cantidad como número; «Active» es activo sin importar mayúsculas; cualquier otro estado es inactivo | Pasó (JVM local, 12 nov.) |

Los casos 01 a 05 y 08 están en `CollectorDetailE2ETest`, que necesita el backend recién levantado con los datos por defecto de la sección 7. Los casos 09 a 12 son pruebas unitarias en `CollectorServiceAdapterTest`, `CollectorRepositoryTest`, `CollectorDetailViewModelTest` y `CollectorDetailFormatterTest`; las dos primeras clases también tienen las pruebas de la HU05. Los casos manuales 06 y 07 se hacen con el backend como se explica en la sección 7 (el 06 se prueba con el backend apagado). El 12 de noviembre corrimos las seis pruebas de Espresso en el emulador API 36 (Android 16) y las pruebas unitarias en el computador (135 en total en el proyecto, todas pasaron). El 15 de noviembre corrimos la suite completa en API 22 y API 37 (6 de 6 en `CollectorDetailE2ETest` en cada una) y los casos manuales 06 y 07 en los dos emuladores.

### 10.5 Regresión (HU01, HU02, rol y navegación)

Se ejecutan **todos** los casos del [inventario del Sprint 1](Estrategia-de-Pruebas#10-inventario-de-pruebas) (CP-HU01-01 a 14 y CP-HU02-01 a 08). Cambio esperado: CP-HU01-05 ahora navega a la pantalla real de Artistas o Coleccionistas, no a la provisional. La prueba `se_puede_navegar_a_otra_seccion_y_volver_al_catalogo` pasó con las pantallas reales en API 22 y API 37 (15 nov.).

| Momento | Rama / commit | Suite | API 22 | API 37 | Responsable |
|---|---|---|---|---|---|
| Después de integrar HU03-T1 y HU05-T1 | – | Unitarias + Espresso | No se corrió en ese punto | No se corrió en ese punto | – |
| Después de integrar las pantallas | – | Unitarias + Espresso | No se corrió en ese punto | No se corrió en ese punto | – |
| Después de las optimizaciones de HU01/HU02 | `ae08362` | Unitarias + Espresso | Se cubrió en la corrida de cierre (mismo código) | 37 de 37 | Eduard |
| Cierre (`release/v2.0.0`) | `26b3e56` (`main`) | Espresso completo (37) y unitarias (138) | 37 de 37 | 37 de 37 | Eduard |

### 10.6 Desempeño

Los casos de perfilamiento (PERF-xx) y sus resultados están en [Perfilamiento](Perfilamiento), sección 7.

### 10.7 Trazabilidad

| Funcionalidad | Casos | Objetivo |
|---|---|---|
| F1–F4 (Sprint 1) | CP-HU01-01 a 14, CP-HU02-01 a 08 | OBJ-02, OBJ-04 |
| F5 – HU03 | CP-HU03-01 a 11 | OBJ-01, OBJ-06 |
| F6 – HU04 | CP-HU04-01 a 08 | OBJ-01 |
| F7 – HU05 | CP-HU05-01 a 13 | OBJ-01, OBJ-06 |
| F8 – HU06 | CP-HU06-01 a 12 | OBJ-01, OBJ-06 |
| F9 – Desempeño | PERF-01 a 09 | OBJ-03 |

## 11. Convenciones de Espresso

Las mismas del Sprint 1: clases que terminan en `E2ETest` en `app/src/androidTest/java/co/edu/uniandes/misw4203/vinilos/`, una por historia (`ArtistListE2ETest`, `ArtistDetailE2ETest`, `CollectorListE2ETest`, `CollectorDetailE2ETest`), nombres de prueba en frase, esperas con `waitFor` (no pausas fijas), elementos por `id`, animaciones desactivadas y `GrantPermissionRule` para el permiso de red local en API 37.

## 12. Riesgos

| Riesgo | Qué hacemos |
|---|---|
| Los cambios de desempeño (caché, despachadores) rompen pantallas que ya funcionaban | Regresión automática en cada PR; pruebas unitarias del repositorio con caché |
| Los celulares físicos no llegan al backend | Misma wifi, IP correcta en `BASE_URL`, firewall del computador abierto para el puerto 3000 |
| No conseguir 3 celulares distintos | El equipo tiene dos dispositivos Android; el docente aclaró el 11 de noviembre que el perfilamiento se puede hacer con dispositivos virtuales o emuladores, así que D2 y D3 pueden ser emuladores. Los dispositivos se registran en [Sprint 2](Sprint-2#6-dispositivos-para-el-perfilamiento) |
| Los números del perfilador varían entre ejecuciones | Mismo guion, mismos datos, 3 repeticiones y se reporta el promedio |
| Imágenes externas (Queen) caídas | Se verifica la imagen de respaldo; no se cuenta como defecto |
| Poco tiempo para pruebas al final | Fechas internas del cronograma del [Sprint 2](Sprint-2#5-cronograma) |

## 13. Resultados

### 13.1 Resumen por ciclo

**Pruebas unitarias (15 nov. 2026, `testDebugUnitTest`, `develop` en `ae08362`):** 138 de 138 pasan con #72 a #76 (136 antes). Se eliminó 1 plantilla (`ExampleUnitTest`) y se agregaron 3 pruebas de `clearCache()` de los repositorios (#73).

**Análisis estático (`lintDebug`):** 0 errores; de 36 a 34 advertencias y `Overdraw` de 3 a 0. Detalle en [Micro-optimizaciones](Micro-optimizaciones).


| Fecha | Dispositivo | Casos ejecutados | Pasaron | Fallaron | Defectos (issues) |
|---|---|---|---|---|---|
| 15 nov. 2026 | Emulador API 22 (Android 5.1.1), regresión de HU01 y HU02 sobre `v2.0.0` (`26b3e56`) | 16 (`AlbumCatalogE2ETest`, `AlbumDetailE2ETest` y `RoleSelectionE2ETest`) | 16 | 0 | Ninguno |
| 15 nov. 2026 | Emulador API 37 (Android 17), regresión de HU01 y HU02 sobre `v2.0.0` (`26b3e56`) | 16 (las mismas tres clases) | 16 (en la segunda corrida; la primera falló 16 por la pantalla apagada del emulador, ver 13.3) | 0 | Ninguno |
| 15 nov. 2026 | Emulador API 37 (AVD «Reciente», 4 GB de RAM), `develop` en `ae08362` con #68 a #76 | 37 de 37 pasan, según el reporte HTML (antes de #76 fallaba CP-HU03-03) | Todas | 0 | Ninguno; la prueba se corrigió en el PR #76 |
| 15 nov. 2026 | D1 (HUAWEI JLN-LX3, Android 12) | Perfilamiento de HU01 a HU06 sobre `ae08362` (ver [Perfilamiento](Perfilamiento)) | – | – | Ninguno |
| Semana 6 | D2 (Pixel 8, emulador, Android 17) | Perfilamiento de HU01 a HU06 (ver [Perfilamiento](Perfilamiento)) | – | – | Ninguno |
| 15 nov. 2026 | D3 (Small Phone Low-End, emulador, Android 17) | Perfilamiento de HU01 a HU06 (ver [Perfilamiento](Perfilamiento)) | – | – | Ninguno |
| 15 nov. 2026 | Emulador API 22 (Android 5.1.1), suite completa sobre `v2.0.0` (`26b3e56`) | 37 (las 7 clases de Espresso) | 37 | 0 | Ninguno |
| 15 nov. 2026 | Emulador API 37 (Android 17), suite completa sobre `v2.0.0` (`26b3e56`) | 37 (las mismas 7 clases) | 37 (en la segunda corrida; la primera falló 37 por un diálogo del sistema, ver 13.3) | 0 | Ninguno |
| 15 nov. 2026 | Computador (JVM), pruebas unitarias sobre `v2.0.0` | 138 | 138 | 0 | Ninguno |

### 13.2 Resultado de cada prueba de Espresso

| Clase | Prueba | Caso | API 22 | API 37 |
|---|---|---|---|---|
| AlbumCatalogE2ETest | 6 pruebas del Sprint 1, ver [13.3 del Sprint 1](Estrategia-de-Pruebas#133-resultado-de-cada-prueba-de-espresso) | CP-HU01 | Pasó (16 de 16 entre las tres clases, 15 nov.) | Pasó (16 de 16 entre las tres clases, 15 nov.) |
| RoleSelectionE2ETest | (3 pruebas) | CP-HU01-12 a 14 | Pasó (16 de 16 entre las tres clases, 15 nov.) | Pasó (16 de 16 entre las tres clases, 15 nov.) |
| AlbumDetailE2ETest | (7 pruebas) | CP-HU02 | Pasó (16 de 16 entre las tres clases, 15 nov.) | Pasó (16 de 16 entre las tres clases, 15 nov.) |
| ArtistListE2ETest | 6 pruebas de la HU03; `tocar_un_artista_abre_su_detalle` se actualizó en #76 | CP-HU03-01 a 04 | Pasaron 6 de 6 (15 nov.) | Pasaron 6 de 6 (15 nov.) |
| ArtistDetailE2ETest | 4 pruebas de la HU04 | CP-HU04-01 a 05 | Pasaron (15 nov.) | Pasaron (15 nov.) |
| CollectorListE2ETest | 5 pruebas: lista, datos de la tarjeta, toque, título y contador | CP-HU05-01 a 04 y 09 | Pasaron 5 de 5 | Pasaron 5 de 5 |
| CollectorTest | 6 pruebas unitarias de `Collector.initials` | CP-HU05-10 | No aplica (JVM) | No aplica (JVM) |
| CollectorServiceAdapterTest | 4 pruebas unitarias del adapter | CP-HU05-11 | No aplica (JVM) | No aplica (JVM) |
| CollectorRepositoryTest | 7 pruebas unitarias del repositorio | CP-HU05-12 | No aplica (JVM) | No aplica (JVM) |
| CollectorListViewModelTest | 5 pruebas unitarias del ViewModel | CP-HU05-13 | No aplica (JVM) | No aplica (JVM) |
| CollectorDetailE2ETest | 6 pruebas: nombre, teléfono y correo; álbum de la colección; artista favorito; comentario; flecha de volver y toque en un álbum | CP-HU06-01 a 05 y 08 | Pasaron 6 de 6 (15 nov.) | Pasaron 6 de 6 (API 36, 12 nov.; API 37, 15 nov.) |
| CollectorServiceAdapterTest | 8 pruebas unitarias de la HU06 (la clase tiene 12; las otras 4 son de la HU05) | CP-HU06-09 | No aplica (JVM) | No aplica (JVM) |
| CollectorRepositoryTest | 5 pruebas unitarias de `getCollector` (la clase tiene 12; las otras 7 son de la HU05) | CP-HU06-10 | No aplica (JVM) | No aplica (JVM) |
| CollectorDetailViewModelTest | 6 pruebas unitarias del ViewModel | CP-HU06-11 | No aplica (JVM) | No aplica (JVM) |
| CollectorDetailFormatterTest | 4 pruebas unitarias del formatter | CP-HU06-12 | No aplica (JVM) | No aplica (JVM) |

### 13.3 Hallazgos

| Hallazgo | Issue | Qué pasaba | Qué hicimos |
|---|---|---|---|
| HU05: ninguno | – | Con los casos ejecutados no encontramos defectos en el listado de coleccionistas | – |
| HU06: ninguno | – | Con los casos ejecutados no encontramos defectos en el detalle de un coleccionista | – |
| Regresión API 37 (HU01 y HU02): la primera corrida falló 16 de 16 | – | Todas las pruebas fallaron con `NoActivityResumedException` porque la pantalla del emulador estaba apagada (`mWakefulness=Asleep`); la app abría bien y no hubo crash ni ANR | Se despertó el emulador y se repitió una vez sin tocar nada más: pasaron 16 de 16. Es un problema del entorno, no de la app |
| Portadas: en la primera regresión los emuladores mostraron el disco por defecto | – | En la primera regresión de la mañana fallaron las 4 portadas en API 22 y en API 37 y no logramos explicar por qué. Al repetir el diagnóstico en la noche, en API 37 cargan las 4 y en API 22 cargan 3 de 4. La que falla es la de «A Night at the Opera» (`upload.wikimedia.org`) con `Trust anchor for certification path not found`: el Android 5.1.1 del emulador no tiene las raíces de Let's Encrypt (ISRG). El DNS y el reloj están bien y arrancar con `-dns-server 8.8.8.8` no cambia nada | Es una limitación de Android 5.1.1 y no del código; la app y la red funcionan. En el celular D1 las 4 se ven |
| La imagen de Queen no existe | – | La URL de la imagen de Queen en `/bands` (`pm1.narvii.com`) no resuelve en el DNS, ni desde los emuladores ni desde el computador, así que los artistas siempre muestran el micrófono por defecto | Es un dato del backend, no un defecto de la app. Se verifica que se vea la imagen de respaldo |
| Suite completa API 37: la primera corrida falló 37 de 37 | – | Todas las pruebas fallaron con `RootViewWithoutFocusException`. La pantalla estaba encendida; un diálogo del sistema «System UI isn't responding» tomó el foco después del arranque en frío del emulador | Se pulsó «Wait» y se repitió una vez sin tocar nada más: pasaron 37 de 37. Es un problema del emulador, no de la app |
| API 37: en una instalación limpia aparece el permiso de «dispositivos cercanos» | – | La app declara `ACCESS_LOCAL_NETWORK` y en Android 17 el sistema pregunta al abrirla. Las pruebas no se afectan, porque Gradle instala con permisos concedidos | En una demostración manual hay que pulsar «Allow» |
| El APK *debug* trae LeakCanary y un segundo ícono «Leaks» | – | `monkey -p` abre LeakCanary en vez de la app | Se abre la app con `am start -n co.edu.uniandes.misw4203.vinilos/.MainActivity` |
| HU03: la prueba CP-HU03-03 estaba desactualizada | PR #76 | Esperaba el aviso «el detalle del artista estará disponible muy pronto», pero desde la HU04 al tocar un artista se abre su detalle. Ya fallaba en `develop`, no por las optimizaciones | Se actualizó la prueba (ahora `tocar_un_artista_abre_su_detalle`, que revisa el nombre en el detalle) y se borró el string `artist_detail_coming_soon`, que ya no se usaba |

### 13.4 Capturas

**HU03 (15 nov.).**

| Caso | API 22 (Android 5.1.1) | API 37 (Android 17) |
|---|---|---|
| CP-HU03-01, 02 y 04: lista de artistas | ![](imagenes/cp-hu03-01-lista-api22.png) | ![](imagenes/cp-hu03-01-lista-api37.png) |
| CP-HU03-05: estado de carga | ![](imagenes/cp-hu03-05-carga-api22.png) | ![](imagenes/cp-hu03-05-carga-api37.png) |
| CP-HU03-06: error con el backend apagado | ![](imagenes/cp-hu03-06-error-api22.png) | ![](imagenes/cp-hu03-06-error-api37.png) |
| CP-HU03-06: Reintentar con el backend encendido | ![](imagenes/cp-hu03-06-reintento-api22.png) | ![](imagenes/cp-hu03-06-reintento-api37.png) |
| CP-HU03-07: listado vacío | ![](imagenes/cp-hu03-07-vacio-api22.png) | ![](imagenes/cp-hu03-07-vacio-api37.png) |
| CP-HU03-08: rotar la pantalla | ![](imagenes/cp-hu03-08-rotacion-api22.png) | ![](imagenes/cp-hu03-08-rotacion-api37.png) |

En CP-HU03-08 medimos los bytes de red del contenedor del backend antes y después de rotar y no cambiaron, así que la rotación no vuelve a pedir la lista. Las capturas horizontales de API 22 se giraron 90° para poder leerlas.

**Regresión de HU01 y HU02 sobre `v2.0.0` (15 nov.).** En esta corrida de la mañana las portadas aparecen como el disco por defecto en las dos APIs; al repetir la revisión en la noche cargaron (ver hallazgo en 13.3).

| Pantalla | API 22 (Android 5.1.1) | API 37 (Android 17) |
|---|---|---|
| Selección de rol | ![](imagenes/reg-v200-api22-01-rol.png) | ![](imagenes/reg-v200-api37-01-rol.png) |
| Catálogo (4 álbumes) | ![](imagenes/reg-v200-api22-02-catalogo.png) | ![](imagenes/reg-v200-api37-02-catalogo.png) |
| Detalle de «Buscando América» | ![](imagenes/reg-v200-api22-03-detalle.png) | ![](imagenes/reg-v200-api37-03-detalle.png) |


| Caso | API 22 | API 37 / celular |
|---|---|---|
| CP-HU04-01, 02, 03 y 04: detalle de un artista | ![](imagenes/cp-hu02-01-detalle-api22.png) | ![](imagenes/CP-HU04-01-Detalle-Album.png) |
| CP-HU04-05: Volver al listado | ![](imagenes/cp-hu02-05-reintento-api22.png) | ![](imagenes/CP-HU04-05-Volver-Listado.png) |
| CP-HU04-06: Error al cargar el detalle | ![](imagenes/cp-hu02-05-error-api22.png) | ![](imagenes/CP-HU04-06-Error-Detalle-Conexion-Backend.png) |
| CP-HU04-07: Rotar pantalla | ![](imagenes/cp-hu02-08-rotacion-api22.png) | ![](imagenes/CP-HU04-07-Rotar-Pantalla.png) |
| CP-HU05-01, 02, 04 y 09: lista de coleccionistas | ![](imagenes/cp-hu05-01-lista-api22.png) | ![](imagenes/cp-hu05-01-lista-api37.png) |
| CP-HU05-03: aviso al tocar un coleccionista (7 nov., antes de la HU06) | ![](imagenes/cp-hu05-03-toque-api22.png) | ![](imagenes/cp-hu05-03-toque-api37.png) |
| CP-HU05-05: estado de carga | ![](imagenes/cp-hu05-05-carga-api22.png) | No aplica |
| CP-HU05-06: error con el backend apagado | ![](imagenes/cp-hu05-06-error-api22.png) | ![](imagenes/cp-hu05-06-error-api37.png) |
| CP-HU05-06: Reintentar con el backend encendido | ![](imagenes/cp-hu05-06-reintento-api22.png) | ![](imagenes/cp-hu05-06-reintento-api37.png) |
| CP-HU05-07: listado vacío | ![](imagenes/cp-hu05-07-vacio-api22.png) | ![](imagenes/cp-hu05-07-vacio-api37.png) |
| CP-HU05-08: rotar la pantalla | ![](imagenes/cp-hu05-08-rotacion-api22.png) | ![](imagenes/cp-hu05-08-rotacion-api37.png) |
| CP-HU06-01 a 04: detalle de un coleccionista | ![](imagenes/cp-hu06-01-detalle-api22.png) ![](imagenes/cp-hu06-01b-detalle-api22.png) | ![](imagenes/cp-hu06-01-detalle-api37.png) |
| CP-HU06-05: volver al listado | ![](imagenes/cp-hu06-05-volver-api22.png) | ![](imagenes/cp-hu06-05-volver-api37.png) |
| CP-HU06-06: error con el backend apagado | ![](imagenes/cp-hu06-06-error-api22.png) | ![](imagenes/cp-hu06-06-error-api37.png) |
| CP-HU06-06: Reintentar con el backend encendido | ![](imagenes/cp-hu06-06-reintento-api22.png) | ![](imagenes/cp-hu06-06-reintento-api37.png) |
| CP-HU06-07: rotar la pantalla | ![](imagenes/cp-hu06-07-rotacion-api22.png) | ![](imagenes/cp-hu06-07-rotacion-api37.png) |
| CP-HU06-08: tocar un álbum de la colección | ![](imagenes/cp-hu06-08-album-api22.png) | ![](imagenes/cp-hu06-08-album-api37.png) |
