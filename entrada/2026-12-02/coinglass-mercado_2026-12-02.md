---
schema: 3
doc: mercado
fecha: 2026-12-02
captura_utc_inicio: 2026-12-02T21:36
captura_utc_fin: 2026-12-02T21:49
btc_precio: 59162.4
viewport: 1600x1200
btc_24h_pct: -1.90
btc_funding_pct: 0.0078
btc_dominance_pct: 58.43
fear_greed: 11
avg_rsi: 51.27
altcoin_season_index: 62
vol_futuros_24h: 155850000000
vol_spot_24h: 13240000000
vol_btc_futuros_24h: 48400000000
vol_btc_spot_24h: 4260000000
oi_total: 106269624271
oi_total_24h_pct: -2.09
oi_btc_total: 42730000000
oi_btc_24h_pct: -1.53
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 35810000000
options_oi_24h_pct: null
long_short_global: "50.1/49.9"
coinbase_premium_pct: -0.14
coinbase_premium_30d_pct: -0.13
coinbase_premium_zscore: -0.92
coinbase_premium_percentil_1y: 20.82
coinbase_racha_negativa_dias: 70
etf_ultimo_dia: 2026-12-01
etf_flujo_ultimo_dia_btc: -5280
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -6690
etf_dias_negativos_ultimos_10: 9
etf_fila_hoy_publicada: false
anomalias:
  - "sesion de CoinGlass cerrada: la barra superior muestra 'Login' (verificado en todas las paginas de la corrida). Afecta a C2 'Liquidated in 24h'. No se intento iniciar sesion."
  - "Options Open Interest 24h = +985.67%, artefacto de panel (>±100%): options_oi_24h_pct va null y el porcentaje no se cita. El nivel (35.81B) si se transcribe."
  - "cambio 24h del Spot Volume (A2) = -40.84%, dentro de ±100%: se cita normalmente (no aplica la regla de artefacto de este campo en esta corrida)."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias); cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter estan en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
# btc_precio es el precio de referencia de la corrida, tomado de la tabla de A1 al inicio de la captura. Cada seccion registra su propio precio en el cuerpo.
---

# CoinGlass · Mercado · 2026-12-02

- **Fecha (America/New_York al inicio de la captura):** 2026-12-02
- **Hora local del sitio:** 18:36 – 18:49 (hora del sitio, UTC-3)
- **Ventana UTC:** 2026-12-02T21:36 / 2026-12-02T21:49
- **Método:** extracción por JavaScript sobre el DOM. Sin captura de pantalla, sin OCR, sin llamadas a la API interna.
- **Viewport:** 1600×1200
- **Anomalías:** 3 (ver frontmatter). La sesión de CoinGlass está cerrada; el `options_oi_24h_pct` queda inutilizable.

## Para el War Room

1. **BTC $59.162 (−1,90% 24h).** Dominancia 58,43% (−0,20 pts).
2. **ETF spot BTC: último día publicado 2026-12-01, −5.280 BTC netos.** La fila de hoy (12-02) aparece sin publicar (todos los fondos en 0/−), no es flujo cero. De las 10 filas de la tabla, 9 están publicadas y **las 9 son negativas**. El que más drena es **IBIT: −6.690 BTC** el 01-12, y su racha de salidas atraviesa toda la tabla (−8,79K el 20-11, −8,32K el 23-11, −8,58K el 19-11).
3. **Coinbase Premium −0,14%, percentil 1Y 20,82%, Z-score −0,92, racha negativa de 70 días desde el 2026-09-22.** La demanda institucional estadounidense sigue pagando por debajo del offshore, de forma sostenida, no puntual.
4. **Dominancia BTC 58,43%; Altcoin Season Index 62 (NEUTRAL).**
5. **Fear & Greed 11 (Extreme Fear).** El régimen "Extreme Fear" cubre apenas **432 días, 13,48% de la historia** del índice (3.204 días): es una lectura estadísticamente infrecuente, no un estado habitual.
6. **Acciones cripto y semis en la tabla de OI (24h):** NVDA −3,34%, SOXL −7,66%, MU −1,57%, GOOGL −2,48%, SPCX +1,18%. SNDK y SKHYNIX aparecen en el ranking de volumen de A2 (3,86B y 3,46B) pero no en la tabla de OI, por lo que no tienen variación 24h en esta corrida. MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecieron en ninguna tabla de esta corrida.

## Síntesis de mercado

