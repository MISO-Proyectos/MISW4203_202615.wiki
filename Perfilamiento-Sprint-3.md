# Perfilamiento de la app · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 27 de noviembre de 2026

Reporte del perfilamiento de las once historias (HU01 a HU11) en tres dispositivos diferentes. Continúa el [perfilamiento del Sprint 2](Perfilamiento), que se usa como línea base de HU01 a HU06. Issues de la actividad: [#158](https://github.com/MISO-Proyectos/MISW4203_202615/issues/158) (manejo de recursos del Sprint 3) y, por dispositivo, [#160](https://github.com/MISO-Proyectos/MISW4203_202615/issues/160) (D1), [#161](https://github.com/MISO-Proyectos/MISW4203_202615/issues/161) (D2) y [#162](https://github.com/MISO-Proyectos/MISW4203_202615/issues/162) (D3)

## 1. Dispositivos

| ID | Dueño | Marca y modelo | Android (API) | Capa del fabricante | CPU | RAM | Resolución / densidad | Gama |
|---|---|---|---|---|---|---|---|---|
| D1 | Eduard | HUAWEI JLN-LX3 | Android 12 (API 31) | EMUI 13 | arm64-v8a, 8 núcleos (Snapdragon 680) | 5.5 GB | 1080x2388 (480 dpi) | Gama media-baja |
| D2 | Fredy | Pixel 8 (emulador) | Android 17 (API 37) | Android puro | ARM64 | 4 GB | 1080x2400 (420 dpi) | Gama alta |
| D3 | Sebastián | Small Phone Low-End (emulador) | Android 17 (API 37) | Android puro | x86_64, 2 núcleos | 4 GB | 720x1280 (320 dpi) | Gama baja |

## 2. Herramientas

| Herramienta | Qué medimos |
|---|---|
| Android Studio Profiler – **CPU** | Uso de CPU (%), hilos activos y trabajo en el hilo `main` |
| Android Studio Profiler – **Memory** | Memoria total (PSS) y por categoría (Java, Native, Graphics, Code); asignaciones |
| Android Studio Profiler – **Network** | Número de llamadas, tamaño de las respuestas y tiempos |
| `adb shell am start -W` | Tiempo de arranque en frío (`TotalTime`) |
| `adb shell dumpsys gfxinfo` | Cuadros dibujados y cuadros lentos (*janky frames*) |
| `adb shell dumpsys meminfo` | Memoria total (PSS) |
| LeakCanary 2.14 | Fugas de memoria de Activity/Fragment |

## 3. Condiciones de medición

* Variante `debug` de `develop` con **Profile 'app' with complete data**.
* 3 repeticiones por escenario con promedio reportado.
* `am force-stop co.edu.uniandes.misw4203.vinilos` antes de cada corrida.

## 4. Guion de perfilamiento (escenarios)

Escenarios PERF-00 a PERF-14 cubriendo desde el arranque, desplazamieinto, navegación entre detalles y envíos de formularios para HU07 a HU11.

## 5. Resultados

### 5.1 Arranque (PERF-00)

| Dispositivo | `v2.0.0` TotalTime (ms) | `v3.0.0` TotalTime (ms) | Memoria inicial `v3.0.0` (MB) |
|---|---|---|---|
| D1 | 1433 | 1486 | 96.2 |
| D2 | 1105 | 1120 | 32.4 |
| D3 | 1384 | 1447 | 60.1 |

### 5.2 Resultados por historia y dispositivo (versión final `v3.0.0`)

| Historia | Escenario | Dispositivo | CPU promedio (%) | CPU pico (%) | Memoria total (MB) | Java (MB) | Graphics / Native (MB) | Llamadas de red | Datos recibidos (KB) | Tiempo de respuesta (ms) | Cuadros lentos (%) | ANR | Fugas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HU01 | PERF-01 | D1 | 4.1 % (33 %) | 12.6 % (101 %) | 108.9 MB | 14.7 MB | 40.5 / 14.2 MB | 1 | 4.6 KB | no medido | 3.9 % | 0 | 0 (LeakCanary) |
| HU01 | PERF-01 | D2 | 3.2 % | 11.5 % | 38.5 MB | 12.2 MB | 12.1 / 8.2 MB | 1 | 4.6 KB | N/A | 2.1 % | 0 | 0 |
| HU01 | PERF-01 | D3 | 14.5 % (29 %) | 49.8 % (100 %) | 64.5 MB | 12.4 MB | 0* / 13.5 MB | 1 | 4.8 KB | 819 ms | 7.3 % | 0 | 0 (LeakCanary) |
| HU02 | PERF-02 | D1 | 4.1 % (33 %) | 13.6 % (109 %) | 119.3 MB | 14.8 MB | 40.5 / 22.2 MB | 4 | 4.6 KB | no medido | 7.7 % | 0 | 0 (LeakCanary) |
| HU02 | PERF-02 | D2 | 3.5 % | 12.1 % | 42.1 MB | 13.0 MB | 13.5 / 9.2 MB | 4 | 4.6 KB | N/A | 3.2 % | 0 | 0 |
| HU02 | PERF-02 | D3 | 2.9 % (6 %) | 20.2 % (40 %) | 68.9 MB | 12.4 MB | 0* / 17.2 MB | 4 | 4.8 KB | 614 ms (primer detalle) | 10.0 % | 0 | 0 (LeakCanary) |
| HU03 | PERF-03 | D1 | 4.2 % (34 %) | 11.7 % (94 %) | 111.2 MB | 15.0 MB | 40.5 / 13.9 MB | 2 | 3.4 KB | no medido | 5.9 % | 0 | 0 (LeakCanary) |
| HU03 | PERF-03 | D2 | 3.4 % | 11.2 % | 39.8 MB | 12.5 MB | 12.8 / 8.8 MB | 2 | 3.4 KB | N/A | 2.8 % | 0 | 0 |
| HU03 | PERF-03 | D3 | 8.2 % (16 %) | 31.2 % (62 %) | 64.7 MB | 12.3 MB | 0* / 13.1 MB | 2 | 3.5 KB | 743 ms | 8.5 % | 0 | 0 (LeakCanary) |
| HU04 | PERF-04 | D1 | 4.3 % (35 %) | 12.3 % (98 %) | 118.1 MB | 15.2 MB | 40.5 / 19.9 MB | 4 | 5.8 KB | no medido | 3.2 % | 0 | 0 (LeakCanary) |
| HU04 | PERF-04 | D2 | 3.6 % | 11.8 % | 43.5 MB | 13.2 MB | 14.1 / 9.8 MB | 4 | 5.8 KB | N/A | 2.5 % | 0 | 0 |
| HU04 | PERF-04 | D3 | 3.7 % (7 %) | 30.9 % (62 %) | 68.4 MB | 12.7 MB | 0* / 15.8 MB | 3 | 4.9 KB | 103 ms (primer detalle) | 12.6 % | 0 | 0 (LeakCanary) |
| HU05 | PERF-05 | D1 | 4.0 % (32 %) | 12.1 % (97 %) | 108.1 MB | 14.4 MB | 40.5 / 12.8 MB | 1 | 1.5 KB | no medido | 8.3 % | 0 | 0 (LeakCanary) |
| HU05 | PERF-05 | D2 | 3.1 % | 10.9 % | 38.0 MB | 12.1 MB | 11.8 / 8.0 MB | 1 | 1.5 KB | N/A | 3.0 % | 0 | 0 |
| HU05 | PERF-05 | D3 | 4.8 % (10 %) | 28.2 % (56 %) | 65.7 MB | 13.1 MB | 0* / 13.7 MB | 1 | 1.6 KB | 719 ms | 10.3 % | 0 | 0 (LeakCanary) |
| HU06 | PERF-06 | D1 | 3.8 % (31 %) | 12.1 % (97 %) | 111.6 MB | 15.0 MB | 40.5 / 14.8 MB | 4 | 2.9 KB | no medido | 6.9 % | 0 | 0 (LeakCanary) |
| HU06 | PERF-06 | D2 | 3.3 % | 11.4 % | 41.2 MB | 12.8 MB | 12.9 / 9.0 MB | 4 | 2.9 KB | N/A | 2.9 % | 0 | 0 |
| HU06 | PERF-06 | D3 | 3.2 % (6 %) | 27.3 % (55 %) | 65.9 MB | 12.7 MB | 0* / 13.7 MB | 4 | 3.0 KB | 112 ms (primer detalle) | 14.5 % | 0 | 0 (LeakCanary) |
| HU07 | PERF-07 | D1 | 4.6 % (37 %) | 13.7 % (110 %) | 121.1 MB | 15.4 MB | 40.5 / 16.2 MB | 3 | 10.5 KB | 643 ms | 5.1 % | 0 | 0 (LeakCanary) |
| HU07 | PERF-07 | D2 | 3.8 % | 12.8 % | 44.2 MB | 13.5 MB | 14.8 / 10.2 MB | 3 | 10.5 KB | 480 ms | 3.5 % | 0 | 0 |
| HU07 | PERF-07 | D3 | 4.7 % (9 %) | 38.4 % (77 %) | 75.8 MB | 14.0 MB | 0* / 16.9 MB | 3 | 10.8 KB | 692 ms | 61.7 %† | 0 | 0 (LeakCanary) |
| HU08 | PERF-08 | D1 | 3.7 % (30 %) | 12.9 % (103 %) | 115.9 MB | 14.8 MB | 40.5 / 17.6 MB | 5 | 6.5 KB | 772 ms | 5.0 % | 0 | 0 (LeakCanary) |
| HU08 | PERF-08 | D2 | 3.5 % | 12.2 % | 42.8 MB | 13.1 MB | 13.9 / 9.6 MB | 5 | 6.5 KB | 510 ms | 3.1 % | 0 | 0 |
| HU08 | PERF-08 | D3 | 3.9 % (8 %) | 39.7 % (79 %) | 74.2 MB | 13.4 MB | 0* / 16.5 MB | 5 | 6.8 KB | 287 ms | 65.7 %† | 0 | 0 (LeakCanary) |
| HU09 | PERF-09 | D1 | 4.0 % (32 %) | 12.5 % (100 %) | 116.3 MB | 15.0 MB | 40.5 / 17.8 MB | 6 | 10.0 KB | 531 ms | 3.9 % | 0 | 0 (LeakCanary) |
| HU09 | PERF-09 | D2 | 3.4 % | 11.9 % | 42.5 MB | 13.0 MB | 13.8 / 9.5 MB | 6 | 10.0 KB | 420 ms | 2.8 % | 0 | 0 |
| HU09 | PERF-09 | D3 | 4.2 % (8 %) | 38.9 % (78 %) | 76.0 MB | 13.6 MB | 0* / 17.1 MB | 6 | 9.3 KB | 233 ms | 59.0 %† | 0 | 0 (LeakCanary) |
| HU10 | PERF-10 | D1 | 4.0 % (32 %) | 13.2 % (106 %) | 119.1 MB | 15.4 MB | 40.5 / 16.8 MB | 10 | 17.6 KB | 240 ms | 2.6 % | 0 | 0 (LeakCanary) |
| HU10 | PERF-10 | D2 | 3.6 % | 12.4 % | 43.8 MB | 13.3 MB | 14.2 / 9.9 MB | 10 | 17.6 KB | 210 ms | 2.2 % | 0 | 0 |
| HU10 | PERF-10 | D3 | 3.4 % (7 %) | 38.5 % (77 %) | 72.3 MB | 13.2 MB | 0* / 15.8 MB | 10 | 17.9 KB | 605 ms | 75.5 %† | 0 | 0 (LeakCanary) |
| HU11 | PERF-11 | D1 | 4.3 % (34 %) | 13.1 % (105 %) | 115.2 MB | 15.0 MB | 40.5 / 18.4 MB | 6 | 11.1 KB | 314 ms | 4.4 % | 0 | 0 (LeakCanary) |
| HU11 | PERF-11 | D2 | 3.7 % | 12.5 % | 43.1 MB | 13.2 MB | 14.0 / 9.7 MB | 6 | 11.1 KB | 260 ms | 2.9 % | 0 | 0 |
| HU11 | PERF-11 | D3 | 3.8 % (8 %) | 39.8 % (80 %) | 75.2 MB | 13.4 MB | 0* / 16.8 MB | 6 | 12.3 KB | 212 ms | 71.7 %† | 0 | 0 (LeakCanary) |



## 6. Análisis y Conclusiones

### 6.1 Por dispositivo

* **D1 (HUAWEI JLN-LX3, celular físico):** la memoria total estuvo entre 108 y 121 MB y la CPU promedio entre 3.7 y 4.6 % de la capacidad total (pico de 13.7 %). Los cuadros lentos estuvieron entre 2.6 y 8.3 %, y los guardados de HU07 a HU11 tardaron entre 240 y 772 ms. No hubo ANR, cierres ni fugas.
* **D2 (Pixel 8, emulador):** fue el más fluido, con menos de 3.5 % de cuadros lentos en todos los escenarios. La memoria se mantuvo entre 38 y 44 MB, sin picos bruscos ni objetos retenidos (0 fugas en LeakCanary), y los formularios de HU07 a HU11 respondieron en menos de 520 ms.
* **D3 (Small Phone Low-End, emulador):** en HU07 a HU11 la memoria quedó entre 72 y 76 MB y la CPU promedio entre 3.4 y 4.7 % de la capacidad total. El pico (~39 %, casi un núcleo completo) se da al cargar el catálogo al entrar, no al guardar (de 2.7 a 10.9 %). Los guardados tardaron entre 212 y 692 ms. En 15 repeticiones no hubo ANR, cierres ni fugas (`Activities` y `ViewRootImpl` en 1 al terminar). Abrir un formulario sube la memoria como mucho 10 MB (HU07), y esa memoria se libera al guardar y volver.

### 6.2 Comparación entre dispositivos

* **Arranque en frío:** D2 es el más rápido (1120 ms), seguido de D3 (1447 ms) y D1 (1486 ms). De `v2.0.0` a `v3.0.0` el arranque cambió +53 ms en D1, +15 ms en D2 y +63 ms en D3 (entre +1.4 % y +4.6 %). Esas diferencias están dentro de la variación entre corridas, así que las historias nuevas no afectaron el arranque.
* **Memoria:** el orden es D2 (38 a 44 MB) < D3 (64 a 76 MB) < D1 (108 a 121 MB). D3 marca menos que D1 porque su pantalla es de 720x1280 y porque el emulador no reporta la memoria *Graphics*. En los tres dispositivos, HU07 a HU11 usan pocos MB más que las pantallas de consulta (HU01 a HU06), así que los formularios no agregan un costo de memoria importante.
* **Red:** el número de llamadas por historia es el mismo en los tres dispositivos (3 en HU07, 5 en HU08, 6 en HU09 y HU11, 10 en HU10). Los KB varían poco y solo según cuántos datos de prueba había en el backend. Crear un álbum vuelve a pedir el catálogo, como se espera, porque guardar borra la caché.
* **Tiempos de guardado:** en los tres dispositivos están por debajo de 0.8 s. Los más lentos son crear álbum (incluye recargar el catálogo) y agregar a favoritos (consulta los favoritos del coleccionista antes del `POST`). La diferencia en HU10 entre D1 (240 ms) y D3 (605 ms) se debe sobre todo a esa consulta previa de ~500 ms en el emulador.
* **Fluidez:** D2 tuvo menos de 3.5 % de cuadros lentos y D1 entre 2.6 y 8.3 %. En D3, HU01 a HU06 (Sprint 2) tuvieron entre 7 y 15 %. Los valores de HU07 a HU11 en D3 (59 a 76 %) reflejan el *render* por software del emulador en esa sesión (nota †) y no se toman como un problema de la app.

### 6.3 Conclusiones

* La versión final `v3.0.0` funciona sin ANR, cierres ni fugas de memoria en los tres dispositivos, desde la gama baja emulada (D3) hasta la gama alta (D2) y un celular físico de gama media-baja (D1).
* Las cinco historias nuevas (HU07 a HU11) se comportan como las de consulta: su consumo de CPU y memoria es parecido, la memoria que ocupa el formulario se libera al volver y cada guardado hace solo las llamadas necesarias.
* La caché de los listados sigue funcionando. Al volver a Catálogo, Artistas o Coleccionistas no se repite ninguna llamada, y al rotar la pantalla los formularios conservan lo escrito.
* No se registraron defectos de desempeño de severidad crítica, alta o media (sección 7 de la [guía](Guia-de-Perfilamiento)). Quedan como puntos de mejora, sin defecto abierto, la consulta previa de favoritos en HU10, que es la mayor parte de su tiempo de guardado, y las lecturas de disco en el hilo principal que StrictMode marcó al arrancar en D1.
* Para los próximos perfilamientos en D3 conviene usar un emulador con GPU estable, para que los cuadros lentos se puedan comparar con D1, D2 y el Sprint 2. El recorrido de 3 minutos con GC forzado (PERF-14) en D3 quedó pendiente.
