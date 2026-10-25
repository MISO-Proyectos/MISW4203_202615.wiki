# Estrategia de pruebas

**Proyecto Vinilos · Grupo 4 · Iteración 1 (Sprint 1)**
**Responsable de esta página:** @EduardVillamilUA · **Última actualización:** 24 de octubre de 2026

## 1. Qué probamos y para qué

En esta página explicamos cómo vamos a comprobar que cada historia de usuario del Sprint 1 funciona de principio a fin, en qué dispositivos y con qué herramientas. La idea es probar durante todo el sprint y no dejar las pruebas para el último día: los casos se piensan cuando se planea cada historia, las pruebas automáticas se escriben junto con el código y todo se ejecuta antes de cada entrega.

| Tema | Qué definimos |
|---|---|
| Historias que se prueban | HU01 (consultar el catálogo de álbumes) y HU02 (consultar el detalle de un álbum). También se prueba la pantalla de selección de rol, que es la primera que ve el usuario |
| Tipos de prueba de esta iteración | Pruebas manuales de punta a punta y pruebas automáticas de punta a punta con Espresso (la herramienta de Android para probar la app como si fuera un usuario) |
| Lo que no se prueba todavía | Pruebas de carga, de seguridad y pruebas unitarias a fondo. Las dejamos para las siguientes iteraciones |
| Qué se prueba | La aplicación Android conectada al backend real |

## 2. Reglas del equipo

1. Cada historia tiene como mínimo tres escenarios automáticos, escritos a partir de sus criterios de aceptación.
2. Quien prueba una historia no es quien hizo su pantalla. HU01: la construye @sguerrero3 y la prueba @EduardVillamilUA. HU02: la construye @fredy-alberto-varonguzman y la prueba @sguerrero3.
3. Se prueba contra el backend real, con unos datos de prueba que siempre son los mismos (sección 6).
4. Lo que no se automatiza se escribe como caso manual, con sus pasos, los datos y el resultado esperado.
5. Cada defecto se registra como un issue con la etiqueta `bug`, asociado a la historia y al milestone del sprint.

## 3. Tipos de prueba

| Tipo | Herramienta | Qué revisa | Cuándo se ejecuta |
|---|---|---|---|
| Automática de punta a punta | Espresso | Recorridos completos del usuario en la app real: abrir la app, elegir el rol, ver la lista, desplazarse y cambiar de sección | Cada vez que se integra código a `develop` y antes del release |
| Manual con casos escritos | Emulador y celular | Situaciones difíciles de automatizar con el backend real: cargando, error de red, lista vacía y rotación de pantalla | Antes de dar por terminada cada historia |
| Manual exploratoria | Emulador y celular | Errores que no previmos: gestos, rotación, interrupciones y distintos tamaños de pantalla | Una sesión de 30 minutos por historia |
| Compatibilidad | Emulador con Android 5.1 y emulador reciente | Que la app se instale, abra y funcione desde Lollipop | Antes del release |

## 4. Cómo se prueba durante el sprint

| Momento | Qué se hace | Quién |
|---|---|---|
| Planeación del sprint | Se definen los criterios de aceptación y los escenarios de cada historia | Todos |
| Antes de programar una pantalla | Se escriben los casos de prueba en el inventario (sección 9) | Quien prueba la historia |
| Mientras se programa | Quien construye prueba a mano su rama y abre el pull request | Quien construye |
| Pull request a `develop` | Un compañero revisa el código y se ejecutan las pruebas Espresso que ya existan | Quien revisa |
| Pruebas de la historia | Se ejecutan todos los casos sobre `develop` y los defectos se registran como issues | Quien prueba |
| Cierre del sprint | Se ejecutan todas las pruebas en Android 5.1 y en el emulador reciente, y se publican los resultados en esta página | Quien prueba |

## 5. Dispositivos