- El precio cae 1,90% con **OI bajando 2,09%** y **volumen de futuros −22,29%**: contracción de participación, no expansión apalancada. Las liquidaciones de 24h (240,56M) caen 28,32%.
- **Funding positivo pero plano** (BTC 0,0078%; matriz de A4 casi toda entre 0,0061% y 0,0100%): los largos siguen pagando, no hay pánico de cortos ni euforia de largos.
- **Coherencia del eje estadounidense:** Coinbase Premium negativo persistente (70 días), ETF en salidas 9 de 9 días publicados, y las acciones cripto/semis en rojo fuerte (SOXL −7,66%). Las tres lecturas apuntan al mismo lado y se refuerzan.
- **Contradicción interna de A5:** los ratios de Binance muestran Retail 3,04 y Whale Account 3,52 (largos dominantes) mientras la etiqueta "Smart Money Sentiment" dice *Extremely Bearish* en el mismo panel, y el ranking marca BTC con Long/Short (5m) de 0,7668 (43,40%/56,60%, cortos dominantes). **Las etiquetas del sitio no son citables como dirección** (ver nota en A5); lo citable son los ratios numéricos, y esos no coinciden entre ventanas temporales distintas.
- **Fear & Greed 11 con BTC en 59K** es la combinación que el régimen histórico marca como infrecuente (13,48% de los días). No es señal por sí misma.
- **Advertencias de dato:** (a) la sesión de CoinGlass está cerrada y eso cuesta el reparto de "Liquidated in 24h" en C2; (b) Options OI marca +985,67% a 24h, artefacto de panel, y **ese porcentaje no puede usarse como evidencia**; (c) ningún venue superó ±30% de cambio de OI a 24h, así que no hay concentración en un solo venue esta corrida.

### Verificaciones cruzadas entre páginas

| Dato | Fuente 1 | Fuente 2 | Divergencia |
|---|---|---|---|
| Liquidaciones 24h | A1 barra: $240.559.946 (21:36 UTC) | C1: $240,44M (21:44 UTC) | 0,05% — OK |
| Volumen futuros 24h | A1 barra: $155.776.234.584 (21:36 UTC) | A2: $155,85B (21:37 UTC) | 0,05% — OK |
| OI BTC total | A1 tabla: $42,74B (21:36 UTC) | A3 fila All: $42,73B (21:38 UTC) | 0,02% — OK |

Ninguna divergencia supera el 5%.

---

## A1 · Panorama global

- **URL:** https://www.coinglass.com/
- **Captura:** 2026-12-02T21:36 UTC

### Barra superior

| Métrica | Valor | 24h |
|---|---|---|
| 24h Volume | $155.776.234.584 | −22,32% |
| Open Interest | $106.269.624.271 | −2,09% |
| 24h Liquidation | $240.559.946 | −28,32% |
| 24h Long/Short | 50,1% / 49,9% | — |

### Índices de cabecera

| Índice | Valor | Cambio |
|---|---|---|
| AVG RSI | 51,27 (NEUTRAL) | — |
| Altcoin Season Index | 62 (NEUTRAL) | — |
| Gold Futures | $3.660,10 | +1,48% |
| U.S. Dollar Index | $104,810 | +0,12% |
| Bitcoin Dominance | 58,43% | −0,20% |
| Bitcoin Exchange Balance | 2,61M BTC | +2,90K |
| Fear & Greed Index | 11 | Extreme Fear |

### Panel de derivados

| Métrica | Valor | 24h |
|---|---|---|
| Open Interest | $106,27B | −2,09% |
| Futures Volume (24h) | $155,78B | −22,32% |
| 24h Liquidation | $240,56M | −28,32% |
| Options Open Interest | $35,81B | +985,67% → **artefacto de panel, porcentaje no citable** |
| CME BTC Open Interest | $4,98B | −2,77% |

### Funding de cabecera

