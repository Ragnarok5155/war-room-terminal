---
schema: 4
doc: mercado
fecha: 2026-12-18
captura_utc_inicio: 2026-12-18T21:36:10Z
captura_utc_fin: 2026-12-18T21:50:02Z
btc_precio: 45586.7
viewport: 1600x1200
btc_24h_pct: -0.78
btc_funding_pct: 0.0079
btc_dominance_pct: 54.19
fear_greed: 7
avg_rsi: 57.57
altcoin_season_index: 68
vol_futuros_24h: 188230000000
vol_spot_24h: 16810000000
vol_btc_futuros_24h: 68560000000
vol_btc_spot_24h: 5420000000
oi_total: 96517648421
oi_total_24h_pct: 0.27
oi_btc_total: 35430000000
oi_btc_24h_pct: -1.30
oi_venue_anomalo: HTX
oi_venue_anomalo_pct: 48.62
options_oi: 35570000000
options_oi_24h_pct: null
long_short_global: 0.9916
coinbase_premium_pct: -0.10
coinbase_premium_30d_pct: -0.12
coinbase_premium_zscore: -0.94
coinbase_premium_percentil_1y: 19.73
coinbase_racha_negativa_dias: 86
etf_ultimo_dia: 2026-12-17
etf_flujo_ultimo_dia_btc: -2030
etf_fondo_mayor_salida: GBTC
etf_fondo_mayor_salida_btc: -1410
etf_dias_negativos_ultimos_10: 7
etf_fila_hoy_publicada: false
anomalias:
  - "A1 Options Open Interest: cambio 24h +776,68%, artefacto de panel confirmado (defecto del sitio, no de la sesion). Nivel 35,57 B transcripto; options_oi_24h_pct = null y el porcentaje no se cita."
  - "A3 HTX: OI 24h +48,62% sobre un OI absoluto de 2,00 K BTC. Concentracion en un solo venue, no error. No citable como evidencia."
  - "MU: E5 (accion, cierre regular) -6,23% contra A1/A5 (perp tokenizado) -1,41% / -1,56%. Instrumentos distintos; las dos cifras no son intercambiables."
  - "long_short_global derivado de la barra superior 49,79%/50,21% (ratio 0,9916); la pagina no publica el ratio directo."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos
# `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran
# `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a
# `null` cuando el muro esta a mas de 10% del precio; los campos `etf_*` que ya
# estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y
# los nuevos viven solo en `doc: institucional`.
---

# CoinGlass — Mercado (Bloque A) · 2026-12-18

- **Fecha:** 2026-12-18 (America/New_York al inicio de la captura)
- **Hora local del sitio:** 18:36–18:50 (UTC-3)
- **Ventana UTC:** 2026-12-18T21:36:10Z / 2026-12-18T21:50:02Z
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200, sesión de CoinGlass verificada activa al inicio y en cada página.
- **Anomalías:** 4 (ver frontmatter). Ninguna de ellas puede citarse como evidencia direccional.

## Para el War Room

