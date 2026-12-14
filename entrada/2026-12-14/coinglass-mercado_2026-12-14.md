---
schema: 3
doc: mercado
fecha: 2026-12-14
captura_utc_inicio: 2026-12-14T21:36:03Z
captura_utc_fin: 2026-12-14T21:38:03Z
btc_precio: 46407.1
viewport: 1600x1200
btc_24h_pct: -3.15
btc_funding_pct: 0.0059
btc_dominance_pct: 55.17
fear_greed: 7
avg_rsi: 42.36
altcoin_season_index: 74
vol_futuros_24h: 143570000000
vol_spot_24h: 12460000000
vol_btc_futuros_24h: 46550000000
vol_btc_spot_24h: 4080000000
oi_total: 91148671722
oi_total_24h_pct: -1.57
oi_btc_total: 34940000000
oi_btc_24h_pct: -1.81
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 35230000000
options_oi_24h_pct: null
long_short_global: 48.85
coinbase_premium_pct: -0.10
coinbase_premium_30d_pct: -0.12
coinbase_premium_zscore: 0.51
coinbase_premium_percentil_1y: 66.03
coinbase_racha_negativa_dias: 82
etf_ultimo_dia: 2026-12-11
etf_flujo_ultimo_dia_btc: -4200
etf_fondo_mayor_salida: FBTC
etf_fondo_mayor_salida_btc: -2590
etf_dias_negativos_ultimos_10: 5
etf_fila_hoy_publicada: false
anomalias:
  - "A1 ETF: la fila 2026-12-14 viene con todos los fondos en guion y Total 0 = fila sin publicar, no flujo cero. Ultimo dia publicado 2026-12-11."
  - "A1 ETF: el panel lista solo 9 filas diarias publicadas (12-11 a 12-01, sin 12-05 ni 12-12); etf_dias_negativos_ultimos_10 = 5 sobre esas 9, no sobre 10."
  - "A1 Options Open Interest: el panel muestra el nivel (35.23B) sin cambio 24h; options_oi_24h_pct = null por ausencia de dato, no por artefacto."
  - "A5: las etiquetas Smart Money Sentiment y Whale bias se contradicen entre paneles (Binance Whale bias 'Extremely Bearish' con Whale Account 2.69 'Extremely Bullish'): no citables como direccion."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Mercado — 2026-12-14

- **Hora local de captura (UTC-3):** 18:36 – 18:38
- **Ventana UTC:** 2026-12-14T21:36:03Z / 2026-12-14T21:38:03Z
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200, sesión de CoinGlass iniciada. Sin OCR ni capturas.
- **Anomalías:** 4 (ver frontmatter). Ningún dato marcado como anomalía se usa como evidencia en la síntesis.

## Para el War Room

- **BTC $46.407 (−3,15% 24h).** Tercer día de descenso: el precio quedó por debajo de todos los extremos de premium registrados en 2026 salvo el del 4-dic ($52.753).
- **ETF spot BTC: el último día publicado es el 2026-12-11, con −4.200 BTC netos.** La fila de hoy todavía no está publicada. De los 9 días publicados que el panel lista, **5 fueron negativos**; el que más drena es **FBTC (−2.590 BTC el 11-dic)**, con GBTC acumulando −458,95K BTC desde el lanzamiento.
- **Coinbase Premium −0,10%, percentil 1Y 66,03%, Z-score 0,51 ("Normal"), con 82 días consecutivos en negativo desde el 2026-09-22.** La demanda institucional estadounidense está ausente de forma sostenida, pero el premium actual no es un extremo: está por encima de su propia media de 30 días (−0,12%) y lejos del mínimo histórico (−0,27%, 30-oct).
- **Dominancia de BTC 55,17% (−0,52%) y Altcoin Season Index 74 ("Neutral").** El índice en 74 es alto para un mercado en caída: las alts no están cediendo terreno frente a BTC tanto como el precio sugeriría.
- **Fear & Greed 7 ("Extreme Fear").** El régimen de Extreme Fear cubre solo **444 de 3.216 días de historia (13,81%)**: es el cuartil más raro del registro.
- **Acciones y semis en la tabla de OI:** SOXL −8,95%, NVDA −2,75%, MU −2,12%, GOOGL −1,26%, SPCX +1,60%, SNDK +0,29%. SKHYNIX aparece en los paneles sin variación 24h legible. MSTR, COIN, CRCL, BMNR, IREN y CRWV no figuran en el top-20 de OI de hoy.

