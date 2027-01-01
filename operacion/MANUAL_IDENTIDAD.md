# Manual de identidad · WAR ROOM TERMINAL

**Solo lectura durante los cortes.** El sistema visual vive en `site/terminal.html` y está sellado con `operacion/candado.sha256`. Este manual explica qué es intocable y por qué.

## Principios

1. **Anatomía de terminal de funciones.** Línea de comando arriba, cinta de cotizaciones, pestañas de ventana con nemónicos, pantallas en el pie. Se navega con teclado y con clic.
2. **Del resumen a la evidencia.** Cada ventana resume; el detalle está a un clic.
3. **El color es señal, no decoración.** Ningún color se usa por estética.
4. **Cada dato declara su fuente y su frescura.**

## Estructura fija

| Banda | Alto | Contenido |
|---|---|---|
| Superior | 40 px | Marca WAR ROOM / TERMINAL, línea de comando, semáforo, reloj BA · NY · UTC, tema |
| Cinta | 22 px | Cotizaciones de la watchlist, en movimiento |
| Pestañas | 30 px | Nemónicos de la pantalla activa, SRC, ayuda |
| Pie | 25 px | Pantallas 1–7, fuentes al día, corte, versión |

Pantallas: **1 Apertura · 2 Macro · 3 Cripto · 4 Riesgo · 5 Mercados · 6 Documentos · 7 2026.** La séptima solo aparece si están cargados los informes de 2026.

Ventanas: encabezado de 30 px con nemónico (cian), nombre, fuente con punto de frescura y botones de enlace y maximizar.

## Modo celular (≤ 900 px)

Misma anatomía, adaptada al pulgar. Es parte del diseño sellado.

| Elemento | Escritorio | Celular |
|---|---|---|
| Barra superior | 40 px, línea de comando y reloj | 48 px: marca, semáforo, botones de búsqueda y tema (40 × 40) |
| Pestañas | 30 px | 40 px, deslizables, la activa siempre visible |
| Ventanas | Grilla de la pantalla | Una por vez; se cambia con la pestaña o deslizando de costado |
| Pantallas | Pie de 25 px | Barra fija de 56 px con todas las pantallas, respeta el área segura del teléfono |
| Tablas | Ancho completo | Deslizan de costado; los nombres bajan de renglón, los números nunca |
| Filtros y secciones | Bloque de botones | Una fila deslizable |
| Búsqueda | Ventana flotante | Pantalla completa, texto de 16 px, botón ✕ |

Probar siempre en 390 px de ancho (iPhone estándar) además del escritorio.

## Color

| Rol | Noche | Día | Uso exclusivo |
|---|---|---|---|
| Fondo | #07090B | #E9ECEF | Escritorio |
| Superficie | #0F1215 | #FFFFFF | Ventanas |
| Texto | #E6E8EC | #0D1117 | Contenido |
| Atenuado | #7D838E | #5A6270 | Etiquetas, fechas |
| Positivo | #3CCF6E | #0B8A3C | Solo dirección al alza (ver excepción) |
| Negativo | #FF6B64 | #CC2F27 | Solo dirección a la baja y alertas |
| Advertencia | #F2B33D | #A86A0C | Rezago, dato no actual, slowdown |
| Señal | #3FD9E0 | #00758A | Foco, interacción, nemónicos, enlaces |
| Rumor | #8B5CF6 | #6A3BD4 | **Solo** la Lista X |

**Excepción:** en crédito (OAS), estrés financiero y volatilidad (VIX, VVIX, VXN, RVX, VXD, MOVE, OVX, GVZ) los colores van al revés: suba en rojo, baja en verde.

Semáforo: rojo = negativo, naranja #FF8C42, amarillo = advertencia, verde = positivo. El semáforo, el veredicto y los colores de los activos cuentan la misma historia.

## Lecturas de 12 meses

