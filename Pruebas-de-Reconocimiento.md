# Pruebas de reconocimiento · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 28 de noviembre de 2026

Resultados de las pruebas de reconocimiento de la app con las once historias: pruebas **aleatorias** con Monkey y **exploración sistemática** con Droidbot y un recorrido propio. Hacen parte de la [estrategia de pruebas del Sprint 3](Estrategia-de-Pruebas-Sprint-3). Issue de la actividad: #109

## 1. Objetivo y alcance

**Objetivo:** Encontrar fallas que las pruebas escritas no cubren: cierres inesperados (*crash*), pantallas congeladas (ANR) y estados impredecibles al usar la app sin un guion a mano.

**Pruebas aleatorias (Monkey).** Monkey envía a la app eventos al azar: toques, gestos y teclas. Sirve para encontrar cierres y ANR con entradas impredecibles. Con una semilla fija, la secuencia de eventos se puede repetir.

**Exploración sistemática.** Recorre la app de forma ordenada, pantalla por pantalla y con los dos roles, y registra qué se alcanza y cómo se pasa de una pantalla a otra.

**Qué cubren.** Las once historias de usuario (HU01 a HU11) y los dos roles.

**Dónde se hacen.** En un solo dispositivo, un emulador con API 37, por acuerdo del equipo. API 22 queda cubierta por la regresión ([Estrategia, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados)).

## 2. Herramientas y configuración