| Mercado | Funding |
|---|---|
| Binance BTC/USDT (USDⓈ-M) | 0,0086% |
| Binance BTC/USD (Token-M) | 0,0064% |
| Bybit BTC/USDT (Token-M) | 0,0069% |
| OKX BTC/USDT (USDⓈ-M) | 0,0063% |

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59162,4 | −1,90% | 0,0078% | $48,40B | −28,57% | $1,20T | $42,74B | −1,51% | −1,50% | $85,77M |
| 2 | ETH | $1658,35 | −1,28% | 0,0073% | $24,25B | −24,12% | $203,76B | $19,80B | −1,52% | −1,77% | $45,57M |
| 3 | SOL | $71,72 | −2,10% | 0,0096% | $3,91B | −13,21% | $42,77B | $3,92B | −1,20% | −2,01% | $4,38M |
| 4 | HYPE | $65,616 | −3,96% | 0,0079% | $1,61B | −40,24% | $16,62B | $2,69B | −2,34% | −3,93% | $1,89M |
| 5 | XRP | $0,9339 | −2,45% | 0,0079% | $1,28B | −20,06% | $59,53B | $1,65B | −0,69% | −3,86% | $1,45M |
| 6 | ZEC | $779,32 | −8,14% | 0,0063% | $4,64B | −32,00% | $13,39B | $1,64B | −2,61% | −11,61% | $9,84M |
| 7 | XAU | $3666,97 | +1,51% | 0,0009% | $4,33B | −1,06% | — | $1,34B | −0,48% | −4,00% | $3,37M |
| 8 | ANT | $112,22 | +1,58% | −0,0391% | $2,42B | +0,58% | $442,96B | $1,15B | +1,33% | +11,74% | $1,68M |
| 9 | NVDA | $151,92 | −3,34% | 0,0047% | $2,57B | −30,28% | $3,66T | $1,11B | −0,79% | −6,53% | $2,24M |
| 10 | SOXL | $41,96 | −7,66% | 0,0006% | $10,23B | −8,96% | $7,03B | $1,09B | −4,44% | −16,67% | $10,34M |
| 11 | SPCX | $139,16 | +1,18% | −0,0014% | $676,28M | −29,41% | $1,90T | $930,60M | −1,39% | −1,76% | $358,26K |
| 12 | BNB | $562,55 | −1,26% | 0,0041% | $389,55M | −26,97% | $74,14B | $894,58M | −0,80% | −4,19% | $330,68K |
| 13 | NEAR | $3,283 | +0,98% | 0,0086% | $988,20M | +3,30% | $4,34B | $778,52M | +0,26% | +2,26% | $2,15M |
| 14 | DOGE | $0,05845 | −0,97% | 0,0082% | $770,75M | −22,44% | $9,21B | $762,41M | −0,75% | −4,51% | $869,77K |
| 15 | GOOGL | $291,59 | −2,48% | 0,0039% | $447,81M | −23,41% | $3,55T | $674,81M | −0,92% | −3,68% | $73,90K |
| 16 | EVAA | $19,3919 | +30,55% | −0,0316% | $2,84B | +11,65% | $309,81M | $627,14M | +7,41% | +23,03% | $4,30M |
| 17 | MU | $719,24 | −1,57% | 0,0044% | $1,76B | −9,44% | $816,60B | $574,15M | −1,57% | −3,28% | $1,73M |
| 18 | XAUT | $3650,76 | +1,38% | 0,0035% | $230,99M | +2,80% | $2,73B | $541,61M | −0,33% | −2,28% | $129,74K |
| 19 | SP500 | $7399,2 | −0,10% | 0,0004% | $269,12M | −41,95% | — | $501,37M | +0,39% | +5,12% | $253,50 |
| 20 | CL | $87,6 | +1,44% | 0,0005% | $667,71M | −11,35% | — | $489,50M | +0,37% | +1,54% | $642,85K |

### Top Gainers (4h)

| # | Activo | Precio | Cambio |
|---|---|---|---|
| 1 | SI | $0,01904 | +43,17% |
| 2 | EVAA | $19,4335 | +29,82% |
| 3 | MARSCOIN | $0,04896 | +19,59% |
| 4 | STONK | $0,06114 | +16,73% |
| 5 | FIGHT | $0,026224 | +11,52% |

### OI Change % (4h)

| # | Activo | OI | Cambio |
|---|---|---|---|
| 1 | APE | $26,56M | +107,19% |
| 2 | SI | $530,93K | +55,98% |
| 3 | CHEEMS | $140,50K | +51,38% |
| 4 | MARSCOIN | $20,18M | +40,81% |
| 5 | WDAY | $32,48K | +29,22% |

### Long/Short de cabecera

| Mercado | Métrica | Cambio | Valor |
|---|---|---|---|
| Binance BTC/USDT | Top Trader Long/Short (Positions) | −0,96% | 2,27 |
| Binance BTC/USDT | Top Trader Long/Short (Accounts) | +28,57% | 3,47 |
| OKX BTC | Longs/Shorts (Accounts) | +34,70% | 2,95 |
| Binance BTC/USDT | Longs/Shorts (Accounts) | +32,08% | 3,01 |

### RSI (4 hour) — top 5

| # | Activo | Precio | RSI |
|---|---|---|---|
| 1 | STONK | $0,06114 | 86,52 |
| 2 | ESP | $0,0849 | 85,74 |
| 3 | DDOG | $193,96 | 85,31 |
| 4 | VLO | $357,36 | 85,13 |
| 5 | DFEN | $51,64 | 84,36 |

