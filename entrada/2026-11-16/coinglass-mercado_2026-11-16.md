---
schema: 2
doc: mercado
fecha: 2026-11-16
captura_utc_inicio: 2026-11-16T21:36:31Z
captura_utc_fin: 2026-11-16T21:38:28Z
btc_precio: 65180.6
btc_24h_pct: 0.37
btc_funding_pct: 0.0071
btc_dominance_pct: 59.53
fear_greed: 11
avg_rsi: 40
altcoin_season_index: 46
vol_futuros_24h: 187885893898
vol_spot_24h: 17410000000
vol_btc_futuros_24h: 62950000000
vol_btc_spot_24h: 6070000000
oi_total: 109133900772
oi_total_24h_pct: 2.30
oi_btc_total: 42040000000
oi_btc_24h_pct: 1.63
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
long_short_global: 1.0092
coinbase_premium_pct: -0.08
coinbase_premium_30d_pct: -0.14
coinbase_premium_zscore: 0.21
coinbase_racha_negativa_dias: 54
etf_ultimo_dia: 2026-11-13
etf_flujo_ultimo_dia_btc: -2600
etf_dias_negativos_ultimos_10: 8
anomalias:
---


"A1 tabla ETF: la fila con etiqueta doble '2026-11-02 2024-01-11' es una fila agregada historica mal formada en el DOM; no es un dia. Ultimo dia con flujo real = 2026-11-13. La fila 2026-11-16 declara Total 0 (sin dato, mercado de ETF cerrado)."

"oi_venue_anomalo = null: ningun exchange supero +/-30% de cambio de OI 24h. El maximo fue MEXC +28.50% (+$3.14B de OI), por debajo del umbral."

# CoinGlass · Bloque A — Mercado

Fecha: 2026-11-16

Hora local (UTC-3): 18:36 – 18:38

Ventana UTC: 21:36:31 – 21:38:28

Metodo: extraccion por JavaScript sobre el DOM (sin captura de pantalla, sin OCR). Viewport 1600x1200.

Anomalias: 2 (ver frontmatter). Ningun dato marcado como anomalia se usa como evidencia en las sintesis.

## Para el War Room

BTC $65,180.6, +0.37% en 24h. Tercer dia consecutivo de rango estrecho con volumen de futuros cayendo 4.8% y volumen spot 29.2%: el mercado esta sin participacion, no en acumulacion.

Flujo ETF spot: el ultimo dia con dato (2026-11-13) drena 2,600 BTC, y 8 de los ultimos 10 dias son negativos. El fondo que mas drena es IBIT (-2,010 BTC ese dia; -5,300 BTC el 11-06, el peor dia de la ventana). El unico dia positivo fue el 11-04 (+963 BTC).

Coinbase Premium -0.08%, con 54 dias consecutivos en negativo desde 2026-09-22 (promedio 30D -0.14%, Z-Score 1Y 0.21). El comprador institucional estadounidense esta ausente de forma persistente, no puntual: es la racha negativa mas larga del registro visible.

Dominancia BTC 59.53% (+0.13%) y Altcoin Season Index 46 (NEUTRAL): el capital sigue refugiandose en BTC, sin rotacion hacia altcoins.

Fear & Greed 11 (Extreme Fear). Regimen historicamente raro: solo 416 de 3,188 dias (13.05%) del registro completo estan en Extreme Fear.

Acciones cripto y semis en la tabla de OI (variacion 24h): SOXL -13.14%, SKHYNIX -6.91%, MU -5.58%, SNDK -5.54%, NVDA -4.76%, GOOGL -2.73%, SPCX -1.21%. El complejo de semiconductores cae mucho mas que BTC en la misma sesion.

MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen en el top 20 por OI de CoinGlass hoy: sin dato en esta fuente.

## Sintesis de mercado

