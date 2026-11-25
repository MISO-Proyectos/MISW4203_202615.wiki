# Guía de perfilamiento · Sprint 3

Para quien perfile la app en su dispositivo. Es coherente con la página [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3) de la wiki (secciones 1 a 5). Todos los comandos son de PowerShell.

> **Estado de esta guía.** Se escribió sin emulador, dispositivo ni backend. Los comandos de `adb` son los del Sprint 2 y de la documentación de Android; solo se probó en el computador la parte de PowerShell que saca el número del texto y calcula el promedio. Si algún comando falla en el dispositivo, se anota en el reporte.

## 1. Antes de empezar

**Dispositivo.** Depuración USB o inalámbrica activa (`adb devices` lo muestra como `device`). Batería sobre 50 %, sin ahorro de energía, otras apps cerradas.

**Variables de la sesión** (se pegan una vez en cada terminal):

```powershell
$app = "co.edu.uniandes.misw4203.vinilos"
$disp = "D1"   # D1, D2 o D3
```

**Backend.** Recién recreado con los datos por defecto, PostgreSQL 16 y `setval` a 1000: sigue el README, sección «Preparar el backend para correr todas las pruebas». En un celular físico, `vinilos.baseUrl=http://<IP-del-computador>:3000/` en `local.properties`; en emulador sirve `http://10.0.2.2:3000/`.

**Versión.**

- `v3.0.0` (final): compilación *debug* de `develop`, desde Android Studio con **Run → Profile 'app' with complete data**. No uses *profileable*: la variante *debug* trae LeakCanary y la app se cierra con «LeakCanary in non-debuggable build».
- `v2.0.0` (línea base de HU01 a HU06 y del arranque): `adb install -r releases\vinilos-v2.0.0.apk`.

**Escenarios que escriben datos (PERF-07 a PERF-11).** Usa nombres únicos (por ejemplo `PERF-D1-r1`) y nunca los álbumes 100 a 103, los artistas 100 y 101 ni los coleccionistas 100 y 101. La app no crea coleccionistas: crea uno por repetición con la API, como hace `BackendFixtures` en las E2E (campos `name`, `telephone` y `email` únicos):

```powershell
$base = "http://localhost:3000"   # el backend, visto desde el computador
$n = Get-Random -Minimum 100000 -Maximum 999999
$body = @{ name = "PERF-$disp-r1"; telephone = "3$n"; email = "perf$n@example.com" } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri "$base/collectors" -ContentType "application/json; charset=utf-8" -Body $body
```

Cada repetición usa un coleccionista y un álbum nuevos; si repites el mismo par, la app avisa que ya existe y no guarda. **Al terminar, recrea el backend.**

## 2. Medir cada escenario

Cada medición empieza con la app cerrada. Haz el escenario del guion (sección 4 de la wiki) **3 veces** y reporta el **promedio**.

### Arranque en frío (PERF-00)

```powershell
adb shell am force-stop $app
adb shell am start -W -n "$app/.MainActivity"
```

Anota `TotalTime`. Para 3 repeticiones y el promedio:

```powershell
$tiempos = 1..3 | ForEach-Object {
  adb shell am force-stop $app
  Start-Sleep -Seconds 2
  $salida = adb shell am start -W -n "$app/.MainActivity"
  $linea = $salida | Select-String "TotalTime"
  [int]($linea.ToString().Split(":")[1].Trim())
  Start-Sleep -Seconds 3
}
$tiempos
($tiempos | Measure-Object -Average).Average
```

### Cuadros lentos (`gfxinfo`)

```powershell
adb shell dumpsys gfxinfo $app reset
# ... haz el escenario ...
adb shell dumpsys gfxinfo $app | Select-String "Total frames rendered|Janky frames"
adb shell dumpsys gfxinfo $app framestats > "framestats-HU01-$disp-r1.txt"
```

`reset` va **antes** del escenario y no se repite después. Anota «Janky frames» (el porcentaje entre paréntesis es el de la tabla). Si el escenario tiene pocos cuadros (menos de unos 150), un par de cuadros lentos mueve mucho el porcentaje: anótalo en el análisis.

### Memoria (`meminfo`)

```powershell
adb shell dumpsys meminfo $app | Select-String "TOTAL|Java Heap|Native Heap|Graphics|Activities|ViewRootImpl"
```

Anota la memoria total (PSS), Java, Graphics y Native. Sácala antes y después del escenario. Con `Activities` y `ViewRootImpl` se ve si una pantalla destruida sigue viva.

### CPU, red y fugas