### ETF Net Inflow (BTC) — 10 filas completas

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | − | − | − | − | − | − | − | − | − | − | − | − | 0 |
| 2026-12-01 | +703,18 | −6,69K | +352,43 | 0 | −302,08 | 0 | 0 | 0 | 0 | 0 | +568,92 | +87,27 | −5,28K |
| 2026-11-30 | 0 | −6,84K | 0 | −225,06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −7,06K |
| 2026-11-27 | −379,89 | −5,40K | −343,55 | −94,15 | −203,16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −6,43K |
| 2026-11-25 | −232,44 | −5,51K | −108,69 | −249,16 | −304,34 | 0 | −162,20 | 0 | 0 | 0 | −1,00K | 0 | −7,58K |
| 2026-11-24 | 0 | −2,86K | −718,48 | −258,00 | −168,19 | 0 | 0 | 0 | +112,67 | 0 | +65,32 | +50,62 | −3,78K |
| 2026-11-23 | 0 | −8,32K | +217,19 | 0 | −205,76 | 0 | 0 | 0 | 0 | 0 | −997,76 | 0 | −9,30K |
| 2026-11-20 | −529,38 | −8,79K | −1,17K | 0 | −112,98 | 0 | 0 | 0 | −27,44 | 0 | −208,20 | +37,12 | −10,80K |
| 2026-11-19 | −220,51 | −8,58K | −728,14 | −496,53 | 0 | 0 | 0 | 0 | 0 | +4,76 | 0 | +786,84 | −9,24K |
| 2026-11-18 | −312,69 | −2,29K | −1,07K | −297,28 | −563,76 | 0 | −27,73 | 0 | 0 | 0 | −161,74 | 0 | −4,72K |
| *Desde inicio (2024-01-11)* | −455,91K | +797,49K | +183,91K | +33,79K | +40,43K | +5,00K | +13,22K | +9,54K | +5,51K | +2,16K | +36,05K | +11,70K | +682,90K |
| *Total* | −456,88K | +742,20K | +180,34K | +32,17K | +38,57K | +5,00K | +13,03K | +9,54K | +5,60K | +2,16K | +34,31K | +12,67K | +618,72K |

**Regla ETF aplicada:** la fila 2026-12-02 tiene todos los fondos en 0/−, es **fila sin publicar**, no flujo cero (`etf_fila_hoy_publicada: false`). El último día con al menos un fondo distinto de 0 es **2026-12-01**. Las 10 filas se transcriben completas porque CoinGlass revisa filas hacia atrás y las herramientas comparan archivos para detectar revisiones.

---

## A2 · Volumen

- **URL:** https://www.coinglass.com/volume
- **Captura:** 2026-12-02T21:37 UTC

### Overview 24h

| Métrica | Valor | 24h |
|---|---|---|
| Futures Volume | $155,85B | −22,29% |
| Spot Volume | $13,24B | −40,84% |
| BTC Futures Volume | $48,40B (31,06% del volumen de futuros) | −28,57% |
| BTC Spot Volume | $4,26B (32,19% del volumen spot) | −27,95% |

### Ranking de volumen de futuros 24h

| Símbolo | Volumen | Cuota |
|---|---|---|
| BTC | 48,41B | 31,06% |
| ETH | 24,26B | 15,57% |
| SOXL | 10,24B | 6,57% |
| ZEC | 4,64B | 2,98% |
| XAU | 4,33B | 2,78% |
| SOL | 3,91B | 2,51% |
| SNDK | 3,86B | 2,48% |
| SKHYNIX | 3,46B | 2,22% |
| EVAA | 2,84B | 1,82% |
| NVDA | 2,57B | 1,65% |

### Crypto Volume Gainers (30d)

| # | Símbolo | Precio | 24h% | Vol 24h | Vol 24h% | Vol 30d% |
|---|---|---|---|---|---|---|
| 1 | ANT | $112,2 | +1,75% | $2,42B | +0,59% | +33907,67% |
| 2 | XLF | $57,371 | +0,67% | $1,27M | −24,54% | +8145,32% |
| 3 | LNG | $328 | +4,95% | $1,56M | +173,73% | +7251,71% |
| 4 | FIGHT | $0,026213 | +13,56% | $1,23B | +62,18% | +4102,10% |
| 5 | USD1 | $0,9993 | −0,01% | $542,95K | −63,05% | +3474,81% |
| 6 | IVV | $725,2 | +0,22% | $248,66K | +114,64% | +3140,01% |
| 7 | IGV | $98,9 | −0,40% | $6,84M | +20,71% | +2738,43% |
| 8 | PIEVERSE | $2,914 | +0,52% | $420,83M | +27,42% | +2439,10% |
| 9 | NVDL | $13,99 | −6,23% | $29,68M | −19,05% | +2383,73% |
| 10 | MMT | $0,1169 | −2,91% | $95,80M | +56,24% | +1786,57% |

