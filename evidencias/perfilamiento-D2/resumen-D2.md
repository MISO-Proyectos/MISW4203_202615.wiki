# Perfilamiento · D2 (Pixel 8, emulador API 37)

Medido el 28 de noviembre de 2026 sobre `develop` en `d0a9436`, con `adb`. AVD `Pixel_8_D2`: Google APIs, x86_64, 4 núcleos, 4 GB, 1080x2400 (420 dpi).

Memoria en MB al final del escenario (promedio de las repeticiones válidas). *Graphics* sale en 0 en el emulador. La red de HU02 a HU06 no cuenta los listados que ya mide otra historia.

| Escenario | Repeticiones | Memoria total | Memoria en cada repetición | Java | Native | Llamadas | KB | ANR | Cierres | Objetos retenidos |
|---|---|---|---|---|---|---|---|---|---|---|
| PERF-00 | 3 | 57.1 | 56.9 / 56.8 / 57.5 | 11.3 | 10.3 | 0 | 0.0 | 0 | 0 | 0 |
| PERF-01 | 3 | 65.7 | 65.5 / 66.1 / 65.4 | 12.6 | 13.9 | 1 | 4.6 | 0 | 0 | 0 |
| PERF-02 | 3 | 72.1 | 71.9 / 71.9 / 72.4 | 12.5 | 19.9 | 4 | 4.6 | 0 | 0 | 0 |
| PERF-03 | 3 | 68.1 | 67.8 / 68.3 / 68.1 | 12.9 | 14.2 | 2 | 3.4 | 0 | 0 | 0 |
| PERF-04 | 3 | 71.3 | 68.9 / 72.5 / 72.5 | 11.6 | 18.0 | 4 | 5.8 | 0 | 0 | 0 |
| PERF-05 | 3 | 64.8 | 65 / 64.1 / 65.3 | 12.4 | 13.3 | 1 | 1.5 | 0 | 0 | 0 |
| PERF-06 | 3 | 65.7 | 66.1 / 65.6 / 65.5 | 12.5 | 13.5 | 4 | 2.9 | 0 | 0 | 0 |
| PERF-07 | 2 | 75.2 | 73.4 / 76.9 | 14.0 | 17.4 | 3 | 10.1 | 0 | 0 | 0 |
| PERF-08 | 2 | 72.9 | 71.2 / 74.6 | 13.2 | 17.4 | 5 | 6.1 | 0 | 0 | 0 |
| PERF-09 | 2 | 74.4 | 72.7 / 76.1 | 13.4 | 18.0 | 6 | 9.1 | 0 | 0 | 0 |
| PERF-10 | 2 | 72.0 | 72.1 / 71.8 | 13.2 | 16.5 | 10 | 16.7 | 0 | 0 | 0 |
| PERF-11 | 1 | 72.3 | 72.3 | 13.0 | 17.4 | 6 | 9.3 | 0 | 0 | 0 |

Arranque en frío (PERF-00), `TotalTime`: 2075, 2251, 2872 ms; promedio 2399 ms (con reserva). Memoria inicial: 58.8 MB.

## Intentos descartados

| Escenario | Repetición | Intento | Motivo |
|---|---|---|---|
| PERF-11 | 1 | 1 | Verificación: El coleccionista quedó con 0 álbumes y se esperaba 1 |
| PERF-08 | 2 | 1 | La app perdió el foco durante la medición |
| PERF-09 | 2 | 1 | Verificación: Pantalla final inesperada: 'Comentar álbum' (se esperaba 'Detalle del álbum') |
| PERF-09 | 2 | 2 | Verificación: Pantalla final inesperada: 'Comentar álbum' (se esperaba 'Detalle del álbum') |

## Sobre el CSV

[resultados-D2.csv](resultados-D2.csv) es la salida completa del script. Trae también columnas de CPU, cuadros y tiempos que **no se reportan**: en esa sesión el equipo de medición no tenía memoria suficiente para el emulador (8 GB; el emulador recomienda 16 GB) y esos valores variaron demasiado entre repeticiones.

[resumen-crudo-D2.txt](resumen-crudo-D2.txt) trae, por cada intento, el resumen de `dumpsys meminfo`, las respuestas de la API según OkHttp y los avisos de LeakCanary.