1. **BTC 45.586,7 USD, −0,78% en 24 h.** Dominancia 54,19% (−0,35%). El rango de precio entre secciones de la corrida fue 45.539–45.740, normal para 14 minutos.
2. **ETF spot de bitcoin: el último día publicado es el 2026-12-17 con −2,03 K BTC (−89,40 M USD).** La fila del 2026-12-18 todavía no existe. **7 de los últimos 10 días diarios son negativos.** El fondo que más drena en el último día es **GBTC (−1,41 K BTC)**; en los 10 días, IBIT y FBTC son los mayores drenadores acumulados. **AUM total del complejo: 66,45 B USD** (Total Net Assets declarado 66,44 B) y **volumen diario de 2,30 B USD**.
3. **Coinbase Premium −0,10%, percentil 1Y 19,73%, Z-Score −0,94, racha negativa de 86 días desde el 2026-09-22.** La demanda institucional estadounidense sigue pagando por debajo del mercado offshore, sin llegar a extremo histórico (el peor registro es −0,27%).
4. **Posicionamiento CME (reporte CFTC del 2026-12-14):** Leveraged funds netos **cortos en −2.689 contratos**; Asset Manager neto **largo en +2.224 contratos**. Open Interest 18.931 contratos, 120 traders.
5. **Dominancia de BTC 54,19% y Altcoin Season Index 68 (NEUTRAL):** el índice está más cerca de temporada de alts que de temporada de BTC, con la dominancia cayendo.
6. **Fear & Greed 7 (Extreme Fear).** El régimen de Extreme Fear ocupa 448 días (13,91%) de la historia del índice; es el segundo régimen menos frecuente después de Extreme Greed (4,63%).
7. **Índices de EE. UU. (cierre del 2026-12-18):** SPY 726,96 (+1,15%), QQQ 677,33 (+1,53%), DIA 495,36 (+1,04%), IWM 266,73 (+0,71%). **Amplitud 7.889 suben / 3.853 bajan (ratio 2,05).** Market Sentiment: High.
8. **Acciones y semis relevantes:** en E5 (acción real, cierre + after-hours) NVDA 141,26 **+2,53%** / AH −0,28%; MU 806,27 **−6,23%** / AH −0,28%; SK hynix 132,30 **−3,30%** / AH −0,42%; PANW 487,41 +4,60% / AH +0,43%. En A1 (perp tokenizado, 24/7): NVDA +2,34%, SOXL +4,85%, MU −1,41%, SNDK −1,57%, GOOGL +1,34%. MSTR, COIN, CRCL, BMNR, IREN y CRWV no figuran en ninguna de las dos tablas de esta corrida.

## Síntesis de mercado

- **Coinciden** en frío: Fear & Greed 7, Coinbase Premium negativo con racha de 86 días, 7 de 10 días de salida de ETF y un precio de BTC que acumula caída. El lado de la demanda institucional estadounidense está apagado y lleva meses así, no días.
- **Se contradicen** el frío cripto y el calor de la renta variable: la misma jornada en que BTC cae 0,78% cierra con SPY +1,15%, QQQ +1,53% y amplitud 2,05 a favor. La correlación cripto–equities no está operando hoy.
- **Se contradicen entre sí** las etiquetas del propio sitio: en A5, Binance marca "Smart Money Sentiment: Extremely Bearish" mientras OKX marca "Extremely Bullish" sobre el mismo BTC. Son etiquetas del sitio, contradictorias entre paneles: **no citables como dirección**. Lo citable son los ratios numéricos (Retail Binance 2,33; Whale Position 1,96; Retail OKX 2,29; Whale Account OKX 0,43).
- **Advertencia de dato 1:** Options Open Interest de la barra superior marcó +776,68% en 24 h. Es artefacto de panel ya confirmado. El dato bueno de opciones está en E4.
- **Advertencia de dato 2:** HTX reportó OI 24h +48,62% sobre apenas 2,00 K BTC. Es concentración en un solo venue sobre base chica; no mueve la lectura del OI agregado.
- **Advertencia de dato 3:** el OI de BTC cae tanto en A1 (−2,10%) como en A3 (−1,30%), mismo signo. Para el frontmatter vale A3, la página dedicada. La divergencia de magnitud (0,8 puntos) es menor y no cambia la dirección.
- **Funding sigue positivo pero chato** (BTC 0,0079%; predicho 0,0054–0,0095% según venue, con WhiteBIT en −0,0080%). No hay euforia apalancada que pagar; tampoco capitulación de funding.

## A1 · Panorama global

**URL:** `https://www.coinglass.com/` · **Captura:** 2026-12-18T21:36:10Z

### Barra superior y derivados

| Métrica | Valor | Cambio 24 h |
|---|---|---|
| 24h Volume (futuros) | $188.254.286.498 | −1,34% |
| Open Interest | $96.517.648.421 | +0,27% |
| 24h Liquidation | $479.213.481 | +0,40% |
| 24h Long/Short | 49,79% / 50,21% | — |
| Options Open Interest | $35,57 B | **+776,68% — artefacto, no citable** |
| CME BTC Open Interest | $4,32 B | −13,30% |
| AVG RSI | 57,57 | NEUTRAL |
| Altcoin Season Index | 68 | NEUTRAL |
| Bitcoin Dominance | 54,19% | −0,35% |
| Bitcoin Exchange Balance | 2,63 M BTC | +34,51 K |
| Fear & Greed Index | 7 | Extreme Fear |
| Gold Futures | $3.654,33 | −1,10% |
| U.S. Dollar Index | $106,130 | +0,38% |