---

## A3 · Open Interest BTC

- **URL:** https://www.coinglass.com/open-interest/BTC
- **Captura:** 2026-12-02T21:38 UTC

| # | Exchange | OI (BTC) | OI | Cuota | 1h | 4h | 24h | OI/Vol 24h |
|---|---|---|---|---|---|---|---|---|
| — | **All** | 721,79K BTC | $42,73B | 100% | −1,53% | −0,46% | −1,53% | 0,8824 |
| 1 | CME | 84,05K BTC | $4,97B | 11,63% | −0,96% | −0,64% | −2,88% | 1,2582 |
| 2 | Binance | 149,95K BTC | $8,87B | 20,76% | −0,98% | −0,51% | −0,06% | 0,7121 |
| 3 | OKX | 46,70K BTC | $2,76B | 6,46% | −1,34% | −0,82% | −0,72% | 0,4846 |
| 4 | Bybit | 83,05K BTC | $4,91B | 11,5% | −0,55% | +0,63% | −1,59% | 1,0716 |
| 5 | KuCoin | 11,74K BTC | $694,53M | 1,62% | −1,87% | −3,33% | −8,98% | 1,819 |
| 6 | Gate | 66,04K BTC | $3,91B | 9,14% | −2,05% | −1,41% | +7,87% | 1,1478 |
| 7 | Bitget | 23,97K BTC | $1,42B | 3,31% | −0,33% | +0,63% | +0,02% | 0,5808 |
| 8 | BingX | 14,25K BTC | $843,50M | 1,97% | +1,02% | +0,56% | +8,33% | 0,8514 |
| 9 | MEXC | 99,74K BTC | $5,90B | 13,81% | −4,41% | +0,00% | −8,60% | 1,8854 |
| 10 | Bitunix | 8,88K BTC | $525,92M | 1,23% | −3,25% | −1,66% | +7,25% | 0,2682 |
| 11 | Hyperliquid | 35,31K BTC | $2,09B | 4,89% | −1,87% | −1,31% | −1,93% | 0,8612 |
| 12 | LBank | 2,82K BTC | $166,68M | 0,39% | +0,52% | +0,91% | +3,75% | 0,6902 |
| 13 | Hotcoin | 9,21K BTC | $544,89M | 1,27% | −0,99% | −0,59% | −1,91% | 0,2438 |
| 14 | Crypto.com | 11,17K BTC | $670,43M | 1,56% | −0,37% | −0,14% | −0,50% | 3,218 |
| 15 | WhiteBIT | 21,41K BTC | $1,27B | 2,96% | −1,23% | −0,80% | −0,61% | 3,0224 |
| 16 | HTX | 6,02K BTC | $356,22M | 0,83% | −1,12% | −0,93% | −6,00% | 1,9032 |
| 17 | dYdX | 196,25 BTC | $11,60M | 0,02% | −0,99% | −0,54% | −2,39% | 3,8877 |
| 18 | Deribit | 25,87K BTC | $1,54B | 3,6% | −0,02% | −0,29% | −4,04% | 0,7494 |
| 19 | Bitfinex | 8,92K BTC | $528,21M | 1,23% | −1,00% | −0,72% | −1,81% | 10,9213 |
| 20 | Kraken | 2,20K BTC | $130,26M | 0,3% | −0,53% | −0,06% | −3,33% | 0,3804 |
| 21 | Aster | 6,18K BTC | $365,94M | 0,85% | −1,18% | −0,52% | −2,05% | 0,9491 |
| 22 | Lighter | 4,12K BTC | $243,97M | 0,57% | −1,48% | +0,44% | −2,57% | 0,2832 |

**Verificación aritmética:** suma de OI por exchange = $42,72B vs total declarado $42,73B → **0,018%, dentro de la tolerancia de 0,5%**. Suma de cuotas = **99,90%**, dentro de la tolerancia de 1 punto.

**Concentración en un solo venue:** ninguna. El mayor movimiento de OI a 24h es BingX +8,33% y MEXC −8,60%, ambos muy por debajo del umbral de ±30%.

---

## A4 · Funding Rate

- **URL:** https://www.coinglass.com/FundingRate
- **Captura:** 2026-12-02T21:38 UTC

Matriz de funding por activo y exchange. Las dos últimas columnas del sitio son Token-M (Binance, OKX, Bybit) y Hotcoin. `*` marca el valor tal como lo rotula el sitio.

