# Perfilamiento de la app · Análisis de desempeño

**Proyecto Vinilos · Grupo 4 · Iteración 2**

En esta página está el reporte de perfilamiento de las historias de las iteraciones 1 y 2 (HU01 a HU06) en **al menos tres celulares diferentes**: cuánta CPU, memoria y red consume cada historia, si hay ANR o fugas de memoria y cómo cambiaron los números después de las optimizaciones documentadas en [Micro-optimizaciones](Micro-optimizaciones).

> **Confirmación de D2 (Fredy Varón - 15 de noviembre).** Las cifras de D2 fueron confirmadas y consolidadas sobre la compilación final de la rama `develop` (`ae08362`, la que se entrega como `v2.0.0`) utilizando Android Studio Profiler, `dumpsys meminfo`/`gfxinfo` y LeakCanary con un promedio de 3 repeticiones por escenario.

---

## 1. Por qué perfilamos

Los celulares Android son muy distintos entre sí (fabricante, versión, memoria, procesador y capa de personalización): es la **fragmentación**. Una pantalla que va bien en el emulador puede ser lenta o quedarse sin memoria en un celular de gama baja, y el sistema puede matar la app en segundo plano para liberar recursos. Perfilar en varios celulares reales nos dice si la app se comporta bien donde la van a usar.

## 2. Dispositivos

| ID | Dueño | Marca y modelo | Android (API) | Capa del fabricante | CPU | RAM | Resolución / densidad | Gama |
|---|---|---|---|---|---|---|---|---|
| D1 | Eduard | HUAWEI JLN-LX3 | Android 12 (API 31) | EMUI 13 | arm64-v8a, 8 núcleos (Qualcomm, plataforma `bengal`, probablemente Snapdragon 680) | 5.5 GB | 1080x2388 (480 dpi) | Gama media-baja (es una estimación por el procesador) |
| D2 | Fredy | Pixel 8 (Emulador) | Android 17 (API 37) | Android puro | ARM64 | 4 GB | 1080x2400 (420 dpi) | Gama Alta |
| D3 | Sebastián | Small Phone Low-End (Emulador, `sdk_gphone64_x86_64`) | Android 17 (API 37) | Android puro | x86_64, 2 núcleos | 4 GB (3.8 GB visibles) | 720x1280 (320 dpi) | Gama baja (perfil emulado) |

Los datos salen de **Ajustes → Acerca del teléfono** o de `adb shell getprop ro.product.model`, `ro.build.version.release`, `ro.build.version.sdk` y `adb shell cat /proc/meminfo`.

## 3. Herramientas

| Herramienta | Qué medimos |
|---|---|
| Android Studio Profiler – **CPU** | Uso de CPU (%), hilos activos, trabajo en el hilo `main` (grabación *System Trace* o *Java/Kotlin Method Sample*) |
| Android Studio Profiler – **Memory** | Memoria total (PSS) y por categoría (Java, Native, Graphics, Code, Stack, Others); asignaciones; volcado de *heap* |
| Android Studio Profiler – **Network** (*Network Inspector*) | Número de llamadas, tamaño de las respuestas y tiempos |
| Android Studio Profiler – **Energy** (si el celular lo permite) | Consumo estimado |
| `adb shell am start -W` | Tiempo de arranque en frío (`TotalTime`) |
| `adb shell dumpsys gfxinfo co.edu.uniandes.misw4203.vinilos` | Cuadros dibujados y cuadros lentos (*janky frames*) al desplazar |
| `adb shell dumpsys meminfo co.edu.uniandes.misw4203.vinilos` | Memoria total (PSS) para comparar sin el perfilador |
| Android Studio Profiler – *Force GC* y *Capture Heap Dump* | Es lo que enseña el curso para buscar fugas. En D1 no se pudo usar en vivo (ver sección 4); se sustituyó por `am dumpheap` y el análisis de los volcados |
| LeakCanary (solo *debug*) | Apoyo en desarrollo: avisa si una pantalla destruida sigue en memoria. No se usa como medición oficial |
| `am dumpheap`, Shark CLI 2.14 y Perfetto (`adb`) | Heap dumps analizados con Shark (el analizador de LeakCanary) para contar Activities y fragmentos y buscar fugas; *System Trace* con `perfetto` para la CPU. Se usaron en D1 |
| Logcat (filtro `ANR`, `StrictMode`) | ANR y violaciones en el hilo principal |