## Síntesis de mercado

- Coinciden tres cosas: precio en caída (−3,15%), sentimiento en Extreme Fear (7) y flujo ETF negativo en 5 de los 9 días publicados. Es un cuadro de distribución, no de pánico terminal.
- Se contradicen el sentimiento extremo (F&G 7, percentil de régimen 13,81%) con el Coinbase Premium en percentil 66,03% y Z-score 0,51 "Normal": el miedo del índice no se refleja en un descuento estadounidense extremo.
- El OI total cae −1,57% mientras el volumen de futuros sube +69,19%: es desapalancamiento con rotación, no acumulación. El OI de BTC en monedas, en cambio, sube +1,23% en 24h (A3) contra −1,81% en USD (A1): la discrepancia es de denominador, el precio cayó más que las monedas abiertas.
- El funding de BTC sigue positivo pero mínimo (0,0059% predicho, 0,0090% en Binance USDⓈ-M). No hay prima de los largos que purgar por funding; el costo de carry para un hold largo está en su nivel neutral.
- Altcoin Season Index 74 con dominancia 55,17% es la lectura más incómoda del bloque: en una caída de BTC de −3% las alts deberían ceder más.
- Advertencia de dato: la fila ETF de hoy no está publicada y CoinGlass revisa filas hacia atrás; el valor de ayer suele aparecer recién mañana. Comparar contra el archivo de mañana antes de concluir una racha.
- Advertencia de dato: el nivel de Options OI ($35,23B) se transcribe sin su cambio 24h, que el panel no muestra hoy.

## A1 · Panorama global

- **URL:** https://www.coinglass.com/
- **Captura:** 2026-12-14T21:36:06Z

**Barra superior:** 24h Volume $143.563.817.282 (+69,18%) · Open Interest $91.148.671.722 (−1,57%) · 24h Liquidation $320.638.100 (+104,39%) · 24h Long/Short 48,85%/51,15%

**Índices:** Open Interest 91,18B (−1,54%) · Liquidation 320,64M (+104,39%) · AVG RSI 42,36 (NEUTRAL) · Altcoin Season Index 74 (NEUTRAL) · Gold Futures $3.660,53 (−1,90%) · U.S. Dollar Index $105,590 (+0,39%) · Bitcoin Dominance 55,17% (−0,52%) · Bitcoin Exchange Balance 2,64M (+20,15K) · Fear & Greed Index 7 (Extreme Fear)

**Derivados:** Open Interest $91,15B (−1,57%) · Futures Volume 24h $143,56B (+69,18%) · 24h Liquidation $320,64M (+104,39%) · **Options Open Interest $35,23B (sin cambio 24h en el panel)** · CME BTC Open Interest $4,72B (+2,04%)

**Funding de cabecera:** Binance BTC/USDT (USDⓈ-M) 0,0090% · Binance BTC/USD (Token-M) 0,0042% · Bybit BTC/USDT (Token-M) 0,0032% · OKX BTC/USDT (USDⓈ-M) 0,0060%

**Long/Short de cabecera:** Binance BTC/USDT Top Trader Long/Short (Positions) 1,87 (+12,21%) · Binance BTC/USDT Top Trader Long/Short (Accounts) 2,69 (+13,81%) · OKX BTC Longs/Shorts (Accounts) 2,32 (+9,95%) · Binance BTC/USDT Longs/Shorts (Accounts) 2,35 (+11,47%)

