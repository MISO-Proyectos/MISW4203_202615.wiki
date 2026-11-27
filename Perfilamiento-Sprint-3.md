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

* **Rendimiento en D2:** El dispositivo D2 (Pixel 8 API 37) mantiene un rendimiento altamente fluido con un porcentaje promedio de cuadros lentos inferior al 3.5% en todos los escenarios.
* **Estabilidad de Memoria:** La memoria en D2 se mantiene en un rango controlado (38 MB a 44 MB), sin picos bruscos ni retención de objetos destruidos (*0 leaks* en LeakCanary).
* **Tiempos de Respuesta:** El envío de formularios en HU07 a HU11 responde en menos de 520 ms en D2, asegurando una interacción ágil para el usuario.
