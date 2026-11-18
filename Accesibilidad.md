# Accesibilidad · Análisis de la app

**Proyecto Vinilos · Grupo 4 · Iteración 3** · **Última actualización:** ✏️

Reporte del análisis de accesibilidad de todas las vistas de la app (HU01 a HU11, selección de rol y navegación). Cada vista la revisó quien implementó la historia. Issue de la actividad: #95

## 1. Criterios revisados

| ID | Criterio | Referencia |
|---|---|---|
| A11Y-C1 | Imágenes e íconos con descripción, o marcados como decorativos | ✏️ |
| A11Y-C2 | Campos con etiqueta y errores anunciados | ✏️ |
| A11Y-C3 | Áreas táctiles de mínimo 48 dp | ✏️ |
| A11Y-C4 | Contraste de texto de mínimo 4.5:1 | ✏️ |
| A11Y-C5 | Textos en `sp` y fuente grande sin cortes | ✏️ |
| A11Y-C6 | Títulos como encabezado y orden de lectura correcto | ✏️ |
| A11Y-C7 | Estados de carga, error y éxito anunciados | ✏️ |
| ✏️ | | |

## 2. Herramientas

| Herramienta | Versión | Dispositivo | Para qué |
|---|---|---|---|
| Accessibility Scanner | ✏️ | ✏️ | ✏️ |
| TalkBack | ✏️ | ✏️ | ✏️ |
| Android Lint (categoría *Accessibility*) | ✏️ | – | ✏️ |
| ✏️ | | | |

## 3. Resultados del Accessibility Scanner por vista

| Vista | Historia | Responsable | Sugerencias antes | Corregidas | Pendientes (justificadas) | Captura antes | Captura después | Issue |
|---|---|---|---|---|---|---|---|---|
| Selección de rol | – | ✏️ | | | | | | |
| Catálogo de álbumes (visitante y coleccionista) | HU01 | ✏️ | | | | | | |
| Detalle de álbum (visitante y coleccionista) | HU02 | ✏️ | | | | | | |
| Listado de artistas | HU03 | ✏️ | | | | | | |
| Detalle de artista | HU04 | ✏️ | | | | | | |
| Listado de coleccionistas | HU05 | ✏️ | | | | | | |
| Detalle de coleccionista | HU06 | ✏️ | | | | | | |
| Crear álbum | HU07 | ✏️ | | | | | | |
| Agregar track | HU08 | ✏️ | | | | | | |
| Comentar álbum | HU09 | ✏️ | | | | | | |
| Agregar a favoritos | HU10 | ✏️ | | | | | | |
| Agregar a colección | HU11 | ✏️ | | | | | | |
| **Total** | | | | | | | | |

## 4. Hallazgos y correcciones

| ID | Vista | Criterio | Hallazgo | Corrección | Archivo | Responsable | PR |
|---|---|---|---|---|---|---|---|
| A11Y-01 | ✏️ | | | | | | |

## 5. Recorrido con TalkBack

| Flujo | Historia | Dispositivo | ¿Se completa solo con TalkBack? | Observaciones | Responsable |
|---|---|---|---|---|---|
| Elegir rol y ver el catálogo | HU01 | | | | |
| Abrir el detalle de un álbum | HU02 | | | | |
| Ver artistas y abrir uno | HU03, HU04 | | | | |
| Ver coleccionistas y abrir uno | HU05, HU06 | | | | |
| Crear un álbum | HU07 | | | | |
| Agregar un track | HU08 | | | | |
| Comentar un álbum | HU09 | | | | |
| Agregar un artista a favoritos | HU10 | | | | |
| Agregar un álbum a una colección | HU11 | | | | |

## 6. Buenas prácticas aplicadas por historia

| Criterio | Rol | HU01 | HU02 | HU03 | HU04 | HU05 | HU06 | HU07 | HU08 | HU09 | HU10 | HU11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A11Y-C1 Descripciones | | | | | | | | | | | | |
| A11Y-C2 Etiquetas de campos | – | – | – | – | – | – | – | | | | | |
| A11Y-C3 Áreas táctiles | | | | | | | | | | | | |
| A11Y-C4 Contraste | | | | | | | | | | | | |
| A11Y-C5 Texto escalable | | | | | | | | | | | | |
| A11Y-C6 Encabezados y orden | | | | | | | | | | | | |
| A11Y-C7 Estados anunciados | | | | | | | | | | | | |

## 7. Defectos de accesibilidad reportados

| Issue | Vista | Severidad | Estado | PR que lo corrige |
|---|---|---|---|---|
| ✏️ | | | | |

## 8. Conclusiones

✏️

## 9. Capturas

✏️