**Funding Rate (panel):** Binance BTC/USDT (USDⓈ-M) 0,0086% · Binance BTC/USD (Token-M) 0,0100% · Bybit BTC/USDT (Token-M) 0,0062% · OKX BTC/USDT (USDⓈ-M) 0,0065%.

**Long/Short (panel):** Binance BTC/USDT Top Trader Long/Short (Positions) 1,96 (+0,51%) · Binance BTC/USDT Top Trader Long/Short (Accounts) 2,63 (+6,30%) · OKX BTC Longs/Shorts (Accounts) 2,28 (+3,64%).

**Top Gainers (4h):** ANUU $41,89 +15,58% · LAES $3,28 +15,37% · VRAX $0,003089 +12,82% · STONK $0,0679 +11,53% · VELO $0,001683 +11,02%.

**OI Change % (4h):** ZIG $3,73 K +47,02% · GALA $15,86 M +34,35% · JCT $17,39 M +31,24% · ANSEM $285,09 K +20,51% · CHEEMS $210,85 K +13,77%.

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45.586,7 | −0,78% | 0,0079% | $68,56B | −0,93% | $916,26B | $35,46B | −0,26% | −2,10% | $225,92M |
| 2 | ETH | $1.500,07 | +0,55% | 0,0077% | $39,93B | +0,87% | $182,89B | $20,20B | +0,03% | +0,78% | $109,13M |
| 3 | SOL | $57,35 | −0,92% | 0,0061% | $5,77B | +10,87% | $34,07B | $3,26B | −0,70% | +0,45% | $10,91M |
| 4 | HYPE | $65,457 | +2,27% | 0,0079% | $1,64B | −19,06% | $16,39B | $2,65B | −0,16% | +0,45% | $1,37M |
| 5 | ANT | $154,99 | +12,65% | −0,0826% | $4,64B | +135,57% | $469,37B | $2,43B | +12,65% | +38,88% | $15,18M |
| 6 | NVDA | $140,86 | +2,34% | 0,0011% | $2,92B | −26,76% | $3,39T | $1,40B | −1,55% | −5,81% | $2,73M |
| 7 | XAU | $3.660,24 | −1,12% | 0,0071% | $3,33B | −8,24% | — | $1,38B | −0,02% | −6,79% | $1,83M |
| 8 | ZEC | $663,98 | −1,70% | 0,0097% | $3,30B | −14,48% | $11,25B | $1,35B | −0,81% | −3,65% | $4,87M |
| 9 | XRP | $0,7672 | −1,60% | 0,0093% | $1,95B | −4,56% | $48,83B | $1,31B | −0,69% | +0,55% | $3,05M |
| 10 | SOXL | $44,93 | +4,85% | 0,0005% | $9,47B | +3,08% | $7,03B | $1,16B | −0,20% | +10,66% | $10,67M |
| 11 | BNB | $442,71 | −0,75% | 0,0093% | $577,96M | +7,23% | $58,12B | $900,06M | −0,42% | +1,44% | $555,70K |
| 12 | SPCX | $154,73 | +1,86% | 0,0010% | $650,55M | +22,89% | $2,09T | $639,74M | +1,18% | +1,42% | $548,73K |
| 13 | GOOGL | $283,2 | +1,34% | 0,0066% | $357,68M | −25,73% | $3,38T | $598,66M | +0,53% | +1,60% | $39,48K |
| 14 | DOGE | $0,04756 | +0,78% | 0,0087% | $890,27M | −8,47% | $7,46B | $558,57M | −0,64% | −0,56% | $1,66M |
| 15 | XAUT | $3.638,21 | −1,15% | 0,0035% | $252,08M | +14,69% | $2,72B | $558,06M | −0,14% | +2,61% | $46,64K |
| 16 | NEAR | $2,328 | +1,04% | 0,0058% | $587,10M | −0,48% | $3,06B | $551,49M | −0,63% | +2,58% | $981,91K |
| 17 | MU | $804,3 | −1,41% | 0,0010% | $2,78B | +2,98% | $915,18B | $517,32M | −1,68% | +2,00% | $2,55M |
| 18 | XYZ100 | $27.802 | +1,98% | −0,0011% | $628,41M | +27,25% | — | $513,92M | −1,14% | +49,69% | $0 |
| 19 | SP500 | $7.304,5 | +1,56% | −0,0000% | $305,77M | −28,51% | — | $471,35M | −0,92% | +2,81% | $25,01 |
| 20 | SNDK | $91,74 | −1,57% | 0,0034% | $3,05B | −17,47% | $105,09B | $425,43M | −1,79% | +5,73% | $4,52M |

