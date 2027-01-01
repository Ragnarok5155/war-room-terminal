# Contrato de entrada

Cada corte vive en `entrada/AAAA-MM-DD/`. La fecha es la de la sesión de mercado (hora de Buenos Aires), no la de subida. Fin de semana: no hay carpeta; los archivos de X del sábado y del domingo van en la del lunes.

## Insumos que sube Elías

| Insumo | Nombre esperado | Formato | Obligatorio |
|---|---|---|---|
| Watchlist TradingView (135 símbolos desde el 19/12/2026, 22 bloques) | `metricas_AAAA-MM-DD.md` | `.md` o `.md.docx` | Sí |
| Paneles de régimen | `regimen-macro_AAAA-MM-DD.md` | `.md` o `.md.docx` | Sí |
| Paneles de mercado | `mercado_AAAA-MM-DD.md` | `.md` o `.md.docx` | No |
| Paneles de riesgo | `riesgo-credito_AAAA-MM-DD.md` | `.md` o `.md.docx` | No |
| CoinGlass · mercado | `coinglass-mercado_AAAA-MM-DD.md` | `.md` o `.md.docx` | Sí |
| CoinGlass · liquidaciones | `coinglass-liquidaciones_AAAA-MM-DD.md` | `.md` o `.md.docx` | Sí |
| CoinGlass · order flow | `coinglass-orderflow_AAAA-MM-DD.md` | `.md` o `.md.docx` | No |
| CoinGlass · on-chain | `coinglass-onchain_AAAA-MM-DD.md` | `.md` o `.md.docx` | No |
| CoinGlass · institucional | `coinglass-institucional_AAAA-MM-DD.md` | `.md` o `.md.docx` | No |
| Trader, 50 acciones de EE. UU. (tarea programada) | `trader_AAAA-MM-DD.md` | `.md` | No (ventana TRD) |
| Informe War Room | `analisis_macro_*.md` | `.md` | No (fuente del semáforo) |
| Lista X · análisis | `x-analisis_AAAA-MM-DD.docx` | `.docx` | No |
| Lista X · recopilatorio | `x-posts_AAAA-MM-DD.docx` | `.docx` | No |
| Mercados de predicción (Kalshi + Polymarket, tarea programada) | `prediccion_AAAA-MM-DD.md` | `.md` | No (ventana PRD) |

## Mercados de predicción

La ventana PRD toma la captura `prediccion_*.md` más reciente con fecha igual o anterior al corte (una captura de sábado o domingo cuenta para el corte del viernes), la anterior para "vs ayer" y las últimas 10 para la serie. Busca en las carpetas del día y en `archivo/prediccion/` del repo privado. A igual fecha manda la captura real sobre una reconstruida (`reconstruido: true`). Si falta, la ventana queda marcada FALTA.

## Trader

La ventana TRD publica las ideas, su lectura, sus niveles de confirmación y descarte, las ruedas que le quedan a cada una, las que se cerraron y el tablero de tendencias. Los argumentos con sus medidas y el archivo `reglas_trader_*.md` quedan solo en el repo privado: el build toma una lista cerrada de campos. Si el archivo cambia sus títulos o columnas, la ventana queda en ERROR y se reporta.

## Informes 2026

La pantalla 2026 se arma con la carpeta `entrada/informes-2026/` del repo privado. Si falta, la pantalla no aparece y el corte sigue igual.

| Archivo | Quién | Se publica |
|---|---|---|
| `INFORME_ANUAL_2026.md` e `INFORME_SEMESTRAL_2S2026.md` | Elías, completos | No |
| `publico-anual.md` y `publico-semestral.md` | Editor, a partir de los completos | Sí |
| `pantalla.json` | Editor: semáforo del año, hitos y cierres que la base todavía no tiene | Sí |

Las series salen de la base diaria del recolector. `cierres` solo agrega días posteriores al último de la base: nunca pisa un dato oficial. `correcciones` sí lo reemplaza, y solo cuando se comprobó que la serie oficial está corrida de fecha (hoy, Bitcoin desde el 04/12, con el cierre diario de Binance). El encabezado `estado` vale `borrador` (el verificador lo frena), `provisorio` (se publica con aviso) o `final` (sin cifras entre corchetes). Un cambio en esta carpeta no reconstruye la página por sí solo: hay que correr el workflow a mano o esperar el próximo corte.

## Hitos del gráfico de 12 meses

`entrada/hitos.json` (opcional): lista de `{"f": "AAAA-MM-DD", "t": "título", "x": "qué pasó", "s": "serie"}`. Se suma a los hitos de 2026 y cada uno sale del gráfico cuando cumple 12 meses. Si el archivo no existe, no pasa nada.

## Lo que escribe el editor (Claude)

| Archivo | Ubicación |
|---|---|
| `x-curado_AAAA-MM-DD.md` | misma carpeta del día |
| `lectura_AAAA-MM-DD.md` | misma carpeta del día |
| `memoria/memoria.md` | raíz del repo, se sobrescribe |

## Normalización de nombres

Los nombres que exporta cada herramienta varían. El editor los renombra (sin tocar el contenido) así:

| Si el archivo se llama… | Renombrar a |
|---|---|
| `_Análisis completo de los mercados…docx` o similar con “Análisis” | `x-analisis_AAAA-MM-DD.docx` |
| `_Recopilatorio de posts…docx`, `posts de x…docx` | `x-posts_AAAA-MM-DD.docx` |
| `_Panorama del día…docx` | `x-analisis_AAAA-MM-DD.docx` |
| Dos `x-posts` de la misma fecha (`x-posts_FECHA.md` y `x-posts_FECHA - 2.md`) | Según el contenido: “Análisis completo…” a `x-analisis_FECHA.md`, “Recopilatorio…” a `x-posts_FECHA.md` |
| Cualquier nombre con `~`, `(`, `)` o espacios dobles | El nombre esperado de la tabla |
| `coinglass-*_AAAA-MM-DD.md.docx` | Se deja: el build lee `.md.docx` |

Si un archivo trae una fecha distinta de la carpeta (por ejemplo, CoinGlass del día anterior), no se renombra: se reporta en el inventario.

**Excepción de los lunes.** Los archivos de X del sábado y del domingo anteriores entran en la carpeta del lunes con su fecha original (`x-analisis_` y `x-posts_`). Vale solo para X, no para los demás insumos. Si faltan, el corte sigue con los del lunes.

## Recolectores automáticos (no se suben)

El workflow los descarga en cada corrida desde GitHub. El editor no los toca.

| Repo | Aporta |
|---|---|
| fred-arbitro | 38 series FRED, calendario económico, resultados Nasdaq, SEC EDGAR, estrechos, proyecciones de la Fed, base diaria desde 2024 e inflación por grupo |
| cripto-radar | CoinMarketCap, OKX, Hyperliquid, Deribit, Kraken |
| ken-french-arbitro | Factores FF3, FF5 y momentum |

**Una vez por año:** cuando sale la inflación de enero (a mediados de febrero), BLS publica los pesos de diciembre. Se cargan en `config/pesos_ipc.json` de fred-arbitro. Si en un corte de febrero o marzo la ventana IPC ya muestra enero y falta ese peso, avisarlo en el cierre.

Para leerlos durante un corte local: clonarlos al lado del repo y pasar `--fred`, `--cripto` y `--kf` al build.
