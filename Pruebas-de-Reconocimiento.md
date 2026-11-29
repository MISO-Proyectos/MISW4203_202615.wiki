# Pruebas de reconocimiento · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 28 de noviembre de 2026

Resultados de las pruebas de reconocimiento de la app con las once historias: pruebas **aleatorias** con Monkey y **exploración sistemática** con Droidbot y un recorrido propio. Hacen parte de la [estrategia de pruebas del Sprint 3](Estrategia-de-Pruebas-Sprint-3). Issue de la actividad: #109

## 1. Objetivo y alcance

**Objetivo:** Encontrar fallas que las pruebas escritas no cubren: cierres inesperados (*crash*), pantallas congeladas (ANR) y estados impredecibles al usar la app sin un guion a mano.

**Pruebas aleatorias (Monkey).** Monkey envía a la app eventos al azar: toques, gestos y teclas. Sirve para encontrar cierres y ANR con entradas impredecibles. Con una semilla fija, la secuencia de eventos se puede repetir.

**Exploración sistemática.** Recorre la app de forma ordenada, pantalla por pantalla y con los dos roles, y registra qué se alcanza y cómo se pasa de una pantalla a otra.

**Qué cubren.** Las once historias de usuario (HU01 a HU11) y los dos roles.

**Dónde se hacen.** En los cinco dispositivos de la estrategia ([Estrategia, sección 6](Estrategia-de-Pruebas-Sprint-3#6-dispositivos)): D1 (celular físico, API 31), D2 (Pixel 8, API 37), D3 (Small Phone Low-End, API 37), el emulador reciente (API 37) y el emulador `Lollipop-22` (API 22).

## 2. Herramientas y configuración

| Herramienta | Versión | Para qué | Quién la usó |
|---|---|---|---|
| Monkey (`adb shell monkey`) | Incluido en Android 5.1, 12 y 17 | Pruebas aleatorias (REC-01, REC-02, REC-03 y REC-07) | Eduard Alonso Villamil |
| [Droidbot](https://github.com/honeynet/droidbot) | 1.0.2b4 (commit `cc4cc93`) | Exploración sistemática (REC-04) | Eduard Alonso Villamil |
| [Recorrido propio](evidencias/reconocimiento/recorrido.py) (`adb` y `uiautomator dump`) | Script de Python | Exploración (REC-04, REC-05 y REC-08) y formularios | Eduard Alonso Villamil |
| LeakCanary | 2.14 (incluido en el APK `debug`) | Análisis de los volcados de memoria | Eduard Alonso Villamil |

### Monkey

```bash
adb shell am force-stop co.edu.uniandes.misw4203.vinilos
adb logcat -c
adb logcat -v threadtime > logcat-REC-02-1.txt &
adb shell monkey -p co.edu.uniandes.misw4203.vinilos -s 42 --throttle 200 --pct-syskeys 0 -v -v 5000 > monkey-REC-02-1.txt
```

Las otras dos corridas usan las semillas 43 y 44. El mismo comando se usó en los cinco dispositivos; en D1, D2, D3 y API 22 los archivos llevan el nombre del dispositivo y las corridas se lanzaron con un [script](evidencias/reconocimiento/monkey-dispositivos.py). Antes de cada semilla el script deja el modo avión apagado y el wifi encendido.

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

**En D1, D2, D3 y API 22** se usó el mismo recorrido con estos [ajustes](evidencias/reconocimiento/recorrido-dispositivos.py):

* El dispositivo se elige con `ANDROID_SERIAL` y su nombre va en los archivos.
* Los deslizamientos se calculan según el tamaño de la pantalla.
* La fase en anchura se corta a los 40 minutos (ninguna llegó al límite).
* En API 22 el volcado de la pantalla se escribe en `/data/local/tmp`, se borra el campo sin combinación de teclas y, como el volcado no ve las listas desplegables, las opciones se tocan según la posición de la lista y se comprueba que el campo quede con ese valor.
* En los formularios no se toca una tarjeta que esté debajo del botón «Agregar álbum» y se usa el nombre del álbum tal como quedó guardado.
* En los formularios de D2 y D3 se concedió antes el permiso de notificaciones que pide LeakCanary.
* Droidbot solo se usó en el emulador reciente.

## 3. Versión probada y entorno

### Dispositivos y APK

| Dispositivo | Android (API) | Pantalla | Núcleos y RAM | Idioma del sistema | APK `debug` | Cómo llega al backend |
|---|---|---|---|---|---|---|
| D1: HUAWEI JLN-LX3, celular físico, EMUI | 12 (31) | 1080×2388 (480 dpi) | 8 y 5.5 GB | Inglés (`en-CO`) | D1 | Wifi, misma red del PC (`http://<IP del PC>:3000/`) |
| D2: AVD `Pixel_8_D2`, Google APIs, x86_64 | 17 (37) | 1080×2400 (420 dpi) | 4 y 4 GB | Inglés | Emuladores | `10.0.2.2:3000` |
| D3: AVD `Small_Phone_LowEnd_API_37` (perfil `small_phone`), Google APIs, x86_64, GPU activada | 17 (37) | 720×1280 (320 dpi) | 2 y 4 GB | Inglés | Emuladores | `10.0.2.2:3000` |
| API 22: AVD `Lollipop-22` (perfil Pixel 2), Google APIs, x86 | 5.1.1 (22) | 1080×1920 (420 dpi) | 4 y 2 GB | Inglés | Emuladores | `10.0.2.2:3000` |
| Emulador reciente `Reciente-GPS` (detalle abajo) | 17 (37) | 1080×2424 | 3 GB | Español | 2.1.0 | `10.0.2.2:3000` |

| APK | Rama y commit | SHA-256 |
|---|---|---|
| D1 | `develop` `e9d98d2` | `4071bff3e295fb84dcbca194216033d36964a3134a5968a0b80b70684d5ae8c0` |
| Emuladores (D2, D3 y API 22) | `develop` `e9d98d2` | `5e8f41db09a883018c63fde2eb1bb76705ef29926d24ec14f0bbe12d49b3e388` |

Los dos APK marcan la versión 3.0.0 y traen LeakCanary. El código de la app es el de `d0a9436`; entre ese commit y `e9d98d2` solo cambian la versión, el README y el APK publicado. El backend fue una copia limpia de BackVynils `7178f83` con PostgreSQL 16 y secuencias en 1000. En todos, las animaciones estuvieron desactivadas y en API 37 se concedió el permiso de red local.

### Emulador reciente

| Dato | Valor |
|---|---|
| APK | `debug` 2.1.0 compilado de `develop`, con LeakCanary (SHA-256 `92098abc…f86760`) |
| Rama / commit | `develop` · `d0a9436` |
| Dispositivo | Emulador `Reciente-GPS`: perfil Pixel 10, Android 17 (API 37), x86_64, 1080×2424, 3 GB de RAM, imagen con Google Play |
| Backend | BackVynils `7178f83`, copia limpia, en Docker con PostgreSQL 16 y secuencias en 1000 (`setval`) |
| Datos | Por defecto: álbumes 100 a 103, artistas 100 y 101, coleccionistas 100 y 101 |
| Roles | Visitante y Coleccionista |
| Estado del emulador | Animaciones del sistema desactivadas y permiso de red local concedido |

**Limitación.** El APK `debug` trae el ícono de LeakCanary (`LeakLauncherActivity`) en el mismo paquete y Monkey también lo abre. No se pudo desactivar desde `adb` en ningún dispositivo: en API 31 y 37 responde `SecurityException`, y en API 22 el comando no cambia el estado del componente.

## 4. Pruebas aleatorias (Monkey)

### 4.1 Corridas

| ID | Responsable | Dispositivo | Android (API) | Semilla | Eventos | *Throttle* (ms) | Duración | Crash | ANR | Resultado | Log |
|---|---|---|---|---|---|---|---|---|---|---|---|
| REC-01, corrida 1 | Eduard Alonso Villamil | D1 HUAWEI JLN-LX3 (físico) | 12 (31) | 42 | 5000 de 5000 | 200 | 4 min 6 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D1-42.txt) · [logcat](evidencias/reconocimiento/logcat-D1-42.txt) |
| REC-01, corrida 2 | Eduard Alonso Villamil | D1 HUAWEI JLN-LX3 (físico) | 12 (31) | 43 | 5000 de 5000 | 200 | 4 min 33 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D1-43.txt) · [logcat](evidencias/reconocimiento/logcat-D1-43.txt) |
| REC-01, corrida 3 | Eduard Alonso Villamil | D1 HUAWEI JLN-LX3 (físico) | 12 (31) | 44 | 5000 de 5000 | 200 | 4 min 11 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D1-44.txt) · [logcat](evidencias/reconocimiento/logcat-D1-44.txt) |
| REC-02 · D2, corrida 1 | Eduard Alonso Villamil | D2 Pixel 8 (emulador) | 17 (37) | 42 | 5000 de 5000 | 200 | 4 min 58 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D2-42.txt) · [logcat](evidencias/reconocimiento/logcat-D2-42.txt) |
| REC-02 · D2, corrida 2 | Eduard Alonso Villamil | D2 Pixel 8 (emulador) | 17 (37) | 43 | 5000 de 5000 | 200 | 4 min 54 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D2-43.txt) · [logcat](evidencias/reconocimiento/logcat-D2-43.txt) |
| REC-02 · D2, corrida 3 | Eduard Alonso Villamil | D2 Pixel 8 (emulador) | 17 (37) | 44 | 5000 de 5000 | 200 | 4 min 37 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D2-44.txt) · [logcat](evidencias/reconocimiento/logcat-D2-44.txt) |
| REC-02, corrida 1 | Eduard Alonso Villamil | Emulador reciente (Pixel 10) | 17 (37) | 42 | 4183 de 5000 | 200 | 4 min 33 s | 0 | 1 | Se detuvo por un ANR en la actividad de LeakCanary | [Monkey](evidencias/reconocimiento/monkey-REC-02-1.txt) · [logcat](evidencias/reconocimiento/logcat-REC-02-1.txt) |
| REC-02, corrida 2 | Eduard Alonso Villamil | Emulador reciente (Pixel 10) | 17 (37) | 43 | 5000 | 200 | 5 min 19 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-REC-02-2.txt) · [logcat](evidencias/reconocimiento/logcat-REC-02-2.txt) |
| REC-02, corrida 3 | Eduard Alonso Villamil | Emulador reciente (Pixel 10) | 17 (37) | 44 | 5000 | 200 | 5 min 3 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-REC-02-3.txt) · [logcat](evidencias/reconocimiento/logcat-REC-02-3.txt) |
| REC-02, repetición de la 1 | Eduard Alonso Villamil | Emulador reciente (Pixel 10) | 17 (37) | 42 | 2962 de 5000 | 200 | 2 min 55 s | 0 en la app | 0 | No reprodujo el ANR: se detuvo por un cierre del launcher del sistema | [Monkey](evidencias/reconocimiento/monkey-REC-02-1-repro.txt) · [logcat](evidencias/reconocimiento/logcat-REC-02-1-repro.txt) |
| REC-03, corrida 1 | Eduard Alonso Villamil | D3 Small Phone Low-End (emulador) | 17 (37) | 42 | 5000 de 5000 | 200 | 4 min 29 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D3-42.txt) · [logcat](evidencias/reconocimiento/logcat-D3-42.txt) |
| REC-03, corrida 2 | Eduard Alonso Villamil | D3 Small Phone Low-End (emulador) | 17 (37) | 43 | 5000 de 5000 | 200 | 4 min 34 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D3-43.txt) · [logcat](evidencias/reconocimiento/logcat-D3-43.txt) |
| REC-03, corrida 3 | Eduard Alonso Villamil | D3 Small Phone Low-End (emulador) | 17 (37) | 44 | 5000 de 5000 | 200 | 4 min 15 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-D3-44.txt) · [logcat](evidencias/reconocimiento/logcat-D3-44.txt) |
| REC-07, corrida 1 | Eduard Alonso Villamil | Lollipop-22 (emulador) | 5.1.1 (22) | 42 | 5000 de 5000 | 200 | 4 min 10 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-API22-42.txt) · [logcat](evidencias/reconocimiento/logcat-API22-42.txt) |
| REC-07, corrida 2 | Eduard Alonso Villamil | Lollipop-22 (emulador) | 5.1.1 (22) | 43 | 5000 de 5000 | 200 | 4 min 28 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-API22-43.txt) · [logcat](evidencias/reconocimiento/logcat-API22-43.txt) |
| REC-07, corrida 3 | Eduard Alonso Villamil | Lollipop-22 (emulador) | 5.1.1 (22) | 44 | 5000 de 5000 | 200 | 4 min 16 s | 0 | 0 | Terminó (`Monkey finished`) | [Monkey](evidencias/reconocimiento/monkey-API22-44.txt) · [logcat](evidencias/reconocimiento/logcat-API22-44.txt) |