| Herramienta | Versión | Para qué | Quién la usó |
|---|---|---|---|
| Monkey (`adb shell monkey`) | Incluido en Android 17 | Pruebas aleatorias (REC-02) | Eduard Alonso Villamil |
| [Droidbot](https://github.com/honeynet/droidbot) | 1.0.2b4 (commit `cc4cc93`) | Exploración sistemática (REC-04) | Eduard Alonso Villamil |
| [Recorrido propio](evidencias/reconocimiento/recorrido.py) (`adb` y `uiautomator dump`) | Script de Python | Completa REC-04 y llena los formularios | Eduard Alonso Villamil |
| LeakCanary | 2.14 (incluido en el APK `debug`) | Análisis de los volcados de memoria | Eduard Alonso Villamil |

### Monkey

```bash
adb shell am force-stop co.edu.uniandes.misw4203.vinilos
adb logcat -c
adb logcat -v threadtime > logcat-REC-02-1.txt &
adb shell monkey -p co.edu.uniandes.misw4203.vinilos -s 42 --throttle 200 --pct-syskeys 0 -v -v 5000 > monkey-REC-02-1.txt
```

Las otras dos corridas usan las semillas 43 y 44.

| Opción | Para qué sirve |
|---|---|
| `-p co.edu.uniandes.misw4203.vinilos` | Limita los eventos al paquete de la app |
| `-s 42` | Semilla fija para repetir la misma secuencia |
| `--throttle 200` | Espera 200 ms entre eventos |
| `--pct-syskeys 0` | Quita las teclas del sistema (*Home*, volumen y similares) |
| `-v -v` | Log detallado |
| `5000` | Eventos por corrida |

### Exploración sistemática

**Herramienta elegida:** Droidbot, la que propone la estrategia. Antes se hizo una prueba de viabilidad de 4 minutos en API 37: instaló la app, envió eventos y guardó estados.

```bash
droidbot -d emulator-5554 -a app-debug.apk -o salida -is_emulator -grant_perm -keep_app -policy bfs_greedy -count 1000 -timeout 600
```

Para que corriera con Python 3.14 hubo que instalar `setuptools<81` y `standard-telnetlib`. Un primer arranque de la corrida completa se quedó esperando el servicio de accesibilidad de su app auxiliar y se descartó (sin eventos); se repitió y corrió.

Droidbot no llegó a todas las pantallas (sección 5), así que se completó con un **recorrido propio**: desde la selección de rol y con cada rol, recorre en anchura cada elemento clicable de cada pantalla, vuelve con «atrás» y expande cada estado (rol, pantalla) una sola vez. Profundidad máxima: 5. Después llena los formularios de HU07 a HU11 con datos válidos e inválidos, solo sobre registros creados para la prueba.

Durante Droidbot y el recorrido, la base del backend estuvo en **solo lectura**, para que ningún toque cambiara los datos por defecto. Para los formularios se creó una base nueva.

## 3. Versión probada y entorno

| Dato | Valor |
|---|---|
| APK | `debug` 2.1.0 compilado de `develop`, con LeakCanary (SHA-256 `92098abc…f86760`) |
| Rama / commit | `develop` · `d0a9436` |
| Dispositivo | Emulador `Reciente-GPS`: perfil Pixel 10, Android 17 (API 37), x86_64, 1080×2424, 3 GB de RAM, imagen con Google Play |
| Backend | BackVynils `7178f83`, copia limpia, en Docker con PostgreSQL 16 y secuencias en 1000 (`setval`) |
| Datos | Por defecto: álbumes 100 a 103, artistas 100 y 101, coleccionistas 100 y 101 |
| Roles | Visitante y Coleccionista |
| Estado del emulador | Animaciones del sistema desactivadas y permiso de red local concedido |

El acuerdo del equipo fijó el reconocimiento en un solo dispositivo, emulador API 37 (D2). Las corridas se hicieron en el emulador *Reciente-GPS* (perfil Pixel 10, Android 17, API 37), equivalente en versión de Android.

**Limitación.** El APK `debug` trae el ícono de LeakCanary (`LeakLauncherActivity`) en el mismo paquete y Monkey también lo abre. No se pudo desactivar desde `adb` (`SecurityException`).

## 4. Pruebas aleatorias (Monkey)

### 4.1 Corridas

| ID | Responsable | Dispositivo | Android (API) | Semilla | Eventos | *Throttle* (ms) | Duración | Crash | ANR | Resultado | Log |
|---|---|---|---|---|---|---|---|---|---|---|---|
| REC-01 | – | – | – | – | – | – | – | – | – | No aplica: por acuerdo del equipo, el reconocimiento se hace en un solo dispositivo (API 37); API 22 queda cubierta por la regresión ([Estrategia, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados)) | – |
| REC-02, corrida 1 | Eduard Alonso Villamil | Emulador Pixel 10 | 17 (37) | 42 | 4183 de 5000 | 200 | 4 min 33 s | 0 | 1 | Se detuvo por un ANR en la actividad de LeakCanary | [Monkey](evidencias/reconocimiento/monkey-REC-02-1.txt) · [logcat](evidencias/reconocimiento/logcat-REC-02-1.txt) |
| REC-02, corrida 2 | Eduard Alonso Villamil | Emulador Pixel 10 | 17 (37) | 43 | 5000 | 200 | 5 min 19 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-REC-02-2.txt) · [logcat](evidencias/reconocimiento/logcat-REC-02-2.txt) |
| REC-02, corrida 3 | Eduard Alonso Villamil | Emulador Pixel 10 | 17 (37) | 44 | 5000 | 200 | 5 min 3 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-REC-02-3.txt) · [logcat](evidencias/reconocimiento/logcat-REC-02-3.txt) |
| REC-02, repetición de la 1 | Eduard Alonso Villamil | Emulador Pixel 10 | 17 (37) | 42 | 2962 de 5000 | 200 | 2 min 55 s | 0 en la app | 0 | No reprodujo el ANR: se detuvo por un cierre del launcher del sistema | [Monkey](evidencias/reconocimiento/monkey-REC-02-1-repro.txt) · [logcat](evidencias/reconocimiento/logcat-REC-02-1-repro.txt) |
| REC-03 | – | – | – | – | – | – | – | – | – | No aplica: por acuerdo del equipo, el reconocimiento se hace en un solo dispositivo (API 37); API 22 queda cubierta por la regresión ([Estrategia, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados)) | – |

La repetición partió con los datos de la app borrados (`pm clear`) para volver LeakCanary a su configuración inicial. Con la misma semilla los eventos son los mismos, pero el estado de la app no era idéntico al de la corrida 1.

### 4.2 Distribución de eventos

Porcentajes que imprime Monkey, iguales en las tres corridas.