### Total Bitcoin Spot ETF Net Inflow (BTC)

**Update Time del sitio:** Dec 18, 2026 - 2:05 AM (UTC-3) → **2026-12-18T05:05Z**.

| Time (UTC) | GBTC | IBIT | FBTC | TBIT | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 | −1,41K | −826,89 | −749,65 | 0 | −170,38 | 0 | 0 | 0 | 0 | 0 | +1,07K | +59,06 | **−2,03K** |
| 2026-12-16 | −517,15 | −2,73K | −3,11K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −6,36K |
| 2026-12-15 | 0 | −3,08K | −2,44K | 0 | 0 | 0 | +28,44 | 0 | 0 | 0 | 0 | 0 | −5,49K |
| 2026-12-14 | −1,01K | −3,23K | −2,43K | −88,28 | −69,36 | 0 | 0 | 0 | 0 | 0 | +781,92 | −117,71 | −6,16K |
| 2026-12-11 | 0 | −1,62K | −2,59K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −4,20K |
| 2026-12-10 | −620,98 | +809,46 | −817,40 | 0 | −172,61 | 0 | −73,41 | +93,25 | +109,12 | +15,87 | 0 | −152,77 | −809,47 |
| 2026-12-09 | 0 | +1,29K | +2,75K | 0 | −131,06 | 0 | −73,99 | 0 | 0 | 0 | −88,78 | 0 | +3,74K |
| 2026-12-08 | −232,09 | +2,87K | +6,29K | 0 | −37,98 | 0 | 0 | 0 | 0 | 0 | −65,41 | 0 | +8,82K |
| 2026-12-07 | 0 | −2,58K | +7,34K | +646,50 | 0 | − | +73,27 | 0 | 0 | 0 | 0 | −866,31 | +4,61K |
| 2026-12-04 | −213,91 | −10,00K | 0 | +126,83 | −198,77 | 0 | 0 | 0 | 0 | 0 | +81,40 | +66,26 | −10,14K |
| 2026-12-03 2024-01-11 *(acumulada histórica, no es un día)* | −457,89K | +738,78K | +176,60K | +32,09K | +38,16K | +5,00K | +13,03K | +9,54K | +5,55K | +2,16K | +33,99K | +12,74K | +609,76K |
| **Total** | −461,89K | +719,68K | +180,85K | +32,77K | +37,38K | +5,00K | +12,99K | +9,64K | +5,66K | +2,18K | +35,77K | +11,73K | **+591,74K** |

**Regla ETF aplicada:** no existe fila para el 2026-12-18 → `etf_fila_hoy_publicada: false`. El último día con al menos un fondo distinto de 0 es el **2026-12-17**. Los días negativos se contaron sobre los **10 días diarios** presentes (la fila fusionada "2026-12-03 2024-01-11" es la acumulada histórica y queda excluida): **7 de 10**.

## A2 · Volumen

**URL:** `https://www.coinglass.com/volume` · **Captura:** 2026-12-18T21:36:59Z

| Métrica | Valor | Cambio 24 h |
|---|---|---|
| Futures Volume | $188,23B | −1,35% |
| Spot Volume | $16,81B | −1,41% |
| BTC Futures Volume | $68,56B (36,42% del total futuros) | −0,94% |
| BTC Spot Volume | $5,42B (32,24% del total spot) | −3,14% |

El cambio 24 h del Spot Volume (−1,41%) está muy dentro de ±100%, así que **sí es citable** en esta corrida.

**Ranking de futuros 24 h:** BTC 68,56B (36,42%) · ETH 39,93B (21,21%) · SOXL 9,47B (5,03%) · SOL 5,77B (3,07%) · ANT 4,64B (2,46%) · XAU 3,33B (1,77%) · ZEC 3,30B (1,75%) · SNDK 3,04B (1,62%) · NVDA 2,92B (1,55%) · MU 2,78B (1,48%).

