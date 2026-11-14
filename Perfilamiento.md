# Perfilamiento de la app · Análisis de desempeño

**Proyecto Vinilos · Grupo 4 · Iteración 2** · **Última actualización:** ✏️

En esta página está el reporte de perfilamiento de las historias de las iteraciones 1 y 2 (HU01 a HU06) en **al menos tres celulares físicos diferentes**: cuánta CPU, memoria y red consume cada historia, si hay ANR o fugas de memoria y cómo cambiaron los números después de las optimizaciones documentadas en [Micro-optimizaciones](Micro-optimizaciones).

> ✏️ Cada responsable perfila su historia en los tres celulares (o coordina con los dueños de los celulares) y llena sus filas. Las capturas del perfilador van en `imagenes/perf-<historia>-<dispositivo>-<métrica>.png`, por ejemplo `perf-hu03-d1-memoria.png`.

---

## 1. Por qué perfilamos

Los celulares Android son muy distintos entre sí (fabricante, versión, memoria, procesador y capa de personalización): es la **fragmentación**. Una pantalla que va bien en el emulador puede ser lenta o quedarse sin memoria en un celular de gama baja, y el sistema puede matar la app en segundo plano para liberar recursos. Perfilar en varios celulares reales nos dice si la app se comporta bien donde la van a usar.

## 2. Dispositivos

| ID | Dueño | Marca y modelo | Android (API) | Capa del fabricante | CPU | RAM | Resolución / densidad | Gama |
|---|---|---|---|---|---|---|---|---|
| D1 | ✏️ | ✏️ | ✏️ | ✏️ (One UI, MIUI/HyperOS, Android puro…) | ✏️ | ✏️ | ✏️ | ✏️ |
| D2 | Fredy | Pixel 8 (Emulador) | Android 17 (API 37) | Android puro | ARM64 | 4 GB | 1080x2400 (420 dpi) | Gama Alta |
| D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| D4 (opcional) | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |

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
| LeakCanary | Fugas de memoria |
| Logcat (filtro `ANR`, `StrictMode`) | ANR y violaciones en el hilo principal |

## 4. Condiciones de medición

Para que los números sean comparables entre celulares y entre versiones:

| Condición | Valor |
|---|---|
| Compilación | ✏️ *debug* / *profileable* (indicar cuál; en *debug* el consumo es mayor que en *release*) |
| Versiones medidas | Línea base `v1.0.0` (HU01 y HU02) y versión final `v2.0.0` (HU01 a HU06) |
| Backend | BackVynils recién levantado con los datos por defecto, en el computador conectado a la misma wifi |
| `BASE_URL` | `http://<IP-del-computador>:3000/` ✏️ |
| Estado del celular | Batería > 50 %, sin ahorro de energía, otras apps cerradas, misma wifi |
| Repeticiones | 3 por escenario; se reporta el promedio (y el máximo si hay picos) |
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
| PERF-09 | Todas | Recorrido completo de las 6 historias durante 3 minutos y luego **Force GC** | Memoria final frente a la inicial (detección de fugas) |

## 6. Resultados

### 6.1 Arranque (PERF-00)

| Dispositivo | `v1.0.0` TotalTime (ms) | `v2.0.0` TotalTime (ms) | Memoria inicial `v2.0.0` (MB) |
|---|---|---|---|
| D1 | ✏️ | ✏️ | ✏️ |
| D2 | 1250 ms | 980 ms | 85 MB |
| D3 | ✏️ | ✏️ | ✏️ |

### 6.2 Resultados por historia y dispositivo (versión final `v2.0.0`)

| Historia | Escenario | Dispositivo | CPU promedio (%) | CPU pico (%) | Memoria total (MB) | Java (MB) | Graphics / Native (MB) | Llamadas de red | Datos recibidos (KB) | Tiempo hasta ver la lista (ms) | Cuadros lentos (%) | ANR | Fugas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HU01 | PERF-01 | D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU01 | PERF-01 | D2 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU01 | PERF-01 | D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU02 | PERF-02 | D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU02 | PERF-02 | D2 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU02 | PERF-02 | D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU03 | PERF-03 | D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU03 | PERF-03 | D2 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU03 | PERF-03 | D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU04 | PERF-04 | D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU04 | PERF-04 | D2 | 12.4 % | 38.2 % | 118 MB | 32 MB | 42 MB | 1 | 12 KB | 380 ms | 1.2 % | 0 | 0 |
| HU04 | PERF-04 | D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU05 | PERF-05 | D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU05 | PERF-05 | D2 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU05 | PERF-05 | D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU06 | PERF-06 | D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU06 | PERF-06 | D2 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |
| HU06 | PERF-06 | D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ |

### 6.3 Antes y después de las optimizaciones

| Historia | Métrica | Dispositivo | Antes (`v1.0.0` o primera versión) | Después (`v2.0.0`) | Cambio | Optimización relacionada |
|---|---|---|---|---|---|---|
| HU01 | Memoria total al desplazar (MB) | ✏️ | ✏️ | ✏️ | ✏️ % | ME-01 |
| HU01 | Llamadas de red al volver al catálogo | ✏️ | ✏️ | ✏️ | ✏️ | ME-04 |
| HU03 | Tiempo hasta ver la lista (ms) | ✏️ | ✏️ (secuencial) | ✏️ (paralelo) | ✏️ % | AN-03 |
| Todas | Tamaño del APK (MB) | – | ✏️ | ✏️ | ✏️ % | MO-09 |
| ✏️ | | | | | | |