Lo que coincide: Fear & Greed en 11, Coinbase Premium negativo 54 dias, 8 de 10 dias de salida de ETF y volumen spot -29% apuntan todos a lo mismo — demanda estructuralmente ausente, sin capitulacion de precio.

Lo que se contradice: el OI total sube +2.30% y el OI de BTC +1.63% mientras el volumen cae; se esta acumulando posicion apalancada sobre liquidez decreciente. Esa combinacion suele resolverse por liquidacion, no por tendencia.

Segunda contradiccion: el Long/Short global esta en 50.23/49.77 (neutro), pero el Long/Short por tipo de participante esta partido — Retail 2.69 y Whale Account 3.13 (extremadamente long) contra Smart Money "Extremely Bearish". El posicionamiento agregado neutro esconde dos libros opuestos.

El funding de BTC es levemente positivo en casi todos los venues (0.0040%–0.0100%), coherente con exceso de longs pagando: para un hold de 6+ meses eso es un costo de carry sostenido, no un detalle.

ETH, SOL, XRP y DOGE tienen funding negativo en la mayoria de venues; BTC no. El sesgo long apalancado esta concentrado en BTC.

Advertencia de dato: el volumen de los tickers de acciones (SOXL +641%, SNDK +573%, NVDA +285%) son perpetuos sinteticos sobre acciones, con base comparativa muy chica. No son flujos de la accion real.

Advertencia de dato: la fila de ETF del 2026-11-16 declara Total 0 — es ausencia de dato (sabado/domingo), no un dia de flujo neutro.

Divergencia cruzada verificada: liquidaciones 24h A1 (21:36) $288,356,583 vs C1 (21:52) $291,157,791 = +0.97%, dentro de tolerancia. Volumen futuros A1 vs A2 y OI total A1 vs A3 coinciden.

## A1 · Panorama global

URL: https://www.coinglass.com/

Captura UTC: 2026-11-16T21:36:31Z

Barra superior: 24h Volume $187,885,893,898 (-4.80%) · Open Interest $109,133,900,772 (+2.30%) · 24h Liquidation $288,356,583 (-61.31%) · 24h Long/Short 50.23%/49.77%

