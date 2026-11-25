# Perfilamiento de la app · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 24 de noviembre de 2026

Reporte del perfilamiento de las once historias (HU01 a HU11) en tres dispositivos diferentes. Continúa el [perfilamiento del Sprint 2](Perfilamiento), que se usa como línea base de HU01 a HU06. Issues de la actividad: [#158](https://github.com/MISO-Proyectos/MISW4203_202615/issues/158) (manejo de recursos del Sprint 3) y, por dispositivo, [#160](https://github.com/MISO-Proyectos/MISW4203_202615/issues/160) (D1), [#161](https://github.com/MISO-Proyectos/MISW4203_202615/issues/161) (D2) y [#162](https://github.com/MISO-Proyectos/MISW4203_202615/issues/162) (D3)

## 1. Dispositivos

Son los mismos tres dispositivos del [perfilamiento del Sprint 2](Perfilamiento#2-dispositivos), para que las cifras de HU01 a HU06 se puedan comparar.

| ID | Dueño | Marca y modelo | Android (API) | Capa del fabricante | CPU | RAM | Resolución / densidad | Gama |
|---|---|---|---|---|---|---|---|---|
| D1 | Eduard | HUAWEI JLN-LX3 | Android 12 (API 31) | EMUI 13 | arm64-v8a, 8 núcleos (Qualcomm, plataforma `bengal`, probablemente Snapdragon 680) | 5.5 GB | 1080x2388 (480 dpi) | Gama media-baja (es una estimación por el procesador) |
| D2 | Fredy | Pixel 8 (emulador) | Android 17 (API 37) | Android puro | ARM64 | 4 GB | 1080x2400 (420 dpi) | Gama alta |
| D3 | Sebastián | Small Phone Low-End (emulador, `sdk_gphone64_x86_64`) | Android 17 (API 37) | Android puro | x86_64, 2 núcleos | 4 GB (3.8 GB visibles) | 720x1280 (320 dpi) | Gama baja (perfil emulado) |

Los datos salen de **Ajustes → Acerca del teléfono** o de `adb shell getprop ro.product.model`, `ro.build.version.release`, `ro.build.version.sdk` y `adb shell cat /proc/meminfo`.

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
| Compilación | La misma en los tres dispositivos: la variante *debug* de `develop`, ejecutada desde Android Studio con **Profile 'app' with complete data** (modo *debuggable*). No se usa el modo de bajo impacto (*profileable*): la variante *debug* trae LeakCanary y con *profileable* la app se cierra al abrir con el error «LeakCanary in non-debuggable build». Por eso CPU y memoria salen algo más altas que en un uso normal; como los tres dispositivos usan la misma compilación, las cifras se pueden comparar entre sí |
| Versiones medidas | `v2.0.0` (línea base del Sprint 2, solo HU01 a HU06 y el arranque) y `v3.0.0` (versión final, HU01 a HU11). HU07 a HU11 no existen en `v2.0.0`, así que solo se miden en `v3.0.0` |
| Backend | BackVynils recién levantado con los datos por defecto (PostgreSQL 16 y `setval` a 1000, según el [README](https://github.com/MISO-Proyectos/MISW4203_202615#preparar-el-backend-para-correr-todas-las-pruebas)). La URL se configura con `vinilos.baseUrl` en `local.properties`, o es `http://10.0.2.2:3000/` en emulador |
| Estado del dispositivo | Batería sobre 50 %, sin ahorro de energía, otras apps cerradas |
| Repeticiones | 3 por escenario; se reporta el promedio |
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
| D1 | | | |
| D2 | | | |
| D3 | | | |

### 5.2 Resultados por historia y dispositivo (versión final `v3.0.0`)

| Historia | Escenario | Dispositivo | CPU promedio (%) | CPU pico (%) | Memoria total (MB) | Java (MB) | Graphics / Native (MB) | Llamadas de red | Datos recibidos (KB) | Tiempo de respuesta (ms) | Cuadros lentos (%) | ANR | Fugas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HU01 | PERF-01 | D1 | | | | | | | | | | | |
| HU01 | PERF-01 | D2 | | | | | | | | | | | |
| HU01 | PERF-01 | D3 | | | | | | | | | | | |
| HU02 | PERF-02 | D1 | | | | | | | | | | | |
| HU02 | PERF-02 | D2 | | | | | | | | | | | |
| HU02 | PERF-02 | D3 | | | | | | | | | | | |
| HU03 | PERF-03 | D1 | | | | | | | | | | | |
| HU03 | PERF-03 | D2 | | | | | | | | | | | |
| HU03 | PERF-03 | D3 | | | | | | | | | | | |
| HU04 | PERF-04 | D1 | | | | | | | | | | | |
| HU04 | PERF-04 | D2 | | | | | | | | | | | |
| HU04 | PERF-04 | D3 | | | | | | | | | | | |
| HU05 | PERF-05 | D1 | | | | | | | | | | | |
| HU05 | PERF-05 | D2 | | | | | | | | | | | |
| HU05 | PERF-05 | D3 | | | | | | | | | | | |
| HU06 | PERF-06 | D1 | | | | | | | | | | | |
| HU06 | PERF-06 | D2 | | | | | | | | | | | |
| HU06 | PERF-06 | D3 | | | | | | | | | | | |
| HU07 | PERF-07 | D1 | | | | | | | | | | | |
| HU07 | PERF-07 | D2 | | | | | | | | | | | |
| HU07 | PERF-07 | D3 | | | | | | | | | | | |
| HU08 | PERF-08 | D1 | | | | | | | | | | | |
| HU08 | PERF-08 | D2 | | | | | | | | | | | |
| HU08 | PERF-08 | D3 | | | | | | | | | | | |
| HU09 | PERF-09 | D1 | | | | | | | | | | | |
| HU09 | PERF-09 | D2 | | | | | | | | | | | |
| HU09 | PERF-09 | D3 | | | | | | | | | | | |
| HU10 | PERF-10 | D1 | | | | | | | | | | | |
| HU10 | PERF-10 | D2 | | | | | | | | | | | |
| HU10 | PERF-10 | D3 | | | | | | | | | | | |
| HU11 | PERF-11 | D1 | | | | | | | | | | | |
| HU11 | PERF-11 | D2 | | | | | | | | | | | |
| HU11 | PERF-11 | D3 | | | | | | | | | | | |

### 5.3 Comparación con el Sprint 2 (HU01 a HU06)

| Historia | Métrica | Dispositivo | `v2.0.0` | `v3.0.0` | Cambio | Explicación |
|---|---|---|---|---|---|---|
| ✏️ | | | | | | |

### 5.4 Rotación, caché y fugas (PERF-12 a PERF-14)

| Dispositivo | Memoria antes de rotar (MB) | Después de 5 rotaciones (MB) | ¿Se repitieron llamadas al rotar? | Llamadas evitadas por la caché | Memoria inicial / final del recorrido tras GC (MB) | Fugas |
|---|---|---|---|---|---|---|
| D1 | | | | | | |
| D2 | | | | | | |
| D3 | | | | | | |

### 5.5 Capturas del perfilador

✏️

## 6. Análisis

### 6.1 Resumen por historia

| Historia | D1 | D2 | D3 |
|---|---|---|---|
| HU01 | | | |
| HU02 | | | |
| HU03 | | | |
| HU04 | | | |
| HU05 | | | |
| HU06 | | | |
| HU07 | | | |
| HU08 | | | |
| HU09 | | | |
| HU10 | | | |
| HU11 | | | |

### 6.2 Conclusiones

✏️

## 7. Defectos de desempeño

| Issue | Historia | Dispositivo | Problema | Severidad | Estado |
|---|---|---|---|---|---|
| ✏️ | | | | | |