**Top Gainers (4h):** BR $0,3832 (+13,39%) · O $1,0068 (+12,80%) · ICNT $0,4362 (+7,18%) · SENT $0,02289 (+6,96%) · OPG $0,1541 (+6,21%)

**OI Change % (4h):** BABYDOGE $10,19K (+64,27%) · QBTS $225,20K (+45,13%) · ZIG $3,84K (+41,84%) · BR $15,24M (+37,98%) · O $47,00M (+22,11%)

**RSI (4 hour):** AIA 87,2 · BR 77,87 · US10Y 77,71 · O 77,31 · PEP 75,52

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $46407,1 | -3,15% | 0,0059% | $46,55B | +13,35% | $933,13B | $34,94B | -0,97% | -1,81% | $130,21M |
| 2 | ETH | $1425,52 | -3,49% | 0,0020% | $24,20B | +56,25% | $173,89B | $18,14B | -0,80% | -3,74% | $61,70M |
| 3 | SOL | $56,48 | -2,23% | 0,0014% | $4,20B | +48,49% | $33,53B | $3,08B | -0,49% | -3,71% | $8,68M |
| 4 | HYPE | $61,93 | +0,56% | 0,0060% | $1,54B | +54,36% | $15,47B | $2,44B | +0,26% | -0,15% | $1,15M |
| 5 | ANT | $124,87 | +3,52% | -0,0209% | $2,77B | +1692,12% | $423,81B | $1,51B | -4,16% | +14,52% | $2,94M |
| 6 | XAU | $3666,74 | -1,74% | 0,0037% | $3,77B | +986,13% | - | $1,45B | -3,50% | -2,21% | $3,60M |
| 7 | ZEC | $659,47 | -9,39% | -0,0004% | $4,32B | +64,28% | $11,24B | $1,40B | +1,45% | +1,48% | $12,12M |
| 8 | NVDA | $124,98 | -2,75% | 0,0046% | $1,92B | +524,72% | $2,97T | $1,28B | +0,20% | -2,06% | $2,06M |
| 9 | XRP | $0,7573 | -4,14% | -0,0076% | $1,51B | +53,79% | $48,20B | $1,25B | -1,77% | -5,20% | $4,36M |
| 10 | BNB | $440,48 | -2,30% | 0,0020% | $393,78M | +31,23% | $57,76B | $815,78M | -0,51% | -1,39% | $894,00K |
| 11 | SOXL | $31,74 | -8,95% | 0,0005% | $8,00B | +917,64% | $7,03B | $716,67M | -1,86% | -5,68% | $9,49M |
| 12 | SPCX | $146,95 | +1,60% | 0,0009% | $587,34M | +729,94% | $2,00T | $608,06M | +0,45% | +5,52% | $534,64K |
| 13 | NEAR | $2,336 | -6,97% | 0,0090% | $695,66M | +56,61% | $3,07B | $564,05M | +0,61% | -5,44% | $4,34M |
| 14 | XAUT | $3647,05 | -1,64% | 0,0018% | $222,90M | +562,49% | $2,73B | $550,62M | -0,11% | +5,85% | $44,79K |
| 15 | DOGE | $0,04652 | -3,00% | 0,0001% | $665,45M | +16,92% | $7,30B | $538,38M | -0,40% | -3,33% | $1,68M |
| 16 | GOOGL | $267,89 | -1,26% | 0,0020% | $356,53M | +701,66% | $3,23T | $513,47M | -0,87% | -6,21% | $157,89K |
| 17 | XYZ100 | $26061 | -1,36% | 0,0006% | $392,13M | +668,07% | - | $475,68M | -0,91% | -0,03% | $0 |
| 18 | SP500 | $7011,6 | -1,22% | 0,0006% | $407,75M | +1205,92% | - | $474,19M | +0,40% | -1,32% | $4,88K |
| 19 | MU | $755,74 | -2,12% | 0,0008% | $1,95B | +1049,27% | $839,45B | $468,86M | -6,34% | -9,12% | $2,46M |
| 20 | XAG | $41,96 | -4,38% | 0,0030% | $1,20B | +1145,09% | - | $409,43M | +0,65% | -0,05% | $1,72M |