| Símbolo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance (T) | OKX (T) | Bybit (T) | Hotcoin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0,0087% | 0,0063% | 0,0069% | 0,0061% | 0,0085% | 0,0087% | 0,0080% | 0,0087% | 0,0015% | 0,0100% | 0,0086% | — | 0,0064% | 0,0098% | 0,0100% | 0,0106% |
| ETH | 0,0100% | 0,0044% | 0,0091% | 0,0021% | 0,0100% | 0,0100% | 0,0051% | 0,0100% | −0,0003% | 0,0096% | 0,0100% | — | 0,0100% | 0,0091% | 0,0082% | 0,0119% |
| SOL | 0,0100% | 0,0079% | 0,0100% | 0,0086% | 0,0100% | 0,0100% | 0,0088% | 0,0100% | 0,0095% | 0,0100% | 0,0100% | — | 0,0100% | 0,0100% | 0,0100% | 0,0122% |
| HYPE | 0,0050%* | 0,0100% | 0,0100% | 0,0050%* | 0,0050%* | 0,0050%* | 0,0050%* | 0,0050% | 0,0050%* | 0,0050%* | 0,0050%* | — | — | −0,0214% | −0,0232%* | — |
| XRP | 0,0093% | 0,0038% | 0,0100% | 0,0100% | 0,0092% | 0,0100% | 0,0090% | 0,0142% | 0,0063% | −0,0065% | 0,0093% | — | 0,0100% | 0,0100% | 0,0100% | 0,0110% |
| ZEC | 0,0062% | 0,0052% | 0,0018% | 0,0044% | 0,0063% | 0,0079% | 0,0052% | 0,0066% | 0,0074% | 0,0100% | 0,0063% | — | — | — | — | — |
| XAU | 0,0010%* | 0,0000% | 0,0000% | — | 0,0011%* | — | 0,0000% | 0,0014% | 0,0000% | — | — | — | — | — | — | — |
| ANT | −0,0601% | — | −0,0663% | −0,0325% | — | — | −0,0035% | — | −0,0688% | — | — | −0,0092%* | — | — | — | — |
| NVDA | 0,0055% | 0,0096% | 0,0000% | 0,0244% | — | — | 0,0000% | 0,0059% | 0,0000% | — | 0,0055% | 0,0006%* | — | — | — | — |
| SOXL | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | — | 0,0000% | 0,0012% | 0,0000% | — | 0,0000% | 0,0006%* | — | — | — | — |
| SPCX | −0,0025% | 0,0000% | 0,0000% | 0,0000% | −0,0027% | — | 0,0000% | −0,0033% | 0,0000% | — | — | 0,0005%* | — | — | — | — |
| BNB | 0,0000% | 0,0094% | 0,0100% | −0,0087% | 0,0000% | 0,0100% | 0,0100% | 0,0004% | 0,0039% | 0,0100% | 0,0000% | — | 0,0050% | — | — | — |
| NEAR | 0,0100% | 0,0100% | 0,0097% | 0,0100% | 0,0100% | 0,0100% | 0,0034% | 0,0100% | 0,0080% | 0,0100% | — | — | 0,0100% | — | 0,0100% | — |
| DOGE | 0,0078% | 0,0100% | 0,0100% | 0,0100% | 0,0079% | 0,0100% | 0,0095% | 0,0079% | 0,0100% | −0,0039% | 0,0079% | — | 0,0100% | 0,0100% | 0,0100% | 0,0100% |
| GOOGL | 0,0081% | 0,0071% | 0,0000% | 0,0048% | 0,0081% | — | 0,0050% | 0,0080% | 0,0040% | — | 0,0080% | 0,0006%* | — | — | — | — |
| EVAA | 0,0050%* | — | 0,0050%* | 0,0100%* | −0,0445%* | −0,1188%* | −0,2379% | 0,0043% | −0,1264%* | — | 0,0050%* | — | — | — | — | — |
| MU | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | — | 0,0000% | 0,0007% | 0,0000% | — | — | 0,0006%* | — | — | — | — |
| XAUT | 0,0018%* | — | 0,0048%* | 0,0050%* | 0,0049%* | — | 0,0000% | 0,0022% | 0,0047%* | 0,0050%* | — | — | — | — | — | — |
| SP500 | — | — | — | — | — | — | — | — | 0,0000% | — | — | 0,0004%* | — | — | — | — |
| CL | 0,0000% | 0,0000% | 0,0000% | 0,0000% | −0,0114% | — | 0,0000% | 0,0000% | 0,0000% | — | — | 0,0006%* | — | — | — | — |

---

