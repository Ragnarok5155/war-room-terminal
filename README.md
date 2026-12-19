# WAR ROOM TERMINAL

Terminal diario de mercados con anatomía de terminal de funciones: línea de comando, cinta de cotizaciones, ventanas con nemónicos y seis pantallas (Apertura, Macro, Cripto, Riesgo, Mercados, Documentos). Tema noche y día.

Sitio: **https://ragnarok5155.github.io/war-room-terminal/**

## Cómo se actualiza

Un editor de IA (Claude Code) hace el corte diario sobre este repo: lee los insumos, escribe la Lectura del día y la Lista X curada, actualiza la memoria, construye, verifica y publica. Las instrucciones del editor están en [`CLAUDE.md`](CLAUDE.md). La puesta en marcha, en [`operacion/PUESTA_EN_MARCHA.md`](operacion/PUESTA_EN_MARCHA.md).

```
Elías sube insumos  →  "corte de hoy" en Claude Code  →  build + verificar  →  push  →  Pages + aviso en Discord
```

## Fuentes

| Origen | Qué aporta | Cómo llega |
|---|---|---|
| war-room-entrada (privado) | Watchlist y paneles de TradingView, CoinGlass, informe War Room, lista X | Tareas programadas + manual |
| fred-arbitro | 38 series FRED, calendario, resultados, SEC EDGAR | Automático |
| cripto-radar | CoinMarketCap, OKX, Hyperliquid, Deribit, Kraken | Automático |
| ken-french-arbitro | Factores FF3, FF5 y momentum | Automático |

Detalle de nombres y formatos en [`operacion/CONTRATO_ENTRADA.md`](operacion/CONTRATO_ENTRADA.md).

## Estructura

```
CLAUDE.md                      instrucciones del editor diario
operacion/
  CONTRATO_ENTRADA.md          insumos, nombres, faltantes
  REGLAS_EDITORIALES.md        qué se publica, voz, números
  MANUAL_IDENTIDAD.md          sistema visual (solo lectura en los cortes)
  PUESTA_EN_MARCHA.md          configuración y rutina diaria
  plantillas/                  estructura de la Lectura y la Lista X
  candado.sha256               sello del diseño
memoria/memoria.md             continuidad narrativa, con tope
entrada/                       clon local del repo privado war-room-entrada (ignorado)
build/build.py                 parser → docs/hoy.json + docs/index.html
build/verificar.py             guardián del corte
build/docx2md.py               conversor .docx → markdown
build/discord.py               aviso al canal
site/terminal.html             plantilla del terminal
docs/                          sitio publicado (y archivo de los últimos 30 días)
```

## Navegación

| Tecla | Acción |
|---|---|
| `` ` `` o `Ctrl K` | Línea de comando: funciones, símbolos y documentos |
| `Alt 1–6` | Cambiar de pantalla |
| `Alt T` | Tema día / noche |
| Doble clic en encabezado | Maximizar ventana |
| `F1` | Ayuda |

Cada vista tiene enlace propio (`#cripto`, `#w-LIQ`, `#des-SPY`) para compartir en Discord.

## Comandos locales

```
pip install -r build/requirements.txt
python build/build.py --fred RUTA --cripto RUTA --kf RUTA
python build/verificar.py
```

---

No es asesoramiento financiero. Datos de terceros, con rezagos y posibles errores; cada ventana declara su fuente y su frescura.