- **CPU y memoria en el tiempo:** Android Studio Profiler (CPU y Memory). Con `adb`, `adb shell dumpsys cpuinfo | Select-String vinilos` da el porcentaje del periodo reciente.
- **Red:** *Network Inspector* del Profiler (número de llamadas, KB y tiempos). Alternativa: el registro de OkHttp en Logcat, `adb logcat -d -s OkHttp`, donde cada respuesta sale como `<-- 200 … N-byte body`. Solo cuenta la API, no las carátulas.
- **Fugas:** al terminar el recorrido (PERF-14), **Force GC** y luego **Capture Heap Dump** en el Profiler. En D1, `am dumpheap` y Shark. LeakCanary es solo apoyo.
- **ANR y StrictMode:** `adb logcat -d | Select-String "ANR in|StrictMode"`.

## 3. Dónde anotar y cómo promediar

Para cada historia y dispositivo, llena **una fila por repetición** en una hoja de trabajo (la que quieras, no va a la wiki) y calcula el promedio de cada columna numérica. A la wiki solo va la fila con el promedio.

| Historia | Escenario | Dispositivo | Repetición | CPU promedio (%) | CPU pico (%) | Memoria total (MB) | Java (MB) | Graphics / Native (MB) | Llamadas de red | Datos recibidos (KB) | Tiempo de respuesta (ms) | Cuadros lentos (%) | ANR | Fugas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HU01 | PERF-01 | D1 | 1 | | | | | | | | | | | |
| HU01 | PERF-01 | D1 | 2 | | | | | | | | | | | |
| HU01 | PERF-01 | D1 | 3 | | | | | | | | | | | |
| HU01 | PERF-01 | D1 | **promedio** | | | | | | | | | | | |

Promedio en PowerShell, por ejemplo con tres cifras de memoria total:

```powershell
(104.6, 105.1, 103.9 | Measure-Object -Average).Average
```

**Plantilla para pegar en la wiki** (sección 5.2 de la página; mismas columnas, una fila por historia y dispositivo):

```markdown
| Historia | Escenario | Dispositivo | CPU promedio (%) | CPU pico (%) | Memoria total (MB) | Java (MB) | Graphics / Native (MB) | Llamadas de red | Datos recibidos (KB) | Tiempo de respuesta (ms) | Cuadros lentos (%) | ANR | Fugas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HU07 | PERF-07 | D1 | | | | | | | | | | | |
```

Reglas para llenar:

- Una cifra que no se pudo medir queda como `no medido` y se explica en una nota debajo de la tabla (como en las notas de D1 y D3 del Sprint 2). No se estima.
- La CPU va como porcentaje de la capacidad total del dispositivo; si usas `top` o `/proc`, convierte o aclara la unidad en la nota.
- El arranque (PERF-00) va en la tabla 5.1; rotación, caché y recorrido (PERF-12 a PERF-14), en la 5.4.
- Las notas de cada dispositivo van debajo de la tabla 5.2, como en el [perfilamiento del Sprint 2](Perfilamiento).

## 4. Capturas del Profiler

Guarda las capturas en la carpeta `imagenes/` de la wiki, con nombres claros:

| Qué | Nombre |
|---|---|
| Memoria de una historia | `perf-hu07-d1-memoria.png` |
| CPU de una historia | `perf-hu07-d1-cpu.png` |
| Red de una historia | `perf-hu07-d1-red.png` |
| Heap dump abierto | `perf-hu01-d1-heap.png` |
| Gráfica de rotación o recorrido | `perf-d1-memoria-rotacion.png`, `perf-d1-memoria-recorrido.png` |

Formato: `perf-<historia>-<dispositivo>-<qué>.png`, todo en minúsculas y sin espacios. En la wiki se enlazan con `![](imagenes/perf-hu07-d1-memoria.png)` en la sección 5.5. Las grabaciones grandes (`.trace`, `.hprof`) no van a la wiki: se adjuntan al issue si hace falta.

## 5. Cuándo un resultado es un defecto

Es defecto lo que sale del perfilamiento sobre código ya integrado en `develop` ([estrategia, sección 9](Estrategia-de-Pruebas-Sprint-3#9-registro-de-defectos)). Se registra como issue con las etiquetas **`bug`** y **`desempeno`**, el milestone Sprint 3 y la etiqueta de la historia (`HU01` a `HU11`).

| Hallazgo | Severidad |
|---|---|
| ANR o cierre de la app | Crítica |
| Fuga de memoria confirmada (la pantalla destruida sigue en el *heap dump*) | Alta |
| Consumo de memoria o CPU, o cuadros lentos, claramente más altos que la línea base `v2.0.0` o que las demás historias | Media |

Si no está claro, se deja como observación en el análisis (sección 6 de la página) con la cifra que la respalda. Cada defecto va en la tabla de la sección 7 de la wiki, con el issue, la historia, el dispositivo y el PR que lo corrige, y el issue lleva la plantilla de la estrategia: dispositivo, versión, pasos, resultado esperado y obtenido, y la captura del Profiler como evidencia.

---

Volver a [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3).
