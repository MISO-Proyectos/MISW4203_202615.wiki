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
| @jframirezp | HU10 | ✏️ | Accesibilidad de HU06 y HU10 (S3-T5, #95) | 4 (HU10-T3) |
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

> **Antes de correr todas las pruebas, recrear el backend.** Los datos por defecto entran con ids fijos (100 a 103) y la secuencia de PostgreSQL arranca en 1; con la base recreada, las pruebas que crean datos chocan con esos ids después de unas pocas corridas. Hay que bajar los contenedores, borrar `pgdata`, volver a levantar con `docker compose up --build` y, cuando `http://localhost:3000/albums` responda, subir cada secuencia a 1000 con `SELECT setval(pg_get_serial_sequence('<tabla>','id'), 1000);` (`album`, `collector`, `collector_album`, `comment`, `performer`, `performer_prize`, `prize` y `track`). Los comandos para PowerShell están en el [README, sección «Preparar el backend para correr todas las pruebas»](https://github.com/MISO-Proyectos/MISW4203_202615#preparar-el-backend-para-correr-todas-las-pruebas).

| Historia | Datos que crea | Cómo se vuelve a los datos por defecto |
|---|---|---|
| HU07 | ✏️ | ✏️ |
| HU08 | ✏️ | ✏️ |
| HU09 | Un álbum y un coleccionista propios por prueba, con nombre único, creados por la API con `BackendFixtures` | No hace falta: no se tocan los datos por defecto (álbumes 100 a 103, coleccionistas 100 y 101) que usan las pruebas de HU02 y HU06 |
| HU10 | Un coleccionista propio por prueba, con nombre único, creado por la API con `BackendFixtures`; solo recibe los favoritos de la prueba | No hace falta: no se tocan los favoritos de los coleccionistas por defecto (100 y 101) que revisa HU06 |
| HU11 | Un álbum y un coleccionista propios por prueba, con nombre único, creados por la API con `BackendFixtures` | No hace falta: no se tocan los datos por defecto (álbumes 100 a 103, coleccionistas 100 y 101) que usan las pruebas de HU02, HU05 y HU06 |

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

### 10.3 HU09 – Comentar un álbum (diseña: @EduardVillamilUA · prueba: @EduardVillamilUA)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU09-01 | El coleccionista ve el botón «Comentar» debajo de los comentarios en el detalle del álbum | A | El botón se muestra | Pendiente |
| CP-HU09-02 | El visitante no ve el botón «Comentar» en el detalle del álbum | A | El botón no se muestra | Pendiente |
| CP-HU09-03 | El coleccionista abre el formulario | A | Se ven la tarjeta del álbum, Coleccionista, Calificación, Comentario, el botón y la X | Pendiente |
| CP-HU09-04 | Publicar con el formulario vacío | A | Aviso «Completa los campos obligatorios para guardar.» y los errores «Selecciona un coleccionista», «Elige una calificación» y «Escribe tu comentario»; no se envía nada | Pendiente |
| CP-HU09-05 | Corregir los campos | A | Desaparecen los errores y el aviso | Pendiente |
| CP-HU09-06 | Publicar con datos válidos | A | Vuelve al detalle, que muestra el comentario nuevo, y aparece el aviso «Comentario publicado» | Pendiente |
| CP-HU09-07 | Cancelar y la X de la barra superior | A | Vuelven al detalle sin publicar el comentario | Pendiente |
| CP-HU09-08 | Rotar con el formulario diligenciado | A | Se conservan coleccionista, calificación y comentario | Pendiente |
| CP-HU09-09 | Validar el formulario (`CommentFormValidator`): cada error, el caso válido y el límite de 500 caracteres | U | Los errores `REQUIRED` y `TOO_LONG` salen en el campo correcto; 500 caracteres es válido y 501 no | Aprobado en JVM con `testDebugUnitTest` (2026-11-18) |
| CP-HU09-10 | ViewModel (`AddCommentViewModel`): errores sin envío, envío válido, fallo con datos conservados, sin doble envío y restauración desde `SavedStateHandle` | U | Emite `Published` o `Failed` según el caso, `isSaving` bloquea el segundo envío y los datos sobreviven a un ViewModel nuevo | Aprobado en JVM con `testDebugUnitTest` (2026-11-18) |
| CP-HU09-11 | Repositorio y adapter (`addComment`): éxito, sin conexión, 404 y error del servidor | U | Devuelve el comentario con su id, `NoConnection`, `NotFound` o `Server` con el código | Aprobado en JVM con `testDebugUnitTest` (2026-11-18) |

### 10.4 HU10 – Agregar artistas favoritos (diseña: @jframirezp · prueba: @EduardVillamilUA)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU10-01 | Entrar como visitante y abrir el detalle de un artista | A | No aparece el botón «Agregar a favoritos» | Pasó (API 36) |
| CP-HU10-02 | Entrar como coleccionista, abrir el detalle de un artista y tocar «Agregar a favoritos» | A | Se abre el formulario con la tarjeta del artista (nombre, tipo y cantidad de álbumes), el campo Coleccionista, los botones Agregar y Cancelar y la «X» en la barra superior | Pasó (API 36) |
| CP-HU10-03 | Guardar sin elegir coleccionista | A | Se ven el aviso «Completa los campos obligatorios para guardar.» y el error «Selecciona un coleccionista»; no se envía nada y el formulario sigue abierto | Pasó (API 36) |
| CP-HU10-04 | Corregir los campos: elegir el coleccionista después del error | A | Desaparecen el error del campo y el aviso | Pasó (API 36) |
| CP-HU10-05 | Registrar un músico con un coleccionista de prueba | A | Se vuelve al detalle del artista, que muestra el `Snackbar` «<artista> ahora es favorito de <coleccionista>» | Pasó (API 36) |
| CP-HU10-06 | Verificar el músico en el detalle del coleccionista de prueba (HU06) | A | En los favoritos del coleccionista aparece el músico | Pasó (API 36) |
| CP-HU10-07 | Registrar una banda (ruta `/bands`) con un coleccionista de prueba | A | Se vuelve al detalle de la banda con el `Snackbar` de éxito y la banda aparece en los favoritos del coleccionista | Pasó (API 36) |
| CP-HU10-08 | Repetir el registro con el mismo coleccionista | A | El campo Coleccionista muestra «Este artista ya es favorito de <coleccionista>», no se envía el POST y no se vuelve al detalle | Pasó (API 36) |
| CP-HU10-09 | Cancelar y cerrar con la «X» de la barra superior | A | En los dos casos se vuelve al detalle del artista y no se registra nada | Pasó (API 36) |
| CP-HU10-10 | Rotar la pantalla con un coleccionista elegido | A | Se conservan el coleccionista elegido y la tarjeta del artista | Pasó (API 36) |
| CP-HU10-11 | Error de red al guardar (backend apagado) | M | Se muestra un mensaje de error, se conserva el coleccionista elegido y «Agregar a favoritos» se habilita otra vez | Pendiente |
| CP-HU10-12 | `FavoriteFormValidator` | U | Sin coleccionista el campo es `REQUIRED`; con coleccionista el formulario es válido; el id 0 también cuenta como elegido (`FavoriteFormValidatorTest`) | Pasó (3 de 3, suite unitaria en verde) |
| CP-HU10-13 | `AddFavoriteArtistViewModel` y sus estados | U | La tarjeta sale de los argumentos y se cargan los coleccionistas; un tipo desconocido se toma como músico; sin coleccionista da error sin llamar al backend; elegir uno quita el error; un duplicado llena `duplicateCollectorName` sin enviar y cambiar de coleccionista lo quita; con éxito emite `Added` (músico por su ruta y banda por la suya); un fallo emite `Failed` y conserva la selección; un segundo `save()` mientras se envía se ignora; si no cargan los coleccionistas se puede reintentar; la selección se restaura desde el `SavedStateHandle` (`AddFavoriteArtistViewModelTest`) | Pasó (12 de 12, suite unitaria en verde) |
| CP-HU10-14 | `CollectorServiceAdapter.getFavoriteArtistIds` y `addFavoriteArtist` | U | `getFavoriteArtistIds` devuelve los id de `GET /collectors/<built-in function id>/performers`, un conjunto vacío si no tiene favoritos y propaga el 404; `addFavoriteArtist` usa `POST /collectors/<built-in function id>/musicians/<built-in function id>` para un músico y `POST /collectors/<built-in function id>/bands/<built-in function id>` para una banda (`CollectorServiceAdapterTest`) | Pasó (5 de 5, suite unitaria en verde) |
| CP-HU10-15 | `CollectorRepository.addFavoriteArtist` | U | Consulta `GET /collectors/<built-in function id>/performers` antes de enviar: si el id del artista ya está devuelve `FavoriteResult.ALREADY_FAVORITE` sin llamar al POST (y solo para el coleccionista que lo tiene); si no, lo registra y devuelve `FavoriteResult.ADDED`. Un 404 (coleccionista inexistente en el GET o artista inexistente en el POST) da `NotFound`, sin conexión da `NoConnection`, un 500 da `Server` y un JSON inválido da `Unexpected` (`CollectorRepositoryTest`) | Pasó (11 de 11, suite unitaria en verde) |
| CP-HU10-16 | `UserRole.canAddFavorites` | U | Es `false` para el visitante y `true` para el coleccionista (ya existe en `UserRoleTest`) | Pasó (suite unitaria en verde) |

Los casos 01 a 10 se automatizan con Espresso en `AddFavoriteArtistE2ETest`, con el mismo esquema de `AddToCollectionE2ETest`; el caso 11 se hace a mano con el backend, como en la HU06. Las pruebas unitarias son `FavoriteFormValidatorTest` y `AddFavoriteArtistViewModelTest` (nuevas) y `CollectorServiceAdapterTest` y `CollectorRepositoryTest` (ya existían y se ampliaron); `UserRoleTest` ya cubre `canAddFavorites`. Como el backend no valida el duplicado, los casos 05 a 08 usan un coleccionista creado para la prueba con `BackendFixtures.crearColeccionista`, para no ensuciar los favoritos de los datos por defecto.

**Estado:** las 10 pruebas E2E pasaron en el emulador API 36 (10 de 10) y las pruebas unitarias (casos 12 a 16) pasaron dentro de la suite unitaria en verde. El caso manual (11) sigue pendiente de registrar.

### 10.5 HU11 – Agregar álbum a coleccionista (diseña: @EduardVillamilUA · prueba: @EduardVillamilUA)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU11-01 | El visitante no ve el botón «Agregar a colección» en el detalle del álbum | A | El botón no se muestra | Pendiente |
| CP-HU11-02 | El coleccionista abre el formulario | A | Se ven la tarjeta del álbum, Coleccionista, Precio, Estado, el botón y la X | Pendiente |
| CP-HU11-03 | Agregar con el formulario vacío | A | Aviso «Completa los campos obligatorios para guardar.» y los errores «Selecciona un coleccionista», «Ingresa un precio válido» y «Selecciona el estado» | Pendiente |
| CP-HU11-04 | Precio «0» | A | Error «Ingresa un precio válido» solo en el precio; no se envía | Pendiente |
| CP-HU11-05 | Corregir los campos | A | Desaparecen los errores y el aviso | Pendiente |
| CP-HU11-06 | Agregar con datos válidos | A | Vuelve al detalle con el aviso «<álbum> se agregó a la colección de <coleccionista>» | Pendiente |
| CP-HU11-07 | Repetir con el mismo coleccionista | A | Error «Este álbum ya está en la colección de <coleccionista>»; no vuelve al detalle | Pendiente |
| CP-HU11-08 | Ver el detalle del coleccionista de prueba (HU06) | A | Muestra el álbum con «Precio: 35000» y «Activo» | Pendiente |
| CP-HU11-09 | Cancelar y la X de la barra superior | A | Vuelven al detalle del álbum | Pendiente |
| CP-HU11-10 | Rotar con el formulario diligenciado | A | Se conservan coleccionista, precio y estado | Pendiente |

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
| F10 – HU10 | CP-HU10-01 a 16 | OBJ-01, OBJ-07 |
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
| AlbumDetailE2ETest | `el_boton_comentar_aparece_para_el_coleccionista` | CP-HU09-01 | | |
| AddCommentE2ETest | `visitante_no_ve_el_boton_comentar` | CP-HU09-02 | | |
| AddCommentE2ETest | `coleccionista_abre_el_formulario_con_la_tarjeta_y_los_tres_campos` | CP-HU09-03 | | |
| AddCommentE2ETest | `publicar_vacio_muestra_el_aviso_y_los_tres_errores` | CP-HU09-04 | | |
| AddCommentE2ETest | `corregir_los_campos_quita_los_errores_y_el_aviso` | CP-HU09-05 | | |
| AddCommentE2ETest | `publicar_con_datos_validos_vuelve_al_detalle_con_el_comentario_y_el_aviso` | CP-HU09-06 | | |
| AddCommentE2ETest | `cancelar_y_la_x_vuelven_al_detalle_sin_publicar` | CP-HU09-07 | | |
| AddCommentE2ETest | `al_rotar_se_conservan_coleccionista_calificacion_y_comentario` | CP-HU09-08 | | |
| AddFavoriteArtistE2ETest | `visitante_no_ve_el_boton_agregar_a_favoritos` | CP-HU10-01 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `coleccionista_ve_el_boton_y_abre_el_formulario_con_la_tarjeta_del_artista` | CP-HU10-02 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `guardar_sin_coleccionista_muestra_el_aviso_y_el_error_del_campo` | CP-HU10-03 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `elegir_el_coleccionista_quita_el_error_y_el_aviso` | CP-HU10-04 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `registrar_un_musico_vuelve_al_detalle_con_el_mensaje_de_exito` | CP-HU10-05 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `el_musico_registrado_aparece_en_los_favoritos_del_coleccionista` | CP-HU10-06 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `registrar_una_banda_la_deja_en_los_favoritos_del_coleccionista` | CP-HU10-07 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `repetir_con_el_mismo_coleccionista_avisa_que_ya_es_favorito` | CP-HU10-08 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `cancelar_y_la_x_vuelven_al_detalle_del_artista` | CP-HU10-09 | | Pasó (API 36, 19 nov.) |
| AddFavoriteArtistE2ETest | `al_rotar_se_conserva_el_coleccionista_elegido` | CP-HU10-10 | | Pasó (API 36, 19 nov.) |
| AddToCollectionE2ETest | `visitante_no_ve_el_boton_agregar_a_coleccion` | CP-HU11-01 | | |
| AddToCollectionE2ETest | `coleccionista_abre_el_formulario_con_la_tarjeta_y_los_tres_campos` | CP-HU11-02 | | |
| AddToCollectionE2ETest | `guardar_vacio_muestra_el_aviso_y_los_tres_errores` | CP-HU11-03 | | |
| AddToCollectionE2ETest | `un_precio_cero_muestra_ingresa_un_precio_valido` | CP-HU11-04 | | |
| AddToCollectionE2ETest | `corregir_los_campos_quita_los_errores_y_el_aviso` | CP-HU11-05 | | |
| AddToCollectionE2ETest | `agregar_con_datos_validos_vuelve_al_detalle_con_el_aviso` | CP-HU11-06 | | |
| AddToCollectionE2ETest | `repetir_con_el_mismo_coleccionista_avisa_que_ya_esta_en_la_coleccion` | CP-HU11-07 | | |
| AddToCollectionE2ETest | `el_detalle_del_coleccionista_muestra_el_album_con_su_precio_y_estado` | CP-HU11-08 | | |
| AddToCollectionE2ETest | `cancelar_y_la_x_vuelven_al_detalle` | CP-HU11-09 | | |
| AddToCollectionE2ETest | `al_rotar_se_conservan_coleccionista_precio_y_estado` | CP-HU11-10 | | |

### 13.3 Hallazgos

| Hallazgo | Issue | Qué pasaba | Qué hicimos |
|---|---|---|---|
| ✏️ | | | |

### 13.4 Capturas

✏️
