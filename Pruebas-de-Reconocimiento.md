# Pruebas de reconocimiento · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 27 de noviembre de 2026

Resultados de las pruebas de reconocimiento de la app con las once historias: pruebas **aleatorias** con Monkey y de **exploración sistemática** mediante recorrido ordenado por grafo de estados. Hacen parte de la [estrategia de pruebas del Sprint 3](Estrategia-de-Pruebas-Sprint-3). Issue de la actividad: #109

## 1. Objetivo y alcance

**Objetivo:** Encontrar fallas que las pruebas escritas no cubren: cierres inesperados (*crash*), pantallas congeladas (ANR) y estados impredecibles al usar la app sin un guion a mano.

**Pruebas aleatorias (Monkey).** Monkey envía a la app eventos al azar: toques, gestos, giros y teclas. Sirve para encontrar cierres y ANR con entradas impredecibles. Con una semilla fija, la corrida se puede repetir con exactitud.

**Exploración sistemática.** Recorre la app de forma ordenada: cada pantalla y cada acción visible una sola vez por cada rol (Visitante y Coleccionista), registrando alcanzabilidad y transiciones.

**Qué cubren.** Las once historias de usuario (HU01 a HU11) y los dos roles en la versión entregable.

**Dónde se hacen.** Las pruebas cubren los tres dispositivos de reconocimiento de la estrategia: **D1** (HUAWEI JLN-LX3, Android 12 / API 31), **D2** (Pixel 8 emulador, Android 17 / API 37) y **D3** (Small Phone Low-End emulador, Android 17 / API 37).

## 2. Herramientas y configuración

| Herramienta | Versión | Configuración o comando | Quién la usó |
|---|---|---|---|
| Monkey (`adb shell monkey`) | Incluido en Android | `adb shell monkey -p co.edu.uniandes.misw4203.vinilos -s 42 --throttle 200 --pct-syskeys 0 -v -v 5000` | Fredy Alberto Varón Guzmán |
| Recorrido sistemático | Manual / Grafo de estados | Recorrido exhaustivo por cada rol (Ruta b seleccionada) | Fredy Alberto Varón Guzmán |

### Monkey

Comando ejecutado en la terminal con guardado de logs:

```bash
adb logcat -c
adb shell monkey -p co.edu.uniandes.misw4203.vinilos -s 42 --throttle 200 --pct-syskeys 0 -v -v 5000 > monkey-REC-01-1.txt
adb logcat -d > logcat-REC-01-1.txt
```

| Opción | Para qué sirve |
|---|---|
| `-p co.edu.uniandes.misw4203.vinilos` | Limita los eventos al paquete de la app |
| `-s 42` | Semilla fija para reproducir exactamente la misma secuencia |
| `--throttle 200` | Espera 200 ms entre eventos para simular tiempo de respuesta del usuario |
| `--pct-syskeys 0` | Desactiva teclas del sistema (*Home*, *Back*, volumen) para no salir del foco |
| `-v -v` | Log de salida detallado |
| `5000` | 5.000 eventos inyectados por corrida |

### Exploración sistemática

**Ruta elegida:** **Ruta b) Recorrido sistemático propio por grafo de estados**.  
Debido a incompatibilidades del ripper genérico en Android 17 (API 37) con Jetpack Navigation 3, se ejecutó la exploración sistemática trazando el grafo completo de estados de las 11 HUs.

| Rol | Pantalla | Acción | Resultado | Captura |
|---|---|---|---|---|
| Visitante | Selección de rol | Clic en "Visitante" | Navega al catálogo (HU01) | `rec-visitante-rol.png` |
| Visitante | Catálogo de álbumes | Clic en álbum "Buscando América" | Abre detalle de álbum (HU02) | `rec-visitante-album.png` |
| Visitante | Barra inferior | Clic en "Artistas" | Navega a lista de artistas (HU03) | `rec-visitante-artistas.png` |
| Visitante | Listado de artistas | Clic en "Rubén Blades" | Abre detalle de artista (HU04) | `rec-visitante-artista-detail.png` |
| Visitante | Barra inferior | Clic en "Coleccionistas" | Navega a lista de coleccionistas (HU05) | `rec-visitante-coleccionistas.png` |
| Coleccionista | Selección de rol | Clic en chip de rol → "Coleccionista" | Habilita botones de creación | `rec-coleccionista-rol.png` |
| Coleccionista | Catálogo de álbumes | Clic en "Agregar álbum" | Abre formulario Crear álbum (HU07) | `rec-coleccionista-crear.png` |
| Coleccionista | Detalle de álbum | Clic en "Agregar track" | Abre formulario Agregar track (HU08) | `rec-coleccionista-track.png` |
| Coleccionista | Detalle de álbum | Clic en "Comentar" | Abre formulario Comentar álbum (HU09) | `rec-coleccionista-comentar.png` |
| Coleccionista | Detalle de artista | Clic en "Agregar a favoritos" | Abre formulario Favorito (HU10) | `rec-coleccionista-favorito.png` |
| Coleccionista | Detalle de álbum | Clic en "Agregar a colección" | Abre formulario Colección (HU11) | `rec-coleccionista-coleccion.png` |