**Crypto Volume Gainers (30 d), top 10:** ANTX +56.134,01% · IVV +27.030,54% · FIGHT +8.408,10% · ANT +7.385,46% · EDEN +5.347,66% · POWER +3.781,69% · ZETA +2.666,00% · FRAX +2.640,06% · LISTA +2.425,89% · USD1 +2.221,11%.

## A3 · Open Interest BTC

**URL:** `https://www.coinglass.com/open-interest/BTC` · **Captura:** 2026-12-18T21:37:23Z

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| **Total** | 777,27K BTC | $35,43B | 100,00% | +0,03% | −0,26% | −0,22% | **−1,30%** | 1,93 | 3,87% |
| 1 Binance | 165,67K | $7,55B | 21,31% | +0,01% | −0,05% | −0,91% | +0,97% | — | 0,82% |
| 2 CME Institutional | 94,67K | $4,31B | 12,17% | 0,00% | 0,00% | 0,00% | −12,59% | — | 0,47% |
| 3 MEXC | 90,19K | $4,11B | 11,60% | −0,00% | −0,26% | +1,29% | −0,12% | — | 0,45% |
| 4 Bybit | 78,49K | $3,58B | 10,09% | +0,09% | +0,29% | −0,28% | −0,36% | — | 0,39% |
| 5 Gate | 77,28K | $3,52B | 9,94% | −0,02% | −0,77% | +1,36% | −1,61% | — | 0,38% |
| 6 Hyperliquid On-chain | 48,02K | $2,19B | 6,17% | −0,06% | −1,45% | −1,70% | +4,48% | — | 0,24% |
| 7 OKX | 44,86K | $2,04B | 5,76% | −0,02% | +0,00% | −1,04% | −0,75% | — | 0,22% |
| 8 Deribit Coin-margined | 37,87K | $1,73B | 4,88% | −0,08% | −0,27% | −0,65% | −2,58% | — | 0,19% |
| 9 BingX | 24,29K | $1,11B | 3,12% | −0,46% | −1,00% | +0,72% | +14,02% | — | 0,12% |
| 10 Bitget | 23,54K | $1,07B | 3,02% | −0,05% | −0,48% | −2,62% | −0,48% | — | 0,12% |
| 11 WhiteBIT | 21,88K | $997,51M | 2,81% | +0,03% | −0,02% | −1,30% | +0,63% | — | 0,11% |
| 12 KuCoin | 12,69K | $578,33M | 1,63% | −0,08% | −0,69% | +0,06% | −3,43% | — | 0,06% |
| 13 Crypto.com | 11,17K | $505,56M | 1,42% | −0,00% | +0,01% | +0,06% | +0,10% | — | 0,06% |
| 14 Hotcoin | 10,76K | $490,74M | 1,38% | +0,00% | +0,00% | +0,00% | +0,70% | — | 0,05% |
| 15 Bitfinex | 9,80K | $447,15M | 1,26% | +0,00% | −0,00% | +0,01% | +0,03% | — | 0,05% |
| 16 Bitunix | 8,25K | $376,28M | 1,06% | +0,48% | +0,33% | +1,23% | −5,13% | — | 0,04% |
| 17 Aster On-chain | 5,58K | $254,23M | 0,71% | +0,00% | −0,05% | −0,29% | −1,20% | — | 0,03% |
| 18 Lighter On-chain | 3,98K | $181,43M | 0,51% | +0,39% | −0,54% | +5,10% | +2,85% | — | 0,02% |
| 19 LBank | 3,25K | $147,98M | 0,41% | +0,00% | −0,30% | +0,28% | +2,30% | — | 0,02% |
| 20 Kraken | 2,91K | $132,48M | 0,37% | −0,07% | −1,05% | −3,21% | −6,60% | — | 0,01% |
| 21 HTX | 2,00K | $90,99M | 0,25% | +19,58% | −0,21% | −2,04% | **+48,62%** | — | <0,01% |
| 22 dYdX On-chain | 161,63 | $7,37M | 0,02% | +0,00% | +0,00% | −1,96% | +1,28% | — | <0,01% |