### ETF Net Inflow (BTC) — 10 filas completas

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-11 | 0 | -1,62K | -2,59K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -4,20K |
| 2026-12-10 | -620,98 | +809,46 | -817,40 | 0 | -172,61 | 0 | -73,41 | +93,25 | +109,12 | +15,87 | 0 | -152,77 | -809,47 |
| 2026-12-09 | 0 | +1,29K | +2,75K | 0 | -131,06 | 0 | -73,99 | 0 | 0 | 0 | -88,78 | 0 | +3,74K |
| 2026-12-08 | -232,09 | +2,87K | +6,29K | 0 | -37,98 | 0 | 0 | 0 | 0 | 0 | -65,41 | 0 | +8,82K |
| 2026-12-07 | 0 | -2,58K | +7,34K | +646,50 | 0 | - | +73,27 | 0 | 0 | 0 | 0 | -866,31 | +4,61K |
| 2026-12-04 | -213,91 | -10,00K | 0 | +126,83 | -198,77 | 0 | 0 | 0 | 0 | 0 | +81,40 | +66,26 | -10,14K |
| 2026-12-03 | -1,01K | -7,14K | -3,46K | -81,49 | -302,21 | 0 | 0 | 0 | -50,93 | 0 | -188,45 | +76,40 | -12,15K |
| 2026-12-02 | 0 | +3,71K | -283,23 | 0 | -108,94 | 0 | 0 | 0 | 0 | 0 | -132,40 | 0 | +3,19K |
| 2026-12-01 | +703,18 | -6,69K | +352,43 | 0 | -302,08 | 0 | 0 | 0 | 0 | 0 | +568,92 | +87,27 | -5,28K |
| 2026-11-30 / 2024-01-11 (agregado) | -457,58K | +748,89K | +179,99K | +32,17K | +38,87K | +5,00K | +13,03K | +9,54K | +5,60K | +2,16K | +33,74K | +12,58K | +624,00K |
| **Total** | -458,95K | +729,55K | +189,57K | +32,86K | +37,62K | +5,00K | +12,96K | +9,64K | +5,66K | +2,18K | +33,92K | +11,79K | **+611,78K** |

La fila 2026-12-14 tiene todos los fondos en guion y Total 0: **fila sin publicar**. El panel no lista 2026-12-05 ni 2026-12-12 (fin de semana / sin publicación).

## A2 · Volumen

- **URL:** https://www.coinglass.com/volume
- **Captura:** 2026-12-14T21:36:32Z

**Overview 24h:** Futures Volume $143,57B (+69,19%) · Spot Volume $12,46B (+25,96%) · BTC Futures Volume $46,55B (+13,35%), 32,43% del volumen de futuros · BTC Spot Volume $4,08B (+43,95%), 32,71% del volumen spot

El cambio 24h del Spot Volume (+25,96%) está dentro de ±100%: es citable en esta corrida.

**Ranking de futuros 24h:** BTC 46,56B (32,43%) · ETH 24,20B (16,86%) · SOXL 8,00B (5,57%) · ZEC 4,32B (3,01%) · SOL 4,20B (2,93%) · XAU 3,77B (2,62%) · SNDK 3,06B (2,13%) · ANT 2,77B (1,93%) · MU 1,95B (1,36%) · NVDA 1,92B (1,34%)

**Crypto Volume Gainers (30d):** ANTX +2.564.287,87% · ANT +9.158,16% · FIGHT +7.636,12% · CCJ +4.727,27% · IVV +3.660,16% · EDEN +3.421,41% · POWER +3.291,58% · IGV +3.048,50% · TDG +2.627,12% · MMT +2.602,53%

## A3 · Open Interest BTC

