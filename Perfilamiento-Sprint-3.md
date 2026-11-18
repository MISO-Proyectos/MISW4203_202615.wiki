# Perfilamiento de la app · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** ✏️

Reporte del perfilamiento de las once historias (HU01 a HU11) en tres dispositivos diferentes. Continúa el [perfilamiento del Sprint 2](Perfilamiento), que se usa como línea base de HU01 a HU06. Issue de la actividad: ✏️

## 1. Dispositivos

| ID | Dueño | Marca y modelo | Android (API) | Capa del fabricante | CPU | RAM | Resolución / densidad | Gama |
|---|---|---|---|---|---|---|---|---|
| D1 | ✏️ | | | | | | | |
| D2 | ✏️ | | | | | | | |
| D3 | ✏️ | | | | | | | |

## 2. Herramientas

| Herramienta | Qué medimos |
|---|---|
| ✏️ | ✏️ |

## 3. Condiciones de medición

| Condición | Valor |
|---|---|
| Compilación | ✏️ |
| Versiones medidas | ✏️ |
| Backend | ✏️ |
| Estado del dispositivo | ✏️ |
| Repeticiones | ✏️ |
| Inicio de cada medición | ✏️ |

## 4. Guion de perfilamiento (escenarios)

| ID | Historia | Escenario | Qué se mide |
|---|---|---|---|
| PERF-00 | Todas | ✏️ | ✏️ |
| PERF-01 | HU01 | ✏️ | ✏️ |
| PERF-02 | HU02 | ✏️ | ✏️ |
| PERF-03 | HU03 | ✏️ | ✏️ |
| PERF-04 | HU04 | ✏️ | ✏️ |
| PERF-05 | HU05 | ✏️ | ✏️ |
| PERF-06 | HU06 | ✏️ | ✏️ |
| PERF-07 | HU07 | ✏️ | ✏️ |
| PERF-08 | HU08 | ✏️ | ✏️ |
| PERF-09 | HU09 | ✏️ | ✏️ |
| PERF-10 | HU10 | ✏️ | ✏️ |
| PERF-11 | HU11 | ✏️ | ✏️ |
| PERF-12 | Todas | ✏️ rotación | ✏️ |
| PERF-13 | Todas | ✏️ caché | ✏️ |
| PERF-14 | Todas | ✏️ recorrido completo y *Force GC* | ✏️ |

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