Las filas «REC-02, corrida» y la repetición son del emulador reciente; «REC-02 · D2» es el Pixel 8. En D2, D3 y API 22 los emuladores corrieron de a uno; D1 corrió a la par.

La repetición partió con los datos de la app borrados (`pm clear`) para volver LeakCanary a su configuración inicial. Con la misma semilla los eventos son los mismos, pero el estado de la app no era idéntico al de la corrida 1.

### 4.2 Distribución de eventos

Porcentajes que imprime Monkey. Son iguales en todas las corridas de los cinco dispositivos; en API 22 Monkey no tiene la categoría de permisos.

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

**D1, D2, D3 y API 22.** Las 12 corridas terminaron con 5000 eventos, sin cierres (`FATAL EXCEPTION`) ni ANR de la app ni del sistema. No se abrió ningún issue ni hubo que repetir una semilla por fallas.

| Corrida | Qué pasó | Issue | Severidad |
|---|---|---|---|
| REC-02 · D2, semilla 42 | El emulador quedó en modo avión 16 s antes de terminar. La corrida de la semilla 43 que arrancó así se detuvo y se descartó; se repitió con la red normal | Ninguno | No aplica |
| REC-01 | Al terminar, el celular quedó con la rotación automática activada; se devolvió a como estaba | Ninguno | No aplica |
| REC-07 | El emulador arrancó con el wifi apagado; se encendió antes de la semilla 42 | Ninguno | No aplica |
| REC-01, 02 · D2, 03 y 07 | Monkey pidió 8 volcados de memoria desde la pantalla de LeakCanary. Los 6 análisis que terminaron dieron 0 fugas de la aplicación y 0 de librería; 2 no alcanzaron a terminar | Ninguno | No aplica |
| REC-01 | StrictMode registró entre 245 y 355 avisos por corrida, casi todos lecturas de disco (`DiskReadViolation`). En D2 y D3 fueron de 7 a 18, solo de sockets sin etiqueta. No hubo cierres | Ninguno | No aplica |