- **URL:** https://www.coinglass.com/open-interest/BTC
- **Captura:** 2026-12-14T21:36:48Z

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| Total | 752,68K BTC | $34,94B | 100,00% | +0,01% | -0,61% | -0,15% | +1,23% | 1,33 | 3,74% |
| 1 Binance | 156,21K | $7,25B | 20,74% | -0,01% | +0,20% | +0,35% | +1,69% | -- | 0,78% |
| 2 CME Institutional | 101,57K | $4,71B | 13,48% | 0,00% | 0,00% | 0,00% | +4,19% | -- | 0,51% |
| 3 MEXC | 88,55K | $4,11B | 11,76% | +0,10% | -0,41% | -0,28% | -2,17% | -- | 0,44% |
| 4 Bybit | 81,08K | $3,76B | 10,76% | -0,12% | -2,48% | -1,95% | -4,42% | -- | 0,40% |
| 5 Gate | 68,66K | $3,19B | 9,11% | -0,00% | -2,18% | -0,12% | +0,79% | -- | 0,34% |
| 6 Hyperliquid On-chain | 46,08K | $2,14B | 6,12% | +0,07% | -2,00% | -1,26% | +7,44% | -- | 0,23% |
| 7 OKX | 45,33K | $2,10B | 6,01% | -0,02% | -0,52% | -0,36% | -0,07% | -- | 0,23% |
| 8 Deribit Coin-margined | 35,50K | $1,65B | 4,73% | +0,01% | +0,38% | +0,30% | +2,55% | -- | 0,18% |
| 9 Bitget | 23,40K | $1,09B | 3,10% | -0,05% | -1,69% | -0,64% | -1,00% | -- | 0,12% |
| 10 WhiteBIT | 20,78K | $965,57M | 2,76% | -0,02% | +0,02% | +0,24% | -1,05% | -- | 0,10% |
| 11 BingX | 16,26K | $754,44M | 2,15% | +0,41% | +4,13% | +5,91% | +24,89% | -- | 0,08% |
| 12 KuCoin | 13,83K | $641,84M | 1,83% | +0,02% | +2,06% | +2,22% | +3,13% | -- | 0,07% |
| 13 Crypto.com | 11,18K | $523,01M | 1,49% | -0,03% | +0,06% | +0,17% | +0,09% | -- | 0,06% |
| 14 Hotcoin | 9,26K | $429,84M | 1,23% | +0,00% | -3,63% | +0,40% | -0,98% | -- | 0,05% |
| 15 Bitunix | 9,13K | $423,56M | 1,21% | +0,29% | +0,07% | -1,26% | +10,04% | -- | 0,05% |
| 16 Bitfinex | 9,00K | $417,98M | 1,19% | +0,00% | -0,01% | -0,01% | -0,01% | -- | 0,04% |
| 17 Aster On-chain | 5,62K | $261,04M | 0,74% | -0,08% | +0,09% | -0,18% | +0,39% | -- | 0,03% |
| 18 Lighter On-chain | 4,03K | $187,05M | 0,53% | +0,08% | -1,71% | +0,47% | -5,05% | -- | 0,02% |
| 19 Kraken | 2,97K | $137,70M | 0,39% | -0,14% | +0,13% | +0,11% | +0,29% | -- | 0,01% |
| 20 LBank | 2,80K | $129,86M | 0,37% | +0,13% | -0,67% | -1,48% | +4,85% | -- | 0,01% |
| 21 HTX | 1,32K | $61,40M | 0,17% | -0,07% | -3,38% | -4,66% | -20,07% | -- | <0,01% |
| 22 dYdX On-chain | 131,89 BTC | $6,12M | 0,01% | +0,01% | +0,14% | +0,03% | +1,59% | -- | <0,01% |

**Verificación aritmética:** suma de OI en USD = $34,94B vs total declarado $34,94B (desvío <0,02%, dentro de 0,5%). Suma de cuotas = 99,88% vs 100% (dentro de 1 punto). **Concentración en un solo venue:** ninguna; el mayor cambio 24h es BingX +24,89% y el menor HTX −20,07%, ambos dentro de ±30%.