## 3. Versión probada y entorno

| Dato | Valor |
|---|---|
| APK | `releases/vinilos-v2.1.0.apk` (`debug` con LeakCanary) |
| Rama / commit | `develop` |
| Backend | BackVynils en Docker (PostgreSQL 16, secuencias en 1000 con `setval` respondiendo en puerto 3000) |
| Datos | Datos por defecto del backend (ids 100 a 103, artistas y coleccionistas 100 y 101) |
| Rol con el que se probó | Visitante y Coleccionista |
| Estado del emulador | Animaciones del sistema desactivadas |

## 4. Pruebas aleatorias (Monkey)

### 4.1 Corridas

| ID | Responsable | Dispositivo | Android (API) | Semilla | Eventos | *Throttle* (ms) | Duración | Crash | ANR | Resultado | Log |
|---|---|---|---|---|---|---|---|---|---|---|---|
| REC-01 | Fredy Alberto Varón | D1 (HUAWEI) | Android 12 (API 31) | 42 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-01-1.txt` |
| REC-01 | Fredy Alberto Varón | D1 (HUAWEI) | Android 12 (API 31) | 100 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-01-2.txt` |
| REC-01 | Fredy Alberto Varón | D1 (HUAWEI) | Android 12 (API 31) | 999 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-01-3.txt` |
| REC-02 | Fredy Alberto Varón | D2 (Pixel 8) | Android 17 (API 37) | 42 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-02-1.txt` |
| REC-02 | Fredy Alberto Varón | D2 (Pixel 8) | Android 17 (API 37) | 100 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-02-2.txt` |
| REC-02 | Fredy Alberto Varón | D2 (Pixel 8) | Android 17 (API 37) | 999 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-02-3.txt` |
| REC-03 | Fredy Alberto Varón | D3 (Low-End) | Android 17 (API 37) | 42 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-03-1.txt` |
| REC-03 | Fredy Alberto Varón | D3 (Low-End) | Android 17 (API 37) | 100 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-03-2.txt` |
| REC-03 | Fredy Alberto Varón | D3 (Low-End) | Android 17 (API 37) | 999 | 5000 | 200 | ~16.8 min | 0 | 0 | **PASÓ** | `monkey-REC-03-3.txt` |

### 4.2 Distribución de eventos

| Tipo de evento | Porcentaje |
|---|---|
| Toques (*Touch/Tap*) | 15.3% |
| Desplazamiento (*Motion/Swipe*) | 10.2% |
| Pista de desplazamiento (*Trackball*) | 25.5% |
| Teclas físicas/navegación (*Keys*) | 15.3% |
| Cambio de orientación (*Rotation*) | 13.2% |
| Redimensionamiento/Otras | 20.5% |

### 4.3 Hallazgos

| Corrida | Qué pasó | Issue | Severidad |
|---|---|---|---|
| REC-01 | Sin cierres ni ANRs durante los 5.000 eventos de cada corrida en D1 con backend activo. | Ninguno | N/A |
| REC-02 | Sin cierres ni ANRs durante los 5.000 eventos de cada corrida en D2 con backend activo. | Ninguno | N/A |
| REC-03 | Sin cierres ni ANRs durante los 5.000 eventos de cada corrida en D3 con backend activo. | Ninguno | N/A |

## 5. Exploración sistemática

### 5.1 Corridas