| Dispositivo | Versión de Android | Para qué lo usamos |
|---|---|---|
| Emulador «Lollipop» (Pixel, imagen x86 con Google APIs) | 5.1 (API 22) | Comprobar la versión mínima. |
| Emulador «Reciente» | La más reciente que tengamos instalada | Pruebas del día a día |
| Celular físico (si alguien tiene uno disponible) | La que tenga | Revisar el APK antes del release |

Para que Espresso funcione bien hay que desactivar las animaciones del emulador. En **Opciones de desarrollador** se ponen en «Animación desactivada» la escala de animación de ventana, la escala de animación de transición y la escala de duración de animador.

## 6. Datos de prueba

- El backend corre en el computador de cada uno, en `http://localhost:3000`. El emulador lo ve como `http://10.0.2.2:3000`.
- La base de datos tiene 5 álbumes, que se cargan con el script `scripts/seed-backend.ps1` del repositorio. Hay que ejecutarlo sobre una base vacía.
- En la lista, el primer álbum es **Buscando América** y el último es **Blonde on Blonde**.
- Para volver a los datos iniciales se reinicia el backend con la base vacía y se ejecuta el script otra vez.

## 7. Cuándo se puede empezar a probar y cuándo se termina

| Momento | Condición |
|---|---|
| Empezar a probar una tarea | La tarea ya está en `develop`, la app compila y el backend está encendido con los datos de prueba |
| Historia terminada | Pasan todas las pruebas automáticas, se ejecutaron los casos manuales y no queda ningún defecto abierto de severidad alta o crítica |
| Release aprobado | Todas las pruebas pasan en Android 5.1 y en el emulador reciente, y el APK se instala y abre en un celular |

## 8. Cómo registramos los defectos

Cada defecto es un issue con la etiqueta `bug`, el milestone del sprint y, si aplica, la etiqueta de la historia (`HU01` o `HU02`).

| Severidad | Qué significa | Ejemplo |
|---|---|---|
| Crítica | La app se cierra o no se puede usar la función principal | La app se cierra al abrir el catálogo |
| Alta | Una función no cumple el criterio de aceptación | La lista no muestra el nombre del álbum |
| Media | Funciona, pero con un problema visible | Un texto largo se corta sin puntos suspensivos |
| Baja | Detalle de apariencia | Un margen mal puesto |

Plantilla del issue:

```
Título: [HU01] Resumen corto del defecto
Dónde ocurre: emulador o celular, versión de Android, rama o commit
Pasos para reproducirlo:
1. ...
2. ...
Resultado esperado:
Resultado obtenido:
Severidad: Crítica / Alta / Media / Baja
Caso de prueba relacionado: CP-HU01-xx
Evidencia: captura o video
```

## 9. Inventario de pruebas

En la columna «Tipo», **A** es automática (Espresso) y **M** es manual. El resultado puede ser Pendiente, Pasó o Falló.

### HU01 – Consultar el catálogo de álbumes

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU01-01 | Abrir la app, entrar como Visitante y ver el catálogo | A | Se muestra la lista con al menos un álbum | Pendiente |
| CP-HU01-02 | Ver los datos del primer álbum | A | Aparecen el nombre «Buscando América», su año y su género | Pendiente |
| CP-HU01-03 | Desplazarse hasta el último álbum | A | Al final de la lista se ve «Blonde on Blonde» | Pendiente |
| CP-HU01-04 | Ver la barra de navegación de abajo | A | Aparecen Álbumes, Artistas y Coleccionistas | Pendiente |
| CP-HU01-05 | Ir a otra sección y volver al catálogo | A | Se muestra la otra sección y, al volver, la lista de álbumes | Pendiente |
| CP-HU01-06 | Ver el estado de carga | M | Se ven las tarjetas grises de carga mientras responde el backend | Pendiente |
| CP-HU01-07 | Error de red y reintento | M | Con el backend apagado aparecen el mensaje «No pudimos cargar los álbumes» y el botón Reintentar; con el backend encendido, Reintentar muestra la lista | Pendiente |
| CP-HU01-08 | Catálogo vacío | M | Con la base de datos vacía aparece el mensaje «Aún no hay álbumes» | Pendiente |
| CP-HU01-09 | Rotar la pantalla | M | La lista se mantiene y la app no se cierra | Pendiente |
| CP-HU01-10 | Probar en Android 5.1 (API 22) | M | La app se instala, abre y muestra el catálogo sin errores | Pendiente |
| CP-HU01-11 | Ver el título de la pantalla | A | En la barra de arriba se lee «Álbumes» | Pendiente |