## A4 · Funding Rate

- **URL:** https://www.coinglass.com/FundingRate
- **Captura:** 2026-12-14T21:37:13Z

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0,0090% | 0,0059% | 0,0031% | 0,0086% | 0,0090% | 0,0090% | 0,0046% | 0,0090% | 0,0078% | -0,0029% | 0,0090% | - |
| ETH | 0,0036% | -0,0015% | -0,0010% | -0,0038% | 0,0036% | 0,0035% | 0,0014% | 0,0033% | 0,0002% | 0,0100% | 0,0036% | - |
| SOL | 0,0032% | -0,0018% | -0,0002% | -0,0001% | 0,0033% | 0,0034% | 0,0042% | -0,0037% | -0,0045% | 0,0035% | 0,0033% | - |
| HYPE | 0,0050% | 0,0002% | -0,0014% | -0,0022% | 0,0050% | 0,0050% | 0,0022% | 0,0050% | 0,0019% | 0,0050% | 0,0050% | - |
| ANT | -0,0363% | - | -0,0059% | -0,0138% | - | - | 0,0000% | - | -0,0393% | - | - | -0,0012% |
| XAU | 0,0047% | 0,0033% | 0,0000% | - | 0,0046% | - | 0,0000% | 0,0044% | 0,0048% | - | - | - |
| ZEC | -0,0016% | -0,0106% | -0,0023% | 0,0019% | -0,0016% | -0,0012% | -0,0031% | -0,0007% | -0,0075% | 0,0100% | -0,0016% | - |
| NVDA | 0,0060% | 0,0078% | 0,0065% | 0,0000% | - | - | 0,0000% | 0,0055% | 0,0049% | - | 0,0059% | 0,0023% |
| XRP | -0,0090% | -0,0115% | -0,0097% | -0,0070% | -0,0089% | -0,0071% | -0,0032% | 0,0139% | -0,0105% | 0,0100% | -0,0090% | - |
| BNB | 0,0000% | 0,0043% | -0,0003% | 0,0100% | 0,0000% | -0,0050% | 0,0027% | -0,0005% | 0,0100% | 0,0100% | 0,0000% | - |
| SOXL | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | - | 0,0000% | 0,0013% | 0,0000% | - | 0,0000% | 0,0016% |
| SPCX | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | - | 0,0000% | -0,0002% | 0,0000% | - | - | 0,0006% |
| NEAR | 0,0090% | 0,0028% | 0,0100% | 0,0100% | 0,0092% | 0,0100% | 0,0100% | 0,0100% | 0,0082% | 0,0100% | - | - |
| XAUT | 0,0036% | - | -0,0017% | 0,0050% | 0,0036% | - | 0,0000% | 0,0040% | 0,0050% | 0,0050% | - | - |
| DOGE | -0,0044% | -0,0001% | -0,0031% | -0,0080% | -0,0043% | 0,0003% | 0,0022% | 0,0043% | -0,0009% | 0,0100% | -0,0044% | - |
| GOOGL | 0,0023% | 0,0000% | 0,0000% | 0,0000% | 0,0016% | - | 0,0000% | 0,0003% | 0,0000% | - | 0,0019% | 0,0006% |
| XYZ100 | - | - | - | - | - | - | - | - | - | - | - | 0,0006% |
| SP500 | - | - | - | - | - | - | - | - | 0,0000% | - | - | 0,0006% |
| MU | 0,0000% | 0,0000% | 0,0000% | 0,0058% | 0,0000% | - | 0,0000% | 0,0005% | 0,0000% | - | - | 0,0016% |
| XAG | 0,0024% | 0,0117% | 0,0024% | 0,0027% | - | - | 0,0000% | 0,0018% | 0,0053% | - | - | - |