**Cambios de actividad que abrieron LeakCanary** (de todos los cambios de actividad de la corrida):

| Dispositivo | Semilla 42 | Semilla 43 | Semilla 44 |
|---|---|---|---|
| D1 | 16 de 31 | 17 de 30 | 12 de 26 |
| D2 | 16 de 32 | 12 de 30 | 13 de 25 |
| D3 | 16 de 32 | 12 de 30 | 13 de 25 |
| API 22 | 15 de 30 | 18 de 29 | 12 de 24 |

## 5. Exploración sistemática

### 5.1 Corridas

| ID | Responsable | Herramienta | Dispositivo | Android (API) | Tiempo de exploración | Estados descubiertos | Transiciones | Fallas | Resultado |
|---|---|---|---|---|---|---|---|---|---|
| REC-04, Droidbot | Eduard Alonso Villamil | Droidbot 1.0.2b4 (`bfs_greedy`) | Emulador reciente (Pixel 10) | 17 (37) | 8 min | 11 estados (5 pantallas) | 21 | 0 | Sin cierres ni ANR; cobertura parcial |
| REC-04, recorrido | Eduard Alonso Villamil | Recorrido propio, 94 acciones | Emulador reciente (Pixel 10) | 17 (37) | 31 min 55 s | 20 estados (rol, pantalla): 12 pantallas y el selector de fecha | 40 distintas (2 de ellas, salidas de la app) | 0 | Sin cierres ni ANR |
| REC-04, formularios | Eduard Alonso Villamil | Recorrido propio, 15 casos de HU07 a HU11 | Emulador reciente (Pixel 10) | 17 (37) | 13 min 58 s | – | – | 0 | 15 casos con la respuesta esperada |
| REC-04 · D2 | Eduard Alonso Villamil | Recorrido propio, 94 acciones | D2 Pixel 8 (emulador) | 17 (37) | 27 min 16 s | 20 estados (rol, pantalla): 12 pantallas y el selector de fecha | 40 distintas (2 de ellas, salidas de la app) | 0 | Sin cierres ni ANR |
| REC-04 · D2, formularios | Eduard Alonso Villamil | Recorrido propio, 15 casos de HU07 a HU11 | D2 Pixel 8 (emulador) | 17 (37) | 11 min 58 s | – | – | 0 | 15 casos con la respuesta esperada y datos confirmados en el backend |
| REC-04 · D3 | Eduard Alonso Villamil | Recorrido propio, 88 acciones | D3 Small Phone Low-End (emulador) | 17 (37) | 31 min 41 s | 19 estados (rol, pantalla): 11 pantallas y el selector de fecha | 37 distintas (2 de ellas, salidas de la app) | 0 | Sin cierres ni ANR; no llegó a «Agregar track» (ver 5.4) |
| REC-04 · D3, formularios | Eduard Alonso Villamil | Recorrido propio, 15 casos de HU07 a HU11 | D3 Small Phone Low-End (emulador) | 17 (37) | 14 min 33 s | – | – | 0 | 15 casos con la respuesta esperada y datos confirmados en el backend |
| REC-05 | Eduard Alonso Villamil | Recorrido propio, 95 acciones | Lollipop-22 (emulador) | 5.1.1 (22) | 25 min 15 s | 20 estados (rol, pantalla): 12 pantallas y el selector de fecha | 40 distintas (2 de ellas, salidas de la app) | 0 | Sin cierres ni ANR |
| REC-05, formularios | Eduard Alonso Villamil | Recorrido propio, 15 casos de HU07 a HU11 | Lollipop-22 (emulador) | 5.1.1 (22) | 12 min 32 s | – | – | 0 | 15 casos con la respuesta esperada y datos confirmados en el backend |
| REC-08 | Eduard Alonso Villamil | Recorrido propio, 94 acciones | D1 HUAWEI JLN-LX3 (físico) | 12 (31) | 34 min 9 s | 20 estados (rol, pantalla): 12 pantallas y el selector de fecha | 40 distintas (2 de ellas, salidas de la app) | 0 | Sin cierres ni ANR |
| REC-08, formularios | Eduard Alonso Villamil | Recorrido propio, 15 casos de HU07 a HU11 | D1 HUAWEI JLN-LX3 (físico) | 12 (31) | 18 min 18 s | – | – | 0 | 15 casos con la respuesta esperada y datos confirmados en el backend |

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