**Verificación aritmética:** suma de OI en USD por exchange = $35,42 B contra total declarado $35,43 B (0,03%) ✓. Suma de cuotas = 99,89% contra 100% (0,11 pt) ✓. Ningún venue falta.

**Open interest overview (cabecera):** BTC $35,44B · ETH $20,19B · SOL $3,26B · HYPE $2,66B · ZEC $1,35B · XRP $1,31B · BNB $899,82M.

## A4 · Funding Rate

**URL:** `https://www.coinglass.com/FundingRate` · **Captura:** 2026-12-18T21:37:56Z

Matriz de funding por activo y exchange (USDⓈ-M a la izquierda; las últimas cuatro columnas son Token-M: Binance, OKX, Bybit, Hotcoin).

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance T-M | OKX T-M | Bybit T-M | Hotcoin T-M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0,0087% | 0,0065% | 0,0061% | 0,0027% | 0,0086% | 0,0083% | 0,0095% | 0,0083% | 0,0054% | **−0,0080%** | 0,0087% | — | 0,0100% | 0,0057% | 0,0060% | **−0,0048%** |
| ETH | 0,0079% | 0,0013% | 0,0066% | 0,0100% | 0,0077% | 0,0100% | 0,0061% | 0,0074% | 0,0100% | 0,0042% | 0,0079% | — | 0,0100% | 0,0040% | 0,0077% | 0,0073% |
| SOL | 0,0100% | 0,0046% | 0,0046% | 0,0100% | 0,0100% | 0,0100% | 0,0008% | −0,0100% | 0,0054% | 0,0100% | 0,0100% | — | 0,0033% | 0,0095% | 0,0094% | 0,0129% |
| HYPE | 0,0050%* | 0,0100% | 0,0100% | 0,0050%* | 0,0050%* | 0,0050%* | 0,0050%* | 0,0050% | 0,0050%* | 0,0131%* | 0,0050%* | — | — | 0,0100% | 0,0050%* | — |
| ANT | −0,1108% | — | −0,1707% | −0,1089% | — | — | 0,0000% | — | −0,1286% | — | — | −0,0219%* | — | — | — | — |
| NVDA | 0,0000% | 0,0000% | 0,0000% | 0,0000% | — | — | 0,0000% | 0,0013% | 0,0000% | — | 0,0000% | 0,0006%* | — | — | — | — |
| XAU | 0,0112%* | 0,0102% | 0,0050%* | — | 0,0112%* | — | 0,0000% | 0,0111% | 0,0102%* | — | — | — | — | — | — | — |
| ZEC | 0,0100% | 0,0100% | 0,0100% | 0,0211% | 0,0100% | 0,0100% | 0,0102% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | — | — | — | — | — |
| XRP | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0081% | 0,0150% | 0,0100% | 0,0100% | 0,0100% | — | 0,0100% | 0,0100% | −0,0121% | 0,0079% |
| SOXL | 0,0000% | 0,0000% | 0,0000% | 0,0078% | 0,0000% | — | 0,0000% | 0,0008% | 0,0000% | — | 0,0000% | 0,0014%* | — | — | — | — |
| BNB | 0,0117% | 0,0100% | 0,0100% | 0,0077% | 0,0116% | 0,0112% | 0,0100% | 0,0112% | 0,0073% | 0,0093% | 0,0116% | — | 0,0000% | — | — | — |
| SPCX | 0,0000% | 0,0000% | 0,0000% | 0,0597% | 0,0000% | — | 0,0000% | −0,0002% | 0,0000% | — | — | −0,0009%* | — | — | — | — |
| GOOGL | 0,0130% | 0,0080% | 0,0080% | 0,1119% | 0,0128% | — | 0,0006% | 0,0126% | 0,0042% | — | 0,0130% | 0,0019%* | — | — | — | — |
| DOGE | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | — | −0,0017% | 0,0100% | 0,0100% | 0,0019% |
| XAUT | 0,0046%* | — | 0,0045%* | 0,0072%* | 0,0045%* | — | 0,0000% | 0,0042% | 0,0050%* | 0,0050%* | — | — | — | — | — | — |
| NEAR | 0,0100% | 0,0100% | 0,0100% | −0,0955% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | — | — | 0,0075% | — | 0,0100% | — |
| MU | 0,0000% | 0,0000% | 0,0000% | 0,0716% | 0,0000% | — | 0,0000% | 0,0019% | 0,0000% | — | — | 0,0006%* | — | — | — | — |
| XYZ100 | — | — | — | — | — | — | — | — | — | — | — | −0,0011%* | — | — | — | — |
| SP500 | — | — | — | — | — | — | — | — | 0,0000% | — | — | −0,0000%* | — | — | — | — |
| SNDK | 0,0000% | 0,0000% | 0,0150% | 0,0000% | 0,0000% | — | 0,0000% | 0,0018% | 0,0015% | — | — | 0,0006%* | — | — | — | — |