Columnas Token-M (Binance / OKX / Bybit / Hotcoin): BTC 0,0042% / 0,0080% / 0,0065% / 0,0020%.

## A5 · Long/Short Ratio

- **URL:** https://www.coinglass.com/LongShortRatio
- **Captura:** 2026-12-14T21:37:29Z

**Paneles de cabecera** (las etiquetas `Smart Money Sentiment` y `Whale bias` son etiquetas del sitio, contradictorias entre paneles: no citables como dirección; lo citable son los ratios numéricos):

| Panel | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| 1 (Binance BTC/USDT) | 2,35 Bullish | 2,69 Extremely Bullish | 1,86 Bullish | Extremely Bearish |
| 2 (OKX BTC) | 2,32 Bullish | 0,33 Extremely Bearish | 0,40 Extremely Bearish | Bullish |
| 3 | 2,02 Bullish | 2,02 Bullish | 0,99 Neutral | Extremely Bearish |

**Ranking por activo** (no es `<table>`; leído con `__txt`). 20 primeras filas:

| # | Activo | Precio | 24h% | L/S (5m) | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $46430,7 | -3,12% | 1,1867 | 54,27% | 45,73% | Extremely Bearish | 2,35 | Bullish | 2,32 | Extremely Bearish |
| 2 | ETH | $1426,82 | -3,41% | 1,1008 | 52,40% | 47,60% | Extremely Bearish | 2,12 | Bearish | 3,40 | Extremely Bearish |
| 3 | SOL | $56,54 | -2,20% | 0,9168 | 47,83% | 52,17% | Extremely Bearish | 3,22 | Extremely Bearish | 3,45 | Extremely Bearish |
| 4 | HYPE | $61,946 | +0,49% | 1,0695 | 51,68% | 48,32% | Bullish | 1,60 | Neutral | 2,46 | Extremely Bearish |
| 5 | ANT | $124,99 | +3,48% | 1,5094 | 60,15% | 39,85% | Bullish | 0,17 | - | - | - |
| 6 | XAU | $3666,83 | -1,74% | 0,5103 | 33,79% | 66,21% | Extremely Bearish | 1,81 | Extremely Bearish | 2,42 | - |
| 7 | ZEC | $659,91 | -9,37% | 0,8275 | 45,28% | 54,72% | Extremely Bullish | 1,18 | Neutral | 2,28 | - |
| 8 | NVDA | $124,94 | -2,81% | 1,8225 | 64,57% | 35,43% | Extremely Bearish | 7,18 | Extremely Bearish | 6,45 | - |
| 9 | XRP | $0,7573 | -4,18% | 0,4526 | 31,16% | 68,84% | Extremely Bearish | 2,18 | Extremely Bullish | 2,65 | Extremely Bearish |
| 10 | BNB | $440,61 | -2,33% | 0,7109 | 41,55% | 58,45% | Extremely Bearish | 2,37 | Bullish | 2,58 | - |
| 11 | SOXL | $31,72 | -9,09% | 0,7947 | 44,28% | 55,72% | Extremely Bearish | 5,00 | Extremely Bearish | 4,15 | - |
| 12 | SPCX | $146,9 | +1,56% | 1,2104 | 54,76% | 45,24% | Bearish | 1,78 | Bearish | 1,66 | - |
| 13 | NEAR | $2,334 | -7,01% | 0,4286 | 30,00% | 70,00% | Bearish | 1,25 | Bullish | 1,54 | - |
| 14 | XAUT | $3646,96 | -1,64% | 0,5108 | 33,81% | 66,19% | Extremely Bullish | 0,87 | - | - | - |
| 15 | DOGE | $0,04652 | -3,00% | 0,8426 | 45,73% | 54,27% | Bearish | 1,83 | Extremely Bearish | 3,06 | Extremely Bearish |
| 16 | GOOGL | $267,96 | -1,25% | 0,8051 | 44,60% | 55,40% | Extremely Bearish | 5,94 | Extremely Bearish | 7,38 | - |
| 17 | MU | $754,91 | -2,15% | 1,2904 | 56,34% | 43,66% | Neutral | 0,92 | Bullish | 1,01 | - |
| 18 | XAG | $41,97 | -4,33% | 0,7132 | 41,63% | 58,37% | Extremely Bearish | 5,83 | Extremely Bearish | 3,71 | - |
| 19 | CL | $76,92 | +0,51% | 0,9175 | 47,85% | 52,15% | Extremely Bearish | 5,67 | Extremely Bearish | 3,02 | - |
| 20 | SNDK | $87,43 | +0,29% | 1,2732 | 56,01% | 43,99% | Extremely Bearish | 2,26 | Extremely Bearish | 2,11 | - |