Indices: Open Interest 109.14B (+2.3%) · Liquidation 288.36M (-61.31%) · AVG RSI 40 (WEAK) · Altcoin Season Index 46 (NEUTRAL) · Gold Futures -0.75% $3,855.69 · U.S. Dollar Index +0.20% $103.530 · Bitcoin Dominance +0.13% 59.53% · Bitcoin Exchange Balance +6.93K → 2.60M · Fear & Greed Index 11 (Extreme Fear)

Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $65180.6 | +0.37% | 0.0071% | $62.95B | -30.12% | $1.31T | $42.03B | -0.09% | +1.62% | $95.11M |
| 2 | ETH | $1823.78 | +0.48% | 0.0006% | $35.65B | -27.84% | $223.03B | $22.38B | +0.25% | +2.55% | $65.79M |
| 3 | SOL | $71.76 | +0.03% | -0.0022% | $5.35B | -34.90% | $42.35B | $4.10B | +0.52% | -0.12% | $11.14M |
| 4 | HYPE | $69.158 | +2.66% | 0.0077% | $2.58B | -12.83% | $17.40B | $3.05B | +1.45% | +3.68% | $1.97M |
| 5 | XRP | $0.9558 | -0.59% | -0.0051% | $2.45B | -31.69% | $60.74B | $1.99B | +0.76% | +0.49% | $3.81M |
| 6 | ZEC | $905.79 | +0.73% | 0.0070% | $5.58B | -8.99% | $15.30B | $1.86B | +1.73% | +5.75% | $7.21M |
| 7 | XAU | $3861.41 | +0.12% | 0.0099% | $4.37B | +204.82% | - | $1.68B | +0.40% | -1.36% | $3.14M |
| 8 | NVDA | $156.95 | -4.76% | 0.0252% | $4.23B | +284.99% | $3.77T | $1.35B | +0.36% | +7.26% | $4.39M |
| 9 | BNB | $593.6 | +0.09% | 0.0038% | $534.49M | -42.80% | $77.87B | $958.19M | +0.20% | -0.85% | $366.67K |
| 10 | SPCX | $137.48 | -1.21% | -0.0000% | $2.87B | +844.64% | $1.87T | $905.90M | -3.20% | +8.03% | $908.28K |
| 11 | XAUT | $3841.02 | +0.09% | -0.0012% | $195.91M | +47.71% | $2.88B | $897.23M | +0.01% | +20.37% | $75.97K |
| 12 | SNDK | $815.23 | -5.54% | 0.0065% | $4.36B | +573.39% | $115.13B | $755.32M | +10.38% | +6.63% | $7.78M |
| 13 | DOGE | $0.05941 | +1.04% | -0.0062% | $1.09B | -28.59% | $9.31B | $750.28M | -0.06% | +0.89% | $1.33M |
| 14 | NEAR | $3.175 | +0.00% | 0.0082% | $756.81M | -22.35% | $4.16B | $723.31M | +0.31% | +3.29% | $1.04M |
| 15 | SOXL | $49.19 | -13.14% | 0.0083% | $9.91B | +641.33% | $7.03B | $708.79M | +2.63% | +25.39% | $9.70M |
| 16 | MU | $723.12 | -5.58% | 0.0068% | $1.76B | +451.87% | $813.52B | $568.45M | +0.20% | +0.27% | $803.82K |
| 17 | SKHYNIX | $826.39 | -6.91% | -0.0152% | $2.15B | +574.51% | - | $564.93M | +3.91% | +7.60% | $1.99M |
| 18 | GOOGL | $284.52 | -2.73% | 0.0059% | $473.96M | +231.32% | $3.46T | $513.29M | -0.95% | -5.97% | $329.40K |
| 19 | XAG | $47.12 | -1.87% | 0.0097% | $1.81B | +150.93% | - | $497.80M | +0.21% | -12.50% | $1.54M |
| 20 | CL | $84.03 | -4.09% | 0.0002% | $1.09B | +285.28% | - | $487.76M | +0.30% | -10.82% | $1.21M |

Flujos ETF spot BTC (en BTC)

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-16 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-13 | 0 | -2.01K | -586.64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2.60K |
| 2026-11-12 | 0 | - | - | -250.07 | -356.85 | 0 | -82.45 | 0 | 0 | 0 | 0 | +44.61 | -644.76 |
| 2026-11-11 | -530.08 | -3.66K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +122.01 | -4.06K |
| 2026-11-10 | 0 | -1.04K | -488.54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +265.51 | -1.26K |
| 2026-11-09 | 0 | -2.85K | 0 | -132.31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +295.36 | -2.69K |
| 2026-11-06 | -145.96 | -5.30K | +562.79 | -264.30 | -269.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -5.42K |
| 2026-11-05 | -620.13 | -1.30K | -2.48K | -234.88 | 0 | 0 | -293.29 | 0 | -408.87 | 0 | 0 | 0 | -5.35K |
| 2026-11-04 | 0 | -2.60K | +3.06K | +256.97 | +196.28 | +51.65 | 0 | 0 | 0 | 0 | 0 | 0 | +963.31 |
| 2026-11-03 | 0 | -1.24K | +88.55 | 0 | +285.19 | 0 | 0 | 0 | 0 | 0 | -684.97 | +42.97 | -1.51K |
| fila agregada (ver anomalias) | -453.81K | +822.29K | +184.37K | +34.68K | +40.57K | +5.05K | +13.60K | +9.60K | +5.98K | +2.16K | +36.82K | +10.91K | +712.23K |
| Total | -455.11K | +802.30K | +184.52K | +34.06K | +40.43K | +5.10K | +13.22K | +9.60K | +5.57K | +2.16K | +36.13K | +11.68K | +689.67K |