| Tipo de evento | Porcentaje |
|---|---|
| Toques | 15,31 % |
| Gestos de arrastre (*motion*) | 10,20 % |
| Pellizco (*pinch zoom*) | 2,04 % |
| *Trackball* | 15,31 % |
| Navegación (flechas) | 25,51 % |
| Navegación principal (menú, centro) | 15,31 % |
| Cambio de actividad | 2,04 % |
| Teclado (*flip*) | 1,02 % |
| Otras teclas y eventos | 13,27 % |
| Rotación, permisos y teclas del sistema | 0 % |

### 4.3 Hallazgos

| Corrida | Qué pasó | Issue | Severidad |
|---|---|---|---|
| REC-02, corrida 1 | ANR en la actividad de LeakCanary (librería de depuración, solo en la variante `debug`). No es una falla del código de la app | Ninguno | No aplica |
| REC-02, repetición | Cierre de `com.google.android.apps.nexuslauncher` (`NullPointerException` en la búsqueda del launcher). No es de la app | Ninguno | No aplica |
| REC-02, antes de la corrida 3 | Monkey desactivó el volcado de memoria desde la pantalla «About» de LeakCanary y el ajuste quedó guardado. La corrida 3 corrió con el volcado desactivado | Ninguno | No aplica |

**El ANR de la corrida 1 (semilla 42, evento 4183).**

* **Dónde:** `leakcanary.internal.activity.LeakLauncherActivity`. «Input dispatching timed out… Waited 5000ms for KeyEvent».
* **Hilo principal** ([trazo](evidencias/reconocimiento/anr-REC-02-1.txt)): estaba entregando un evento de tecla y esperaba dentro de ART (código del sistema). No tiene marcos de `co.edu.uniandes.misw4203.vinilos` ni de `leakcanary`.
* **Qué lo detuvo:** un volcado de memoria (`hprof: heap dump`) que tardó 6,5 s, más que el límite de 5 s. El trazo se tomó durante ese volcado.
* **Quién pidió el volcado:** Monkey, desde la pantalla de LeakCanary. El logcat dice `Dumping the heap because user requested it`; no hubo avisos de objetos retenidos.
* **¿Había una fuga?** No se encontró. En la corrida el análisis no alcanzó a terminar, así que los volcados se importaron después en LeakCanary. Los dos de la corrida 1 ([primero](evidencias/reconocimiento/leakcanary-analisis-corrida1-volcado1.txt), [segundo](evidencias/reconocimiento/leakcanary-analisis-corrida1-volcado2.txt)) y el de la [corrida 2](evidencias/reconocimiento/leakcanary-analisis-corrida2.txt) dan **0 fugas de la aplicación, 0 de librería y 0 caminos a objetos retenidos**.
* **Alcance:** en una variante `release` esa actividad no existe. El APK de `releases/` es `debug` y sí la incluye; el ANR apareció al pedir volcados a mano desde su pantalla.

## 5. Exploración sistemática

### 5.1 Corridas

| ID | Responsable | Herramienta | Dispositivo | Android (API) | Tiempo de exploración | Estados descubiertos | Transiciones | Fallas | Resultado |
|---|---|---|---|---|---|---|---|---|---|
| REC-04, Droidbot | Eduard Alonso Villamil | Droidbot 1.0.2b4 (`bfs_greedy`) | Emulador Pixel 10 | 17 (37) | 8 min | 11 estados (5 pantallas) | 21 | 0 | Sin cierres ni ANR; cobertura parcial |
| REC-04, recorrido | Eduard Alonso Villamil | Recorrido propio, 94 acciones | Emulador Pixel 10 | 17 (37) | 31 min 55 s | 20 estados (rol, pantalla): 12 pantallas y el selector de fecha | 40 distintas (2 de ellas, salidas de la app) | 0 | Sin cierres ni ANR |
| REC-04, formularios | Eduard Alonso Villamil | Recorrido propio, 15 casos de HU07 a HU11 | Emulador Pixel 10 | 17 (37) | 13 min 58 s | – | – | 0 | 15 casos con la respuesta esperada |
| REC-05 | – | – | – | – | – | – | – | – | No aplica: por acuerdo del equipo, el reconocimiento se hace en un solo dispositivo (API 37); API 22 queda cubierta por la regresión ([Estrategia, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados)) |

Droidbot envió 100 eventos (71 toques, 15 teclas, 8 desplazamientos, 5 arranques y 1 cierre de la app).

### 5.2 Pantallas alcanzadas