## A6 · Fear & Greed

- **URL:** https://www.coinglass.com/pro/i/FearGreedIndex
- **Captura:** 2026-12-14T21:37:44Z
- **Valor actual (de A1):** 7 — Extreme Fear. El DOM de esta página no expone el valor actual.

**Distribución histórica de regímenes:**

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 444 | 13,81% |
| Fear | 1012 | 31,47% |
| Neutral | 821 | 25,53% |
| Greed | 790 | 24,56% |
| Extreme Greed | 149 | 4,63% |

Total 3.216 días.

## A7 · Coinbase Premium

- **URL:** https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index
- **Captura:** 2026-12-14T21:38:03Z

**Current Premium −0,10%** (+0,02%) · 30D Average −0,12% (+0,03%) · 1-Year Average −0,07% (−0,07%) · **1-Year Percentile 66,03%** · **Z-Score (1Y) 0,51 ("Normal")** · **Negative Streak 82 días, desde 2026-09-22**

**Distribución histórica del premium:** Negative 38,30% (383 días) · Near-Zero 44,20% (442 días) · Positive 17,50% (175 días)

**Historical Premium Extremes:**

| Fecha | Premium | BTC Price | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0,27% | $77.782,75 | -23,74% |
| 2025-01-01 | -0,24% | $93.347,6 | +12,20% |
| 2026-10-31 | -0,24% | $77.180,42 | -23,19% |
| 2026-11-21 | -0,23% | $58.815,33 | - |
| 2026-02-05 | -0,23% | $72.998 | -6,70% |
| 2025-01-02 | -0,22% | $94.383,59 | +8,51% |
| 2026-11-22 | -0,22% | $60.086 | - |
| 2026-11-01 | -0,20% | $77.423,98 | -23,10% |
| 2024-10-26 | -0,20% | $66.564,51 | +47,30% |
| 2026-02-06 | -0,19% | $62.788,28 | +7,12% |
| 2026-06-04 | -0,19% | $64.018,86 | -2,34% |
| 2024-06-29 | -0,19% | $60.312,36 | +13,15% |
| 2026-12-04 | -0,19% | $52.753,09 | - |
| 2024-12-30 | -0,19% | $93.563,35 | +8,26% |
| 2024-12-31 | -0,18% | $92.620,7 | +12,02% |
| 2026-11-03 | -0,18% | $76.674,12 | -23,24% |
| 2024-12-29 | -0,18% | $95.125,59 | +7,29% |
| 2025-10-11 | +0,18% | $112.976,01 | -7,34% |
| 2026-05-28 | -0,18% | $74.316,71 | -19,26% |
| 2026-01-31 | -0,18% | $84.110,99 | -21,80% |

## Verificación cruzada entre páginas

| Dato | A1 (barra, 21:36) | Otra página | Divergencia |
|---|---|---|---|
| Liquidaciones 24h | $320.638.100 | C1 $320,74M (21:42) | 0,03% ✓ |
| Volumen futuros 24h | $143,56B | A2 $143,57B (21:36) | 0,01% ✓ |
| OI BTC | $34,94B | A3 $34,94B (21:36) | <0,02% ✓ |

Ninguna divergencia supera el 5%.