**D1, D2, D3 y API 22** (recorrido propio). En las pantallas de consulta, ✅ significa que se alcanzó con los dos roles; las de HU07 a HU11 solo existen para el Coleccionista.

| Pantalla | Historia | D1 | D2 | D3 | API 22 |
|---|---|:---:|:---:|:---:|:---:|
| Selección de rol | – | ✅ | ✅ | ✅ | ✅ |
| Catálogo de álbumes | HU01 | ✅ | ✅ | ✅ | ✅ |
| Detalle de álbum | HU02 | ✅ | ✅ | ✅ | ✅ |
| Listado de artistas | HU03 | ✅ | ✅ | ✅ | ✅ |
| Detalle de artista | HU04 | ✅ | ✅ | ✅ | ✅ |
| Listado de coleccionistas | HU05 | ✅ | ✅ | ✅ | ✅ |
| Detalle de coleccionista | HU06 | ✅ | ✅ | ✅ | ✅ |
| Crear álbum | HU07 | ✅ | ✅ | ✅ | ✅ |
| Agregar track | HU08 | ✅ | ✅ | No | ✅ |
| Comentar álbum | HU09 | ✅ | ✅ | ✅ | ✅ |
| Agregar a favoritos | HU10 | ✅ | ✅ | ✅ | ✅ |
| Agregar a colección | HU11 | ✅ | ✅ | ✅ | ✅ |