## A5 · Long/Short Ratio

**URL:** `https://www.coinglass.com/LongShortRatio` · **Captura:** 2026-12-18T21:38:15Z

**Taker Buy/Sell Volume (4 h):** 48,44% long ($3,43B) / 51,56% short ($3,65B).

**Encuesta del sitio "What Is Your Current BTC Sentiment?":** Very Bullish 31% · Bullish 22% · Neutral 20% · Bearish 15% · Very Bearish 12%. (Encuesta de usuarios, no dato de mercado.)

| Venue | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| Binance | 2,33 (Bullish) | 2,64 (Extremely Bullish) | 1,96 (Bullish) | Extremely Bearish |
| OKX | 2,29 (Bullish) | 0,43 (Extremely Bearish) | 1,18 (Neutral) | Extremely Bullish |
| Bybit | 2,21 (Bullish) | 2,21 (Bullish) | 0,98 (Neutral) | Extremely Bearish |

> **Nota obligatoria:** las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` son **etiquetas del sitio, contradictorias entre paneles: no citables como dirección**. Lo citable son los ratios numéricos.

### Ranking por activo (20 filas)

| # | Activo | Precio | 24h% | Long/Short (5m) | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45.611,5 | −0,70% | 1,0375 · 50,92%/49,08% | Extremely Bearish | 2,33 | Extremely Bullish | 2,29 | Extremely Bearish |
| 2 | ETH | $1.501,02 | +0,59% | 1,7917 · 64,18%/35,82% | Bearish | 1,28 | Bearish | 1,82 | Extremely Bearish |
| 3 | SOL | $57,43 | −0,81% | 1,9257 · 65,82%/34,18% | Extremely Bearish | 2,84 | Extremely Bearish | 3,29 | Extremely Bearish |
| 4 | HYPE | $65,675 | +2,87% | 1,7556 · 63,71%/36,29% | Bullish | 1,71 | Neutral | 2,69 | Extremely Bearish |
| 5 | ANT | $154,91 | +12,85% | 0,8245 · 45,19%/54,81% | Bullish | 0,19 | — | — | Extremely Bullish |
| 6 | NVDA | $140,86 | +2,32% | 0,8549 · 46,09%/53,91% | Bearish | 3,07 | Extremely Bearish | 3,33 | Extremely Bearish |
| 7 | XAU | $3.661,85 | −1,06% | 1,5145 · 60,23%/39,77% | Extremely Bearish | 2,02 | Extremely Bearish | 2,96 | — |
| 8 | ZEC | $666,76 | −1,28% | 1,5867 · 61,34%/38,66% | Extremely Bullish | 0,86 | Bullish | 1,37 | — |
| 9 | XRP | $0,7677 | −1,53% | 1,3441 · 57,34%/42,66% | Extremely Bearish | 2,25 | Bullish | 2,56 | Extremely Bearish |
| 10 | SOXL | $44,96 | +4,68% | 0,7867 · 44,03%/55,97% | Extremely Bullish | 1,15 | Neutral | 1,12 | — |
| 11 | BNB | $443,07 | −0,62% | 0,8965 · 47,27%/52,73% | Extremely Bearish | 2,23 | Bullish | 2,50 | — |
| 12 | SPCX | $154,74 | +1,89% | 1,1566 · 53,63%/46,37% | Bearish | 1,56 | Bearish | 1,63 | Extremely Bearish |
| 13 | GOOGL | $283,28 | +1,36% | 1,8417 · 64,81%/35,19% | Extremely Bearish | 4,78 | Bearish | 6,20 | Extremely Bearish |
| 14 | DOGE | $0,04758 | +0,85% | 0,499 · 33,29%/66,71% | Bearish | 1,80 | Extremely Bearish | 2,70 | Extremely Bearish |
| 15 | XAUT | $3.639,18 | −1,11% | 0,7848 · 43,97%/56,03% | Extremely Bullish | 0,84 | — | — | — |
| 16 | NEAR | $2,333 | +1,30% | 1,4795 · 59,67%/40,33% | Bullish | 1,03 | Bullish | 1,40 | — |
| 17 | MU | $804,36 | −1,56% | 1,1473 · 53,43%/46,57% | Bearish | 1,70 | Bullish | 1,97 | Extremely Bearish |
| 18 | SNDK | $91,7 | −1,56% | 0,8345 · 45,49%/54,51% | Extremely Bearish | 2,93 | Extremely Bearish | 3,22 | Extremely Bearish |
| 19 | XAG | $42,92 | −1,36% | 2,6536 · 72,63%/27,37% | Extremely Bearish | 4,00 | Bearish | 3,80 | — |
| 20 | CL | $81,02 | +0,40% | 2,046 · 67,17%/32,83% | Extremely Bearish | 2,87 | Bearish | 1,80 | — |

*(En esta corrida el ranking sí vino como `<table>` y lo leyó `__md()` con las 20 filas; el método con `__txt('Ranking')` queda como respaldo.)*

## A6 · Fear & Greed

**URL:** `https://www.coinglass.com/pro/i/FearGreedIndex` · **Captura:** 2026-12-18T21:38:32Z