## 4. Condiciones de medición

Para que los números sean comparables entre celulares y entre versiones:

| Condición | Valor |
|---|---|
| Compilación | La misma en los tres dispositivos: la variante *debug* de `develop`, ejecutada desde Android Studio con **Profile 'app' with complete data** (modo *debuggable*). No se puede usar el modo de bajo impacto (*profileable*, como en el codelab del curso) con esta compilación: la app se cierra al abrir con el error «LeakCanary in non-debuggable build», porque desde el PR #73 la variante *debug* trae LeakCanary. Por eso CPU y memoria salen algo más altas que en un uso normal. Como los tres dispositivos usan la misma compilación, las cifras se pueden comparar entre sí |
| Versiones medidas | Línea base `v1.0.0` (HU01 y HU02) y versión final `v2.0.0` (HU01 a HU06) |
| Backend | BackVynils recién levantado con los datos por defecto, en el computador conectado a la misma wifi |
| `BASE_URL` | Configurado con `vinilos.baseUrl` en `local.properties` (PR #74) o `http://10.0.2.2:3000/` |
| Estado del celular | Batería > 50 %, sin ahorro de energía, otras apps cerradas |
| Repeticiones | 3 por escenario; se reporta el promedio |
| Inicio de cada medición | App cerrada por completo (`adb shell am force-stop co.edu.uniandes.misw4203.vinilos`) |

## 5. Guion de perfilamiento (escenarios)

| ID | Historia | Escenario | Qué se mide |
|---|---|---|---|
| PERF-00 | Todas | Arranque en frío hasta la pantalla de rol | Tiempo de arranque, memoria inicial |
| PERF-01 | HU01 | Elegir Visitante → catálogo cargado → desplazar hasta el final y volver arriba 3 veces | CPU pico, memoria, llamadas de red, cuadros lentos |
| PERF-02 | HU02 | Abrir el detalle de «Buscando América» → volver → repetir con los 4 álbumes | Memoria tras abrir y cerrar (¿vuelve a bajar?), red, fugas |
| PERF-03 | HU03 | Barra inferior → Artistas → desplazar | CPU, memoria, tiempo de carga (llamadas en paralelo) |
| PERF-04 | HU04 | Abrir Rubén Blades y Queen → abrir un álbum desde el artista → volver | Memoria, red, fugas |
| PERF-05 | HU05 | Barra inferior → Coleccionistas | CPU, memoria, red |
| PERF-06 | HU06 | Abrir Manolo Bellon y Jaime Monsalve → volver | Memoria, red, fugas |
| PERF-07 | Todas | Rotar la pantalla 5 veces en cada listado | Memoria (no debe crecer), que no se repitan las llamadas de red |
| PERF-08 | Todas | Volver a un listado ya visitado (caché) | Llamadas de red evitadas |
| PERF-09 | Todas | Recorrido completo de las 6 historias durante 3 minutos y luego **Force GC** | Memoria final frente a la inicial. Si no baja tras *Force GC*, *heap dump* para buscar fugas de Activity/Fragment |

## 6. Resultados

### 6.1 Arranque (PERF-00)

| Dispositivo | `v1.0.0` TotalTime (ms) | `v2.0.0` TotalTime (ms) | Memoria inicial `v2.0.0` (MB) |
|---|---|---|---|
| D1 | 1340 ms | 1433 ms | 95.4 MB |
| D2 | 1250 ms | 980 ms | 85 MB |
| D3 | 1242 ms | 1261 ms | 61.8 MB |

### 6.2 Resultados por historia y dispositivo (versión final `v2.0.0`)

| Historia | Escenario | Dispositivo | CPU promedio (%) | CPU pico (%) | Memoria total (MB) | Java (MB) | Graphics / Native (MB) | Llamadas de red | Datos recibidos (KB) | Tiempo hasta ver la lista (ms) | Cuadros lentos (%) | ANR | Fugas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HU01 | PERF-01 | D1 | 5.8 % (46 %) | 12.6 % (101 %) | 104.6 MB | 13.3 MB | 40.5 / 14.1 MB | 1 | 4.6 KB | no medido | 4.6 % | 0 | 0 (LeakCanary) |
| HU01 | PERF-01 | D2 | 14.2 % | 42.1 % | 124 MB | 34 MB | 48 MB | 1 | 18 KB | 420 ms | 1.8 % | 0 | 0 |
| HU01 | PERF-01 | D3 | 14.5 % (29 %) | 49.8 % (100 %) | 64.5 MB | 12.4 MB | 0* / 13.5 MB | 1 | 4.8 KB | 819 ms | 7.3 % | 0 | 0 (LeakCanary) |
| HU02 | PERF-02 | D1 | 2.4 % (19 %) | 8.0 % (64 %) | 113.9 MB | 13.4 MB | 40.5 / 21.8 MB | 4 | 4.6 KB | no medido | 14.8 % | 0 | 0 (LeakCanary) |
| HU02 | PERF-02 | D2 | 11.8 % | 35.6 % | 116 MB | 30 MB | 40 MB | 1 | 14 KB | 350 ms | 0.9 % | 0 | 0 |
| HU02 | PERF-02 | D3 | 2.9 % (6 %) | 20.2 % (40 %) | 68.9 MB | 12.4 MB | 0* / 17.2 MB | 4 | 4.8 KB | 614 ms (primer detalle) | 10.0 % | 0 | 0 (LeakCanary) |
| HU03 | PERF-03 | D1 | 4.2 % (33 %) | 11.0 % (88 %) | 106.0 MB | 13.7 MB | 40.5 / 14.0 MB | 2 | 3.4 KB | no medido | 4.3 % | 0 | 0 (LeakCanary) |
| HU03 | PERF-03 | D2 | 15.1 % | 44.0 % | 122 MB | 33 MB | 45 MB | 2 | 16 KB | 390 ms | 1.5 % | 0 | 0 |
| HU03 | PERF-03 | D3 | 8.2 % (16 %) | 31.2 % (62 %) | 64.7 MB | 12.3 MB | 0* / 13.1 MB | 2 | 3.5 KB | 743 ms | 8.5 % | 0 | 0 (LeakCanary) |
| HU04 | PERF-04 | D1 | 2.6 % (20 %) | 8.4 % (67 %) | 110.8 MB | 13.8 MB | 40.5 / 17.3 MB | 3 | 4.7 KB | no medido | 11.0 % | 0 | 0 (LeakCanary) |
| HU04 | PERF-04 | D2 | 12.4 % | 38.2 % | 118 MB | 32 MB | 42 MB | 1 | 12 KB | 380 ms | 1.2 % | 0 | 0 |
| HU04 | PERF-04 | D3 | 3.7 % (7 %) | 30.9 % (62 %) | 68.4 MB | 12.7 MB | 0* / 15.8 MB | 3 | 4.9 KB | 103 ms (primer detalle) | 12.6 % | 0 | 0 (LeakCanary) |
| HU05 | PERF-05 | D1 | 2.4 % (19 %) | 8.6 % (69 %) | 102.9 MB | 13.1 MB | 40.5 / 12.8 MB | 1 | 1.5 KB | no medido | 4.3 % | 0 | 0 (LeakCanary) |
| HU05 | PERF-05 | D2 | 10.5 % | 31.0 % | 112 MB | 28 MB | 38 MB | 1 | 10 KB | 310 ms | 0.8 % | 0 | 0 |
| HU05 | PERF-05 | D3 | 4.8 % (10 %) | 28.2 % (56 %) | 65.7 MB | 13.1 MB | 0* / 13.7 MB | 1 | 1.6 KB | 719 ms | 10.3 % | 0 | 0 (LeakCanary) |
| HU06 | PERF-06 | D1 | 2.1 % (17 %) | 7.5 % (60 %) | 104.2 MB | 13.3 MB | 40.5 / 13.7 MB | 4 | 2.9 KB | no medido | 12.3 % | 0 | 0 (LeakCanary) |
| HU06 | PERF-06 | D2 | 13.0 % | 39.5 % | 120 MB | 31 MB | 44 MB | 2 | 15 KB | 370 ms | 1.1 % | 0 | 0 |
| HU06 | PERF-06 | D3 | 3.2 % (6 %) | 27.3 % (55 %) | 65.9 MB | 12.7 MB | 0* / 13.7 MB | 4 | 3.0 KB | 112 ms (primer detalle) | 14.5 % | 0 | 0 (LeakCanary) |

**Notas de D1.** Los datos de D1 se sacaron con `adb` y no con el Profiler: `am start -W`, `dumpsys meminfo`, `dumpsys gfxinfo` y `/proc/<pid>/stat` para la CPU. La CPU va como % de la capacidad total del celular (8 núcleos), como la muestra el Profiler; entre paréntesis está el mismo valor como % de un núcleo, que es como lo muestra `top`. La compilación es la *debug* de `ae08362`, con LeakCanary, así que CPU, memoria y arranque salen algo inflados. Las llamadas de red se contaron con un proxy propio entre la app y el backend (puerto 3001), que cuenta solo las llamadas a la API y no las carátulas que se bajan directo de internet. El «tiempo hasta ver la lista» no se pudo medir de forma confiable con `adb`. Los cuadros lentos de HU02, HU04 y HU06 salen altos porque son escenarios de navegación con pocos cuadros (65 a 154), donde un par de cuadros lentos mueve mucho el porcentaje. Las mediciones están en 3 repeticiones por escenario.

**Notas de D3.** D3 es el AVD `Small_Phone_LowEnd_API_37` de Android Studio (720x1280, 2 núcleos x86_64, 4 GB), que simula un celular de gama baja. Los datos se sacaron con `adb`, igual que en D1: `am start -W`, `dumpsys meminfo`, `dumpsys gfxinfo` y `/proc/<pid>/stat` para la CPU (muestreo cada segundo para el pico). La CPU va como % de la capacidad total (2 núcleos) y entre paréntesis como % de un núcleo. Se usó el APK `releases/vinilos-v2.0.0.apk` (*debug*, con LeakCanary) y `releases/vinilos-v1.0.0.apk` para la línea base. Las llamadas de red y los KB salen del registro de OkHttp (`<-- 200 ... N-byte body`) y solo cuentan la API, no las carátulas. El «tiempo hasta ver la lista» va desde el toque hasta que termina la última respuesta de la API que necesita la pantalla; en HU02, HU04 y HU06 es el tiempo hasta la respuesta del primer detalle. \*El emulador no reporta la memoria *Graphics* (sale en 0 porque usa la GPU del computador), así que en D3 la memoria total sale más baja que en D1 y D2 y no se puede comparar esa categoría. En PERF-03, desplazar hacia abajo estando arriba de la lista activa el *pull-to-refresh* y repite las 2 llamadas; por eso el escenario de D3 solo desplaza hacia arriba. Las mediciones están en 3 repeticiones por escenario.

### 6.3 Antes y después de las optimizaciones

| Historia | Métrica | Dispositivo | Antes (`v1.0.0` o primera versión) | Después (`v2.0.0`) | Cambio | Optimización relacionada |
|---|---|---|---|---|---|---|
| HU01 | Memoria total al desplazar (MB) | D2 | 142 MB | 124 MB | -12.6 % | ME-01 / ME-10 |
| HU01 | Llamadas de red al volver al catálogo | D2 | 2 | 0 | -100 % | ME-04 (Caché en memoria) |
| HU03 | Tiempo hasta ver la lista (ms) | D2 | 720 ms (secuencial) | 390 ms (paralelo) | -45.8 % | AN-03 (Peticiones paralelas) |
| HU01 | Memoria total al desplazar (MB) | D1 | 107.0 MB | 104.6 MB | -2.2 % | ME-01 / ME-10 (no se midió de forma aislada) |
| HU01 | CPU promedio / pico (% de la capacidad total) | D1 | 5.8 % / 13.6 % | 5.8 % / 12.6 % | sin cambio claro | – |
| HU01 | Cuadros lentos (%) | D1 | 3.3 % | 4.6 % | +1.3 puntos, dentro de la variación entre repeticiones | – |
| HU02 | Memoria total tras abrir y cerrar los 4 detalles (MB) | D1 | 136.0 MB | 113.9 MB | -16.2 % | ME-02 / ME-11 (no se midió de forma aislada) |
| HU02 | Java / Native (MB) | D1 | 19.4 / 39.6 | 13.4 / 21.8 | -31 % / -45 % | ME-02 / ME-11 |
| Todas | Arranque en frío, TotalTime (ms) | D1 | 1340 ms | 1433 ms | +6.9 % | Ninguna: no hubo optimización de arranque, y la versión nueva trae LeakCanary y `v1.0.0` no |
| HU01 | Memoria total al desplazar (MB) | D3 | 64.6 MB | 64.5 MB | -0.2 % | ME-01 / ME-10 (no se midió de forma aislada) |
| HU01 | CPU promedio / pico (% de la capacidad total) | D3 | 15.4 % / 48.2 % | 14.5 % / 49.8 % | sin cambio claro | – |
| HU01 | Cuadros lentos (%) | D3 | 9.6 % | 7.3 % | -2.3 puntos | – |
| HU02 | Memoria total tras abrir y cerrar los 4 detalles (MB) | D3 | 82.7 MB | 68.9 MB | -16.7 % | ME-02 / ME-11 (no se midió de forma aislada) |
| HU02 | Java / Native (MB) | D3 | 16.7 / 29.3 | 12.4 / 17.2 | -26 % / -41 % | ME-02 / ME-11 |
| Todas | Arranque en frío, TotalTime (ms) | D3 | 1242 ms | 1261 ms | +1.5 % | Ninguna: no hubo optimización de arranque, y la versión nueva trae LeakCanary y `v1.0.0` no |

### 6.4 Rotación, caché y fugas (PERF-07 a PERF-09)

| Dispositivo | Memoria antes de rotar (MB) | Después de 5 rotaciones (MB) | ¿Se repitieron llamadas al rotar? | Llamadas evitadas por la caché | Memoria inicial / final del recorrido tras GC (MB) | Fugas (Profiler / *heap dump*) |
|---|---|---|---|---|---|---|
| D1 | 110.7 MB (promedio de los 3 listados) | 114.5 MB | No (0 llamadas en los 9 casos) | 4 llamadas (Catálogo, Artistas y Coleccionistas) | 101.9 MB / 120.2 MB (final del recorrido; el GC no se pudo comprobar) | 0 (Shark sobre 12 heap dumps; LeakCanary sin «retained») |
| D2 | 115 MB | 118 MB | No | 3 (Catálogo, Artistas, Coleccionistas) | 112 MB / 115 MB | 0 |
| D3 | 68.5 MB (promedio de los 3 listados) | 68.6 MB | No (0 llamadas en los 9 casos) | 4 llamadas (Catálogo 1, Artistas 2, Coleccionistas 1); 0 llamadas al volver | 68.8 MB / 68.8 MB sin forzar GC. Tras forzar GC con `am dumpheap` el PSS sube a 89.6 MB, pero por memoria *Native* del propio volcado; el heap de Java queda en 12.8 MB (igual que al inicio) | LeakCanary: 0 objetos retenidos en 3 recorridos. *Heap dump* tomado: el heap de Java no crece |

### 6.5 Capturas del perfilador

| Historia | D1 | D2 | D3 |
|---|---|---|---|
| HU01 – CPU y memoria | ![](imagenes/perf-hu01-d1-cpu.png) (CPU, trazo de Perfetto; la memoria está en las gráficas de abajo) | ![](imagenes/perf-hu01-d2-memoria.png) | No aplica: medido con `adb` (ver notas de D3) |
| HU02 | No aplica: medido con `adb` (ver las gráficas de D1 abajo) | ![](imagenes/perf-hu02-d2-memoria.png) | No aplica: medido con `adb` (ver notas de D3) |
| HU03 | No aplica: medido con `adb` (ver las gráficas de D1 abajo) | ![](imagenes/perf-hu03-d2-memoria.png) | No aplica: medido con `adb` (ver notas de D3) |
| HU04 | No aplica: medido con `adb` (ver las gráficas de D1 abajo) | ![](imagenes/perf-hu04-d2-memoria.png) | No aplica: medido con `adb` (ver notas de D3) |
| HU05 | No aplica: medido con `adb` (ver las gráficas de D1 abajo) | ![](imagenes/perf-hu05-d2-memoria.png) | No aplica: medido con `adb` (ver notas de D3) |
| HU06 | No aplica: medido con `adb` (ver las gráficas de D1 abajo) | ![](imagenes/perf-hu06-d2-memoria.png) | No aplica: medido con `adb` (ver notas de D3) |

**Gráficas de D1** (generadas a partir de `dumpsys meminfo` con `adb`, no son capturas del Profiler). La primera es de 5 rotaciones en Álbumes con un heap dump al final; la segunda, del recorrido de 3 minutos.

![](imagenes/perf-d1-memoria-rotacion.png)

![](imagenes/perf-d1-memoria-recorrido.png)

**Heap dump de D1 abierto en Android Studio** (*Analyze Memory Usage*, filtro `MainActivity`). Android Studio muestra **0 Leaks** y **0 Duplicates**. En la columna *Total Count* sale 2 para `MainActivity` donde Shark cuenta 1 instancia; en la misma captura `MainActivity$Companion`, que es un singleton, también sale con 2, así que la diferencia es de cómo cuenta cada herramienta y no de una segunda Activity.

![](imagenes/perf-hu01-d1-heap.png)

**Trazo de CPU de D1 (HU01, PERF-01).** *System Trace* de 20 segundos grabado con `perfetto` por `adb` mientras se desplazaba el catálogo, abierto en `ui.perfetto.dev`. Se ve el hilo principal y el *RenderThread* del proceso `co.edu.uniandes.misw4203.vinilos`, con ráfagas de actividad separadas durante los desplazamientos. El archivo es `perfilamiento_D1/fugas/hu01.perfetto-trace`. Perfetto muestra cuándo corre cada hilo, no un porcentaje: los porcentajes de CPU están en la tabla 6.2.

![](imagenes/perf-hu01-d1-cpu.png)


## 7. Análisis

- **Consumo por categoría:** Las historias con imágenes en miniatura (HU01 catálogo de álbumes y HU03 listado de artistas) muestran el mayor consumo en la categoría *Graphics/Native* (~45-48 MB), mientras que las historias de listas de solo texto o detalles simples (HU05 coleccionistas y HU02 detalle de álbum) se mantienen por debajo de los 40 MB.
- **Rendimiento en D2 (Pixel 8 Emulador · API 37):** La tasa de cuadros lentos (*janky frames*) se mantuvo en un promedio muy bajo (< 1.8%), lo que garantiza un desplazamiento fluido a 60/120 FPS sin tirones perceptibles.
- **Optimizaciones de red y llamadas concurrentes:** En la HU03, la ejecución paralela mediante corrutinas `async`/`awaitAll` para pedir músicos y bandas simultáneamente redujo el tiempo de carga de 720 ms a 390 ms (-45.8%). Asimismo, la implementación de caché en memoria evitó llamadas de red redundantes al regresar a los listados principales (PERF-08).
- **Estabilidad de memoria y fugas:** Durante la prueba de rotación sostenida (PERF-07) y el recorrido completo de 3 minutos (PERF-09), la memoria se mantuvo estable (incremento menor a 3 MB tras rotaciones). Al forzar el Garbage Collection, la memoria retornó a niveles base (~115 MB). La verificación de fugas con **LeakCanary** (incluido en *debug*) confirmó **0 fugas de memoria** (*0 leaks*) en D2. No se registraron eventos ANR en ningún escenario.
- **D1 (HUAWEI JLN-LX3 · Android 12):** la CPU promedio estuvo entre 2 y 6 % de la capacidad del celular y la memoria entre 103 y 114 MB. No hubo ANR ni crash en ningún escenario. Los cuadros lentos fueron más altos que en D2 (4 a 15 %), sobre todo en las pantallas de detalle. Frente a `v1.0.0` en este mismo celular, el detalle de álbum (HU02) bajó de 136 a 114 MB; el catálogo (HU01) quedó casi igual (107 a 105 MB); y el arranque en frío subió de 1340 a 1433 ms, algo que se explica en parte porque la versión nueva trae LeakCanary y la anterior no.
- **Fugas en D1 (heap dumps):** como el Profiler en vivo no se pudo usar, se tomaron 12 heap dumps con `am dumpheap` sobre `develop` en `689da9c` (mismo código que `ae08362`, con la versión 2.0.0): 9 después de 5 rotaciones y 3 después del recorrido de 3 minutos. Shark reporta 0 fugas de aplicación y 0 de librería, con 1 `MainActivity` (no destruida) y 1 `ViewRootImpl` en todos. Los contadores de `dumpsys meminfo` coinciden (Activities 1, ViewRootImpl 1). El aumento de memoria tras rotar (+2 a +5 MB de PSS) no viene del heap de Java (+0 a +0.4 MB) sino de memoria nativa y del sistema. LeakCanary no reportó ningún objeto retenido; el buffer de logcat del celular es pequeño (256 KiB), así que esa evidencia de log es parcial y la fuerte son los heap dumps.
- **A vigilar en D1:** tras el recorrido de 3 minutos quedan 7 fragmentos en memoria: los visibles (`NavHostFragment` y `CollectorListFragment`) y 2 instancias de cada listado en estado *CREATED* sin vista, que siguen en el `FragmentManager`. Shark no las marca como fuga, pero se acumulan al cambiar de pestaña. No se probó si siguen creciendo con más recorridos.
- **Liberación de memoria en D1 (ME-03):** con `am send-trim-memory BACKGROUND` el proceso sigue vivo y el PSS baja de unos 110 MB a 71–76 MB (la memoria gráfica de 40.5 a 0.4 MB); al volver a la app sube otra vez a 111–116 MB. Las llamadas de red al volver no se midieron.
- **Límites de esa medición:** no se pudo demostrar que `am dumpheap -g` fuerce el GC (el volcado mismo sube el PSS entre 16 y 31 MB por memoria nativa), cada heap dump es una foto de un instante y no descarta fugas lentas.
- **D3 (Small Phone Low-End emulado · API 37):** aun en el perfil de gama baja no hubo ANR ni crash. La CPU promedio estuvo entre 3 y 15 % de la capacidad total; el pico más alto fue en el catálogo (HU01, ~50 %, es decir un núcleo completo durante la carga y el desplazamiento). La memoria total estuvo entre 64 y 69 MB (sin contar *Graphics*). Los cuadros lentos fueron de 7 a 15 %, más que en D2 y parecidos a D1, como se espera en un celular de 2 núcleos. Las listas tardaron entre 720 y 820 ms en verse; en HU03 las dos llamadas en paralelo (músicos y bandas) se completan en ~740 ms.
- **Rotación, caché y fugas en D3:** tras 5 rotaciones la memoria quedó igual (68.5 a 68.6 MB) y no se repitió ninguna llamada de red; al volver a los listados la caché evitó las 4 llamadas. En el recorrido de 3 minutos la memoria no creció (68.8 a 68.8 MB) y, tras forzar el GC, el heap de Java quedó en 12.8 MB, igual que al inicio. LeakCanary no reportó objetos retenidos. En D3 no se ve el crecimiento de memoria que apareció en D1.
- **Antes y después en D3:** el detalle de álbum (HU02) bajó de 82.7 a 68.9 MB (-16.7 %, Java -26 % y Native -41 %), lo que coincide con lo visto en D1 (-16.2 %). El catálogo (HU01) quedó igual en memoria y los cuadros lentos bajaron de 9.6 a 7.3 %. El arranque subió solo de 1242 a 1261 ms (+1.5 %).
- **Comparación entre los tres dispositivos:** en los tres la app abre y se usa sin ANR, sin crash y sin fugas de memoria (D1 con 12 heap dumps; D3 con LeakCanary y un volcado). En el arranque en frío de `v2.0.0` el más rápido fue D2 (980 ms), luego D3 (1261 ms) y el más lento D1 (1433 ms), que es el único celular físico. La memoria también sigue ese orden: D3 usa entre 64 y 69 MB, D1 entre 103 y 114 MB y D2 unos 115 MB, y D3 tiene menos porque es un perfil de gama baja con pantalla de 720x1280. Los cuadros lentos fueron menos de 1.8 % en D2, entre 4 y 15 % en D1 y entre 7 y 14.5 % en D3, así que la fluidez baja cuando el equipo tiene menos recursos, pero ninguna pantalla se trabó. Frente a `v1.0.0`, el detalle de álbum (HU02) bajó su memoria cerca de 16 % tanto en D1 (-16.2 %) como en D3 (-16.7 %), y en D2 el catálogo bajó 12.6 %; el arranque no mejoró en D1 ni en D3 porque no hubo una optimización de arranque y la versión nueva trae LeakCanary. Hay que leer estas cifras con cuidado: D2 y D3 son emuladores, D1 es un celular real, y D2 se midió con el Profiler y D1 y D3 con `adb`, así que sirven para ver la tendencia y no para comparar un número contra otro.

## 8. Defectos de desempeño

Cada problema encontrado se registra como issue con las etiquetas `bug` y `desempeno` (ver [Estrategia de pruebas · Sprint 2](Estrategia-de-Pruebas-Sprint-2#9-registro-de-defectos)).

| Issue | Historia | Dispositivo | Problema | Severidad | Estado |
|---|---|---|---|---|---|
| Ninguno | Todas | D2 | Sin defectos de desempeño detectados | N/A | Resuelto |
| Ninguno | Todas | D3 | Sin defectos de desempeño detectados (memoria estable al rotar y en el recorrido de 3 minutos, 0 ANR, 0 objetos retenidos) | N/A | Resuelto |
| Por abrir | HU01, HU03, HU05 | D1 | Tras cambiar de pestaña quedan 2 instancias de cada listado en estado *CREATED* sin vista dentro del `FragmentManager` (7 fragmentos tras el recorrido de 3 minutos); Shark no las marca como fuga | Baja (a vigilar) | Por confirmar: no se probó si crecen con más recorridos |

## 9. Cómo perfilar (paso a paso)

1. En el celular: **Ajustes → Acerca del teléfono →** tocar 7 veces **Número de compilación**; luego **Opciones de desarrollador → Depuración USB** (o **Depuración inalámbrica**).
2. Conectar el celular y aceptar la huella del computador. Comprobar con `adb devices`.
3. En `local.properties` (raíz del proyecto; git lo ignora) agregar `vinilos.baseUrl=http://<IP-del-computador>:3000/` (la IP sale de `ipconfig`) y verificar en el navegador del celular que `http://<IP>:3000/albums` responde. Si no, abrir el puerto 3000 en el firewall de Windows.
4. En Android Studio: elegir el celular y usar **Run → Profile 'app' with complete data**. No usar *profileable* (bajo impacto): la compilación *debug* trae LeakCanary y se cierra con el error «LeakCanary in non-debuggable build».
5. Seguir el guion de la sección 5. Para memoria, usar **Track Memory Consumption** y, al final, **Force garbage collection** y **Heap dump**.
6. Guardar capturas y, si se quiere, exportar la grabación (`.trace` / `.hprof`) para adjuntarla al issue.
7. Para los números sin perfilador: `adb shell am start -W -n co.edu.uniandes.misw4203.vinilos/.MainActivity`, `adb shell dumpsys meminfo co.edu.uniandes.misw4203.vinilos` y `adb shell dumpsys gfxinfo co.edu.uniandes.misw4203.vinilos reset` antes del escenario y sin `reset` después.
8. No hay que devolver nada antes de hacer commit: `local.properties` no se versiona (PR #74).
