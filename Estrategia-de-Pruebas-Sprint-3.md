# Estrategia de pruebas · Sprint 3

**Proyecto Vinilos · Grupo 4 · Iteración 3 (Sprint 3)**
**Responsable de esta página:** ✏️ · **Última actualización:** ✏️

Esta estrategia continúa la del [Sprint 2](Estrategia-de-Pruebas-Sprint-2) y conserva su estructura. En este sprint hay cinco frentes:

1. **Probar las funcionalidades nuevas** (HU07 a HU11).
2. **Asegurar que no se inyectan daños colaterales** en lo que ya funciona (regresión de HU01 a HU06, rol y navegación).
3. **Perfilar el desempeño** de la app en diferentes dispositivos (detalle en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3)).
4. **Pruebas de reconocimiento**, aleatorias y de exploración sistemática (detalle en [Pruebas de reconocimiento](Pruebas-de-Reconocimiento)).
5. **Revisión de accesibilidad** (detalle en [Accesibilidad](Accesibilidad)).

---

## 1. Aplicación bajo pruebas

### 1.1 Nombre y versión

| Dato | Valor |
|---|---|
| Aplicación | Vinilos (app móvil Android) |
| Versión | 3.0.0 (se publica al cerrar el Sprint 3). Versión anterior: 2.0.0 |
| Sistema con el que se conecta | Backend REST BackVynils, en el computador de cada integrante |
| Versión mínima de Android | 5.0 Lollipop (API 21) |

### 1.2 Funcionalidades a probar

| ID | Funcionalidad | Qué permite | Prioridad | Tipo de prueba en el sprint |
|---|---|---|---|---|
| F1 | HU01 – Catálogo de álbumes | Ver la lista de álbumes y sus estados | ✏️ | ✏️ |
| F2 | HU02 – Detalle de un álbum | Ver la información completa de un álbum | ✏️ | ✏️ |
| F3 | HU03 – Listado de artistas | Ver músicos y bandas | ✏️ | ✏️ |
| F4 | HU04 – Detalle de un artista | Ver la información y los álbumes de un artista | ✏️ | ✏️ |
| F5 | HU05 – Listado de coleccionistas | Ver los coleccionistas | ✏️ | ✏️ |
| F6 | HU06 – Detalle de un coleccionista | Ver colección, favoritos y comentarios | ✏️ | ✏️ |
| F7 | HU07 – Crear un álbum | Agregar un álbum al catálogo | ✏️ | ✏️ |
| F8 | HU08 – Asociar tracks a un álbum | Agregar un track a un álbum | ✏️ | ✏️ |
| F9 | HU09 – Comentar un álbum | Publicar un comentario con calificación | ✏️ | ✏️ |
| F10 | HU10 – Agregar artistas favoritos | Agregar un artista a los favoritos de un coleccionista | ✏️ | ✏️ |
| F11 | HU11 – Agregar álbum a coleccionista | Agregar un álbum a la colección con precio y estado | ✏️ | ✏️ |
| F12 | Selección de rol y navegación | Entrar como visitante o coleccionista y moverse entre secciones | ✏️ | ✏️ |

### 1.3 Arquitectura

Ver [Diseño arquitectónico · Sprint 3](Diseno-Arquitectonico-Sprint-3).

### 1.4 Diagrama de contexto

✏️

### 1.5 Modelo de datos usado en el sprint

✏️

### 1.6 Modelo de la interfaz

✏️

## 2. Contexto de la estrategia

### 2.1 Objetivos

| ID | Objetivo | Cómo lo medimos | Fecha |
|---|---|---|---|
| OBJ-01 | Comprobar que HU07 a HU11 cumplen sus criterios de aceptación | ✏️ | ✏️ |
| OBJ-02 | Que los cambios del sprint no rompan HU01 a HU06, rol ni navegación | ✏️ | ✏️ |
| OBJ-03 | Conocer el consumo de recursos de las historias y comprobar que no hay ANR ni fugas | ✏️ | ✏️ |
| OBJ-04 | La app funciona desde la versión mínima de Android y en distintos dispositivos | ✏️ | ✏️ |
| OBJ-05 | Encontrar fallas no previstas con pruebas de reconocimiento | ✏️ | ✏️ |
| OBJ-06 | La app es accesible | ✏️ | ✏️ |
| OBJ-07 | Cubrir con pruebas unitarias la lógica nueva | ✏️ | ✏️ |
| OBJ-08 | Defectos controlados | ✏️ | ✏️ |

### 2.2 Duración

| Dato | Valor |
|---|---|
| Inicio | 16 de noviembre de 2026 |
| Fin | 29 de noviembre de 2026 |
| Corte de la semana 7 | 22 de noviembre de 2026, 11:59 p. m. (estrategia y diseño en la wiki) |

### 2.3 Presupuesto de pruebas