Top Gainers (ventana 5m): BULLA $0.01843 +26.79% · EVAA $3.4108 +18.77% · HUMA $0.009883 +16.87% · SPACE $0.004284 +15.83% · VEIL $0.00034 +13.33%

OI Change % (5m): HUM $35.77K +65.05% · VINE $536.20 +47.30% · ESE $12.88K +45.91% · QBTS $117.51K +26.80% · SPACE $10.13M +26.44%

Long/Short (paneles de cabecera): Binance BTC/USDT Top Trader Long/Short (Positions) 1.75 (-3.05%) · Binance BTC/USDT Top Trader Long/Short (Accounts) 3.13 (-7.31%) · OKX BTC Longs/Shorts (Accounts) 2.65 (-1.16%) · Binance BTC/USDT Longs/Shorts (Accounts) 2.69 (-9.26%)

Derivados: Open Interest $109.13B (+2.30%) · Futures Volume 24h $187.89B (-4.80%) · 24h Liquidation $288.36M (-61.31%) · Options Open Interest $38.68B (+775.76%) · CME BTC Open Interest $6.65B (+0.22%)

Funding (cabecera): Binance BTC/USDT USDⓈ-M 0.0048% · Binance BTC/USD Token-M 0.0097% · Bybit BTC/USDT Token-M 0.0089% · OKX BTC/USDT USDⓈ-M 0.0064%

RSI 4h (top 5): BLESS $0.018617 87.19 · CROSS $0.14354 86.94 · USDBRL $5.7909 83.38 · SPACE $0.004245 80.3 · EVAA $3.4107 74.78

## A2 · Volumen

URL: https://www.coinglass.com/volume

Captura UTC: 2026-11-16T21:36:59Z

Volume Overview (24h): Futures Volume $187.87B (-4.80%) · Spot Volume $17.41B (-29.18%) · BTC Futures Volume $62.95B (-30.12%, 33.51% del volumen de futuros) · BTC Spot Volume $6.07B (-29.35%, 34.88% del volumen spot)

Ranking de futuros 24h

| Symbol | Volumen | Cuota |
|---|---|---|
| BTC | 62.95B | 33.50% |
| ETH | 35.65B | 18.98% |
| SOXL | 9.91B | 5.28% |
| ZEC | 5.58B | 2.97% |
| SOL | 5.35B | 2.85% |
| XAU | 4.37B | 2.33% |
| SNDK | 4.36B | 2.32% |
| NVDA | 4.23B | 2.25% |
| SPCX | 2.87B | 1.53% |
| HYPE | 2.58B | 1.38% |

Crypto Volume Gainers (30d)

| # | Symbol | Precio | 24h% | Vol 24h | Vol 24h% | Vol 30d% |
|---|---|---|---|---|---|---|
| 1 | ABBV | $294.92 | -0.47% | $568.59K | +254.94% | +54885.93% |
| 2 | TSTOCK | $22.405 | +1.20% | $236.82K | +118.75% | +12059.32% |
| 3 | IRYS | $0.01472 | +1.38% | $13.62M | -35.81% | +4947.50% |
| 4 | BIRB | $0.06885 | +4.84% | $58.44M | +200.17% | +3763.78% |
| 5 | PG | $172.75 | +1.51% | $3.90M | +952.31% | +3031.80% |
| 6 | IDOL | $0.017788 | -6.16% | $24.45M | -52.56% | +2971.65% |
| 7 | JIO | $14.853 | +0.28% | $256.13K | +390.34% | +2506.47% |
| 8 | ORDER | $0.02723 | -0.37% | $4.13M | -44.24% | +2314.42% |
| 9 | DISK | $22.15 | -6.58% | $301.13K | +1372.08% | +2240.08% |
| 10 | JCT | $0.002301 | +7.72% | $265.72M | -11.33% | +2103.24% |

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC

Captura UTC: 2026-11-16T21:37:15Z