| Elemento | Dónde | Regla |
|---|---|---|
| Punto entre mínimo y máximo | SEM, CRX, MAC, CRD, VOL, RNG | Línea gris de 2 px, punto cian de 8 px, extremos en gris |
| ¿Qué tan raro fue el día? | MOV | Histograma gris; cian = hoy; gris claro = días con un movimiento igual o mayor. Del más raro al más común |
| Línea del semáforo | SEM, debajo del veredicto | Ancho proporcional a los días, desde la primera lectura |

Se calculan en cada corte. Si un dato no tiene historia suficiente, el elemento no aparece.

## Frases y glosario

- **Frase del día:** una o dos oraciones simples al comienzo de cada ventana de datos, en texto principal con una línea debajo. Se calcula con los datos del corte; si falta el dato, no aparece. Describe, nunca recomienda ni muestra umbrales propios. En SEM va debajo de la línea del semáforo.
- **Glosario:** la primera aparición de cada término en una ventana lleva subrayado de puntos cian. Al tocarlo abre su explicación (globo en escritorio, hoja inferior en celular). La lista completa está en Ayuda y en la línea de comando. Los indicadores propios se definen sin explicar cómo se calculan.
- **Nombres:** las series oficiales y los eventos del calendario se muestran en español y con su unidad. Un evento sin traducción queda en su idioma original.

## Macro

Cinco ventanas: MAC, IPC, CAL, CRV y ERN (Empresas: resultados y avisos a la SEC de empresas grandes; las demás, en “Todas”). FIL y FAC no están en la pantalla, pero se abren desde la línea de comando.

## Evolución de 12 meses (EVO)

- Primera ventana de Mercados. Muestra los 12 meses que terminan en el corte y se corre sola. GRA, en la pantalla 2026, queda fija como archivo del año.
- Una serie en cian; la que se compara, en gris claro y a rayas; la media de un año, en gris fino. Máximo y mínimo del período van marcados con su fecha.
- En 1 y 3 meses la escala es la del precio: si la media queda afuera, se ve solo su valor.
- Los grupos de la watchlist son una lista desplegable en escritorio y botones en celular.

## Inflación por grupo (IPC)

Cinco colores propios, que **no se usan en ninguna otra ventana**. El orden de apilado es fijo, de abajo hacia arriba, y no cambia aunque cambie el peso de cada grupo.

| Grupo | Noche | Día |
|---|---|---|
| Vivienda | #338CED | #257DE0 |
| Otros servicios | #00A888 | #009E80 |
| Alimentos | #D28E05 | #D99400 |
| Bienes | #8B95A3 | #7C8794 |
| Energía | #E76624 | #D9581A |

La línea es la inflación total de 12 meses. Un mes sin dato oficial queda como hueco. Cada color va siempre con su nombre y su número en la tabla.

## Versión para IA (`hoy.md` y `llms.txt`)

- Va de lo esencial al detalle, porque muchas IA cortan los textos largos: semáforo, Lectura, contexto de 12 meses y macro primero; tablas extensas e informes de 2026 al final.
- Cada ventana nueva del terminal suma ahí sus datos, con fecha y unidad.

## Tipografía

| Rol | Fuente | Noche | Día |
|---|---|---|---|
| Marca y veredicto | Archivo Black | — | — |
| Todo lo demás | IBM Plex Mono 13/18 | 400 / 500 / 600 | 500 / 600 / 700 |

El tema Día sube un peso cada nivel para mantener la legibilidad sobre blanco.

## Lo que el editor sí controla

Solo el **contenido** que entra por `lectura_*.md`, `x-curado_*.md` y la memoria. Para que se vea bien sin tocar el diseño:

- Encabezados `##` para secciones (generan los botones de navegación de cada documento).
- Negrita para el dato o la conclusión clave; nunca párrafos enteros en negrita.
- Tablas solo para escenarios o comparaciones; máximo 4 columnas.
- Sin HTML, sin imágenes, sin colores, sin emojis en el cuerpo.

## Cambios de diseño

Se hacen solo a pedido de Elías, en una sesión dedicada:

1. Editar `site/terminal.html`.
2. Probar ambos temas y el ancho de celular.
3. Actualizar este manual si cambió un token.
4. Sellar con `python build/verificar.py --sellar` y subir el nuevo `candado.sha256`.