«–» en una columna del recorrido: la pantalla no existe para ese rol.

| Pantalla | Historia | Droidbot | Recorrido, Visitante | Recorrido, Coleccionista |
|---|---|:---:|:---:|:---:|
| Selección de rol | – | ✅ | ✅ | ✅ |
| Catálogo de álbumes | HU01 | ✅ | ✅ | ✅ |
| Detalle de álbum | HU02 | ✅ | ✅ | ✅ |
| Listado de artistas | HU03 | ✅ | ✅ | ✅ |
| Detalle de artista | HU04 | No | ✅ | ✅ |
| Listado de coleccionistas | HU05 | ✅ | ✅ | ✅ |
| Detalle de coleccionista | HU06 | No | ✅ | ✅ |
| Crear álbum | HU07 | No | – | ✅ |
| Agregar track | HU08 | No | – | ✅ |
| Comentar álbum | HU09 | No | – | ✅ |
| Agregar a favoritos | HU10 | No | – | ✅ |
| Agregar a colección | HU11 | No | – | ✅ |

### 5.3 Grafo de estados

Transiciones que registró el recorrido. Las líneas punteadas solo existen con el rol Coleccionista.

```mermaid
graph TD
    R[Selección de rol] --> A[HU01 Catálogo de álbumes]
    A -->|chip de rol| R
    A <--> AR[HU03 Listado de artistas]
    A <--> CO[HU05 Listado de coleccionistas]
    AR <--> CO
    AR -->|chip de rol| R
    CO -->|chip de rol| R
    A <--> D[HU02 Detalle de álbum]
    AR <--> DA[HU04 Detalle de artista]
    CO <--> DC[HU06 Detalle de coleccionista]
    DA <--> D
    DC <--> D
    A -.-> CA[HU07 Crear álbum]
    CA -.-> A
    CA -.-> F[Selector de fecha]
    F -.-> CA
    D -.-> T[HU08 Agregar track]
    T -.-> D
    D -.-> C[HU09 Comentar álbum]
    C -.-> D
    D -.-> L[HU11 Agregar a colección]
    L -.-> D
    DA -.-> FA[HU10 Agregar a favoritos]
    FA -.-> DA
```

### Formularios

Datos propios de la prueba: un álbum creado por HU07 y un coleccionista y un músico creados por la API. Al final se comprobó en el backend que quedaron el track, el comentario, el álbum en la colección y el artista favorito.

| Historia | Caso | Respuesta de la app |
|---|---|---|
| HU07 | Guardar vacío | Un mensaje de obligatorio en cada uno de los 6 campos |
| HU07 | URL de portada sin formato | «Ingresa un enlace válido que empiece por http:// o https://.» |
| HU07 | Datos válidos | «Álbum «Reco Album 0143» creado» y vuelve al catálogo |
| HU08 | Guardar vacío | «Este campo es obligatorio» y «Usa el formato MM:SS» |
| HU08 | Duración 3:75 | «Usa el formato MM:SS» |
| HU08 | Datos válidos | «Track «Reco Track» agregado» |
| HU09 | Guardar vacío | Pide coleccionista, calificación y comentario |
| HU09 | Datos válidos | «Comentario publicado» |
| HU11 | Guardar vacío | Pide coleccionista y un precio válido |
| HU11 | Precio 0 | «Ingresa un precio válido» |
| HU11 | Datos válidos | El álbum se agrega a la colección |
| HU11 | Mismo álbum otra vez | «Este álbum ya está en la colección de…» |
| HU10 | Sin coleccionista | «Selecciona un coleccionista» |
| HU10 | Datos válidos | El artista queda como favorito |
| HU10 | Mismo artista otra vez | «Este artista ya es favorito de…» |

### 5.4 Hallazgos

| Corrida | Qué pasó | Issue | Severidad |
|---|---|---|---|
| REC-04 | Sin cierres ni ANR en Droidbot, el recorrido y los formularios | Ninguno | No aplica |
| REC-04 | «Atrás» desde el catálogo, o desde la selección de rol, sale de la app. Es lo que define el grafo de navegación | Ninguno | No aplica |