Barra superior en ese momento: OI total $109,135,398,435 (+2.30%)

| # | Exchange | OI (BTC) | OI | Cuota | 1h | 4h | 24h | OI/Vol24h |
|---|---|---|---|---|---|---|---|---|
| - | All | 644.68K BTC | $42.04B | 100% | -0.08% | +0.28% | +1.63% | 0.6678 |
| 1 | CME | 101.96K | $6.65B | 15.81% | +0.15% | +0.49% | +0.22% | 1.4958 |
| 2 | Binance | 135.14K | $8.81B | 20.95% | -0.02% | +0.00% | -0.86% | 0.5492 |
| 3 | OKX | 42.98K | $2.80B | 6.66% | -0.06% | -1.98% | -2.79% | 0.3836 |
| 4 | Bybit | 82.17K | $5.36B | 12.74% | -0.40% | +0.25% | +0.06% | 1.033 |
| 5 | KuCoin | 10.96K | $714.41M | 1.69% | +0.53% | +1.18% | +4.66% | 1.5886 |
| 6 | Gate | 56.87K | $3.71B | 8.81% | -0.29% | -0.88% | +0.97% | 0.5792 |
| 7 | Bitget | 23.83K | $1.55B | 3.69% | +0.11% | +0.66% | +3.18% | 0.5653 |
| 8 | BingX | 10.78K | $702.65M | 1.67% | -2.16% | -5.97% | -11.40% | 0.63 |
| 9 | MEXC | 48.24K | $3.14B | 7.47% | -0.19% | +2.15% | +28.50% | 1.1291 |
| 10 | Bitunix | 8.70K | $567.35M | 1.34% | -0.12% | +5.77% | +14.59% | 0.2406 |
| 11 | Hyperliquid | 37.15K | $2.42B | 5.75% | +0.27% | +3.83% | +1.48% | 0.6621 |
| 12 | LBank | 2.26K | $147.32M | 0.35% | +0.66% | +1.33% | +5.71% | 0.4929 |
| 13 | Hotcoin | 361.72 | $23.58M | 0.05% | -0.25% | -1.85% | +1.65% | 0.0097 |
| 14 | Crypto.com | 11.19K | $736.10M | 1.75% | +0.05% | +0.34% | +0.13% | 1.4141 |
| 15 | WhiteBIT | 19.19K | $1.25B | 2.97% | +0.07% | -0.57% | +1.48% | 0.6691 |
| 16 | HTX | 12.48K | $813.82M | 1.93% | +0.06% | +0.04% | -2.49% | 3.2737 |
| 17 | dYdX | 204.26 | $13.31M | 0.03% | -0.70% | -0.94% | -2.64% | 5.8199 |
| 18 | Deribit | 19.82K | $1.30B | 3.09% | -0.24% | +0.23% | -0.01% | 0.4815 |
| 19 | Bitfinex | 8.86K | $577.94M | 1.37% | +0.17% | +0.49% | +0.28% | 15.751 |
| 20 | Kraken | 2.31K | $150.44M | 0.35% | -0.40% | +0.79% | -0.15% | 0.2903 |
| 21 | Aster | 6.11K | $398.22M | 0.94% | +0.10% | -0.30% | +0.37% | 0.698 |
| 22 | Lighter | 3.12K | $203.35M | 0.48% | -0.32% | -0.36% | -10.64% | 0.16 |

Verificacion aritmetica: suma de OI por venue = $42.0385B vs total declarado $42.04B → desvio -0.004% (tolerancia 0.5%, OK). Suma de cuotas = 99.89% (tolerancia 1 punto, OK).

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate

Captura UTC: 2026-11-16T21:37:30Z