### Pantalla de selección de rol (primera pantalla de la app)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU01-12 | Abrir la app | A | Se ven las opciones Visitante y Coleccionista | Pendiente |
| CP-HU01-13 | Elegir Visitante | A | Se abre el catálogo y la barra de arriba dice «Visitante» | Pendiente |
| CP-HU01-14 | Cambiar de rol desde la barra de arriba | A | Se vuelve a la pantalla de rol y, al elegir Coleccionista, la barra de arriba dice «Coleccionista» | Pendiente |

### HU02 – Consultar el detalle de un álbum (semana 4)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU02-01 | Abrir el detalle desde el catálogo | A | Se muestra el detalle del álbum elegido | Pendiente |
| CP-HU02-02 | Ver los datos del álbum | A | Aparecen el nombre, la descripción, el género, la discográfica y el año | Pendiente |
| CP-HU02-03 | Volver al catálogo | A | Con el botón de atrás se regresa a la lista | Pendiente |
| CP-HU02-04 | Álbum sin tracks | M | Se muestra un mensaje en lugar de la lista de tracks | Pendiente |
| CP-HU02-05 | Error al cargar el detalle | M | Se muestra el error y la opción de reintentar | Pendiente |

## 10. Cómo escribimos las pruebas con Espresso

| Tema | Lo que decidimos |
|---|---|
| Dónde van | En `app/src/androidTest/java/co/edu/uniandes/misw4203/vinilos/` |
| Nombres | Cada clase termina en `E2ETest` (por ejemplo `AlbumCatalogE2ETest`). Cada prueba es una frase en minúsculas con guiones bajos que dice qué se verifica |
| Esperas | La app recibe los datos por internet y tarda un poco. En lugar de pausas fijas, cada verificación se repite hasta que se cumple o pasan 10 segundos (función `waitFor`) |
| Cómo se encuentran los elementos | Por su `id`. Los textos solo se usan para comprobar lo que se ve en pantalla |
| Cómo se ejecutan | Desde Android Studio (clic derecho sobre la clase de prueba) o con `gradlew connectedDebugAndroidTest` y el emulador abierto |
| Dónde queda el reporte | `app/build/reports/androidTests/connected/debug/index.html` |
| Cómo se entra a la app | La app abre en la pantalla de rol, así que las pruebas del catálogo empiezan tocando «Visitante» |

## 11. Riesgos

| Riesgo | Qué hacemos |
|---|---|
| Nadie del equipo había usado Android ni Espresso | Escribimos las pruebas con una misma plantilla y las revisamos en pareja |
| Las pruebas fallan a veces por la red o las animaciones | Usamos siempre los mismos datos de prueba, desactivamos las animaciones y repetimos las verificaciones con `waitFor` |
| El backend no está disponible cuando se prueba | Cada uno lo corre en su computador |
| La app se comporta distinto según la versión de Android | Antes del release se ejecutan todas las pruebas en Android 5.1 y en el emulador reciente |

## 12. Resultados

Esta tabla se actualiza al terminar cada ciclo de pruebas.

| Fecha | Dispositivo | Casos ejecutados | Pasaron | Fallaron | Defectos (issues) |
|---|---|---|---|---|---|
| _pendiente_ | _pendiente_ | _pendiente_ | _pendiente_ | _pendiente_ | _pendiente_ |