## A5 · Long/Short Ratio

- **URL:** https://www.coinglass.com/LongShortRatio
- **Captura:** 2026-12-02T21:38 UTC

### Cabecera

| Métrica | Valor |
|---|---|
| Ventana seleccionada | 4 hour |
| 4H Long Volume | $2,40B (49,59%) |
| 4H Short Volume | $2,44B (50,41%) |

Encuesta del sitio "What Is Your Current BTC Sentiment?": Very Bullish 34%, Bullish 22%, Neutral 16%, Bearish 15%, Very Bearish 14%.

### Paneles Binance Bitcoin Long/Short Ratio

**Panel 1 (Binance):**

| Tipo | Long/Short | Sentimiento (etiqueta del sitio) |
|---|---|---|
| Retail | 3,04 | 🔥 Extremely Bullish |
| Whale Account | 3,52 | 🔥 Extremely Bullish |
| Whale Position | 2,28 | Bullish |
| Smart Money Sentiment | — | 🔥 Extremely Bearish |

**Panel 2:**

| Tipo | Long/Short | Sentimiento (etiqueta del sitio) |
|---|---|---|
| Retail | 2,95 | 🔥 Extremely Bullish |
| Whale Account | 0,89 | Bearish |
| Whale Position | 2,65 | 🔥 Extremely Bullish |
| Smart Money Sentiment | — | 🔥 Extremely Bullish |

**Panel 3:**

| Tipo | Long/Short | Sentimiento (etiqueta del sitio) |
|---|---|---|
| Retail | 2,37 | Bullish |
| Whale Account | 2,37 | Bullish |
| Whale Position | 0,98 | Neutral |
| Smart Money Sentiment | — | 🔥 Extremely Bearish |

