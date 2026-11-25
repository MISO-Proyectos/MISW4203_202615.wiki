# Pruebas de reconocimiento · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** 24 de noviembre de 2026

Resultados de las pruebas de reconocimiento de la app con las once historias: pruebas **aleatorias** con Monkey y de **exploración sistemática** con ✏️ (herramienta por elegir, ver la sección 2). Hacen parte de la [estrategia de pruebas del Sprint 3](Estrategia-de-Pruebas-Sprint-3). Issue de la actividad: #109

## 1. Objetivo y alcance

**Objetivo:** encontrar fallas que las pruebas escritas no cubren: cierres inesperados (*crash*), pantallas congeladas (ANR) y estados raros al usar la app sin un guion.

**Pruebas aleatorias (Monkey).** Monkey manda a la app eventos al azar: toques, gestos, giros y teclas. No sabe qué hace cada pantalla. Sirve para encontrar cierres y ANR con entradas que nadie escribiría a mano. Con una semilla fija, la misma corrida se puede repetir.

**Exploración sistemática.** Recorre la app de forma ordenada: cada pantalla y cada acción visible, una vez, por cada rol. Sirve para saber qué pantallas se alcanzan y si alguna acción termina en falla. La herramienta se elige en la sección 2.

**Qué cubren.** Las once historias (HU01 a HU11) y los dos roles (Visitante y Coleccionista), en la versión de la sección 3.

**Dónde se hacen.** Las dos pruebas se hacen en **un solo dispositivo: el emulador Pixel 8 con Android 17 (API 37), el D2** de [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3#1-dispositivos) (ARM64, 4 GB de RAM, 1080x2400 a 420 dpi). La verificación en Android 5.1 (API 22) está en la regresión de la [estrategia de pruebas, sección 13](Estrategia-de-Pruebas-Sprint-3#13-resultados).

**Qué no cubren.** No miden el desempeño (eso es el perfilamiento) ni reemplazan las pruebas E2E con Espresso.

## 2. Herramientas y configuración

| Herramienta | Versión | Configuración o comando | Quién la usó |
|---|---|---|---|
| Monkey (`adb shell monkey`) | Incluido en Android | Comando de referencia (abajo): paquete `co.edu.uniandes.misw4203.vinilos`, semilla 42, *throttle* de 200 ms, sin eventos de teclas del sistema, 5000 eventos | ✏️ |
| ✏️ (ripper) | ✏️ | Herramienta elegida: ✏️ (ver las dos rutas abajo) | ✏️ |

### Monkey

Comando de referencia, en PowerShell, con la salida de Monkey guardada en un archivo:

```
adb logcat -c
adb shell monkey -p co.edu.uniandes.misw4203.vinilos -s 42 --throttle 200 --pct-syskeys 0 -v -v 5000 > monkey-REC-xx.txt
adb logcat -d > logcat-REC-xx.txt
```

| Opción | Para qué sirve |
|---|---|
| `-p co.edu.uniandes.misw4203.vinilos` | Limita los eventos a la app. Sin esto, Monkey sale a otras apps |
| `-s 42` | **Semilla fija.** Con la misma semilla y la misma app, Monkey genera la misma secuencia de eventos, así que una falla se puede repetir. Para otras corridas se cambia el número y se anota en la tabla 4.1 |
| `--throttle 200` | Espera 200 ms entre eventos, para que la app alcance a responder y la corrida se parezca más a un uso real |
| `--pct-syskeys 0` | Sin eventos de teclas del sistema (*Home*, *Back*, volumen, etc.). Con ellos, Monkey saca la app del primer plano o la cierra con *Back* y la corrida pierde tiempo fuera de las pantallas |
| `-v -v` | Salida detallada: deja en el archivo cada evento y el resumen de la corrida |
| `5000` | Número de eventos |

El `adb logcat -d` se guarda aparte, en otro archivo: Monkey marca en su salida los cierres y los ANR que detecta, pero el detalle (la traza del error) está en logcat, donde se buscan `FATAL EXCEPTION` y `ANR in`. Monkey puede llenar formularios y crear registros en el backend: por eso el backend se recrea antes de cada corrida (sección 3).

### Exploración sistemática

Se describen dos rutas. La herramienta elegida queda en ✏️ hasta que se haga la prueba de viabilidad en API 37.

| Ruta | Qué es | Cuándo se usa |
|---|---|---|
| a) Ripper del curso | La herramienta de ripper que se vio en el curso, que explora la app sola y arma el grafo de estados | Si corre en API 37 |
| b) Recorrido sistemático propio | Por cada rol, cada pantalla y cada acción visible **una sola vez**, anotada en una tabla (pantalla, acción, resultado, captura). Al final se revisa `adb logcat *:E` y que no haya ANR | Si el ripper no corre en API 37 |