### 5.3 Grafo de estados

Transiciones que registró el recorrido. D1, D2 y API 22 registraron la misma cantidad de transiciones distintas (40) que el emulador reciente. Las líneas punteadas solo existen con el rol Coleccionista.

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

**Emulador reciente (REC-04).** Datos propios de la prueba: un álbum creado por HU07 y un coleccionista y un músico creados por la API. Al final se comprobó en el backend que quedaron el track, el comentario, el álbum en la colección y el artista favorito.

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

**Formularios en D1, D2, D3 y API 22.** Los mismos 15 casos, cada dispositivo con su propio álbum, coleccionista y artista. ✅ significa que terminó en la pantalla esperada y, en los casos inválidos, con su mensaje.

| Caso | D1 | D2 | D3 | API 22 |
|---|:---:|:---:|:---:|:---:|
| HU07 inválido: guardar vacío | ✅ | ✅ | ✅ | ✅ |
| HU07 inválido: URL sin formato | ✅ | ✅ | ✅ | ✅ |
| HU07 válido | ✅ | ✅ | ✅ | ✅ |
| HU08 inválido: guardar vacío | ✅ | ✅ | ✅ | ✅ |
| HU08 inválido: duración 3:75 | ✅ | ✅ | ✅ | ✅ |
| HU08 válido | ✅ | ✅ | ✅ | ✅ |
| HU09 inválido: guardar vacío | ✅ | ✅ | ✅ | ✅ |
| HU09 válido | ✅ | ✅ | ✅ | ✅ |
| HU11 inválido: guardar vacío | ✅ | ✅ | ✅ | ✅ |
| HU11 inválido: precio 0 | ✅ | ✅ | ✅ | ✅ |
| HU11 válido | ✅ | ✅ | ✅ | ✅ |
| HU11 inválido: álbum repetido | ✅ | ✅ | ✅ | ✅ |
| HU10 inválido: sin coleccionista | ✅ | ✅ | ✅ | ✅ |
| HU10 válido | ✅ | ✅ | ✅ | ✅ |
| HU10 inválido: artista repetido | ✅ | ✅ | ✅ | ✅ |