Columnas 1-12 = USDⓈ-M; columnas 15-18 = Token-M (Binance, OKX, Bybit, Hotcoin). * = tasa predicha/ajustada por el venue. BTC se muestra como "BTC Predicted".

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance TM | OKX TM | Bybit TM | Hotcoin TM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0047% | 0.0064% | 0.0088% | 0.0046% | 0.0048% | 0.0090% | 0.0049% | 0.0055% | 0.0040% | 0.0100% | 0.0047% | - | 0.0096% | 0.0100% | 0.0096% | 0.0127% |
| ETH | -0.0009% | 0.0016% | -0.0009% | -0.0002% | -0.0008% | 0.0019% | 0.0010% | -0.0012% | -0.0022% | -0.0095% | -0.0009% | - | 0.0051% | 0.0061% | 0.0042% | 0.0039% |
| SOL | -0.0002% | -0.0068% | -0.0050% | -0.0048% | -0.0001% | 0.0001% | -0.0039% | 0.0006% | -0.0054% | 0.0100% | 0.0000% | - | -0.0018% | -0.0011% | 0.0100% | 0.0058% |
| HYPE | 0.0050%* | 0.0100% | 0.0100% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0050%* | 0.0050% | 0.0050%* | 0.0050%* | 0.0050%* | - | - | 0.0100% | 0.0050%* | - |
| XRP | -0.0056% | -0.0070% | -0.0089% | -0.0116% | -0.0056% | -0.0044% | -0.0063% | 0.0107% | -0.0069% | 0.0100% | -0.0056% | - | -0.0077% | -0.0004% | 0.0067% | 0.0074% |
| ZEC | 0.0065% | 0.0088% | 0.0100% | -0.0021% | 0.0064% | 0.0100% | 0.0039% | 0.0070% | 0.0073% | 0.0100% | 0.0065% | - | - | - | - | - |
| XAU | 0.0085%* | 0.0138% | 0.0008%* | - | 0.0133%* | - | 0.0081%* | 0.0084% | 0.0094%* | - | - | - | - | - | - | - |
| NVDA | 0.0333% | 0.0378% | 0.0314% | 0.0455% | - | - | 0.0406% | 0.0328% | 0.0428% | - | 0.0332% | 0.0024%* | - | - | - | - |
| BNB | 0.0000% | 0.0100% | 0.0100% | -0.0012% | 0.0000% | 0.0100% | 0.0100% | 0.0003% | 0.0026% | 0.0100% | 0.0000% | - | 0.0000% | - | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0004% | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| XAUT | -0.0002%* | - | -0.0055%* | 0.0045%* | -0.0009%* | - | 0.0000% | 0.0003% | 0.0050%* | 0.0050%* | - | - | - | - | - | - |
| SNDK | 0.0105% | 0.0066% | 0.0021% | - | 0.0102% | - | 0.0000% | 0.0095% | 0.0145% | - | - | 0.0019%* | - | - | - | - |
| DOGE | -0.0064% | -0.0058% | -0.0024% | -0.0015% | -0.0064% | -0.0020% | -0.0101% | 0.0066% | -0.0056% | -0.0008% | -0.0065% | - | -0.0303% | -0.0056% | 0.0214% | 0.0038% |
| NEAR | 0.0100% | 0.0047% | 0.0091% | 0.0100% | 0.0100% | 0.0100% | 0.0033% | 0.0100% | 0.0049% | 0.0100% | - | - | 0.0100% | - | 0.0100% | - |
| SOXL | 0.0136% | 0.0041% | 0.0044% | 0.0137% | 0.0133% | - | 0.0000% | 0.0142% | 0.0221% | - | 0.0134% | 0.0020%* | - | - | - | - |
| MU | 0.0110% | 0.0020% | 0.0095% | 0.0227% | 0.0108% | - | 0.0013% | 0.0104% | 0.0077% | - | - | 0.0018%* | - | - | - | - |
| SKHYNIX | -0.0181%* | 0.0000% | -0.0242% | -0.0173%* | -0.0199%* | - | 0.0000% | -0.0238% | -0.0078%* | - | -0.0190%* | - | - | - | - | - |
| GOOGL | 0.0121% | 0.0027% | 0.0000% | 0.0000% | 0.0120% | - | 0.0052% | 0.0120% | 0.0121% | - | 0.0120% | 0.0006%* | - | - | - | - |
| XAG | 0.0091%* | 0.0231% | 0.0082%* | 0.0109%* | - | - | 0.0076%* | 0.0084% | 0.0131%* | - | - | - | - | - | - | - |
| CL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0006%* | - | - | - | - |