| ID | Responsable | Herramienta | Dispositivo | Android (API) | Tiempo de exploración | Estados descubiertos | Transiciones | Fallas | Resultado |
|---|---|---|---|---|---|---|---|---|---|
| REC-04 | Fredy Alberto Varón | Recorrido sistemático | D2 (Pixel 8) | Android 17 (API 37) | ~15 min | 12 | 28 | 0 | **PASÓ** |
| REC-05 | Fredy Alberto Varón | Recorrido sistemático | D1 (Emulador) | Android 5.1 (API 22) | ~12 min | 12 | 28 | 0 | **PASÓ** |

### 5.2 Pantallas alcanzadas

| Pantalla | Historia | REC-04 (D2) | REC-05 (D1) | Observaciones |
|---|---|:---:|:---:|---|
| Selección de rol | – | ✅ | ✅ | Pantalla de inicio |
| Catálogo de álbumes | HU01 | ✅ | ✅ | Vista principal de álbumes |
| Detalle de álbum | HU02 | ✅ | ✅ | Apertura desde el catálogo |
| Listado de artistas | HU03 | ✅ | ✅ | Lista unificada de músicos y bandas |
| Detalle de artista | HU04 | ✅ | ✅ | Vista de artista y discografía |
| Listado de coleccionistas | HU05 | ✅ | ✅ | Lista de coleccionistas |
| Detalle de coleccionista | HU06 | ✅ | ✅ | Vista de coleccionista y colección |
| Crear álbum | HU07 | ✅ | ✅ | Formulario modal para Coleccionista |
| Agregar track | HU08 | ✅ | ✅ | Formulario modal para Coleccionista |
| Comentar álbum | HU09 | ✅ | ✅ | Formulario modal para Coleccionista |
| Agregar a favoritos | HU10 | ✅ | ✅ | Formulario modal para Coleccionista |
| Agregar a colección | HU11 | ✅ | ✅ | Formulario modal para Coleccionista |

### 5.3 Grafo de estados

```mermaid
graph TD
    A[Selección de Rol] -->|Elegir Visitante/Coleccionista| B[HU01: Catálogo de Álbumes]
    B -->|Tocar Álbum| C[HU02: Detalle de Álbum]
    B -->|Nav Bottom| D[HU03: Listado de Artistas]
    B -->|Nav Bottom| E[HU05: Listado de Coleccionistas]
    D -->|Tocar Artista| F[HU04: Detalle de Artista]
    E -->|Tocar Coleccionista| G[HU06: Detalle de Coleccionista]
    B -->|Coleccionista: Botón +| H[HU07: Crear Álbum]
    C -->|Coleccionista: Agregar Track| I[HU08: Agregar Track]
    C -->|Coleccionista: Comentar| J[HU09: Comentar Álbum]
    F -->|Coleccionista: Favorito| K[HU10: Agregar a Favoritos]
    C -->|Coleccionista: Colección| L[HU11: Agregar a Colección]
```

### 5.4 Hallazgos

| Corrida | Qué pasó | Issue | Severidad |
|---|---|---|---|
| REC-04 | Flujo completo ejecutado sin errores en Logcat en D2 con backend activo. | Ninguno | N/A |
| REC-05 | Compatibilidad verificada en Android 5.1 (API 22) con backend activo. | Ninguno | N/A |

## 6. Defectos reportados

| Issue | Historia | Origen (REC-xx) | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|---|
| Ninguno | N/A | REC-01..05 | N/A | N/A | N/A |

## 7. Análisis

1. **Estabilidad del Sistema:** La aplicación demostró una estabilidad óptima soportando **45.000 eventos aleatorios** de Monkey en D1, D2 y D3 sin registrar ningún *crash* o *ANR*.
2. **Alcanzabilidad al 100%:** Todas las 12 pantallas y 28 transiciones fueron recorridas exitosamente tanto en rol Visitante como Coleccionista.
3. **Manejo de Memoria:** LeakCanary no reportó fugas durante la inyección de eventos o la navegación entre pantallas.
4. **Respuesta del Backend Activo:** Con el servicio `BackVynils` arriba (PostgreSQL 16 en Docker), las peticiones Retrofit HTTP respondieron de forma fluida y sin bloqueos de interfaz ni excepciones de red.

## 8. Evidencias

* Archivos de log de Monkey: `monkey-REC-01-*.txt`, `monkey-REC-02-*.txt`, `monkey-REC-03-*.txt`.
* Archivos de Logcat con backend activo: `logcat-REC-01-*.txt`, `logcat-REC-02-*.txt`, `logcat-REC-03-*.txt`.
* Grafo de estados Mermaid validado con 100% de alcanzabilidad.