En los casos válidos, el aviso de éxito dura poco y no siempre alcanzó a leerse: en D1, el de HU07, HU08, HU09, HU11, HU10; en D3, el de HU08, HU11; en API 22, el de HU07, HU08, HU09, HU11, HU10. En esos casos se comprobó la pantalla final y que los datos quedaran guardados en el backend.

### 5.4 Hallazgos

| Corrida | Qué pasó | Issue | Severidad |
|---|---|---|---|
| REC-04 | Sin cierres ni ANR en Droidbot, el recorrido y los formularios | Ninguno | No aplica |
| REC-04 | «Atrás» desde el catálogo, o desde la selección de rol, sale de la app. Es lo que define el grafo de navegación | Ninguno | No aplica |

**Diferencias entre dispositivos.**

| Corrida | Qué se vio | Issue | Severidad |
|---|---|---|---|
| REC-04 · D2 y D3, REC-05 y REC-08 | El selector de fecha de HU07 sale en inglés (`November 2026`, `Cancel`, `OK`) cuando el sistema está en inglés, mientras el resto de la app está en español. En el emulador reciente, con el sistema en español, sale en español | [#190](https://github.com/MISO-Proyectos/MISW4203_202615/issues/190) | Baja |
| REC-04 · D3 | En 720×1280 las vistas necesitan más desplazamiento y un nombre largo se corta con puntos suspensivos en el listado de artistas. El botón «Agregar álbum» queda sobre la última tarjeta visible hasta que se baja al final de la lista, donde queda libre ([capturas](evidencias/reconocimiento/pantallas-D3.png)) | Ninguno | No aplica |
| REC-05 | En Android 5.1 las pantallas se ven y se navegan igual ([capturas](evidencias/reconocimiento/pantallas-API22.png)) | Ninguno | No aplica |
| REC-08, formularios | El teclado del celular autocorrigió «Reco» a «Record» en el nombre del álbum y del track. Es del teclado | Ninguno | No aplica |
| REC-04 · D2 y D3, REC-05 | Varias portadas no cargaron por la red del emulador y la app mostró la imagen de reemplazo | Ninguno | No aplica |
| REC-04 · D3 | LeakCanary pidió el permiso de notificaciones y su diálogo tapó la app varias veces; por eso el recorrido no llegó a «Agregar track» (sí en los formularios) | Ninguno | No aplica |
| REC-04 · D2 | En el primer intento, recién arrancado el emulador, *System UI* dejó de responder (aviso del sistema, no de la app). Se repitió | Ninguno | No aplica |

En D1, D2, D3 y API 22 no hubo cierres ni ANR de la app, y «atrás» desde el catálogo o desde la selección de rol sale de la app, como en el emulador reciente.

**Límites del recorrido.** No elige opciones de las listas desplegables durante el recorrido en anchura (sí en los formularios) y en el selector de fecha no pudo volver a tocar el encabezado del mes. LeakCanary no hizo volcados ni avisó objetos retenidos, pero el recorrido reinicia la app muy seguido, así que esto no cuenta como prueba de fugas.

## 6. Defectos reportados

| Issue | Historia | Origen (REC-xx) | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|---|
| [#190](https://github.com/MISO-Proyectos/MISW4203_202615/issues/190) | HU07 | REC-04 · D2 y D3, REC-05 y REC-08 | Baja | Abierto (limitación conocida) | – |

## 7. Análisis

| Dispositivo | Eventos de Monkey (3 semillas) | Cierres de la app | ANR | Estados del recorrido | Transiciones distintas | Duración del recorrido |
|---|---|---|---|---|---|---|
| D1 | 15.000 | 0 | 0 | 20 | 40 | 34 min 9 s |
| D2 | 15.000 | 0 | 0 | 20 | 40 | 27 min 16 s |
| D3 | 15.000 | 0 | 0 | 19 | 37 | 31 min 41 s |
| API 22 | 15.000 | 0 | 0 | 20 | 40 | 25 min 15 s |
| Emulador reciente | 14.183 | 0 | 1 (LeakCanary) | 20 | 40 | 31 min 55 s |

1. **Monkey.** En los cinco dispositivos se inyectaron 74.183 eventos en las corridas principales, sin cierres de la app. En D1, D2, D3 y API 22 las 12 corridas terminaron completas.
2. **ANR.** El único ANR fue en el emulador reciente, en la pantalla de LeakCanary, por un volcado de memoria pedido desde allí; no es una falla de la app, no se encontraron fugas en los volcados y no se reprodujo.
3. **LeakCanary resta eventos.** En cada corrida entre 40 y 62 % de los cambios de actividad abrieron LeakCanary, así que parte de los eventos no probó la app.
4. **Cobertura.** El recorrido propio llegó a las 12 pantallas en D1, D2, API 22 y el emulador reciente, y a 11 en D3 (la duodécima, «Agregar track», se probó en los formularios). Droidbot llegó a 5 en 8 minutos.
5. **Formularios.** En D1, D2, D3 y API 22 se obtuvo la respuesta esperada en 60 de 60 casos ejecutados; en el emulador reciente, en 15 de 15.
6. **Diferencias entre dispositivos.** El comportamiento fue el mismo. Cambian el idioma del selector de fecha (sigue el del sistema) (registrado como [#190](https://github.com/MISO-Proyectos/MISW4203_202615/issues/190), severidad Baja), el desplazamiento necesario en la pantalla de 720×1280 y la cantidad de avisos de StrictMode en D1.
7. **Lo que no se probó.** Rotación (Monkey le dio 0 %), red caída o lenta, Droidbot fuera del emulador reciente y un celular físico distinto de D1.

## 8. Evidencias

Todas están en la carpeta `evidencias/reconocimiento/` de la wiki. Las horas del logcat de los emuladores están en UTC (cinco horas más que la hora local); las de D1, en hora local. Del logcat de D1, un celular personal, solo se guardan las líneas de Vinilos sobre la prueba, y de sus logs de Monkey y del recorrido se quitaron las líneas con nombres de otras apps. En `tiempos.txt`, el arranque de Droidbot de las 00:37 es el que se descartó.

**Emulador reciente**

| Qué | Archivos |
|---|---|
| Horas y duración de las corridas | [tiempos.txt](evidencias/reconocimiento/tiempos.txt) |
| Monkey | [corrida 1](evidencias/reconocimiento/monkey-REC-02-1.txt), [corrida 2](evidencias/reconocimiento/monkey-REC-02-2.txt), [corrida 3](evidencias/reconocimiento/monkey-REC-02-3.txt), [repetición](evidencias/reconocimiento/monkey-REC-02-1-repro.txt) |
| Logcat de Monkey | [corrida 1](evidencias/reconocimiento/logcat-REC-02-1.txt), [corrida 2](evidencias/reconocimiento/logcat-REC-02-2.txt), [corrida 3](evidencias/reconocimiento/logcat-REC-02-3.txt), [repetición](evidencias/reconocimiento/logcat-REC-02-1-repro.txt) |
| ANR y LeakCanary | [trazo del ANR](evidencias/reconocimiento/anr-REC-02-1.txt), [análisis 1](evidencias/reconocimiento/leakcanary-analisis-corrida1-volcado1.txt), [análisis 2](evidencias/reconocimiento/leakcanary-analisis-corrida1-volcado2.txt), [análisis 3](evidencias/reconocimiento/leakcanary-analisis-corrida2.txt) |
| Droidbot | [log](evidencias/reconocimiento/droidbot-REC-04.log) (sin las líneas de depuración del análisis del APK), [resumen de estados](evidencias/reconocimiento/droidbot-REC-04-resumen.txt), [logcat, resumen](evidencias/reconocimiento/logcat-REC-04-droidbot.txt) y [completo (.gz)](evidencias/reconocimiento/logcat-REC-04-droidbot.txt.gz) |
| Recorrido propio | [script](evidencias/reconocimiento/recorrido.py), [log](evidencias/reconocimiento/recorrido-bfs.log), [estados y transiciones](evidencias/reconocimiento/recorrido-bfs.json), [logcat, resumen](evidencias/reconocimiento/logcat-REC-04-recorrido.txt) y [completo (.gz)](evidencias/reconocimiento/logcat-REC-04-recorrido.txt.gz) |
| Formularios | [log](evidencias/reconocimiento/recorrido-formularios.log), [resultados](evidencias/reconocimiento/recorrido-formularios.json), [logcat, resumen](evidencias/reconocimiento/logcat-REC-04-formularios.txt) y [completo (.gz)](evidencias/reconocimiento/logcat-REC-04-formularios.txt.gz) |

**D1, D2, D3 y API 22**

| Dispositivo | Monkey | Logcat de Monkey | Recorrido y formularios | Preparación |
|---|---|---|---|---|
| D1 | [42](evidencias/reconocimiento/monkey-D1-42.txt), [43](evidencias/reconocimiento/monkey-D1-43.txt), [44](evidencias/reconocimiento/monkey-D1-44.txt) | [42](evidencias/reconocimiento/logcat-D1-42.txt), [43](evidencias/reconocimiento/logcat-D1-43.txt), [44](evidencias/reconocimiento/logcat-D1-44.txt) | recorrido: [log](evidencias/reconocimiento/recorrido-bfs-D1.log), [datos](evidencias/reconocimiento/recorrido-bfs-D1.json), [logcat](evidencias/reconocimiento/logcat-recorrido-bfs-D1.txt); formularios: [log](evidencias/reconocimiento/recorrido-formularios-D1.log), [datos](evidencias/reconocimiento/recorrido-formularios-D1.json), [logcat](evidencias/reconocimiento/logcat-recorrido-formularios-D1.txt) | [preparación](evidencias/reconocimiento/preparacion-D1.txt) |
| D2 | [42](evidencias/reconocimiento/monkey-D2-42.txt), [43](evidencias/reconocimiento/monkey-D2-43.txt), [44](evidencias/reconocimiento/monkey-D2-44.txt) | [42](evidencias/reconocimiento/logcat-D2-42.txt) ([.gz](evidencias/reconocimiento/logcat-D2-42.txt.gz)), [43](evidencias/reconocimiento/logcat-D2-43.txt), [44](evidencias/reconocimiento/logcat-D2-44.txt) | recorrido: [log](evidencias/reconocimiento/recorrido-bfs-D2.log), [datos](evidencias/reconocimiento/recorrido-bfs-D2.json), [logcat](evidencias/reconocimiento/logcat-recorrido-bfs-D2.txt) ([.gz](evidencias/reconocimiento/logcat-recorrido-bfs-D2.txt.gz)); formularios: [log](evidencias/reconocimiento/recorrido-formularios-D2.log), [datos](evidencias/reconocimiento/recorrido-formularios-D2.json), [logcat](evidencias/reconocimiento/logcat-recorrido-formularios-D2.txt) ([.gz](evidencias/reconocimiento/logcat-recorrido-formularios-D2.txt.gz)) | [preparación](evidencias/reconocimiento/preparacion-D2.txt) |
| D3 | [42](evidencias/reconocimiento/monkey-D3-42.txt), [43](evidencias/reconocimiento/monkey-D3-43.txt), [44](evidencias/reconocimiento/monkey-D3-44.txt) | [42](evidencias/reconocimiento/logcat-D3-42.txt) ([.gz](evidencias/reconocimiento/logcat-D3-42.txt.gz)), [43](evidencias/reconocimiento/logcat-D3-43.txt), [44](evidencias/reconocimiento/logcat-D3-44.txt) | recorrido: [log](evidencias/reconocimiento/recorrido-bfs-D3.log), [datos](evidencias/reconocimiento/recorrido-bfs-D3.json), [logcat](evidencias/reconocimiento/logcat-recorrido-bfs-D3.txt) ([.gz](evidencias/reconocimiento/logcat-recorrido-bfs-D3.txt.gz)); formularios: [log](evidencias/reconocimiento/recorrido-formularios-D3.log), [datos](evidencias/reconocimiento/recorrido-formularios-D3.json), [logcat](evidencias/reconocimiento/logcat-recorrido-formularios-D3.txt) ([.gz](evidencias/reconocimiento/logcat-recorrido-formularios-D3.txt.gz)) | [preparación](evidencias/reconocimiento/preparacion-D3.txt) |
| API 22 | [42](evidencias/reconocimiento/monkey-API22-42.txt), [43](evidencias/reconocimiento/monkey-API22-43.txt), [44](evidencias/reconocimiento/monkey-API22-44.txt) | [42](evidencias/reconocimiento/logcat-API22-42.txt), [43](evidencias/reconocimiento/logcat-API22-43.txt), [44](evidencias/reconocimiento/logcat-API22-44.txt) | recorrido: [log](evidencias/reconocimiento/recorrido-bfs-API22.log), [datos](evidencias/reconocimiento/recorrido-bfs-API22.json), [logcat](evidencias/reconocimiento/logcat-recorrido-bfs-API22.txt); formularios: [log](evidencias/reconocimiento/recorrido-formularios-API22.log), [datos](evidencias/reconocimiento/recorrido-formularios-API22.json), [logcat](evidencias/reconocimiento/logcat-recorrido-formularios-API22.txt) | [preparación](evidencias/reconocimiento/preparacion-API22.txt) |

Scripts: [Monkey](evidencias/reconocimiento/monkey-dispositivos.py) y [recorrido](evidencias/reconocimiento/recorrido-dispositivos.py). Capturas por pantalla: [D3](evidencias/reconocimiento/pantallas-D3.png) y [API 22](evidencias/reconocimiento/pantallas-API22.png). Las horas de todas las corridas están en [tiempos.txt](evidencias/reconocimiento/tiempos.txt).