#### Recursos humanos

| Integrante | Historia que construye | Historia que prueba (revisión cruzada) | Tareas de calidad del sprint | Horas de pruebas |
|---|---|---|---|---|
| @fredy-alberto-varonguzman | ✏️ | ✏️ | ✏️ | ✏️ |
| @jframirezp | ✏️ | ✏️ | ✏️ | ✏️ |
| @sguerrero3 | ✏️ | ✏️ | ✏️ | ✏️ |
| @EduardVillamilUA | ✏️ | ✏️ | ✏️ | ✏️ |

#### Recursos computacionales

| Recurso | Para qué lo usamos |
|---|---|
| 4 computadores personales | Android Studio, backend y emuladores |
| Emulador «Lollipop» (API 22) | Versión mínima y regresión |
| Emulador reciente | Pruebas del día a día |
| 3 dispositivos (D1, D2 y D3) | Perfilamiento, compatibilidad y reconocimiento |
| Android Studio Profiler | Perfilamiento |
| Android Lint | Micro-optimizaciones y avisos de accesibilidad |
| Monkey (`adb shell monkey`) | Pruebas aleatorias |
| ✏️ ripper para la exploración sistemática | Exploración sistemática |
| Accessibility Scanner | Revisión de accesibilidad |
| TalkBack | Recorrido con lector de pantalla |
| GitHub | Código, defectos, resultados y wiki |
| ✏️ | ✏️ |

#### Restricciones

✏️

#### Resumen del presupuesto