**Valor actual: 7 — Extreme Fear** (tomado de A1; esta página no lo expone en el DOM).

| Régimen | Días | % de la historia |
|---|---|---|
| Extreme Fear | 448 | 13,91% |
| Fear | 1.012 | 31,43% |
| Neutral | 821 | 25,50% |
| Greed | 790 | 24,53% |
| Extreme Greed | 149 | 4,63% |

## A7 · Coinbase Premium

**URL:** `https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index` · **Captura:** 2026-12-18T21:38:50Z

| Métrica | Valor | Cambio |
|---|---|---|
| Current Premium | −0,10% | +0,03% |
| 30D Average | −0,12% | +0,01% |
| 1-Year Average | −0,07% | −0,07% |
| 1-Year Percentile | 19,73% | — |
| Z-Score (1Y) | −0,94 (Normal) | — |
| Negative Streak | **86 días** (desde 2026-09-22) | — |

**Historical Premium Rate Distribution:** Negative 38,50% (385 días) · Near-Zero 44,00% (440 días) · Positive 17,50% (175 días).

**Historical Premium Extremes (top 20):**

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | −0,27% | $77.782,75 | −23,74% |
| 2025-01-01 | −0,24% | $93.347,6 | +12,20% |
| 2026-10-31 | −0,24% | $77.180,42 | −23,19% |
| 2026-11-21 | −0,23% | $58.815,33 | — |
| 2026-02-05 | −0,23% | $72.998 | −6,70% |
| 2025-01-02 | −0,22% | $94.383,59 | +8,51% |
| 2026-11-22 | −0,22% | $60.086 | — |
| 2026-11-01 | −0,20% | $77.423,98 | −23,10% |
| 2024-10-26 | −0,20% | $66.564,51 | +47,30% |
| 2026-02-06 | −0,19% | $62.788,28 | +7,12% |
| 2026-06-04 | −0,19% | $64.018,86 | −2,34% |
| 2024-06-29 | −0,19% | $60.312,36 | +13,15% |
| 2026-12-04 | −0,19% | $52.753,09 | — |
| 2024-12-30 | −0,19% | $93.563,35 | +8,26% |
| 2024-12-31 | −0,18% | $92.620,7 | +12,02% |
| 2026-11-03 | −0,18% | $76.674,12 | −23,24% |
| 2024-12-29 | −0,18% | $95.125,59 | +7,29% |
| 2025-10-11 | +0,18% | $112.976,01 | −7,34% |
| 2026-05-28 | −0,18% | $74.316,71 | −19,26% |
| 2026-01-31 | −0,18% | $84.110,99 | −21,80% |