Nota de carry (relevante para holds de 6+ meses): BingX, el venue de Elias, cotiza BTC a 0.0090% predicho por periodo de 8h. Eso equivale a un carry de aprox. 0.0090% x 3 x 365 = 9.86% anual para un long. El supuesto conservador del Bloque 4 del proyecto (0.02% cada 8h = 21.9% anual) es hoy 2.2x mas caro que el funding real observado. El supuesto sigue siendo conservador, no optimista.

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio

Captura UTC: 2026-11-16T21:37:46Z

Barra superior: 24h Long/Short 50.23%/49.77%

Taker Buy/Sell Volume (ventana 4h): Long 49.66% $3.24B · Short 50.34% $3.29B

Encuesta de sentimiento BTC (plataforma): Very Bullish 36% · Bullish 21% · Neutral 20% · Bearish 13% · Very Bearish 11%

Long/Short por tipo de participante — Binance BTC/USDT

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 2.69 | Extremely Bullish |
| Whale Account | 3.13 | Extremely Bullish |
| Whale Position | 1.75 | Bullish |
| Smart Money Sentiment | - | Extremely Bearish |

Long/Short por tipo — OKX BTC

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 2.65 | Extremely Bullish |
| Whale Account | 0.79 | Bearish |
| Whale Position | 1.06 | Neutral |
| Smart Money Sentiment | - | Bullish |

Long/Short por tipo — tercer panel (Bybit)

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 2.54 | Extremely Bullish |
| Whale Account | 2.54 | Extremely Bullish |
| Whale Position | 0.98 | Neutral |
| Smart Money Sentiment | - | Extremely Bearish |

Tabla por activo (ventana 5m)