| Concepto | Detalle | Costo |
|---|---|---|
| Horas del equipo | Ver la carga por integrante en [Sprint 3](Sprint-3#43-carga-del-sprint-por-integrante) | Tiempo propio |
| Recursos computacionales | ✏️ | ✏️ |
| Servicios externos | ✏️ | ✏️ |

---

## 3. Técnicas, niveles y tipos de prueba (TNT)

| Nivel | Tipo | Técnica | Objetivo |
|---|---|---|---|
| Unidad | Funcional, caja blanca | ✏️ | OBJ-07 |
| Sistema | Funcional, caja negra | Pruebas E2E con Espresso de HU07 a HU11 | OBJ-01 |
| Sistema | Funcional, regresión | ✏️ | OBJ-02 |
| Sistema | Funcional, caja negra | ✏️ casos manuales | OBJ-01 |
| Sistema | Reconocimiento, aleatoria | Monkey | OBJ-05 |
| Sistema | Reconocimiento, exploración sistemática | ✏️ ripper | OBJ-05 |
| Sistema | No funcional, desempeño | ✏️ | OBJ-03 |
| Sistema | No funcional, compatibilidad | ✏️ | OBJ-04 |
| Sistema | No funcional, accesibilidad | Accessibility Scanner y TalkBack | OBJ-06 |
| Código | Estático | ✏️ | OBJ-03, OBJ-06 |
| Aceptación | Funcional | Revisión contra los criterios de aceptación por quien no construyó la historia | OBJ-01 |

## 4. Distribución del esfuerzo

✏️

### 4.1 Cronograma

| Semana | Actividad | Responsables | TNT |
|---|---|---|---|
| 7 (16–22 nov.) | ✏️ | ✏️ | ✏️ |
| 8 (23–29 nov.) | ✏️ | ✏️ | ✏️ |

## 5. Cómo probamos durante el sprint

✏️

## 6. Dispositivos

| Dispositivo | Versión de Android (API) | Para qué |
|---|---|---|
| Emulador «Lollipop» | 5.1 (API 22) | ✏️ |
| Emulador reciente | ✏️ | ✏️ |
| D1 ✏️ | ✏️ | ✏️ |
| D2 ✏️ | ✏️ | ✏️ |
| D3 ✏️ | ✏️ | ✏️ |

## 7. Datos de prueba

Los datos que el backend carga por defecto están en la [estrategia del Sprint 2](Estrategia-de-Pruebas-Sprint-2#7-datos-de-prueba).

| Historia | Datos que crea | Cómo se vuelve a los datos por defecto |
|---|---|---|
| HU07 | ✏️ | ✏️ |
| HU08 | ✏️ | ✏️ |
| HU09 | ✏️ | ✏️ |
| HU10 | ✏️ | ✏️ |
| HU11 | ✏️ | ✏️ |

## 8. Criterios de entrada y salida

| Momento | Condición |
|---|---|
| Empezar a probar una tarea | ✏️ |
| Historia terminada | ✏️ |
| Release `v3.0.0` aprobado | ✏️ |

## 9. Registro de defectos

Issue con etiqueta `bug`, milestone **Sprint 3**, etiqueta de la historia (`HU01`…`HU11`) y, según el origen, `regresion`, `desempeno`, `accessibility` o `pruebas` (reconocimiento).

| Severidad | Qué significa |
|---|---|
| Crítica | La app se cierra, hay un ANR o no se puede usar la función principal |
| Alta | No se cumple un criterio de aceptación, o hay una fuga de memoria confirmada |
| Media | Funciona, pero con un problema visible, de accesibilidad o un consumo de recursos claramente alto |
| Baja | Detalle de apariencia |

Plantilla:

```
Título: [HU09] Resumen corto del defecto
Dónde ocurre: dispositivo, versión de Android, rama o commit
Pasos para reproducirlo:
1. ...
Resultado esperado:
Resultado obtenido:
Severidad: Crítica / Alta / Media / Baja
Origen: E2E / manual / reconocimiento (REC-xx) / accesibilidad / perfilamiento (PERF-xx)
Caso de prueba relacionado: CP-HU09-xx
Evidencia: captura, video, log o captura del perfilador
```

| Issue | Historia | Origen | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|---|
| ✏️ | | | | | |

## 10. Inventario de pruebas

**Tipo:** A = automática (Espresso), M = manual, U = unitaria. **Resultado:** Pendiente, Pasó o Falló, con el dispositivo entre paréntesis.

### 10.1 HU07 – Crear un álbum (diseña: ✏️ · prueba: ✏️)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU07-01 | ✏️ | | | |

### 10.2 HU08 – Asociar tracks a un álbum (diseña: ✏️ · prueba: ✏️)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU08-01 | ✏️ | | | |

### 10.3 HU09 – Comentar un álbum (diseña: ✏️ · prueba: ✏️)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU09-01 | ✏️ | | | |

### 10.4 HU10 – Agregar artistas favoritos (diseña: ✏️ · prueba: ✏️)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU10-01 | ✏️ | | | |

### 10.5 HU11 – Agregar álbum a coleccionista (diseña: ✏️ · prueba: ✏️)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU11-01 | ✏️ | | | |

### 10.6 Regresión (HU01 a HU06, rol y navegación)

| Momento | Rama / commit | Suite | API 22 | Versión reciente | Responsable |
|---|---|---|---|---|---|
| ✏️ | | | | | |
| Cierre (`release/v3.0.0`) | | | | | |

### 10.7 Desempeño

Los casos de perfilamiento (PERF-xx) y sus resultados están en [Perfilamiento · Sprint 3](Perfilamiento-Sprint-3).

### 10.8 Reconocimiento

Las corridas (REC-xx) y sus resultados están en [Pruebas de reconocimiento](Pruebas-de-Reconocimiento).

### 10.9 Accesibilidad

La revisión por vista y sus resultados están en [Accesibilidad](Accesibilidad).

### 10.10 Trazabilidad

| Funcionalidad | Casos | Objetivo |
|---|---|---|
| F1–F6 y F12 (Sprints 1 y 2) | ✏️ | OBJ-02, OBJ-04 |
| F7 – HU07 | ✏️ | ✏️ |
| F8 – HU08 | ✏️ | ✏️ |
| F9 – HU09 | ✏️ | ✏️ |
| F10 – HU10 | ✏️ | ✏️ |
| F11 – HU11 | ✏️ | ✏️ |
| Desempeño | PERF-xx | OBJ-03 |
| Reconocimiento | REC-01 a REC-05 | OBJ-05 |
| Accesibilidad | ✏️ | OBJ-06 |

## 11. Convenciones de Espresso

✏️

## 12. Riesgos

| Riesgo | Qué hacemos |
|---|---|
| ✏️ | ✏️ |

## 13. Resultados

### 13.1 Resumen por ciclo

**Pruebas unitarias:** ✏️

**Análisis estático (`lintDebug`):** ✏️

| Fecha | Dispositivo | Casos ejecutados | Pasaron | Fallaron | Defectos (issues) |
|---|---|---|---|---|---|
| ✏️ | | | | | |

### 13.2 Resultado de cada prueba de Espresso

| Clase | Prueba | Caso | API 22 | Versión reciente |
|---|---|---|---|---|
| RoleSelectionE2ETest | ✏️ | | | |
| AlbumCatalogE2ETest | ✏️ | | | |
| AlbumDetailE2ETest | ✏️ | | | |
| ArtistListE2ETest | ✏️ | | | |
| ArtistDetailE2ETest | ✏️ | | | |
| CollectorListE2ETest | ✏️ | | | |
| CollectorDetailE2ETest | ✏️ | | | |
| CreateAlbumE2ETest | ✏️ | | | |
| AddTrackE2ETest | ✏️ | | | |
| ✏️ (HU09) | ✏️ | | | |
| ✏️ (HU10) | ✏️ | | | |
| ✏️ (HU11) | ✏️ | | | |

### 13.3 Hallazgos

| Hallazgo | Issue | Qué pasaba | Qué hicimos |
|---|---|---|---|
| ✏️ | | | |

### 13.4 Capturas

✏️