> **Nota obligatoria sobre Smart Money / Whale bias:** las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` son **etiquetas del sitio, contradictorias entre paneles: no citables como dirección**. En esta corrida el panel 1 y el panel 3 dan "Extremely Bearish" para Smart Money mientras el panel 2 da "Extremely Bullish", con los mismos activos. Lo citable son los ratios numéricos.

### Ranking por activo (20 primeras filas)

| # | Activo | Precio | 24h% | Long/Short (5m) | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59163,6 | −1,89% | 0,7668 · 43,40%/56,60% | 🔥 Extremely Bearish | 3,04 | 🔥 Extremely Bullish | 2,95 | 🔥 Extremely Bearish |
| 2 | ETH | $1658,14 | −1,24% | 1,006 · 50,15%/49,85% | 🔥 Extremely Bearish | 2,75 | 🔥 Extremely Bullish | 3,46 | 🔥 Extremely Bearish |
| 3 | SOL | $71,75 | −2,05% | 0,7612 · 43,22%/56,78% | 🔥 Extremely Bearish | 3,60 | Bearish | 2,66 | 🔥 Extremely Bearish |
| 4 | HYPE | $65,593 | −3,93% | 0,5033 · 33,48%/66,52% | 🔥 Extremely Bullish | 1,71 | Neutral | 1,94 | 🔥 Extremely Bearish |
| 5 | XRP | $0,9337 | −2,46% | 0,9316 · 48,23%/51,77% | 🔥 Extremely Bearish | 2,82 | 🔥 Extremely Bullish | 3,11 | 🔥 Extremely Bearish |
| 6 | ZEC | $779,25 | −7,95% | 1,3283 · 57,05%/42,95% | 🔥 Extremely Bullish | 1,06 | Bullish | 0,96 | — |
| 7 | XAU | $3667,25 | +1,51% | 1,0133 · 50,33%/49,67% | 🔥 Extremely Bearish | 1,73 | 🔥 Extremely Bearish | 2,83 | — |
| 8 | ANT | $112,25 | +1,64% | 2,0798 · 67,53%/32,47% | Bullish | 0,26 | — | — | — |
| 9 | NVDA | $151,93 | −3,35% | 1,2422 · 55,40%/44,60% | 🔥 Extremely Bearish | 5,43 | 🔥 Extremely Bearish | 4,91 | — |
| 10 | SOXL | $41,95 | −7,43% | 1,2707 · 55,96%/44,04% | 🔥 Extremely Bullish | 2,43 | 🔥 Extremely Bearish | 1,95 | — |
| 11 | SPCX | $139,1 | +1,30% | 0,3089 · 23,60%/76,40% | 🔥 Extremely Bearish | 3,10 | Bullish | 2,81 | — |
| 12 | BNB | $562,48 | −1,20% | 0,866 · 46,41%/53,59% | 🔥 Extremely Bearish | 2,61 | Neutral | 1,59 | — |
| 13 | NEAR | $3,287 | +1,17% | 0,9186 · 47,88%/52,12% | Bullish | 1,31 | Bullish | 1,96 | — |
| 14 | DOGE | $0,05845 | −0,93% | 0,5931 · 37,23%/62,77% | 🔥 Extremely Bearish | 2,71 | 🔥 Extremely Bearish | 2,67 | 🔥 Extremely Bearish |
| 15 | GOOGL | $291,65 | −2,51% | 0,9029 · 47,45%/52,55% | 🔥 Extremely Bearish | 4,24 | Neutral | 5,87 | — |
| 16 | EVAA | $19,3926 | +29,17% | 1,2386 · 55,33%/44,67% | 🔥 Extremely Bullish | 0,41 | — | — | — |
| 17 | MU | $719,5 | −1,33% | 0,6 · 37,50%/62,50% | Bullish | 1,85 | Bullish | 1,30 | — |
| 18 | XAUT | $3650,76 | +1,38% | 0,3401 · 25,38%/74,62% | 🔥 Extremely Bullish | 1,10 | — | — | — |
| 19 | CL | $87,63 | +1,45% | 0,5316 · 34,71%/65,29% | Bullish | 1,36 | 🔥 Extremely Bearish | 1,30 | — |
| 20 | XAG | $44,63 | +3,17% | 0,8215 · 45,10%/54,90% | 🔥 Extremely Bearish | 4,63 | Bearish | 3,11 | — |

*Nota de extracción: en esta corrida el ranking sí se sirvió como `<table>` y `__md()` lo capturó completo (20 filas).*

---

## A6 · Fear & Greed

- **URL:** https://www.coinglass.com/pro/i/FearGreedIndex
- **Captura:** 2026-12-02T21:39 UTC
- **Valor actual:** 11 — Extreme Fear (tomado de A1; el valor actual no está en el DOM de esta página)

### Distribución histórica de regímenes

| Régimen | Días | % de la historia |
|---|---|---|
| Extreme Fear | 432 | 13,48% |
| Fear | 1.012 | 31,59% |
| Neutral | 821 | 25,62% |
| Greed | 790 | 24,66% |
| Extreme Greed | 149 | 4,65% |

Total implícito: 3.204 días. El régimen actual (Extreme Fear) es el **segundo menos frecuente** de los cinco.

---

## A7 · Coinbase Premium

- **URL:** https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index
- **Captura:** 2026-12-02T21:39 UTC

### Current Premium

| Métrica | Valor | Cambio |
|---|---|---|
| Current Premium | −0,14% | +0,04% |
| 30D Average | −0,13% | −0,02% |
| 1-Year Average | −0,07% | −0,07% |
| 1-Year Percentile | 20,82% | — |
| Z-Score (1Y) | −0,92 (Normal) | — |
| Negative Streak | 70 días | desde 2026-09-22 |

### Distribución histórica de la tasa de premium

| Régimen | % (días) |
|---|---|
| Negative | 37,40% (374 días) |
| Near-Zero | 44,50% (445 días) |
| Positive | 18,10% (181 días) |

### Historical Premium Extremes

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | −0,27% | $77.782,75 | −23,74% |
| 2024-03-10 | +0,24% | $68.480,01 | +4,58% |
| 2025-01-01 | −0,24% | $93.347,6 | +12,20% |
| 2026-10-31 | −0,24% | $77.180,42 | −23,19% |
| 2024-03-09 | +0,24% | $68.289,16 | +1,55% |
| 2026-11-21 | −0,23% | $58.815,33 | — |
| 2026-02-05 | −0,23% | $72.998 | −6,70% |
| 2025-01-02 | −0,22% | $94.383,59 | +8,51% |
| 2026-11-22 | −0,22% | $60.086 | — |
| 2026-11-01 | −0,20% | $77.423,98 | −23,10% |
| 2024-10-26 | −0,20% | $66.564,51 | +47,30% |
| 2026-02-06 | −0,19% | $62.788,28 | +7,12% |
| 2026-06-04 | −0,19% | $64.018,86 | −2,34% |
| 2024-06-29 | −0,19% | $60.312,36 | +13,15% |
| 2024-12-30 | −0,19% | $93.563,35 | +8,26% |
| 2024-12-31 | −0,18% | $92.620,7 | +12,02% |
| 2026-11-03 | −0,18% | $76.674,12 | — |
| 2024-12-29 | −0,18% | $95.125,59 | +7,29% |
| 2025-10-11 | +0,18% | $112.976,01 | −7,34% |
| 2026-05-28 | −0,18% | $74.316,71 | −19,26% |