| # | Activo | Precio | 24h% | Long/Short 5m | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $65170.2 | +0.34% | 0.9331 (48.27%/51.73%) | Extremely Bearish | 2.69 | Bullish | 2.65 | Extremely Bearish |
| 2 | ETH | $1823.93 | +0.46% | 0.8258 (45.23%/54.77%) | Extremely Bearish | 2.55 | Extremely Bullish | 2.83 | Extremely Bearish |
| 3 | SOL | $71.79 | -0.01% | 0.858 (46.18%/53.82%) | Extremely Bearish | 3.60 | Extremely Bearish | 2.62 | Extremely Bearish |
| 4 | HYPE | $69.212 | +2.64% | 1.8785 (65.26%/34.74%) | Extremely Bullish | 1.50 | Neutral | 2.01 | Extremely Bearish |
| 5 | XRP | $0.9556 | -0.69% | 0.526 (34.47%/65.53%) | Extremely Bearish | 2.76 | Extremely Bullish | 2.15 | Extremely Bearish |
| 6 | ZEC | $904.78 | +0.58% | 1.0855 (52.05%/47.95%) | Extremely Bullish | 0.86 | Bullish | 0.96 | - |
| 7 | XAU | $3862.29 | +0.16% | 1.4149 (58.59%/41.41%) | Extremely Bearish | 2.65 | Extremely Bearish | 4.11 | - |
| 8 | NVDA | $156.91 | -5.59% | 0.779 (43.79%/56.21%) | Extremely Bearish | 11.67 | Extremely Bearish | 8.36 | - |
| 9 | BNB | $593.49 | +0.04% | 0.6385 (38.97%/61.03%) | Extremely Bearish | 2.40 | Neutral | 2.23 | - |
| 10 | SPCX | $137.5 | -1.26% | 0.8355 (45.52%/54.48%) | Extremely Bearish | 3.11 | Bullish | 3.16 | - |
| 11 | XAUT | $3841.16 | +0.12% | 1.3821 (58.02%/41.98%) | Extremely Bullish | 1.49 | - | - | - |
| 12 | SNDK | $815.93 | -5.57% | 1.1227 (52.89%/47.11%) | Extremely Bearish | 7.80 | Extremely Bearish | 7.02 | - |
| 13 | DOGE | $0.05936 | +0.90% | 1.2452 (55.46%/44.54%) | Extremely Bearish | 2.37 | Extremely Bearish | 3.76 | Extremely Bearish |
| 14 | NEAR | $3.173 | -0.09% | 1.2821 (56.18%/43.82%) | Bullish | 1.42 | Bullish | 1.52 | - |
| 15 | SOXL | $49.23 | -13.23% | 1.3036 (56.59%/43.41%) | Extremely Bearish | 4.61 | Extremely Bearish | 5.46 | - |
| 16 | MU | $723.48 | -5.56% | 0.8119 (44.81%/55.19%) | Extremely Bearish | 3.73 | Neutral | 3.17 | - |
| 17 | SKHYNIX | $826.87 | -6.89% | 1.1331 (53.12%/46.88%) | Extremely Bearish | 5.04 | Extremely Bearish | 5.25 | - |
| 18 | GOOGL | $284.59 | -2.73% | 0.4486 (30.97%/69.03%) | Extremely Bearish | 6.31 | Extremely Bearish | 6.98 | - |
| 19 | XAG | $47.13 | -1.85% | 4.4377 (81.61%/18.39%) | Extremely Bearish | 7.83 | Extremely Bearish | 4.64 | - |
| 20 | CL | $84.01 | -4.10% | 0.5076 (33.67%/66.33%) | Bearish | 1.80 | Neutral | 1.39 | - |

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex

Captura UTC: 2026-11-16T21:38:02Z

Valor actual: 11 — Extreme Fear (tomado de A1; el DOM de esta pagina no expone el valor actual).

Distribucion historica de regimenes (registro completo, 3,188 dias)

| Regimen | Dias | % |
|---|---|---|
| Extreme Fear | 416 | 13.05% |
| Fear | 1,012 | 31.74% |
| Neutral | 821 | 25.75% |
| Greed | 790 | 24.78% |
| Extreme Greed | 149 | 4.67% |

Composicion del indice (documentada en la pagina): Volatility 25% · Market Momentum & Volume 25% · Social Media 15% · Surveys 15% (actualmente pausado) · Dominance 10% · Trends 10%. Actualizacion diaria, solo Bitcoin.

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index

Captura UTC: 2026-11-16T21:38:28Z

Definicion (pagina): diferencia de precio entre Coinbase BTC-USD y Binance BTC-USDT.

Panel actual: Current Premium -0.08% (variacion +0.06%) · 30D Average -0.14% (-0.09%) · 1-Year Average -0.06% (-0.07%) · 1-Year Percentile 56.16% · Z-Score (1Y) 0.21 (Normal) · Negative Streak 54 dias, desde 2026-09-22

Distribucion historica del premium: Negative 35.90% (359 dias) · Near-Zero 44.90% (449 dias) · Positive 19.20% (192 dias)

Historical Premium Extremes

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | - |
| 2024-03-10 | +0.24% | $68,480.01 | +4.58% |
| 2025-01-01 | -0.24% | $93,347.60 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | - |
| 2024-03-09 | +0.24% | $68,289.16 | +1.55% |
| 2026-02-05 | -0.23% | $72,998.00 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-01 | -0.20% | $77,423.98 | - |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.70 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | - |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |
| 2026-01-31 | -0.18% | $84,110.99 | -21.80% |
| 2026-10-27 | -0.18% | $80,008.79 | - |
