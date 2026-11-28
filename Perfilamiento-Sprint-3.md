# Perfilamiento de la app · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 28 de noviembre de 2026

Reporte del perfilamiento de las once historias (HU01 a HU11) en tres dispositivos diferentes. Continúa el [perfilamiento del Sprint 2](Perfilamiento), que se usa como línea base de HU01 a HU06. Issues de la actividad: [#158](https://github.com/MISO-Proyectos/MISW4203_202615/issues/158) (manejo de recursos del Sprint 3) y, por dispositivo, [#160](https://github.com/MISO-Proyectos/MISW4203_202615/issues/160) (D1), [#161](https://github.com/MISO-Proyectos/MISW4203_202615/issues/161) (D2) y [#162](https://github.com/MISO-Proyectos/MISW4203_202615/issues/162) (D3)

## 1. Dispositivos

| ID | Dueño | Marca y modelo | Android (API) | Capa del fabricante | CPU | RAM | Resolución / densidad | Gama |
|---|---|---|---|---|---|---|---|---|
| D1 | Eduard | HUAWEI JLN-LX3 | Android 12 (API 31) | EMUI 13 | arm64-v8a, 8 núcleos (Snapdragon 680) | 5.5 GB | 1080x2388 (480 dpi) | Gama media-baja |
| D2 | Eduard | Pixel 8 (emulador) | Android 17 (API 37) | Android puro | x86_64, 4 núcleos | 4 GB | 1080x2400 (420 dpi) | Gama alta |
| D3 | Sebastián | Small Phone Low-End (emulador) | Android 17 (API 37) | Android puro | x86_64, 2 núcleos | 4 GB | 720x1280 (320 dpi) | Gama baja |

## 2. Herramientas

| Herramienta | Qué medimos |
|---|---|
| Android Studio Profiler – **CPU** | Uso de CPU (%), hilos activos y trabajo en el hilo `main` (grabación *System Trace* o *Java/Kotlin Method Sample*) |
| Android Studio Profiler – **Memory** | Memoria total (PSS) y por categoría (Java, Native, Graphics, Code, Stack, Others); asignaciones |
| Android Studio Profiler – **Network** (*Network Inspector*) | Número de llamadas, tamaño de las respuestas y tiempos |
| `adb shell am start -W` | Tiempo de arranque en frío (`TotalTime`) |
| `adb shell dumpsys gfxinfo co.edu.uniandes.misw4203.vinilos` | Cuadros dibujados y cuadros lentos (*janky frames*) al desplazar |
| `adb shell dumpsys meminfo co.edu.uniandes.misw4203.vinilos` | Memoria total (PSS) para comparar sin el perfilador |
| Android Studio Profiler – *Force GC* y *Capture Heap Dump* | Memoria final frente a la inicial y búsqueda de fugas de Activity y fragmentos |
| LeakCanary 2.14 (solo *debug*) | Apoyo en desarrollo: avisa si una pantalla destruida sigue en memoria. **No es medición oficial** |
| `am dumpheap`, Shark CLI y Perfetto (`adb`) | Para D1, donde el Profiler en vivo no funcionó en el Sprint 2: *heap dumps* analizados con Shark para contar Activities y fragmentos, y *System Trace* con `perfetto` para la CPU |
| Logcat (filtro `ANR`, `StrictMode`) | ANR y violaciones de StrictMode en el hilo principal |

Los comandos, las 3 repeticiones con promedio y una plantilla de tabla están en la [Guía de perfilamiento](Guia-de-Perfilamiento).

## 3. Condiciones de medición

Son las mismas del Sprint 2, para que los números sean comparables entre celulares y entre versiones.

| Condición | Valor |
|---|---|
| Compilación | La variante *debug* de `develop` en los tres dispositivos, con LeakCanary y StrictMode. D1 y D2 se midieron con `adb` y el mismo script, sin el Profiler (ver sus notas en 5.2). El plan era usar Android Studio con **Profile 'app' with complete data** (modo *debuggable*); el modo de bajo impacto (*profileable*) no sirve, porque con LeakCanary la app se cierra al abrir («LeakCanary in non-debuggable build»). Al ser *debug*, CPU y memoria salen algo más altas que en un uso normal |
| Versiones medidas | `v2.0.0` (línea base del Sprint 2, solo HU01 a HU06 y el arranque) y la versión final: `develop` en `597cddb` (D1) y en `d0a9436` (D2), que es el código de `v3.0.0` (la rama del release solo cambia la versión, el README y el APK); D3 no registra el commit medido. HU07 a HU11 no existen en `v2.0.0`, así que solo se miden en la versión final |
| Backend | BackVynils recién levantado con los datos por defecto (PostgreSQL 16 y `setval` a 1000, según el [README](https://github.com/MISO-Proyectos/MISW4203_202615#preparar-el-backend-para-correr-todas-las-pruebas)). La URL se configura con `vinilos.baseUrl` en `local.properties`, o es `http://10.0.2.2:3000/` en emulador |
| Estado del dispositivo | Batería sobre 50 %, sin ahorro de energía, otras apps cerradas |
| Repeticiones | 3 por escenario; se reporta el promedio (en D2, menos repeticiones de PERF-07 a PERF-11: ver sus notas) |
| Inicio de cada medición | App cerrada por completo: `adb shell am force-stop co.edu.uniandes.misw4203.vinilos` |

## 4. Guion de perfilamiento (escenarios)

Los escenarios PERF-00 a PERF-06 son los del [Sprint 2](Perfilamiento#5-guion-de-perfilamiento-escenarios). Los de rotación, caché y recorrido completo, que allá eran PERF-07 a PERF-09, aquí son PERF-12 a PERF-14, porque PERF-07 a PERF-11 son las historias nuevas.

**Escenarios que escriben datos (PERF-07 a PERF-11).** Guardan registros reales en el backend, así que:

- Usan **nombres únicos** (por ejemplo `PERF-D1-r1`, con el dispositivo y el número de repetición) y no tocan los álbumes 100 a 103, los artistas 100 y 101 ni los coleccionistas 100 y 101.
- La app no crea coleccionistas: el coleccionista propio de cada repetición se crea antes por la API (`POST /collectors` con nombre, teléfono y correo únicos), igual que las [pruebas E2E](Estrategia-de-Pruebas-Sprint-3#7-datos-de-prueba) con `BackendFixtures`. Cada repetición usa un coleccionista y un álbum nuevos: si se repite el mismo par, la app avisa que ya existe y no guarda.
- En HU10 el artista (Rubén Blades o Queen) solo se elige; el favorito queda guardado en el coleccionista propio y no se cambia nada del artista.
- **Después de perfilar hay que recrear el backend** (README) para que los datos por defecto queden limpios para las demás pruebas.
- Todos entran con el rol **Coleccionista**.

| ID | Historia | Escenario | Qué se mide |
|---|---|---|---|
| PERF-00 | Todas | Arranque en frío hasta la pantalla de rol | Tiempo de arranque (`TotalTime`), memoria inicial |
| PERF-01 | HU01 | Elegir Visitante → catálogo cargado → desplazar hasta el final y volver arriba 3 veces | CPU pico, memoria, llamadas de red, cuadros lentos |
| PERF-02 | HU02 | Abrir el detalle de «Buscando América» → volver → repetir con los 4 álbumes | Memoria tras abrir y cerrar (¿vuelve a bajar?), red, fugas |
| PERF-03 | HU03 | Barra inferior → Artistas → desplazar | CPU, memoria, tiempo de carga (llamadas en paralelo) |
| PERF-04 | HU04 | Abrir Rubén Blades y Queen → abrir un álbum desde el artista → volver | Memoria, red, fugas |
| PERF-05 | HU05 | Barra inferior → Coleccionistas | CPU, memoria, red |
| PERF-06 | HU06 | Abrir Manolo Bellon y Jaime Monsalve → volver | Memoria, red, fugas |
| PERF-07 | HU07 | **Pasos:** entrar como Coleccionista → Catálogo → botón «Agregar álbum» → llenar nombre (único), URL de la portada (`https://…`), fecha de lanzamiento (selector, no futura), género, sello y descripción → «Guardar álbum» → ver el álbum nuevo en el catálogo.<br>**Datos:** un álbum nuevo con nombre único por repetición; ningún álbum por defecto | Memoria antes de abrir el formulario, con el formulario abierto y después de volver al catálogo; CPU pico al guardar; llamadas de red (se espera el `POST /albums` y la recarga del catálogo, porque guardar borra la caché); tiempo desde tocar «Guardar álbum» hasta ver el catálogo; fugas |
| PERF-08 | HU08 | **Pasos:** abrir el detalle del álbum creado en PERF-07 → «Agregar track» → nombre único y duración `MM:SS` (por ejemplo `03:30`) → «Guardar track» → volver al detalle y ver el track nuevo.<br>**Datos:** el álbum de PERF-07; nunca los álbumes 100 a 103 | Memoria antes y después de guardar; llamadas de red al guardar y al volver al detalle; tiempo de guardado; cuadros lentos al volver al detalle; fugas |
| PERF-09 | HU09 | **Pasos:** abrir el detalle del álbum de PERF-07 → «Comentar» → elegir el coleccionista propio en la lista → calificación de 1 a 5 estrellas → comentario con texto (hasta 500 caracteres) → «Publicar comentario» → ver el comentario en el detalle.<br>**Datos:** el álbum de PERF-07 y un coleccionista propio con nombre único; nunca los coleccionistas 100 y 101 | Memoria antes y después; llamadas de red (lista de coleccionistas, que usa la caché si ya se pidió, el `POST` del comentario y la recarga del detalle); tiempo de guardado; fugas |
| PERF-10 | HU10 | **Pasos:** Artistas → abrir Rubén Blades (y repetir con Queen) → «Agregar a favoritos» → elegir el coleccionista propio → «Agregar a favoritos» → volver al detalle del artista.<br>**Datos:** el artista solo se elige; el favorito queda en un coleccionista propio con nombre único, distinto en cada repetición | Memoria antes y después; llamadas de red (se espera una consulta de los favoritos del coleccionista y el `POST`); tiempo de guardado; fugas |
| PERF-11 | HU11 | **Pasos:** abrir el detalle del álbum creado en PERF-07 → «Agregar a colección» → elegir el coleccionista propio → precio entero positivo (por ejemplo `50000`) → estado Activo o Inactivo → «Agregar a la colección» → volver al detalle.<br>**Datos:** el álbum de PERF-07 y un coleccionista propio con nombre único; nunca los álbumes 100 a 103 ni los coleccionistas 100 y 101 | Memoria antes y después; llamadas de red (carga del álbum para la tarjeta, lista de coleccionistas, consulta de la colección y el `POST`); tiempo de guardado; fugas |
| PERF-12 | Todas | Rotar la pantalla 5 veces en cada listado (Catálogo, Artistas, Coleccionistas) y, además, 5 veces con un formulario abierto y a medio llenar (HU07 a HU11) | Memoria (no debe crecer) y que no se repitan las llamadas de red; en los formularios, que se conserven los datos escritos |
| PERF-13 | Todas | Volver a un listado ya visitado (caché): Catálogo, Artistas y Coleccionistas | Llamadas de red evitadas. Después de guardar un álbum en PERF-07 el catálogo sí debe volver a pedirse (la caché se borra) |
| PERF-14 | Todas | Recorrido completo de las 11 historias durante 3 minutos y luego **Force GC**. El recorrido incluye una pasada por cada formulario (HU07 a HU11) con datos únicos | Memoria final frente a la inicial. Si no baja tras *Force GC*, *heap dump* para buscar fugas de Activity y fragmentos |

## 5. Resultados

### 5.1 Arranque (PERF-00)

| Dispositivo | `v2.0.0` TotalTime (ms) | `v3.0.0` TotalTime (ms) | Memoria inicial `v3.0.0` (MB) |
|---|---|---|---|
| D1 | 1433 | 1486 | 96.2 |
| D2 | 980 (Sprint 2, otro método; no comparable) | 2399 | 58.8 |
| D3 | 1384 | 1447 | 60.1 |

**D1.** El valor de `v2.0.0` es el de la tabla 6.1 de [Perfilamiento](Perfilamiento) del Sprint 2; no se volvió a medir. La columna `v3.0.0` de D1 se midió sobre `develop` en `597cddb`, antes de publicar esa versión.

**D2.** Promedio de 3 repeticiones sobre `develop` en `d0a9436` (2075, 2251, 2872 ms). El valor de `v2.0.0` es el de la tabla 6.1 de [Perfilamiento](Perfilamiento), tomado con otro emulador y otro método (nota de D2 en 5.3). Es un valor con reserva: en esa sesión al equipo de medición le faltaba memoria para el emulador (ver las notas de D2 en 5.2), así que no se compara con D1 ni con D3.

**D3.** Los dos valores se tomaron en este sprint (ver la nota de D3 en 5.3). En el Sprint 2, `v2.0.0` dio 1261 ms en D3 (tabla 6.1 de [Perfilamiento](Perfilamiento)); la comparación de 5.3 usa la medición de este sprint.

### 5.2 Resultados por historia y dispositivo (versión final `v3.0.0`)

| Historia | Escenario | Dispositivo | CPU promedio (%) | CPU pico (%) | Memoria total (MB) | Java (MB) | Graphics / Native (MB) | Llamadas de red | Datos recibidos (KB) | Tiempo de respuesta (ms) | Cuadros lentos (%) | ANR | Fugas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HU01 | PERF-01 | D1 | 4.1 % (33 %) | 12.6 % (101 %) | 108.9 MB | 14.7 MB | 40.5 / 14.2 MB | 1 | 4.6 KB | no medido | 3.9 % | 0 | 0 (LeakCanary) |
| HU01 | PERF-01 | D2 | Sin dato | Sin dato | 65.7 MB | 12.6 MB | 0* / 13.9 MB | 1 | 4.6 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU01 | PERF-01 | D3 | 14.5 % (29 %) | 49.8 % (100 %) | 64.5 MB | 12.4 MB | 0* / 13.5 MB | 1 | 4.8 KB | 819 ms | 7.3 % | 0 | 0 (LeakCanary) |
| HU02 | PERF-02 | D1 | 4.1 % (33 %) | 13.6 % (109 %) | 119.3 MB | 14.8 MB | 40.5 / 22.2 MB | 4 | 4.6 KB | no medido | 7.7 % | 0 | 0 (LeakCanary) |
| HU02 | PERF-02 | D2 | Sin dato | Sin dato | 72.1 MB | 12.5 MB | 0* / 19.9 MB | 4 | 4.6 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU02 | PERF-02 | D3 | 2.9 % (6 %) | 20.2 % (40 %) | 68.9 MB | 12.4 MB | 0* / 17.2 MB | 4 | 4.8 KB | 614 ms (primer detalle) | 10.0 % | 0 | 0 (LeakCanary) |
| HU03 | PERF-03 | D1 | 4.2 % (34 %) | 11.7 % (94 %) | 111.2 MB | 15.0 MB | 40.5 / 13.9 MB | 2 | 3.4 KB | no medido | 5.9 % | 0 | 0 (LeakCanary) |
| HU03 | PERF-03 | D2 | Sin dato | Sin dato | 68.1 MB | 12.9 MB | 0* / 14.2 MB | 2 | 3.4 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU03 | PERF-03 | D3 | 8.2 % (16 %) | 31.2 % (62 %) | 64.7 MB | 12.3 MB | 0* / 13.1 MB | 2 | 3.5 KB | 743 ms | 8.5 % | 0 | 0 (LeakCanary) |
| HU04 | PERF-04 | D1 | 4.3 % (35 %) | 12.3 % (98 %) | 118.1 MB | 15.2 MB | 40.5 / 19.9 MB | 4 | 5.8 KB | no medido | 3.2 % | 0 | 0 (LeakCanary) |
| HU04 | PERF-04 | D2 | Sin dato | Sin dato | 71.3 MB | 11.6 MB | 0* / 18.0 MB | 4 | 5.8 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU04 | PERF-04 | D3 | 3.7 % (7 %) | 30.9 % (62 %) | 68.4 MB | 12.7 MB | 0* / 15.8 MB | 3 | 4.9 KB | 103 ms (primer detalle) | 12.6 % | 0 | 0 (LeakCanary) |
| HU05 | PERF-05 | D1 | 4.0 % (32 %) | 12.1 % (97 %) | 108.1 MB | 14.4 MB | 40.5 / 12.8 MB | 1 | 1.5 KB | no medido | 8.3 % | 0 | 0 (LeakCanary) |
| HU05 | PERF-05 | D2 | Sin dato | Sin dato | 64.8 MB | 12.4 MB | 0* / 13.3 MB | 1 | 1.5 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU05 | PERF-05 | D3 | 4.8 % (10 %) | 28.2 % (56 %) | 65.7 MB | 13.1 MB | 0* / 13.7 MB | 1 | 1.6 KB | 719 ms | 10.3 % | 0 | 0 (LeakCanary) |
| HU06 | PERF-06 | D1 | 3.8 % (31 %) | 12.1 % (97 %) | 111.6 MB | 15.0 MB | 40.5 / 14.8 MB | 4 | 2.9 KB | no medido | 6.9 % | 0 | 0 (LeakCanary) |
| HU06 | PERF-06 | D2 | Sin dato | Sin dato | 65.7 MB | 12.5 MB | 0* / 13.5 MB | 4 | 2.9 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU06 | PERF-06 | D3 | 3.2 % (6 %) | 27.3 % (55 %) | 65.9 MB | 12.7 MB | 0* / 13.7 MB | 4 | 3.0 KB | 112 ms (primer detalle) | 14.5 % | 0 | 0 (LeakCanary) |
| HU07 | PERF-07 | D1 | 4.6 % (37 %) | 13.7 % (110 %) | 121.1 MB | 15.4 MB | 40.5 / 16.2 MB | 3 | 10.5 KB | 643 ms | 5.1 % | 0 | 0 (LeakCanary) |
| HU07 | PERF-07 | D2 | Sin dato | Sin dato | 75.2 MB | 14.0 MB | 0* / 17.4 MB | 3 | 10.1 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU07 | PERF-07 | D3 | 4.7 % (9 %) | 38.4 % (77 %) | 75.8 MB | 14.0 MB | 0* / 16.9 MB | 3 | 10.8 KB | 692 ms | 61.7 %† | 0 | 0 (LeakCanary) |
| HU08 | PERF-08 | D1 | 3.7 % (30 %) | 12.9 % (103 %) | 115.9 MB | 14.8 MB | 40.5 / 17.6 MB | 5 | 6.5 KB | 772 ms | 5.0 % | 0 | 0 (LeakCanary) |
| HU08 | PERF-08 | D2 | Sin dato | Sin dato | 72.9 MB | 13.2 MB | 0* / 17.4 MB | 5 | 6.1 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU08 | PERF-08 | D3 | 3.9 % (8 %) | 39.7 % (79 %) | 74.2 MB | 13.4 MB | 0* / 16.5 MB | 5 | 6.8 KB | 287 ms | 65.7 %† | 0 | 0 (LeakCanary) |
| HU09 | PERF-09 | D1 | 4.0 % (32 %) | 12.5 % (100 %) | 116.3 MB | 15.0 MB | 40.5 / 17.8 MB | 6 | 10.0 KB | 531 ms | 3.9 % | 0 | 0 (LeakCanary) |
| HU09 | PERF-09 | D2 | Sin dato | Sin dato | 74.4 MB | 13.4 MB | 0* / 18.0 MB | 6 | 9.1 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU09 | PERF-09 | D3 | 4.2 % (8 %) | 38.9 % (78 %) | 76.0 MB | 13.6 MB | 0* / 17.1 MB | 6 | 9.3 KB | 233 ms | 59.0 %† | 0 | 0 (LeakCanary) |
| HU10 | PERF-10 | D1 | 4.0 % (32 %) | 13.2 % (106 %) | 119.1 MB | 15.4 MB | 40.5 / 16.8 MB | 10 | 17.6 KB | 240 ms | 2.6 % | 0 | 0 (LeakCanary) |
| HU10 | PERF-10 | D2 | Sin dato | Sin dato | 72.0 MB | 13.2 MB | 0* / 16.5 MB | 10 | 16.7 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU10 | PERF-10 | D3 | 3.4 % (7 %) | 38.5 % (77 %) | 72.3 MB | 13.2 MB | 0* / 15.8 MB | 10 | 17.9 KB | 605 ms | 75.5 %† | 0 | 0 (LeakCanary) |
| HU11 | PERF-11 | D1 | 4.3 % (34 %) | 13.1 % (105 %) | 115.2 MB | 15.0 MB | 40.5 / 18.4 MB | 6 | 11.1 KB | 314 ms | 4.4 % | 0 | 0 (LeakCanary) |
| HU11 | PERF-11 | D2 | Sin dato | Sin dato | 72.3 MB | 13.0 MB | 0* / 17.4 MB | 6 | 9.3 KB | Sin dato | Sin dato | 0 | 0 (LeakCanary) |
| HU11 | PERF-11 | D3 | 3.8 % (8 %) | 39.8 % (80 %) | 75.2 MB | 13.4 MB | 0* / 16.8 MB | 6 | 12.3 KB | 212 ms | 71.7 %† | 0 | 0 (LeakCanary) |

**Notas de la tabla.**

- 0\*: los emuladores (D2 y D3) no reportan la memoria *Graphics* (sale en 0).
- †: cuadros lentos de D3 en HU07 a HU11 afectados por el *render* por software del emulador en esa sesión; no se toman como un problema de la app.
- En D3, HU01 a HU06 conservan los valores del Sprint 2 (`v2.0.0`); en este sprint se midieron HU07 a HU11 y PERF-00 (alcance de [#162](https://github.com/MISO-Proyectos/MISW4203_202615/issues/162)). PERF-12 a PERF-14 no tienen dato en D3 (tabla 5.4).

**Notas de D1.**

- **Compilación:** *debug* de `develop` en `597cddb` (incluye los PR [#180](https://github.com/MISO-Proyectos/MISW4203_202615/pull/180) y [#182](https://github.com/MISO-Proyectos/MISW4203_202615/pull/182)), hecha desde un clon limpio e instalada con `adb`. No se usó el Profiler de Android Studio. La app todavía marca la versión 2.1.0. Trae LeakCanary y StrictMode (`detectAll`, `penaltyLog`), así que arranque, CPU y memoria salen algo inflados.
- **Herramientas:** `am start -W` (arranque), `dumpsys meminfo` (memoria), `dumpsys gfxinfo` (cuadros), `/proc/<pid>/stat` (CPU), Logcat y registro de OkHttp (red, ANR y StrictMode), LeakCanary y Shark CLI 2.14 (fugas).
- **Método:** 3 repeticiones por escenario, cada una con la app cerrada. Se entra siempre como Coleccionista. Los toques van con `adb input`; antes de cada repetición se hizo una pasada sin medir para ubicar los elementos con `uiautomator`.
- **CPU:** una muestra por segundo desde la pantalla de rol hasta el final del escenario, sin los segundos en que se leía la memoria. Va como % de la capacidad total (8 núcleos) y entre paréntesis como % de un núcleo.
- **Memoria y cuadros:** la memoria total es el PSS al final del escenario. Los cuadros lentos son los *janky frames* de `gfxinfo`, reiniciado antes del escenario.
- **Red:** solo la API, no las carátulas. En HU02 a HU06 no se cuentan las llamadas de los listados que ya mide otra historia, como en el Sprint 2. En HU07 a HU11 se cuenta el escenario completo; sus KB dependen de la cantidad de datos de prueba.
- **Tiempo de respuesta (HU07 a HU11):** desde el toque en guardar hasta la última respuesta de la API. No incluye el dibujo de la pantalla e incluye la demora de `adb input`. En HU01 a HU06: `no medido`.
- **Fugas:** contadores de `Activities` y `ViewRootImpl` (1 y 1 al final de HU01 a HU11) y avisos de LeakCanary. A veces LeakCanary informó 2 objetos retenidos y poco después que ya se habían recolectado; se reporta el estado final. Sus revisiones pueden alterar CPU y memoria.
- **GC forzado:** `run-as <paquete> kill -10 <pid>`; ART lo registra como `SIGUSR1 forcing GC`.
- **Arranque:** tiempos de 1521, 1470 y 1466 ms. Memoria inicial unos 4 s después de abrir: 89.9, 99.3 y 99.5 MB; unos segundos después marcaba entre 96.8 y 106.4 MB.
- En el arranque se observaron 13 lecturas de disco en el hilo principal con StrictMode; no se analizó su origen.
- **No medido:** tiempo de respuesta de HU01 a HU06 y capturas del Profiler.

**D1 · Detalle de HU07 a HU11.** La CPU pico al guardar se toma en los 3 s siguientes al toque.

| Historia | Memoria antes de abrir el formulario (MB) | Con el formulario lleno (MB) | Después de guardar (MB) | CPU pico al guardar (%) |
|---|---|---|---|---|
| HU07 | 115.6 | 118.4 | 121.1 | 9.5 % (76 %) |
| HU08 | 118.8 | 112.9 | 115.9 | 10.0 % (80 %) |
| HU09 | 118.0 | 113.9 | 116.3 | 6.2 % (50 %) |
| HU10 | 117.5 | 116.1 | 119.1 | 9.0 % (72 %) |
| HU11 | 116.7 | 113.9 | 115.2 | 9.3 % (75 %) |

- En HU07, después del `POST /albums` el catálogo se vuelve a pedir en las 3 repeticiones (guardar borra la caché). La memoria final varió entre 114.7 y 129.5 MB.
- En HU08, desde el toque en guardar hasta el final hubo 73 a 83 cuadros, con 4.8 % lentos.
- En HU10 se guarda dos veces: 287 ms en promedio con Rubén Blades y 192 ms con Queen. La tabla muestra el promedio de ambas.
- En HU07 el catálogo tenía 5 a 7 álbumes, y la lista de coleccionistas creció con los datos de prueba. Los KB de estas historias dependen de eso.

**Notas de D2.**

- **Medición:** emulador Pixel 8 (AVD `Pixel_8_D2`, Google APIs, API 37, x86_64, 4 GB), 28 de noviembre de 2026, compilación *debug* de `develop` en `d0a9436`, con el mismo script de `adb` de D1 y las animaciones desactivadas. Los componentes y las llamadas se leen como en las notas de D1.
- **Repeticiones:** 3 en PERF-00 a PERF-06; 2 en PERF-07 a PERF-10; 1 en PERF-11. La sesión se detuvo antes de completar las demás.
- **Sin dato:** en esa sesión el equipo de medición no tenía memoria suficiente para el emulador (8 GB; el emulador recomienda 16 GB) y los valores de CPU, fluidez y tiempos variaron demasiado entre repeticiones para describir la app, por eso no se reportan. PERF-12 a PERF-14 no se midieron.
- \*El emulador no reporta la memoria *Graphics* (sale en 0).
- **Salidas:** [resumen](evidencias/perfilamiento-D2/resumen-D2.md), [resumen crudo](evidencias/perfilamiento-D2/resumen-crudo-D2.txt) y [CSV](evidencias/perfilamiento-D2/resultados-D2.csv).

### 5.3 Comparación con el Sprint 2 (HU01 a HU06)

| Historia | Métrica | Dispositivo | `v2.0.0` | `v3.0.0` | Cambio | Explicación |
|---|---|---|---|---|---|---|
| Todas | Arranque en frío, TotalTime (ms) | D1 | 1433 | 1486 | +53 ms (+3.7 %) | Sin causa identificada; el método de medición no es igual (ver nota). |
| Todas | Arranque en frío, TotalTime (ms) | D2 | 980 | 2399 | No comparable | El método no es el mismo y el valor de `v3.0.0` tiene reserva (ver 5.1 y la nota de D2). |
| Todas | Arranque en frío, TotalTime (ms) | D3 | 1384 | 1447 | +63 ms (+4.6 %) | Dentro de la variación entre corridas (ver 6.2). |
| HU01 | Memoria total (MB) | D1 | 104.6 | 108.9 | +4.3 MB (+4.1 %) | Sin causa identificada; el método de medición no es igual (ver nota). |
| HU01 | Memoria total (MB) | D2 | 124 | 65.7 | -58.3 MB (-47.0 %) | El método no es el mismo; no indica una mejora (ver nota de D2). |
| HU01 | Memoria total (MB) | D3 | 64.5 | No se volvió a medir | No se volvió a medir | – |
| HU01 | CPU promedio / pico (% total) | D1 | 5.8 / 12.6 | 4.1 / 12.6 | No comparable | Ver la nota sobre la CPU. |
| HU01 | CPU promedio / pico (% total) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU01 | CPU promedio / pico (% total) | D3 | 14.5 / 49.8 | No se volvió a medir | No se volvió a medir | – |
| HU01 | Cuadros lentos (%) | D1 | 4.6 | 3.9 | -0.7 puntos | Sin causa identificada. |
| HU01 | Cuadros lentos (%) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU01 | Cuadros lentos (%) | D3 | 7.3 | No se volvió a medir | No se volvió a medir | – |
| HU01 | Llamadas / KB | D1 | 1 / 4.6 | 1 / 4.6 | +0 llamadas | – |
| HU01 | Llamadas / KB | D2 | 1 / 18 | 1 / 4.6 | +0 llamadas | – |
| HU01 | Llamadas / KB | D3 | 1 / 4.8 | No se volvió a medir | No se volvió a medir | – |
| HU02 | Memoria total (MB) | D1 | 113.9 | 119.3 | +5.4 MB (+4.7 %) | Sin causa identificada; el método de medición no es igual (ver nota). |
| HU02 | Memoria total (MB) | D2 | 116 | 72.1 | -43.9 MB (-37.8 %) | El método no es el mismo; no indica una mejora (ver nota de D2). |
| HU02 | Memoria total (MB) | D3 | 68.9 | No se volvió a medir | No se volvió a medir | – |
| HU02 | CPU promedio / pico (% total) | D1 | 2.4 / 8.0 | 4.1 / 13.6 | No comparable | Ver la nota sobre la CPU. |
| HU02 | CPU promedio / pico (% total) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU02 | CPU promedio / pico (% total) | D3 | 2.9 / 20.2 | No se volvió a medir | No se volvió a medir | – |
| HU02 | Cuadros lentos (%) | D1 | 14.8 | 7.7 | -7.1 puntos | Sin causa identificada. |
| HU02 | Cuadros lentos (%) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU02 | Cuadros lentos (%) | D3 | 10.0 | No se volvió a medir | No se volvió a medir | – |
| HU02 | Llamadas / KB | D1 | 4 / 4.6 | 4 / 4.6 | +0 llamadas | – |
| HU02 | Llamadas / KB | D2 | 1 / 14 | 4 / 4.6 | +3 llamadas | El método no es el mismo (ver nota de D2). |
| HU02 | Llamadas / KB | D3 | 4 / 4.8 | No se volvió a medir | No se volvió a medir | – |
| HU03 | Memoria total (MB) | D1 | 106.0 | 111.2 | +5.2 MB (+4.9 %) | Sin causa identificada; el método de medición no es igual (ver nota). |
| HU03 | Memoria total (MB) | D2 | 122 | 68.1 | -53.9 MB (-44.2 %) | El método no es el mismo; no indica una mejora (ver nota de D2). |
| HU03 | Memoria total (MB) | D3 | 64.7 | No se volvió a medir | No se volvió a medir | – |
| HU03 | CPU promedio / pico (% total) | D1 | 4.2 / 11.0 | 4.2 / 11.7 | No comparable | Ver la nota sobre la CPU. |
| HU03 | CPU promedio / pico (% total) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU03 | CPU promedio / pico (% total) | D3 | 8.2 / 31.2 | No se volvió a medir | No se volvió a medir | – |
| HU03 | Cuadros lentos (%) | D1 | 4.3 | 5.9 | +1.6 puntos | Sin causa identificada. |
| HU03 | Cuadros lentos (%) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU03 | Cuadros lentos (%) | D3 | 8.5 | No se volvió a medir | No se volvió a medir | – |
| HU03 | Llamadas / KB | D1 | 2 / 3.4 | 2 / 3.4 | +0 llamadas | – |
| HU03 | Llamadas / KB | D2 | 2 / 16 | 2 / 3.4 | +0 llamadas | – |
| HU03 | Llamadas / KB | D3 | 2 / 3.5 | No se volvió a medir | No se volvió a medir | – |
| HU04 | Memoria total (MB) | D1 | 110.8 | 118.1 | +7.3 MB (+6.6 %) | Sin causa identificada; el método de medición no es igual (ver nota). |
| HU04 | Memoria total (MB) | D2 | 118 | 71.3 | -46.7 MB (-39.6 %) | El método no es el mismo; no indica una mejora (ver nota de D2). |
| HU04 | Memoria total (MB) | D3 | 68.4 | No se volvió a medir | No se volvió a medir | – |
| HU04 | CPU promedio / pico (% total) | D1 | 2.6 / 8.4 | 4.3 / 12.3 | No comparable | Ver la nota sobre la CPU. |
| HU04 | CPU promedio / pico (% total) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU04 | CPU promedio / pico (% total) | D3 | 3.7 / 30.9 | No se volvió a medir | No se volvió a medir | – |
| HU04 | Cuadros lentos (%) | D1 | 11.0 | 3.2 | -7.8 puntos | Sin causa identificada. |
| HU04 | Cuadros lentos (%) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU04 | Cuadros lentos (%) | D3 | 12.6 | No se volvió a medir | No se volvió a medir | – |
| HU04 | Llamadas / KB | D1 | 3 / 4.7 | 4 / 5.8 | +1 llamada | En esta medición se abrió un álbum desde cada artista (2 artistas y 2 álbumes). |
| HU04 | Llamadas / KB | D2 | 1 / 12 | 4 / 5.8 | +3 llamadas | El método no es el mismo (ver nota de D2). |
| HU04 | Llamadas / KB | D3 | 3 / 4.9 | No se volvió a medir | No se volvió a medir | – |
| HU05 | Memoria total (MB) | D1 | 102.9 | 108.1 | +5.2 MB (+5.1 %) | Sin causa identificada; el método de medición no es igual (ver nota). |
| HU05 | Memoria total (MB) | D2 | 112 | 64.8 | -47.2 MB (-42.1 %) | El método no es el mismo; no indica una mejora (ver nota de D2). |
| HU05 | Memoria total (MB) | D3 | 65.7 | No se volvió a medir | No se volvió a medir | – |
| HU05 | CPU promedio / pico (% total) | D1 | 2.4 / 8.6 | 4.0 / 12.1 | No comparable | Ver la nota sobre la CPU. |
| HU05 | CPU promedio / pico (% total) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU05 | CPU promedio / pico (% total) | D3 | 4.8 / 28.2 | No se volvió a medir | No se volvió a medir | – |
| HU05 | Cuadros lentos (%) | D1 | 4.3 | 8.3 | +4.0 puntos | Sin causa identificada; el escenario tiene pocos cuadros (92 a 93). |
| HU05 | Cuadros lentos (%) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU05 | Cuadros lentos (%) | D3 | 10.3 | No se volvió a medir | No se volvió a medir | – |
| HU05 | Llamadas / KB | D1 | 1 / 1.5 | 1 / 1.5 | +0 llamadas | – |
| HU05 | Llamadas / KB | D2 | 1 / 10 | 1 / 1.5 | +0 llamadas | – |
| HU05 | Llamadas / KB | D3 | 1 / 1.6 | No se volvió a medir | No se volvió a medir | – |
| HU06 | Memoria total (MB) | D1 | 104.2 | 111.6 | +7.4 MB (+7.1 %) | Sin causa identificada; el método de medición no es igual (ver nota). |
| HU06 | Memoria total (MB) | D2 | 120 | 65.7 | -54.3 MB (-45.2 %) | El método no es el mismo; no indica una mejora (ver nota de D2). |
| HU06 | Memoria total (MB) | D3 | 65.9 | No se volvió a medir | No se volvió a medir | – |
| HU06 | CPU promedio / pico (% total) | D1 | 2.1 / 7.5 | 3.8 / 12.1 | No comparable | Ver la nota sobre la CPU. |
| HU06 | CPU promedio / pico (% total) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU06 | CPU promedio / pico (% total) | D3 | 3.2 / 27.3 | No se volvió a medir | No se volvió a medir | – |
| HU06 | Cuadros lentos (%) | D1 | 12.3 | 6.9 | -5.4 puntos | Sin causa identificada. |
| HU06 | Cuadros lentos (%) | D2 | Sin dato | Sin dato | Sin dato | – |
| HU06 | Cuadros lentos (%) | D3 | 14.5 | No se volvió a medir | No se volvió a medir | – |
| HU06 | Llamadas / KB | D1 | 4 / 2.9 | 4 / 2.9 | +0 llamadas | – |
| HU06 | Llamadas / KB | D2 | 2 / 15 | 4 / 2.9 | +2 llamadas | El método no es el mismo (ver nota de D2). |
| HU06 | Llamadas / KB | D3 | 4 / 3.0 | No se volvió a medir | No se volvió a medir | – |

**Nota de D1 sobre la comparación.** No es una comparación de igual a igual y las diferencias no deben leerse como un empeoramiento. Los valores de `v2.0.0` son los de las tablas 6.1 y 6.2 de [Perfilamiento](Perfilamiento). En los dos sprints D1 se midió con `adb`, pero cambian estas condiciones:

- **CPU:** la ventana de medición del Sprint 2 no está documentada. Por eso la CPU (promedio / pico) se marca como «No comparable».
- **Red:** antes se contaba con un proxy y ahora con el registro de OkHttp.
- **Rol:** PERF-01 se hacía como Visitante y ahora como Coleccionista.
- **Compilación:** son compilaciones distintas (`ae08362` y `597cddb`).

**Nota de D2 sobre la comparación.** Los valores de D2 del Sprint 2 (tabla 6.2 de [Perfilamiento](Perfilamiento)) se tomaron con Android Studio Profiler, `dumpsys meminfo`/`gfxinfo` y LeakCanary, en un emulador ARM64 sobre `ae08362`; los de este sprint, con `adb` en un emulador x86_64 que no reporta la memoria *Graphics*, sobre `d0a9436`. No son comparables con la medición de este sprint y no se sacan conclusiones de esa diferencia.

**D3.** En HU01 a HU06 los valores son los del Sprint 2 (`v2.0.0`) y no se volvieron a medir. El arranque sí se midió en las dos versiones.

### 5.4 Rotación, caché y fugas (PERF-12 a PERF-14)

| Dispositivo | Memoria antes de rotar (MB) | Después de 5 rotaciones (MB) | ¿Se repitieron llamadas al rotar? | Llamadas evitadas por la caché | Memoria inicial / final del recorrido tras GC (MB) | Fugas |
|---|---|---|---|---|---|---|
| D1 | 111.3 MB (promedio de los 3 listados) | 115.3 MB (113.3 MB tras GC) | No (0 llamadas en los 24 casos) | 4 llamadas (Catálogo 1, Artistas 2, Coleccionistas 1); 0 al volver | 112.2 MB / 123.7 MB | 0 (Shark sobre 3 volcados del recorrido; LeakCanary sin objetos retenidos) |
| D2 | Sin dato | Sin dato | Sin dato | Sin dato | Sin dato | Sin dato |
| D3 | Sin dato | Sin dato | Sin dato | Sin dato | Sin dato | Sin dato |

**Notas de D1 (rotación, caché y recorrido).**

- Una rotación es pasar a horizontal y volver a vertical (3 s en cada posición).
- Los formularios a medio llenar conservaron sus datos en las 15 repeticiones (3 por cada historia de HU07 a HU11).
- En una repetición del catálogo quedaron 2 `Activity` al terminar de rotar; después del GC quedó 1 en los 24 casos.
- Al rotar los listados hubo en promedio 25 % de cuadros lentos, con unos 180 cuadros por repetición.
- El recorrido duró entre 3 min 43 s y 3 min 59 s. La memoria inicial es la leída con el catálogo ya cargado.
- Tras el GC la memoria quedó 11.5 MB por encima de la inicial. El heap de Java bajó (de 18.5 a 15.9 MB); lo que creció es memoria nativa (+7.6 MB) y del sistema (+4.7 MB).
- Shark sobre los 3 volcados: 0 fugas de aplicación y 0 de librería, 1 `MainActivity` y 4 fragmentos (los visibles y 1 `AlbumListFragment` y 1 `ArtistListFragment` sin vista).

### 5.5 Capturas del perfilador

**D1.** Gráficas de memoria en el tiempo (rotación y recorrido): no generadas. La medición guardó 4 lecturas de `dumpsys meminfo` por repetición (inicio, antes, final y tras GC), que no alcanzan para una serie en el tiempo. No se incluyen el volcado abierto en Android Studio ni un trazo de Perfetto.

**D2.** No hay capturas del Sprint 3. Las capturas de memoria de HU01 a HU06 son del Sprint 2 (14 de noviembre, `v2.0.0`) y están en [Perfilamiento](Perfilamiento#65-capturas-del-perfilador).

**D3.** No hay capturas.

## 6. Análisis y Conclusiones

### 6.1 Por dispositivo

* **D1 (HUAWEI JLN-LX3, celular físico):** la memoria total estuvo entre 108 y 121 MB y la CPU promedio entre 3.7 y 4.6 % de la capacidad total (pico de 13.7 %). Los cuadros lentos estuvieron entre 2.6 y 8.3 %, y los guardados de HU07 a HU11 tardaron entre 240 y 772 ms. No hubo ANR, cierres ni fugas.
* **D2 (Pixel 8, emulador):** la memoria total estuvo entre 65 y 75 MB (sin la categoría *Graphics*, que el emulador no reporta). Cada historia de HU01 a HU11 hizo las llamadas esperadas. En lo medido (PERF-00 a PERF-11) no hubo ANR, cierres ni objetos retenidos en LeakCanary. CPU, cuadros lentos, tiempos de guardado, rotación, caché y recorrido: sin dato.
* **D3 (Small Phone Low-End, emulador):** en HU07 a HU11 la memoria quedó entre 72 y 76 MB y la CPU promedio entre 3.4 y 4.7 % de la capacidad total. El pico (~39 %, casi un núcleo completo) se da al cargar el catálogo al entrar, no al guardar (de 2.7 a 10.9 %). Los guardados tardaron entre 212 y 692 ms. En 15 repeticiones no hubo ANR, cierres ni fugas (`Activities` y `ViewRootImpl` en 1 al terminar). Abrir un formulario sube la memoria como mucho 10 MB (HU07), y esa memoria se libera al guardar y volver.

### 6.2 Comparación entre dispositivos

* **Arranque en frío:** D3 (1447 ms) fue algo más rápido que D1 (1486 ms). De `v2.0.0` a `v3.0.0` el arranque cambió +53 ms en D1 y +63 ms en D3 (entre +3.7 y +4.6 %). Esas diferencias están dentro de la variación entre corridas, así que las historias nuevas no afectaron el arranque. El de D2 (2399 ms) tiene reserva y no se compara.
* **Memoria:** D2 (65 a 75 MB) y D3 (64 a 76 MB) quedaron en rangos parecidos, por debajo de D1 (108 a 121 MB). Parte de la diferencia es que ninguno de los dos emuladores reporta la memoria *Graphics*; D3, además, tiene una pantalla de 720x1280. En los tres dispositivos, HU07 a HU11 usan pocos MB más que las pantallas de consulta (HU01 a HU06), así que los formularios no agregan un costo de memoria importante.
* **Red:** el número de llamadas por historia es el mismo en los tres dispositivos (3 en HU07, 5 en HU08, 6 en HU09 y HU11, 10 en HU10). Los KB varían poco y solo según cuántos datos de prueba había en el backend. Crear un álbum vuelve a pedir el catálogo, como se espera, porque guardar borra la caché.
* **Tiempos de guardado:** en D1 y D3 están por debajo de 0.8 s. En D3 los más lentos son crear álbum (incluye recargar el catálogo) y agregar a favoritos (consulta los favoritos del coleccionista antes del `POST`). La diferencia en HU10 entre D1 (240 ms) y D3 (605 ms) se debe sobre todo a esa consulta previa de ~500 ms en el emulador.
* **Fluidez:** D1 tuvo entre 2.6 y 8.3 % de cuadros lentos. En D3, HU01 a HU06 (Sprint 2) tuvieron entre 7 y 15 %. Los valores de HU07 a HU11 en D3 (59 a 76 %) reflejan el *render* por software del emulador en esa sesión (nota †) y no se toman como un problema de la app.

### 6.3 Conclusiones

* La versión final `v3.0.0` funciona sin ANR ni fugas de memoria en lo medido en los tres dispositivos, desde la gama baja emulada (D3) hasta la gama alta emulada (D2) y un celular físico de gama media-baja (D1).
* Las cinco historias nuevas (HU07 a HU11) se comportan como las de consulta: su consumo de memoria es parecido (en D1 y D3, también el de CPU) y cada guardado hace solo las llamadas necesarias. En D3, la memoria que ocupa el formulario se libera al volver.
* En D1, la caché de los listados sigue funcionando. Al volver a Catálogo, Artistas o Coleccionistas no se repite ninguna llamada, y al rotar la pantalla los formularios conservan lo escrito.
* No se registraron defectos de desempeño de severidad crítica, alta o media ([sección 7](#7-defectos-de-desempeño)). Quedan como puntos de mejora, sin defecto abierto, la consulta previa de favoritos en HU10, que en D3 es la mayor parte de su tiempo de guardado, y las lecturas de disco en el hilo principal que StrictMode marcó al arrancar en D1.
* Para los próximos perfilamientos en D3 conviene usar un emulador con GPU estable, para que los cuadros lentos se puedan comparar con D1 y el Sprint 2. El recorrido de 3 minutos con GC forzado (PERF-14) en D3 quedó pendiente. En D2 quedaron sin dato la CPU, los cuadros lentos, los tiempos de guardado y PERF-12 a PERF-14; para medirlos se necesita un equipo con más memoria.

## 7. Defectos de desempeño

| Issue | Historia | Dispositivo | Problema | Severidad | Estado |
|---|---|---|---|---|---|
| Ninguno | Todas | D1, D2 y D3 | No se registraron defectos de desempeño | – | – |

**D1:** no se encontraron defectos de desempeño confirmados (sin ANR, cierres ni fugas). Quedan estas observaciones sin causa verificada:

- La memoria total de HU01 a HU06 está entre 4.3 y 7.4 MB por encima de la del Sprint 2, con condiciones de medición distintas (ver la nota de 5.3).
- Tras el recorrido y el GC quedan 11.5 MB más que al inicio, de memoria nativa y del sistema; Shark no muestra fugas.
- StrictMode registra lecturas de disco en el hilo principal; no se analizó su origen.