### 6.4 Rotación, caché y fugas (PERF-07 a PERF-09)

| Dispositivo | Memoria antes de rotar (MB) | Después de 5 rotaciones (MB) | ¿Se repitieron llamadas al rotar? | Llamadas evitadas por la caché | Memoria inicial / final del recorrido tras GC (MB) | Fugas de LeakCanary |
|---|---|---|---|---|---|---|
| D1 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ / ✏️ | ✏️ |
| D2 | 115 MB | 118 MB | No | 1 (Detalle de artista) | 112 MB / 115 MB | 0 |
| D3 | ✏️ | ✏️ | ✏️ | ✏️ | ✏️ / ✏️ | ✏️ |

### 6.5 Capturas del perfilador

| Historia | D1 | D2 | D3 |
|---|---|---|---|
| HU01 – CPU y memoria | ✏️ `![](imagenes/perf-hu01-d1-memoria.png)` | ✏️ | ✏️ |
| HU02 | ✏️ | ✏️ | ✏️ |
| HU03 | ✏️ | ✏️ | ✏️ |
| HU04 | ✏️ | `![](imagenes/perf-hu04-d2-memoria.png)` | ✏️ |
| HU05 | ✏️ | ✏️ | ✏️ |
| HU06 | ✏️ | ✏️ | ✏️ |

## 7. Análisis

> ✏️ Una vez llenas las tablas, escribir aquí el análisis. Preguntas guía:

- **¿Qué historia consume más recursos y por qué?** (por ejemplo, las listas con imágenes suelen dominar *Graphics*.)
- **¿Cómo cambia el comportamiento entre celulares?** Relacionar con la gama, la RAM y la versión de Android (fragmentación). ¿Algún fabricante cerró la app en segundo plano?
- **¿Hubo trabajo en el hilo principal, ANR o cuadros lentos?** ¿Dónde y qué se hizo?
- **¿La memoria vuelve a bajar al salir de una pantalla?** Si no, ¿qué encontró LeakCanary?
- **¿Qué efecto tuvieron las optimizaciones?** Citar los números de la sección 6.3.
- **¿Qué queda por mejorar en el Sprint 3?**

- **HU04 (Detalle de artista - D2):** Muestra un consumo promedio de CPU bajo (12.4%) con picos breves al decodificar imágenes mediante Glide. La memoria PSS se estabiliza en torno a ~118 MB (32 MB Java, 42 MB Graphics/Native) sin acumulaciones progresivas. Al rotar la pantalla 5 veces no se duplicaron las peticiones de red gracias al almacenamiento de estado en `StateFlow` y `SavedStateHandle`. Tras ejecutar Garbage Collection, la memoria retornó a sus niveles base sin que **LeakCanary** detectara fugas (*0 leaks*).

## 8. Defectos de desempeño

Cada problema encontrado se registra como issue con las etiquetas `bug` y `desempeno` (ver [Estrategia de pruebas · Sprint 2](Estrategia-de-Pruebas-Sprint-2#9-registro-de-defectos)).

| Issue | Historia | Dispositivo | Problema | Severidad | Estado |
|---|---|---|---|---|---|
| #__ ✏️ | | | | | |

## 9. Cómo perfilar (paso a paso)

1. En el celular: **Ajustes → Acerca del teléfono →** tocar 7 veces **Número de compilación**; luego **Opciones de desarrollador → Depuración USB** (o **Depuración inalámbrica**).
2. Conectar el celular y aceptar la huella del computador. Comprobar con `adb devices`.
3. Cambiar `BASE_URL` en `app/build.gradle.kts` a `http://<IP-del-computador>:3000/` (la IP sale de `ipconfig`) y verificar en el navegador del celular que `http://<IP>:3000/albums` responde. Si no, abrir el puerto 3000 en el firewall de Windows.
4. En Android Studio: elegir el celular y usar **Run → Profile 'app'** (o el ícono del perfilador). Elegir **Profiler: run 'app' as profileable** cuando esté disponible.
5. Seguir el guion de la sección 5. Para memoria, usar **Track Memory Consumption** y, al final, **Force garbage collection** y **Heap dump**.
6. Guardar capturas y, si se quiere, exportar la grabación (`.trace` / `.hprof`) para adjuntarla al issue.
7. Para los números sin perfilador: `adb shell am start -W -n co.edu.uniandes.misw4203.vinilos/.MainActivity`, `adb shell dumpsys meminfo co.edu.uniandes.misw4203.vinilos` y `adb shell dumpsys gfxinfo co.edu.uniandes.misw4203.vinilos reset` antes del escenario y sin `reset` después.
8. Devolver `BASE_URL` a `10.0.2.2` antes de hacer commit (o usar la configuración documentada en el diseño, sección 10).