**Límites del recorrido.** No elige opciones de las listas desplegables durante el recorrido en anchura (sí en los formularios) y en el selector de fecha no pudo volver a tocar el encabezado del mes. LeakCanary no hizo volcados ni avisó objetos retenidos, pero el recorrido reinicia la app muy seguido, así que esto no cuenta como prueba de fugas.

## 6. Defectos reportados

| Issue | Historia | Origen (REC-xx) | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|---|
| Ninguno | – | REC-02 y REC-04 | – | – | – |

## 7. Análisis

1. **Monkey.** En las tres corridas se inyectaron 14.183 eventos. No hubo cierres de la app. Las corridas 2 y 3 terminaron completas.
2. **ANR.** El único ANR fue en la pantalla de LeakCanary, por un volcado de memoria pedido desde allí; no es una falla de la app y no se encontraron fugas en los volcados. No se reprodujo en la repetición.
3. **LeakCanary resta eventos.** En cada corrida cerca de la mitad de los cambios de actividad abrieron LeakCanary (13 de 25, 12 de 30 y 13 de 25), así que parte de los eventos no probó la app.
4. **Cobertura.** Droidbot llegó a 5 de las 12 pantallas en 8 minutos. El recorrido propio llegó a las 12 con los dos roles.
5. **Formularios.** Las cinco acciones del Coleccionista validaron los datos inválidos, guardaron los válidos y rechazaron los repetidos en HU10 y HU11.
6. **Lo que no se probó.** Rotación (Monkey le dio 0 %), otros dispositivos, red caída o lenta.

## 8. Evidencias

Todas están en la carpeta `evidencias/reconocimiento/` de la wiki. Las horas del logcat están en UTC (cinco horas más que la hora local). En `tiempos.txt`, el arranque de Droidbot de las 00:37 es el que se descartó.

| Qué | Archivos |
|---|---|
| Horas y duración de las corridas | [tiempos.txt](evidencias/reconocimiento/tiempos.txt) |
| Monkey | [corrida 1](evidencias/reconocimiento/monkey-REC-02-1.txt), [corrida 2](evidencias/reconocimiento/monkey-REC-02-2.txt), [corrida 3](evidencias/reconocimiento/monkey-REC-02-3.txt), [repetición](evidencias/reconocimiento/monkey-REC-02-1-repro.txt) |
| Logcat de Monkey | [corrida 1](evidencias/reconocimiento/logcat-REC-02-1.txt), [corrida 2](evidencias/reconocimiento/logcat-REC-02-2.txt), [corrida 3](evidencias/reconocimiento/logcat-REC-02-3.txt), [repetición](evidencias/reconocimiento/logcat-REC-02-1-repro.txt) |
| ANR y LeakCanary | [trazo del ANR](evidencias/reconocimiento/anr-REC-02-1.txt), [análisis 1](evidencias/reconocimiento/leakcanary-analisis-corrida1-volcado1.txt), [análisis 2](evidencias/reconocimiento/leakcanary-analisis-corrida1-volcado2.txt), [análisis 3](evidencias/reconocimiento/leakcanary-analisis-corrida2.txt) |
| Droidbot | [log](evidencias/reconocimiento/droidbot-REC-04.log) (sin las líneas de depuración del análisis del APK), [resumen de estados](evidencias/reconocimiento/droidbot-REC-04-resumen.txt), [logcat, resumen](evidencias/reconocimiento/logcat-REC-04-droidbot.txt) y [completo (.gz)](evidencias/reconocimiento/logcat-REC-04-droidbot.txt.gz) |
| Recorrido propio | [script](evidencias/reconocimiento/recorrido.py), [log](evidencias/reconocimiento/recorrido-bfs.log), [estados y transiciones](evidencias/reconocimiento/recorrido-bfs.json), [logcat, resumen](evidencias/reconocimiento/logcat-REC-04-recorrido.txt) y [completo (.gz)](evidencias/reconocimiento/logcat-REC-04-recorrido.txt.gz) |
| Formularios | [log](evidencias/reconocimiento/recorrido-formularios.log), [resultados](evidencias/reconocimiento/recorrido-formularios.json), [logcat, resumen](evidencias/reconocimiento/logcat-REC-04-formularios.txt) y [completo (.gz)](evidencias/reconocimiento/logcat-REC-04-formularios.txt.gz) |