Herramienta elegida: ✏️

Tabla de la ruta b):

| Rol | Pantalla | Acción | Resultado | Captura |
|---|---|---|---|---|
| ✏️ | | | | |

## 3. Versión probada y entorno

| Dato | Valor |
|---|---|
| APK | `releases/vinilos-v2.1.0.apk` o la versión final que se decida (✏️). Ojo: ese APK es *debug* y trae LeakCanary (se comprobó que las clases de LeakCanary están en el APK): al abrirlo aparece también el ícono «Leaks» y LeakCanary abre su propia actividad. Se anota en cada corrida |
| Rama / commit | ✏️ |
| Backend | BackVynils recién levantado según el [README](https://github.com/MISO-Proyectos/MISW4203_202615#preparar-el-backend-para-correr-todas-las-pruebas): PostgreSQL 16 y secuencias en 1000 con `setval` |
| Datos | Los de por defecto del backend (álbumes 100 a 103, artistas y coleccionistas 100 y 101), con el backend recreado antes de cada corrida |
| Rol con el que se probó | ✏️ |
| Estado del emulador | Animaciones desactivadas; `adb shell pm clear co.edu.uniandes.misw4203.vinilos` antes de cada corrida |

Si se usa una compilación *debug* hecha en Android Studio, también trae LeakCanary; se anota igual.## 4. Pruebas aleatorias (Monkey)

### 4.1 Corridas

| ID | Responsable | Dispositivo | Android (API) | Semilla | Eventos | *Throttle* (ms) | Duración | Crash | ANR | Resultado | Log |
|---|---|---|---|---|---|---|---|---|---|---|---|
| REC-01 | ✏️ | D1 | | | | | | | | | |
| REC-01 | ✏️ | D1 | | | | | | | | | |
| REC-01 | ✏️ | D1 | | | | | | | | | |
| REC-02 | ✏️ | D2 | | | | | | | | | |
| REC-02 | ✏️ | D2 | | | | | | | | | |
| REC-02 | ✏️ | D2 | | | | | | | | | |
| REC-03 | ✏️ | D3 | | | | | | | | | |
| REC-03 | ✏️ | D3 | | | | | | | | | |
| REC-03 | ✏️ | D3 | | | | | | | | | |

Las filas de D1 y D3 se conservan como las dejó la estrategia. Con la decisión de probar en un solo dispositivo (D2), ✏️ queda por confirmar cuáles filas se usan.

### 4.2 Distribución de eventos

| Tipo de evento | Porcentaje |
|---|---|
| ✏️ | |

### 4.3 Hallazgos

| Corrida | Qué pasó | Issue | Severidad |
|---|---|---|---|
| ✏️ | | | |

## 5. Exploración sistemática

### 5.1 Corridas

| ID | Responsable | Herramienta | Dispositivo | Android (API) | Tiempo de exploración | Estados descubiertos | Transiciones | Fallas | Resultado |
|---|---|---|---|---|---|---|---|---|---|
| REC-04 | ✏️ | | | | | | | | |
| REC-05 | ✏️ | | | Android 5.1 (API 22) | | | | | |

### 5.2 Pantallas alcanzadas

| Pantalla | Historia | REC-04 | REC-05 | Observaciones |
|---|---|---|---|---|
| Selección de rol | – | | | |
| Catálogo de álbumes | HU01 | | | |
| Detalle de álbum | HU02 | | | |
| Listado de artistas | HU03 | | | |
| Detalle de artista | HU04 | | | |
| Listado de coleccionistas | HU05 | | | |
| Detalle de coleccionista | HU06 | | | |
| Crear álbum | HU07 | | | |
| Agregar track | HU08 | | | |
| Comentar álbum | HU09 | | | |
| Agregar a favoritos | HU10 | | | |
| Agregar a colección | HU11 | | | |

### 5.3 Grafo de estados

✏️

### 5.4 Hallazgos

| Corrida | Qué pasó | Issue | Severidad |
|---|---|---|---|
| ✏️ | | | |

## 6. Defectos reportados

Todo defecto que sale de una prueba de reconocimiento es `bug`: sale de una prueba del sprint, según el [criterio de la estrategia, sección 9](Estrategia-de-Pruebas-Sprint-3#9-registro-de-defectos). Se registra como issue con las etiquetas `bug` y `pruebas`, y se enlaza desde esta tabla con su REC-xx de origen.

| Issue | Historia | Origen (REC-xx) | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|---|
| ✏️ | | | | | |

## 7. Análisis

✏️

## 8. Evidencias

✏️
