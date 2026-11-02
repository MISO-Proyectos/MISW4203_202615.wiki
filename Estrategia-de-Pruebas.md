# Estrategia de pruebas

**Proyecto Vinilos · Grupo 4 · Iteración 1 (Sprint 1)**
**Responsable de esta página:** @EduardVillamilUA · **Última actualización:** 25 de octubre de 2026

En esta página explicamos qué vamos a probar de la app Vinilos, cómo, cuándo y con qué recursos durante el Sprint 1. La estrategia sigue la estructura que trabajamos en el curso de Pruebas Automatizadas: primero describimos la aplicación, después el contexto (objetivos, tiempo y presupuesto), luego las técnicas, niveles y tipos de prueba (TNT) y por último cómo repartimos el esfuerzo. Al final están el inventario de pruebas, los defectos y los resultados.

Las pruebas no son una fase final: empiezan con el desarrollo y la calidad es responsabilidad de todo el equipo. Por eso una historia solo se da por terminada cuando tiene sus pruebas.

---

## 1. Aplicación bajo pruebas

### 1.1 Nombre y versión

| Dato | Valor |
|---|---|
| Aplicación | Vinilos (app móvil Android) |
| Versión | 1.0.0 (se publica al cerrar el Sprint 1) |
| Sistema con el que se conecta | Backend REST BackVynils, que corre en el computador de cada integrante |
| Versión mínima de Android | 5.0 Lollipop (API 21) |

### 1.2 Descripción

Vinilos es una app para consultar el catálogo de una tienda de discos de vinilo: álbumes, artistas y coleccionistas. Hay dos roles: el visitante, que solo consulta, y el coleccionista, que además podrá agregar álbumes y tracks (eso llega en el Sprint 3). Está hecha en Kotlin con la arquitectura MVVM (la explicamos en [Diseño arquitectónico](Diseno-Arquitectonico)) y toma los datos del backend por una API REST.

### 1.3 Funcionalidades a probar

Las ordenamos por riesgo y valor: primero lo que más usa el usuario y lo que más cosas ponen en riesgo si falla.

| ID | Funcionalidad | Qué permite | Prioridad | Por qué |
|---|---|---|---|---|
| F1 | HU01 – Consultar el catálogo de álbumes | Ver la lista de álbumes con su carátula, nombre, intérprete, género y año, y los estados de carga, vacío y error | Alta | Es la pantalla principal y de ella salen las demás |
| F2 | HU02 – Consultar el detalle de un álbum | Ver la información completa de un álbum (descripción, sello, tracks) | Alta | Es el segundo paso del recorrido del usuario |
| F3 | Selección de rol | Elegir si se entra como visitante o coleccionista y poder cambiarlo desde la barra superior | Media | Es la primera pantalla de la app, pero en este sprint solo se elige y se muestra el rol |
| F4 | Navegación entre secciones | Moverse entre Álbumes, Artistas y Coleccionistas con la barra de abajo | Media | Artistas y Coleccionistas son pantallas provisionales hasta el Sprint 2 |

Las historias HU03 a HU08 no se prueban en este sprint porque todavía no están construidas.

### 1.4 Arquitectura

La app tiene cuatro capas: la pantalla (View), el ViewModel que guarda el estado, el Repository que pide los datos y el Service Adapter que llama a la API REST. El detalle, con los diagramas de paquetes, componentes y clases, está en [Diseño arquitectónico](Diseno-Arquitectonico). Para las pruebas importa que **todo el recorrido pasa por el backend real**: la app no tiene datos propios.

### 1.5 Diagrama de contexto

```mermaid
flowchart LR
    usuario(["Usuario<br/>visitante o coleccionista"])
    subgraph pruebas["Quien prueba"]
        manual["Pruebas manuales<br/>en emulador o celular"]
        espresso["Pruebas Espresso<br/>(automáticas)"]
    end
    app["App Android Vinilos"]
    backend["Backend REST BackVynils<br/>puerto 3000, en cada computador"]
    imagenes["Servidor de imágenes<br/>carátulas de los álbumes"]

    usuario --> app
    manual --> app
    espresso --> app
    app -->|GET /albums y GET /albums/id| backend
    app -->|descarga de carátulas| imagenes
```

### 1.6 Modelo de datos

Estos son los datos que entrega el backend y que usa la app en este sprint.

```mermaid
erDiagram
    ALBUM {
        int id
        string name
        string cover
        date releaseDate
        string description
        string genre
        string recordLabel
    }
    PERFORMER {
        int id
        string name
        string image
    }
    TRACK {
        int id
        string name
        string duration
    }
    ALBUM ||--o{ TRACK : tiene
    ALBUM }o--o{ PERFORMER : interpretado_por
```

El género puede ser Clásica, Salsa, Rock o Folk, y el sello puede ser Sony Music, EMI, Discos Fuentes, Elektra o Fania Records.

### 1.7 Modelo de la interfaz

El diseño de las pantallas está en el prototipo de Figma, que enlazamos en la página [Inception](Inception):

- [Prototipo navegable](https://www.figma.com/proto/2SB7UOJsutnaDdyNXuaLYA/Vinilos?node-id=27-2&t=Kmreia54UmgwcOWJ-1&scaling=scale-down&content-scaling=fixed&page-id=0%3A1&starting-point-node-id=27%3A2)
- [Archivo de diseño en Figma](https://www.figma.com/design/2SB7UOJsutnaDdyNXuaLYA/Vinilos)

| Pantalla | Estados que se prueban |
|---|---|
| Selección de rol | Entrar como visitante, entrar como coleccionista y volver a elegir el rol |
| Catálogo de álbumes (HU01) | Cargando, lista, vacío y error con reintento |
| Detalle de álbum (HU02) | Cargando, datos completos, sin tracks y error |
| Artistas y Coleccionistas (provisionales) | Se muestra el aviso «Disponible en el Sprint 2» |

---

## 2. Contexto de la estrategia

### 2.1 Objetivos

| ID | Objetivo | Cómo lo medimos | Fecha |
|---|---|---|---|
| OBJ-01 | Comprobar que F1 y F2 cumplen sus criterios de aceptación | Cada criterio tiene al menos un caso de prueba y se ejecutan todos. Cada historia tiene mínimo 3 escenarios automáticos | F1: 25 de octubre. F2: 1 de noviembre |
| OBJ-02 | Encontrar los defectos pronto y tenerlos controlados al cerrar el sprint | Todo defecto se registra como issue `bug`. Al cerrar el sprint no queda ninguno abierto de severidad alta o crítica | 1 de noviembre |
| OBJ-03 | Que ninguna funcionalidad quede sin probar | La tabla de trazabilidad (sección 10.4) relaciona el 100 % de las funcionalidades con casos de prueba | 25 de octubre |
| OBJ-04 | Comprobar que la app funciona desde la versión mínima de Android | Todos los casos pasan en un emulador con Android 5.1 (API 22) y en uno reciente | 1 de noviembre |

Estos objetivos hablan del resultado que buscamos (que las historias funcionen, que los defectos se controlen y que no falte nada por probar). Las herramientas que usamos para lograrlos son decisiones que explicamos más abajo.

### 2.2 Duración

| Dato | Valor |
|---|---|
| Inicio | 19 de octubre de 2026 (reunión de planeación del Sprint 1) |
| Fin | 1 de noviembre de 2026 |
| Duración | 2 semanas |
| Primera entrega parcial | 25 de octubre de 2026, 11:59 p. m. (HU01 y esta estrategia) |

Las pruebas siguen el ritmo del sprint: en la semana 3 probamos la HU01 y en la semana 4 la HU02 y el cierre.

### 2.3 Presupuesto de pruebas

#### Recursos humanos

| Integrante | Qué hace en las pruebas | Horas de pruebas en el sprint |
|---|---|---|
| @EduardVillamilUA | Responsable de la estrategia. Prueba la HU01 (casos manuales y escenarios Espresso) | 8 (3 de la estrategia y 5 de HU01-T5) |
| @sguerrero3 | Prueba la HU02 y revisa el catálogo antes de cada entrega | 4 (HU02-T3) |
| @fredy-alberto-varonguzman | Prueba manualmente sus ramas y revisa los pull requests; ayuda a interpretar los fallos de arquitectura | Dentro de sus tareas |
| @jframirezp | Prueba manualmente sus ramas y revisa los pull requests; prepara el README para que cualquiera pueda correr la app | Dentro de sus tareas |

Ninguno del equipo había hecho antes pruebas en Android ni con Espresso. Para compensarlo escribimos las pruebas con una plantilla común y las revisamos en pareja.

| Dato | Valor |
|---|---|
| Horas planeadas del sprint | 53 (más unas 3 de la pantalla de rol, que va dentro de la configuración base) |
| Horas de pruebas dedicadas | 12 (cerca del 23 % del sprint) |
| Horas de prueba dentro de las tareas de desarrollo | Cada tarea incluye probar a mano la rama antes del pull request |

#### Recursos computacionales

| Recurso | Para qué lo usamos |
|---|---|
| 4 computadores personales con Windows | Android Studio, el backend y los emuladores |
| Emulador «Lollipop» (Pixel, Android 5.1, API 22) | Comprobar la versión mínima |
| Emulador «Reciente» (el Android más nuevo que tengamos instalado) | Pruebas del día a día |
| Celular físico (si alguien tiene uno) | Revisar el APK antes del release |
| Android Studio y Espresso | Ejecutar las pruebas automáticas |
| GitHub (repositorio, tablero y wiki) | Código, defectos, resultados y documentación |
| Grabador de pantalla del sistema (barra de juegos de Windows) y el botón de captura del emulador | Evidencia de las pruebas manuales |

Todo el software que usamos es gratuito. No hace falta ningún servidor: el backend corre en el computador de cada uno.

#### Restricciones

- Android Studio, el emulador y el backend usan bastante memoria al mismo tiempo. Si el computador no alcanza, se cierra uno de los emuladores.
- El backend no tiene autenticación y guarda los datos en el propio computador. Al arrancar con la base vacía carga cuatro álbumes por defecto. Antes de cada ciclo de pruebas se recrea la base para partir siempre de esos mismos datos, porque si no los resultados cambian.
- Las pruebas de Espresso solo pueden correr con un emulador abierto a la vez.
- El tiempo es corto: cada uno tiene pocas horas por semana, así que priorizamos lo que más riesgo tiene.

#### Servicios externos

En este sprint no contratamos ningún servicio ni persona externa.

#### Resumen del presupuesto

| Concepto | Detalle | Costo en dinero |
|---|---|---|
| Horas del equipo | 12 horas de pruebas dedicadas, más las incluidas en cada tarea | Es tiempo propio, sin pago |
| Recursos computacionales | Computadores propios, emuladores y herramientas gratuitas | $0 |
| Servicios externos | Ninguno | $0 |
| **Total** | | **$0** |

---

## 3. Técnicas, niveles y tipos de prueba (TNT)

| Nivel | Tipo | Técnica | Objetivo |
|---|---|---|---|
| Sistema | Funcional, caja negra, exploratoria | Prueba manual exploratoria con un objetivo escrito (30 minutos por historia) | OBJ-01 y OBJ-02: encontrar errores que no previmos (gestos, rotación, interrupciones) |
| Sistema | Funcional, caja negra | Casos manuales escritos para los estados de la pantalla: cargando, error, vacío y rotación | OBJ-01: verificar lo que es difícil de automatizar con el backend real |
| Sistema | Funcional, caja negra, regresión | Pruebas E2E automáticas con Espresso | OBJ-01 y OBJ-02: repetir los recorridos principales cada vez que se integra código |
| Sistema | No funcional, compatibilidad | Ejecución de los mismos casos en Android 5.1 y en un emulador reciente | OBJ-04 |
| Aceptación | Funcional, caja negra | Revisión de cada historia contra sus criterios de aceptación, hecha por quien no la construyó | OBJ-01 y OBJ-03 |

**Qué dejamos para otras iteraciones.** En este sprint no hacemos pruebas unitarias ni de integración, ni pruebas de rendimiento o seguridad. Las pruebas unitarias son las más rápidas y baratas, así que las vamos a agregar en las siguientes iteraciones, empezando por los ViewModel y los Repository.

### Por qué elegimos estas técnicas

1. **Exploratoria:** nadie en el equipo conoce a fondo el comportamiento de la app en Android, así que explorar primero nos ayuda a entender qué puede fallar antes de automatizar.
2. **Casos manuales escritos:** estados como «sin conexión» o «base de datos vacía» dependen de apagar el backend o vaciarlo, y eso es más fácil y confiable de hacer a mano.
3. **Espresso:** automatiza los recorridos más importantes (abrir la app, elegir el rol, ver la lista, ir a otra sección). Nos avisa si un cambio rompe algo que ya funcionaba.
4. **Compatibilidad:** Uniandes prueba la app desde Lollipop. Si solo probáramos en un emulador reciente, podríamos no darnos cuenta de errores que solo ocurren en Android 5.

---

## 4. Distribución del esfuerzo

### 4.1 Cómo repartimos el esfuerzo

- **Priorizamos por riesgo y valor.** Primero la lista de álbumes y su detalle (F1 y F2), después la selección de rol y la navegación (F3 y F4). No probamos todo con la misma profundidad.
- **Pocas pruebas costosas y bien elegidas.** Las pruebas automáticas de pantalla (Espresso) son las más lentas y se rompen más fácil cuando cambia el diseño. Por eso las limitamos a los recorridos principales (mínimo 3 por historia) y dejamos los casos raros a los manuales.
- **Más pruebas unitarias después.** Cuando entren a la estrategia (siguientes iteraciones), serán la base: muchas, rápidas y baratas.
- **Probar es parte de terminar.** Una historia no está terminada si no pasó sus pruebas. Si una prueba no alcanza a quedar lista, se crea un issue de deuda técnica con prioridad alta y se resuelve en los días siguientes.

### 4.2 Cronograma de actividades

| Semana | Actividad principal | Responsables | TNT relacionado | Recursos |
|---|---|---|---|---|
| 3 (19–25 oct.) | Estrategia de pruebas en la wiki, datos de prueba del backend e inventario de casos de la HU01 | Eduard | Todos | Computador, GitHub |
| 3 (19–25 oct.) | Prueba manual de cada rama antes de su pull request y revisión cruzada | Todos | Casos manuales | Emulador reciente |
| 3 (19–25 oct.) | Casos manuales y escenarios Espresso de la HU01 (HU01-T5) | Eduard | Manual y Espresso | Emuladores, Android Studio |
| 4 (26 oct.–1 nov.) | Casos manuales y escenarios Espresso de la HU02 (HU02-T3) | Sebastián | Manual y Espresso | Emuladores, Android Studio |
| 4 (26 oct.–1 nov.) | Pruebas exploratorias de HU01 y HU02 y verificación de los criterios de aceptación | Eduard y Sebastián | Exploratoria y aceptación | Emulador, celular |
| 4 (26 oct.–1 nov.) | Ejecución completa en Android 5.1 y en el emulador reciente; reporte de defectos como issues | Eduard y Sebastián | Compatibilidad | Emuladores |
| 4 (26 oct.–1 nov.) | Resultados en esta página, APK y release `v1.0.0` | Todos | Aceptación | GitHub |

### 4.3 Horas de pruebas por integrante

| Actividad | Eduard | Sebastián | Total |
|---|---|---|---|
| Documentación (estrategia y resultados) | 3 h | – | 3 h |
| Diseño y ejecución de pruebas | 5 h | 4 h | 9 h |
| **Total** | **8 h** | **4 h** | **12 h** |

---

## 5. Cómo probamos durante el sprint

| Momento | Qué se hace | Quién |
|---|---|---|
| Planeación | Se definen los criterios de aceptación y los escenarios de cada historia | Todos |
| Antes de programar una pantalla | Se escriben los casos de prueba en el inventario | Quien prueba la historia |
| Mientras se programa | Quien construye prueba a mano su rama antes de abrir el pull request | Quien construye |
| Pull request a `develop` | Un compañero revisa el código y se ejecutan las pruebas Espresso que ya existan | Quien revisa |
| Pruebas de la historia | Se ejecutan todos los casos sobre `develop` y los defectos se registran como issues | Quien prueba |
| Cierre del sprint | Se ejecutan todos los casos en Android 5.1 y en el emulador reciente, y se publican los resultados | Quien prueba |

Reglas del equipo:

1. Quien prueba una historia no es quien hizo su pantalla. HU01: la construye @sguerrero3 y la prueba @EduardVillamilUA. HU02: la construye @fredy-alberto-varonguzman y la prueba @sguerrero3.
2. Se prueba contra el backend real, con datos de prueba que siempre son los mismos.
3. Lo que no se automatiza se escribe como caso manual, con pasos, datos y resultado esperado.
4. Cada defecto es un issue con la etiqueta `bug`, asociado a la historia y al milestone del sprint.

## 6. Dispositivos

| Dispositivo | Versión de Android | Para qué lo usamos |
|---|---|---|
| Emulador «Lollipop» (Pixel, imagen x86 con Google APIs) | 5.1 (API 22) | Comprobar la versión mínima |
| Emulador «Reciente» (Pixel) | 17 (API 37) | Pruebas del día a día |
| Celular físico (si alguien tiene uno) | La que tenga | Revisar el APK antes del release |

Para que Espresso funcione bien hay que desactivar las animaciones del emulador. En **Opciones de desarrollador** se ponen en «Animación desactivada» la escala de animación de ventana, la escala de animación de transición y la escala de duración de animador.

## 7. Datos de prueba

- El backend corre en el computador de cada uno, en `http://localhost:3000`. El emulador lo ve como `http://10.0.2.2:3000`.
- El backend BackVynils, tal como nos lo entregaron, ya trae los datos de prueba: al arrancar con la base nueva ejecuta la migración `DataSetup` y carga cuatro álbumes: **Buscando América**, **Poeta del pueblo**, **A Night at the Opera** y **A Day at the Races**. Esos cuatro son los datos de las pruebas; no se agregan datos a mano ni se usa ningún script nuestro.
- En la lista, el primer álbum es **Buscando América** (Salsa, 1984) y el último es **A Day at the Races**.
- Si la base no tiene esos datos (por ejemplo, porque se vació para una prueba), se recargan con el script original del backend, `sql/data.sql`. Ese script borra los datos y vuelve a insertar los mismos cuatro álbumes, así que se puede ejecutar las veces que haga falta. Desde la carpeta `BackVynils`, con el backend arriba:

```
docker cp sql/data.sql backvynils-db-1:/tmp/data.sql
docker exec backvynils-db-1 psql -U postgres -d vinyls -f /tmp/data.sql
```

- Para el caso de catálogo vacío se ejecuta `docker exec backvynils-db-1 psql -U postgres -d vinyls -c "TRUNCATE album CASCADE;"` y, al terminar la prueba, se recargan los datos con `sql/data.sql`.

## 8. Cuándo se puede empezar a probar y cuándo se termina

| Momento | Condición |
|---|---|
| Empezar a probar una tarea | La tarea ya está en `develop`, la app compila y el backend está encendido con los cuatro álbumes por defecto |
| Historia terminada | Pasan todas las pruebas automáticas, se ejecutaron los casos manuales y no queda ningún defecto abierto de severidad alta o crítica |
| Release aprobado | Todas las pruebas pasan en Android 5.1 y en el emulador reciente, y el APK se instala y abre en un celular |

## 9. Cómo registramos los defectos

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

## 10. Inventario de pruebas

En la columna «Tipo», **A** es automática (Espresso) y **M** es manual. El resultado puede ser Pendiente, Pasó o Falló, y entre paréntesis va la versión de Android en la que se probó. Las capturas están en el apartado 13.2.

### 10.1 HU01 – Consultar el catálogo de álbumes

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU01-01 | Abrir la app, entrar como Visitante y ver el catálogo | A | Se muestra la lista con al menos un álbum | Pasó (API 22 y 37) |
| CP-HU01-02 | Ver los datos del primer álbum | A | Aparecen el nombre «Buscando América», su género y su año | Pasó (API 22 y 37) |
| CP-HU01-03 | Desplazarse hasta el último álbum | A | Al final de la lista se ve «A Day at the Races» | Pasó (API 22 y 37) |
| CP-HU01-04 | Ver la barra de navegación de abajo | A | Aparecen Álbumes, Artistas y Coleccionistas | Pasó (API 22 y 37) |
| CP-HU01-05 | Ir a otra sección y volver al catálogo | A | Se muestra la otra sección y, al volver, la lista de álbumes | Pasó (API 22 y 37) |
| CP-HU01-06 | Ver el estado de carga | M | Se ve el indicador de carga mientras responde el backend | Pasó (API 22 y 37) |
| CP-HU01-07 | Error de red y reintento | M | Con el backend apagado aparecen el mensaje «No pudimos cargar los álbumes» y el botón Reintentar; con el backend encendido, Reintentar muestra la lista | Pasó (API 22 y 37) |
| CP-HU01-08 | Catálogo vacío | M | Con la base de datos vacía aparece el mensaje «Aún no hay álbumes» | Pasó (API 22 y 37) |
| CP-HU01-09 | Rotar la pantalla | M | La lista se mantiene y la app no se cierra | Pasó (API 22 y 37) |
| CP-HU01-10 | Probar en Android 5.1 (API 22) | M | La app se instala, abre y muestra el catálogo sin errores | Pasó (API 22) |
| CP-HU01-11 | Ver el título de la pantalla | A | En la barra de arriba se lee «Álbumes» | Pasó (API 22 y 37) |

### 10.2 Selección de rol (primera pantalla de la app)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU01-12 | Abrir la app | A | Se ven las opciones Visitante y Coleccionista | Pasó (API 22 y 37) |
| CP-HU01-13 | Elegir Visitante | A | Se abre el catálogo y la barra de arriba dice «Visitante» | Pasó (API 22 y 37) |
| CP-HU01-14 | Cambiar de rol desde la barra de arriba | A | Se vuelve a la pantalla de rol y, al elegir Coleccionista, la barra de arriba dice «Coleccionista» | Pasó (API 22 y 37) |

### 10.3 HU02 – Consultar el detalle de un álbum (semana 4)

| ID | Qué se prueba | Tipo | Resultado esperado | Resultado |
|---|---|---|---|---|
| CP-HU02-01 | Abrir el detalle desde el catálogo | A | Se muestra el detalle del álbum elegido | Pasó (API 22 y 37) |
| CP-HU02-02 | Ver los datos del álbum | A | Aparecen el nombre, la descripción, el género, la discográfica y el año | Pasó (API 22 y 37) |
| CP-HU02-03 | Volver al catálogo | A | Con el botón de atrás se regresa a la lista | Pasó (API 22 y 37) |
| CP-HU02-04 | Álbum sin tracks | M | «Poeta del pueblo» muestra «0 canciones» y el mensaje «Este álbum todavía no tiene canciones.» en lugar de la lista | Pasó (API 22 y 37) |
| CP-HU02-05 | Error al cargar el detalle | M | Se muestra el título «No pudimos cargar el álbum», el mensaje y el botón Reintentar; con el backend encendido, Reintentar muestra el detalle | Pasó (API 22 y 37) |
| CP-HU02-06 | Ver los tracks del álbum | A | «Buscando América» muestra «2 canciones» con «Decisiones» (05:05) y «Desapariciones» (06:29) | Pasó (API 22 y 37) |
| CP-HU02-07 | Ver los comentarios del álbum | A | «Buscando América» muestra el contador «1» y el comentario «The most relevant album of Ruben Blades» | Pasó (API 22 y 37) |
| CP-HU02-08 | Rotar la pantalla del detalle | M | El detalle se mantiene y la app no se cierra | Pasó (API 22 y 37) |

### 10.4 Trazabilidad: funcionalidades y casos de prueba

| Funcionalidad | Casos de prueba | Objetivo |
|---|---|---|
| F1 – Catálogo de álbumes | CP-HU01-01 a CP-HU01-03, CP-HU01-06 a CP-HU01-11 | OBJ-01, OBJ-04 |
| F2 – Detalle de álbum | CP-HU02-01 a CP-HU02-08 | OBJ-01, OBJ-04 |
| F3 – Selección de rol | CP-HU01-12 a CP-HU01-14 | OBJ-01 |
| F4 – Navegación entre secciones | CP-HU01-04, CP-HU01-05 | OBJ-01 |

## 11. Cómo escribimos las pruebas con Espresso

| Tema | Lo que decidimos |
|---|---|
| Dónde van | En `app/src/androidTest/java/co/edu/uniandes/misw4203/vinilos/` |
| Nombres | Cada clase termina en `E2ETest` (por ejemplo `AlbumCatalogE2ETest`). Cada prueba es una frase en minúsculas con guiones bajos que dice qué se verifica |
| Esperas | La app recibe los datos por internet y tarda un poco. En lugar de pausas fijas, cada verificación se repite hasta que se cumple o pasan 10 segundos (función `waitFor`) |
| Cómo se encuentran los elementos | Por su `id`. Los textos solo se usan para comprobar lo que se ve en pantalla |
| Cómo se ejecutan | Desde Android Studio (clic derecho sobre la clase de prueba) o con `gradlew connectedDebugAndroidTest` y el emulador abierto |
| Dónde queda el reporte | `app/build/reports/androidTests/connected/debug/index.html` |
| Cómo se entra a la app | La app abre en la pantalla de rol, así que las pruebas del catálogo empiezan tocando «Visitante». En Android 17 las pruebas conceden antes el permiso de red local para que el diálogo del sistema no tape la pantalla |

## 12. Riesgos

| Riesgo | Qué hacemos |
|---|---|
| Nadie del equipo había usado Android ni Espresso | Escribimos las pruebas con una misma plantilla y las revisamos en pareja |
| En Android 17 (API 37) la app no llega al backend y el catálogo queda cargando hasta mostrar el error | A partir de la API 37 la conexión a la red local (10.0.2.2) exige el permiso `ACCESS_LOCAL_NETWORK`. La app lo declara y lo pide al abrir, y los Espresso lo conceden antes de iniciar con `GrantPermissionRule` |
| Las pruebas fallan a veces por la red o las animaciones | Usamos siempre los mismos datos de prueba, desactivamos las animaciones y repetimos las verificaciones con `waitFor` |
| El backend no está disponible cuando se prueba | Cada uno lo corre en su computador |
| La app se comporta distinto según la versión de Android | Antes del release se ejecutan todas las pruebas en Android 5.1 y en el emulador reciente |
| Poco tiempo disponible por integrante | Priorizamos F1 y F2; si una prueba no alcanza, se crea un issue de deuda técnica con prioridad alta |
| Si cambia el diseño de una pantalla, se rompen las pruebas automáticas | Las limitamos a los recorridos principales y buscamos los elementos por `id` |

## 13. Resultados

Esta tabla se actualiza al terminar cada ciclo de pruebas.

| Fecha | Dispositivo | Casos ejecutados | Pasaron | Fallaron | Defectos (issues) |
|---|---|---|---|---|---|
| 1 de noviembre de 2026 | Emulador Lollipop-22 (Android 5.1, API 22) | 14 (CP-HU01-01 a CP-HU01-14) | 14 | 0 | Ninguno abierto. Los errores que salieron antes están cerrados: #44, #45 y #51 |
| 1 de noviembre de 2026 | Emulador Reciente (Android 17, API 37) | 13 (todos menos CP-HU01-10, que es solo de Android 5.1) | 13 | 0 | Ninguno abierto. Los errores que salieron antes están cerrados: #44, #45 y #51 |
| 1 de noviembre de 2026 | Emulador Lollipop-22 (Android 5.1, API 22), HU02 | 8 (CP-HU02-01 a CP-HU02-08) | 8 | 0 | Ninguno abierto. Los errores que salieron antes están cerrados: #44, #45 y #51 |
| 1 de noviembre de 2026 | Emulador Reciente (Android 17, API 37), HU02 | 8 (CP-HU02-01 a CP-HU02-08) | 8 | 0 | Ninguno abierto. Los errores que salieron antes están cerrados: #44, #45 y #51 |

Las pruebas se hicieron con el backend BackVynils recién levantado, con los cuatro álbumes que trae por defecto, y con las animaciones del emulador desactivadas. Los casos automáticos (CP-HU01-01 a 05 y 11 a 14) corresponden a los 9 escenarios de Espresso, más la prueba de ejemplo que crea Android Studio, para un total de 10 pruebas por emulador, todas en verde. Los casos manuales (CP-HU01-06 a 10) los ejecutamos a mano en cada emulador.

### 13.1 Hallazgos durante la ejecución

Antes de este ciclo aparecieron dos problemas que corregimos en el código y que quedaron resueltos (issues #44 y #45, ya cerrados):

| Hallazgo | Qué pasaba | Qué hicimos |
|---|---|---|
| Android 17 no deja llegar al backend | En el emulador con API 37 el catálogo se quedaba cargando y a los 15 segundos mostraba el error. Desde esa versión conectarse a la red local (`10.0.2.2`) exige el permiso `ACCESS_LOCAL_NETWORK` | La app lo declara y lo pide al abrir (en la captura del apartado 13.2 se ve el diálogo). Los Espresso lo conceden antes de empezar |
| La app fallaba al cerrar la pantalla del catálogo | Al destruirse la actividad, Glide lanzaba una excepción y se caía la prueba de navegar y volver (CP-HU01-05) | Se cambió la forma de cancelar la carga de las carátulas en `AlbumAdapter` |

Al revisar a mano el detalle de un álbum (HU02) en los dos emuladores encontramos un tercer punto, que también quedó corregido (issue #51, cerrado):

| Hallazgo | Qué pasaba | Qué hicimos |
|---|---|---|
| El error del detalle no se parecía al prototipo | Con el backend apagado, el detalle mostraba el ícono del disco y solo el mensaje técnico, sin el título «No pudimos cargar el álbum» ni la nube tachada que trae el prototipo | Se cambió el ícono por la nube tachada y se añadió el título, igual que en el catálogo |

Además, `lintDebug` marcaba un error por usar `android:accessibilityHeading` (API 28) en un estilo del detalle, aunque no afectaba a Android 5.1; se resolvió indicando `tools:targetApi="28"`.

Otras observaciones de este ciclo:

- En Android 5.1 el mensaje de error con el backend apagado tarda unos 17 segundos en aparecer; en Android 17 aparece en pocos segundos. Los dos muestran el mensaje correcto y el botón Reintentar.
- En el emulador con API 37 los cuatro álbumes caben en la pantalla, así que CP-HU01-03 se comprueba viendo que «A Day at the Races» aparece en la lista sin desplazarse.
- En el primer arranque del emulador con API 37 apareció un aviso del sistema («System UI isn't responding») que tapó la app y hizo fallar las pruebas. No es un problema de la app; se cierra con «Wait» y se repiten las pruebas.

### 13.2 Capturas de pantalla

| Caso | Android 5.1 (API 22) | Android 17 (API 37) |
|---|---|---|
| Espresso en Android Studio: `AlbumCatalogE2ETest` (6 de 6) | ![](imagenes/espresso-verde-api22-catalogo.png) | ![](imagenes/espresso-verde-api37-catalogo.png) |
| Espresso en Android Studio: `RoleSelectionE2ETest` (3 de 3) | ![](imagenes/espresso-verde-api22-rol.png) | ![](imagenes/espresso-verde-api37-rol.png) |
| Espresso en Android Studio: `AlbumDetailE2ETest` (7 de 7) | <img width="400" height="200"  src="https://github.com/user-attachments/assets/ccb1c514-a478-453e-ad2c-1604e0edfb5a" />| Ver el resultado por prueba en el apartado 13.3 |
| CP-HU01-12: pantalla de rol | ![](imagenes/cp-hu01-12-pantalla-rol-api22.png) | ![](imagenes/cp-hu01-12-pantalla-rol-api37.png) |
| Permiso de red local (solo API 37) | No aplica | ![](imagenes/cp-hu01-permiso-red-local-api37.png) |
| CP-HU01-06: estado de carga | ![](imagenes/cp-hu01-06-carga-api22.png) | ![](imagenes/cp-hu01-06-carga-api37.png) |
| CP-HU01-01, 02 y 03: lista de álbumes | ![](imagenes/cp-hu01-01-lista-api22.png) | ![](imagenes/cp-hu01-01-lista-api37.png) |
| CP-HU01-07: error con el backend apagado | ![](imagenes/cp-hu01-07-error-api22.png) | ![](imagenes/cp-hu01-07-error-api37.png) |
| CP-HU01-07: lista después de Reintentar | ![](imagenes/cp-hu01-07-reintento-api22.png) | ![](imagenes/cp-hu01-07-reintento-api37.png) |
| CP-HU01-08: catálogo vacío | ![](imagenes/cp-hu01-08-vacio-api22.png) | ![](imagenes/cp-hu01-08-vacio-api37.png) |
| CP-HU01-09: pantalla rotada | ![](imagenes/cp-hu01-09-rotacion-api22.png) | ![](imagenes/cp-hu01-09-rotacion-api37.png) |
| CP-HU02-01 y 02: detalle completo | ![](imagenes/cp-hu02-01-detalle-api22.png) | ![](imagenes/cp-hu02-01-detalle-api37.png) |
| CP-HU02-04: álbum sin tracks | ![](imagenes/cp-hu02-04-sin-tracks-api22.png) | ![](imagenes/cp-hu02-04-sin-tracks-api37.png) |
| CP-HU02-05: error con el backend apagado | ![](imagenes/cp-hu02-05-error-api22.png) | ![](imagenes/cp-hu02-05-error-api37.png) |
| CP-HU02-05: detalle después de Reintentar | ![](imagenes/cp-hu02-05-reintento-api22.png) | ![](imagenes/cp-hu02-05-reintento-api37.png) |
| CP-HU02-06 y 07: tracks y comentarios | ![](imagenes/cp-hu02-07-comentarios-api22.png) | ![](imagenes/cp-hu02-07-comentarios-api37.png) |
| CP-HU02-08: pantalla rotada | ![](imagenes/cp-hu02-08-rotacion-api22.png) | ![](imagenes/cp-hu02-08-rotacion-api37.png) |

### 13.3 Resultado de cada prueba de Espresso

El 1 de noviembre de 2026 se ejecutó toda la suite (`connectedDebugAndroidTest`) sobre `develop` después de integrar el último pull request, con el backend recién levantado y los cuatro álbumes por defecto. Pasaron las 17 pruebas en cada emulador: 9 de la HU01, 7 de la HU02 y la prueba de ejemplo que crea Android Studio. El reporte de cada una está en `app/build/reports/androidTests/connected/debug/index.html`.

| Clase | Prueba | Caso | Android 5.1 (API 22) | Android 17 (API 37) |
|---|---|---|---|---|
| AlbumCatalogE2ETest | catalogo_muestra_la_lista_de_albumes | CP-HU01-01 | Pasó | Pasó |
| AlbumCatalogE2ETest | catalogo_muestra_los_datos_del_primer_album | CP-HU01-02 | Pasó | Pasó |
| AlbumCatalogE2ETest | catalogo_permite_llegar_al_ultimo_album | CP-HU01-03 | Pasó | Pasó |
| AlbumCatalogE2ETest | barra_inferior_muestra_las_tres_secciones | CP-HU01-04 | Pasó | Pasó |
| AlbumCatalogE2ETest | se_puede_navegar_a_otra_seccion_y_volver_al_catalogo | CP-HU01-05 | Pasó | Pasó |
| AlbumCatalogE2ETest | catalogo_muestra_el_titulo_de_la_pantalla | CP-HU01-11 | Pasó | Pasó |
| RoleSelectionE2ETest | la_app_abre_en_la_pantalla_de_rol_con_las_dos_opciones | CP-HU01-12 | Pasó | Pasó |
| RoleSelectionE2ETest | elegir_visitante_lleva_al_catalogo_y_muestra_el_rol | CP-HU01-13 | Pasó | Pasó |
| RoleSelectionE2ETest | se_puede_cambiar_de_rol_desde_la_barra_superior | CP-HU01-14 | Pasó | Pasó |
| AlbumDetailE2ETest | el_detalle_se_abre_desde_el_catalogo | CP-HU02-01 | Pasó | Pasó |
| AlbumDetailE2ETest | el_detalle_muestra_los_datos_del_album | CP-HU02-02 | Pasó | Pasó |
| AlbumDetailE2ETest | el_boton_atras_regresa_al_catalogo | CP-HU02-03 | Pasó | Pasó |
| AlbumDetailE2ETest | la_flecha_de_la_barra_regresa_al_catalogo | CP-HU02-03 | Pasó | Pasó |
| AlbumDetailE2ETest | el_detalle_de_un_album_sin_tracks_muestra_un_mensaje | CP-HU02-04 | Pasó | Pasó |
| AlbumDetailE2ETest | el_detalle_muestra_los_tracks_del_album | CP-HU02-06 | Pasó | Pasó |
| AlbumDetailE2ETest | el_detalle_muestra_los_comentarios_del_album | CP-HU02-07 | Pasó | Pasó |
| ExampleInstrumentedTest | useAppContext | (plantilla de Android Studio) | Pasó | Pasó |

Los casos manuales de la HU02 (CP-HU02-04, CP-HU02-05 y CP-HU02-08) también se ejecutaron en los dos emuladores. Una observación en Android 5.1: la carátula de «Poeta del pueblo» no carga y se ve el disco gris de respaldo, porque ese servidor de imágenes usa HTTPS y los certificados de Android 5.1 no lo aceptan. Es el comportamiento previsto para ese caso y no afecta a la información del álbum.
