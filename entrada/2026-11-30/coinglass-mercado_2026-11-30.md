---
schema: 3
doc: mercado
fecha: 2026-11-30
captura_utc_inicio: 2026-11-30T21:36:20Z
captura_utc_fin: 2026-11-30T21:38:42Z
btc_precio: 58833.6
viewport: 1600x1200
btc_24h_pct: -1.10
btc_funding_pct: 0.0049
btc_dominance_pct: 58.35
fear_greed: 20
avg_rsi: 51.88
altcoin_season_index: 60
vol_futuros_24h: 194920000000
vol_spot_24h: 16110000000
vol_btc_futuros_24h: 67250000000
vol_btc_spot_24h: 5790000000
oi_total: 107435226345
oi_total_24h_pct: 2.15
oi_btc_total: 43020000000
oi_btc_24h_pct: 3.45
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 32220000000
options_oi_24h_pct: null
long_short_global: "49.79/50.21"
coinbase_premium_pct: -0.16
coinbase_premium_30d_pct: -0.14
coinbase_premium_zscore: -0.52
coinbase_premium_percentil_1y: 31.78
coinbase_racha_negativa_dias: 68
etf_ultimo_dia: 2026-11-27
etf_flujo_ultimo_dia_btc: -6430
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -5400
etf_dias_negativos_ultimos_10: 8
etf_fila_hoy_publicada: false
anomalias:
---


"Options Open Interest marcó +955.79% en 24h (nivel 32.22B): artefacto de panel, el porcentaje va null y no se cita"

"Sesión de CoinGlass cerrada: el nav muestra 'Login' y C2 pide 'Sign in' para 'Liquidated in 24h'"

"La tabla ETF no trae fila para 2026-11-26 (sí 11-27 y 11-25); la fila 2026-11-30 está sin publicar (todos los fondos en 0/guion)"

"etf_dias_negativos_ultimos_10 se calcula sobre 9 filas publicadas de las 10 visibles (la décima es la fila sin publicar de hoy)"

# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);

# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_,

# muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport;

# oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance_1pct

# y se agregan las vistas libro_futagg_, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h,

# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC

# (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass — Mercado · 2026-11-30

Fecha (America/New_York al inicio): 2026-11-30

Hora local del navegador (UTC-3): 18:36 – 18:38

Ventana UTC: 2026-11-30T21:36:20Z / 2026-11-30T21:38:42Z

Método: extracción por JavaScript sobre el DOM, viewport 1600×1200. Sin OCR, sin API interna.

Anomalías: 4 (ver frontmatter). Options OI 24h, el dato de "Liquidated in 24h" y la fila ETF de hoy no son citables.

## Para el War Room

BTC 58.834 USD, −1,10% en 24h. El mercado cripto sigue en el rango bajo del trimestre: la media móvil de direcciones y el precio están muy por debajo de los niveles de octubre (BTC cotizaba sobre 77.000 el 30-oct según los extremos de premium de A7).

ETF spot de BTC: último día publicado 2026-11-27 con −6.430 BTC de salida neta. De los 9 días publicados en la ventana visible, 8 fueron negativos (solo 11-16 fue positivo, +121 BTC). El fondo que más drena con holgura es IBIT (−5.400 BTC el 27-nov, y −8.3K el 23-nov, −8.8K el 20-nov, −8.6K el 19-nov). La fila de hoy todavía no está publicada.

Coinbase Premium −0,16%, percentil 31,78% de 1 año, Z-Score −0,52 ("Normal"), y racha negativa de 68 días consecutivos desde el 2026-09-22. Como proxy de demanda institucional estadounidense: descuento persistente, pero no en extremo histórico (el mínimo del año fue −0,27% el 30-oct).

Dominancia de BTC 58,35% (−0,43%) y Altcoin Season Index 60 (NEUTRAL): ni rotación clara a alts ni huida a BTC.

Fear & Greed 20 — "Extreme Fear". Régimen poco frecuente: Extreme Fear ocupa solo 430 días (13,43%) del histórico, contra 1.012 días de Fear (31,61%) y 149 de Extreme Greed (4,65%).

Acciones cripto y semis en la tabla de OI (variación 24h): SOXL +3,14%, NVDA +0,92%, GOOGL +5,33%, SKHYNIX +7,04%, MU +4,08%, SNDK +0,60%, SPCX +2,67%. MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen en el top 20 por OI de hoy.

## Síntesis de mercado

El volumen de futuros 24h ($194,92B, +67,39%) y el de spot ($16,11B, +25,64%) suben fuerte con precio a la baja: expansión de actividad en un día rojo, no apatía.

Contradicción a registrar: el funding sigue levemente positivo en casi toda la matriz (BTC predicted 0,0040%–0,0100% según venue, negativo solo en OKX y Bybit a −0,0007%) mientras Fear & Greed marca Extreme Fear. Los largos siguen pagando aunque el sentimiento esté en pánico.

Coinbase Premium negativo + 8 de 9 días de salidas ETF apuntan en la misma dirección: la demanda estadounidense de spot está ausente, y eso es lo relevante para quien tiene exposición vía ETF o acciones cripto.

El OI total subió +2,15% en 24h con BTC −1,10%: se agregó apalancamiento contra el precio. El OI de BTC creció +3,45%.

Ningún exchange supera ±30% de cambio de OI 24h; el máximo es MEXC +12,99%. No hay concentración en un solo venue hoy.

Las etiquetas de sentimiento del sitio son contradictorias entre paneles (ver A5) y no son citables como dirección.

Advertencia de dato: el cambio 24h de Options OI (+955,79%) es artefacto; la sesión de CoinGlass está cerrada, lo que anula el reparto de "Liquidated in 24h" en el archivo de liquidaciones.

## A1 · Panorama global

https://www.coinglass.com/ · captura 2026-11-30T21:36:23Z

Barra superior: 24h Volume $194.941.162.997 (+67,41%) · Open Interest $107.435.226.345 (+2,15%) · 24h Liquidation $333.446.247 (−0,66%) · 24h Long/Short 49,79%/50,21%

Índices: AVG RSI 51,88 (NEUTRAL) · Altcoin Season Index 60 (NEUTRAL) · Gold Futures $3.627,30 (−0,68%) · U.S. Dollar Index $104,390 (+0,40%) · Bitcoin Dominance 58,35% (−0,43%) · Bitcoin Exchange Balance 2,60M BTC (+5,55K) · Fear & Greed Index 20 — Extreme Fear

Paneles: Options Open Interest $32,22B (+955,79% — artefacto, no citable) · CME BTC Open Interest $5,62B (−1,24%) · Funding Rate Binance BTC/USDT (USDⓈ-M) 0,0061%, Binance BTC/USD (Token-M) 0,0038%, Bybit BTC/USDT (Token-M) −0,0008%, OKX BTC/USDT (USDⓈ-M) −0,0006%

Long/Short (paneles): Binance BTC/USDT Top Trader Long/Short (Positions) 2,09 (+2,85%) · Binance BTC/USDT Top Trader Long/Short (Accounts) 4,3 (+19,93%) · OKX BTC Longs/Shorts (Accounts) 3,61 (+17,97%)

Top Gainers (4h): NES $0,311 +24,84% · NESA $0,3108 +24,77% · PCVX $78,15 +21,98% · MANTRA $0,002317 +17,27% · BE $208,05 +17,07%

OI Change (4h): ZIG $2,77K +53,72% · MANTRA $7,97M +31,35% · LIGHT $16,66M +27,08% · NES $6,65M +22,85% · ETHBTC $3,30M +14,37%

RSI (4 hour): PCVX 92,82 · FIGHT 90,66 · BE 90,06 · NET 87,86 · JST 87,69

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $58833,6 | -1,10% | 0,0049% | $67,27B | +42,16% | $1,18T | $43,12B | +1,17% | +3,68% | $116,60M |
| 2 | ETH | $1640,14 | -0,04% | 0,0081% | $29,84B | +26,97% | $199,94B | $19,97B | +1,20% | +1,61% | $50,73M |
| 3 | SOL | $71,07 | +0,49% | 0,0097% | $4,44B | +7,20% | $42,05B | $3,95B | +0,68% | +0,24% | $6,73M |
| 4 | HYPE | $64,933 | +1,17% | 0,0061% | $2,58B | +56,34% | $16,32B | $2,66B | +1,53% | +1,49% | $1,90M |
| 5 | ZEC | $774,94 | +5,95% | 0,0069% | $6,24B | +32,21% | $13,16B | $1,75B | +1,30% | +4,07% | $11,84M |
| 6 | XRP | $0,9311 | -0,10% | 0,0082% | $1,60B | +8,92% | $59,10B | $1,75B | +0,83% | +1,02% | $1,87M |
| 7 | XAU | $3633,6 | -0,88% | 0,0049% | $4,46B | +442,85% | - | $1,41B | -0,23% | +2,07% | $3,19M |
| 8 | SOXL | $39,44 | +3,14% | 0,0294% | $10,28B | +375,26% | $7,03B | $1,23B | -4,06% | -18,12% | $6,88M |
| 9 | NVDA | $151,72 | +0,92% | 0,0017% | $3,37B | +320,53% | $3,68T | $1,08B | -0,32% | -9,47% | $2,94M |
| 10 | SPCX | $136,89 | +2,67% | -0,0112% | $1,54B | +96,37% | $1,87T | $997,78M | -0,01% | +6,30% | $995,96K |
| 11 | BNB | $549,93 | -0,16% | 0,0029% | $433,44M | -7,63% | $72,13B | $884,61M | +0,45% | -2,25% | $738,20K |
| 12 | ANT | $105,39 | +13,59% | -0,0153% | $2,56B | +1322,09% | $405,74B | $865,47M | +2,64% | +32,77% | $2,51M |
| 13 | DOGE | $0,05799 | +2,06% | 0,0055% | $923,99M | +10,97% | $9,10B | $768,69M | -0,17% | +1,05% | $719,37K |
| 14 | NEAR | $2,971 | +1,36% | 0,0089% | $606,54M | +6,14% | $3,90B | $682,94M | +0,92% | +0,67% | $919,83K |
| 15 | GOOGL | $294,34 | +5,33% | 0,0012% | $697,96M | +506,92% | $3,59T | $655,18M | -0,67% | +12,49% | $53,86K |
| 16 | EVAA | $17,5098 | +141,86% | 0,2871% | $4,88B | +35,74% | $303,98M | $621,91M | -3,92% | +90,40% | $16,24M |
| 17 | SKHYNIX | $934,71 | +7,04% | 0,0008% | $5,05B | +622,96% | - | $604,37M | +3,91% | -0,49% | $4,08M |
| 18 | MU | $689,92 | +4,08% | 0,0050% | $1,75B | +360,63% | $783,63B | $596,70M | -2,02% | +2,31% | $1,17M |
| 19 | XAUT | $3617,82 | -0,86% | -0,0005% | $233,70M | +224,65% | $2,71B | $581,08M | -0,76% | -4,67% | $209,05K |
| 20 | SNDK | $88,96 | +0,60% | 0,0010% | $4,52B | +340,08% | $102,25B | $515,17M | -1,07% | -8,69% | $7,77M |

### ETF Bitcoin spot — Net Inflow (BTC)

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-27 | -379,89 | -5,40K | -343,55 | -94,15 | -203,16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6,43K |
| 2026-11-25 | -232,44 | -5,51K | -108,69 | -249,16 | -304,34 | 0 | -162,20 | 0 | 0 | 0 | -1,00K | 0 | -7,58K |
| 2026-11-24 | 0 | -2,86K | -718,48 | -258,00 | -168,19 | 0 | 0 | 0 | +112,67 | 0 | +65,32 | +50,62 | -3,78K |
| 2026-11-23 | 0 | -8,32K | +217,19 | 0 | -205,76 | 0 | 0 | 0 | 0 | 0 | -997,76 | 0 | -9,30K |
| 2026-11-20 | -529,38 | -8,79K | -1,17K | 0 | -112,98 | 0 | 0 | 0 | -27,44 | 0 | -208,20 | +37,12 | -10,80K |
| 2026-11-19 | -220,51 | -8,58K | -728,14 | -496,53 | 0 | 0 | 0 | 0 | 0 | +4,76 | 0 | +786,84 | -9,24K |
| 2026-11-18 | -312,69 | -2,29K | -1,07K | -297,28 | -563,76 | 0 | -27,73 | 0 | 0 | 0 | -161,74 | 0 | -4,72K |
| 2026-11-17 | -272,91 | -3,23K | 0 | -201,99 | 0 | 0 | 0 | -55,51 | 0 | 0 | +16,96 | +44,71 | -3,70K |
| 2026-11-16 | -529,78 | +1,17K | -173,02 | -65,84 | 0 | -99,53 | 0 | 0 | -58,18 | 0 | -101,06 | -22,97 | +120,96 |
| Acumulado (desde 2024-01-11) | -455,11K | +799,55K | +184,08K | +34,06K | +40,43K | +5,10K | +13,22K | +9,60K | +5,57K | +2,16K | +36,13K | +11,68K | +686,48K |
| Total | -457,58K | +755,73K | +179,99K | +32,39K | +38,87K | +5,00K | +13,03K | +9,54K | +5,60K | +2,16K | +33,74K | +12,58K | +631,06K |

La fila 2026-11-30 tiene todos los fondos en 0/guion: fila sin publicar, no flujo cero. No hay fila para 2026-11-26.

## A2 · Volumen

https://www.coinglass.com/volume · captura 2026-11-30T21:37:00Z

Futures Volume 24h: $194,92B (+67,39%)

Spot Volume 24h: $16,11B (+25,64%) — bajo ±100%, el porcentaje es citable hoy

BTC Futures Volume: $67,25B (+42,13%) — 34,50% del volumen de futuros

BTC Spot Volume: $5,79B (+53,81%) — 35,94% del volumen spot

Ranking de futuros 24h: BTC 67,25B (34,50%) · ETH 29,83B (15,31%) · SOXL 10,28B (5,27%) · ZEC 6,24B (3,20%) · SKHYNIX 5,05B (2,59%) · EVAA 4,88B (2,50%) · SNDK 4,52B (2,32%) · XAU 4,46B (2,29%) · SOL 4,44B (2,28%) · NVDA 3,37B (1,73%)

Crypto Volume Gainers (30d): LNG +147.061,60% · INSM +43.948,22% · ANT +34.624,54% · USD1 +3.735,73% · IGV +2.360,32% · NVDL +2.287,32% · PIEVERSE +2.236,55% · FIGHT +2.172,46% · MMT +1.655,62% · HOT +1.652,45%

## A3 · Open Interest BTC

https://www.coinglass.com/open-interest/BTC · captura 2026-11-30T21:37:20Z

| # | Exchange | OI (BTC) | OI | Cuota | 1h | 4h | 24h | OI/Vol24h |
|---|---|---|---|---|---|---|---|---|
| — | All | 731,37K BTC | $43,02B | 100% | +0,88% | +1,77% | +3,45% | 0,6396 |
| 1 | CME | 95,70K | $5,63B | 13,08% | +1,20% | -0,25% | -1,10% | 1,1747 |
| 2 | Binance | 153,23K | $9,01B | 20,93% | +2,03% | +3,44% | +4,61% | 0,5191 |
| 3 | OKX | 47,12K | $2,77B | 6,43% | +0,72% | +1,32% | +4,99% | 0,347 |
| 4 | Bybit | 83,34K | $4,90B | 11,38% | +0,51% | +0,78% | +0,79% | 0,821 |
| 5 | KuCoin | 12,36K | $726,68M | 1,68% | -1,77% | +5,04% | +4,22% | 1,4615 |
| 6 | Gate | 62,52K | $3,68B | 8,54% | +0,03% | +1,13% | -0,39% | 0,8829 |
| 7 | Bitget | 26,09K | $1,53B | 3,56% | +2,41% | +1,53% | +10,27% | 0,4345 |
| 8 | BingX | 15,15K | $890,85M | 2,07% | +0,55% | -2,91% | +10,45% | 0,5918 |
| 9 | MEXC | 90,75K | $5,33B | 12,4% | -0,93% | +4,11% | +12,99% | 0,9695 |
| 10 | Bitunix | 9,24K | $543,34M | 1,26% | +1,72% | +4,00% | +8,62% | 0,2009 |
| 11 | Hyperliquid | 37,74K | $2,22B | 5,15% | +2,07% | +0,87% | -0,11% | 0,5214 |
| 12 | LBank | 2,66K | $156,26M | 0,36% | -0,87% | +0,90% | +2,12% | 0,538 |
| 13 | Hotcoin | 9,21K | $541,60M | 1,25% | +1,23% | -0,31% | -2,78% | 0,1973 |
| 14 | Crypto.com | 11,28K | $673,19M | 1,56% | +0,74% | +0,20% | -1,11% | 1,6123 |
| 15 | WhiteBIT | 21,24K | $1,25B | 2,9% | -0,27% | +1,60% | +3,62% | 3,8161 |
| 16 | HTX | 6,75K | $396,79M | 0,92% | +0,69% | -0,87% | -6,05% | 1,8937 |
| 17 | dYdX | 198,03 | $11,64M | 0,02% | +1,98% | +1,18% | -0,31% | 5,3881 |
| 18 | Deribit | 25,23K | $1,49B | 3,46% | +1,58% | +2,07% | +3,22% | 0,5384 |
| 19 | Bitfinex | 8,91K | $524,32M | 1,21% | +1,13% | -0,37% | -1,46% | 8,5631 |
| 20 | Kraken | 2,46K | $144,37M | 0,33% | +2,70% | +10,97% | +6,18% | 0,2303 |
| 21 | Aster | 6,25K | $367,31M | 0,85% | +1,61% | +0,94% | -0,51% | 0,7204 |
| 22 | Lighter | 3,97K | $233,66M | 0,54% | +1,44% | +1,38% | -3,60% | 0,221 |

Verificación: suma de OI por exchange = $43,020B vs total declarado $43,02B (0,00%) ✔ · suma de cuotas = 99,88% (falta 0,12 pt, dentro de tolerancia) ✔ · ningún venue supera ±30% en 24h.

## A4 · Funding Rate

https://www.coinglass.com/FundingRate · captura 2026-11-30T21:37:46Z

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0,0062% | -0,0007% | -0,0007% | 0,0060% | 0,0061% | 0,0065% | 0,0040% | 0,0062% | 0,0066% | 0,0100% | 0,0062% | - |
| ETH | 0,0099% | 0,0066% | 0,0088% | 0,0040% | 0,0099% | 0,0100% | 0,0042% | 0,0100% | 0,0085% | 0,0057% | 0,0099% | - |
| SOL | 0,0100% | 0,0095% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | - |
| HYPE | 0,0038% | 0,0033% | 0,0068% | 0,0050% | 0,0037% | 0,0048% | -0,0016% | 0,0042% | 0,0050% | 0,0027% | 0,0038% | - |
| ZEC | 0,0084% | -0,0004% | 0,0008% | 0,0039% | 0,0084% | 0,0086% | 0,0071% | 0,0086% | 0,0072% | 0,0100% | 0,0084% | - |
| XRP | 0,0062% | 0,0075% | 0,0100% | 0,0100% | 0,0062% | 0,0100% | 0,0088% | 0,0114% | 0,0098% | 0,0100% | 0,0062% | - |
| XAU | 0,0058% | 0,0048% | 0,0000% | - | 0,0058% | - | 0,0000% | 0,0058% | 0,0044% | - | - | - |
| SOXL | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | - | 0,0000% | 0,0076% | 0,0000% | - | 0,0000% | 0,0006% |
| NVDA | 0,0000% | 0,0000% | 0,0000% | 0,0000% | - | - | 0,0041% | 0,0030% | 0,0000% | - | 0,0000% | 0,0006% |
| SPCX | -0,0211% | 0,0000% | 0,0000% | 0,0000% | -0,0211% | - | 0,0000% | -0,0212% | 0,0000% | - | - | 0,0006% |
| BNB | 0,0005% | 0,0038% | 0,0031% | 0,0100% | 0,0004% | 0,0071% | 0,0048% | 0,0002% | 0,0070% | 0,0088% | 0,0005% | - |
| ANT | -0,0241% | - | -0,0287% | 0,0000% | - | - | 0,0000% | - | -0,0485% | - | - | -0,0027% |
| DOGE | 0,0066% | 0,0085% | 0,0040% | 0,0075% | 0,0066% | 0,0090% | 0,0041% | 0,0069% | 0,0055% | -0,0007% | 0,0066% | - |
| NEAR | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0100% | 0,0022% | 0,0100% | 0,0100% | 0,0100% | - | - |
| GOOGL | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | - | 0,0000% | 0,0048% | 0,0000% | - | 0,0000% | 0,0006% |
| EVAA | 0,3354% | - | 0,3188% | 0,6637% | 0,3340% | 0,0518% | 0,2146% | 0,1146% | 0,0605% | - | 0,3354% | - |
| SKHYNIX | 0,0000% | 0,0106% | 0,0000% | 0,0000% | 0,0000% | - | 0,0000% | 0,0038% | 0,0000% | - | 0,0000% | - |
| MU | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | - | 0,0000% | 0,0008% | 0,0000% | - | - | 0,0006% |
| XAUT | -0,0010% | - | -0,0016% | 0,0050% | -0,0016% | - | 0,0000% | 0,0003% | 0,0050% | 0,0050% | - | - |
| SNDK | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | - | 0,0000% | -0,0016% | 0,0000% | - | - | 0,0006% |

Columnas finales de la tabla (Token-M): Binance / OKX / Bybit / Hotcoin — BTC Predicted 0,0039% / 0,0024% / 0,0068% / 0,0092%.

## A5 · Long/Short Ratio

https://www.coinglass.com/LongShortRatio · captura 2026-11-30T21:38:05Z

Paneles de cabecera (tres venues; las etiquetas de sentimiento son etiqueta del sitio, contradictorias entre paneles: no citables como dirección — lo citable son los ratios):

| Panel | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| 1 (Binance) | 3,69 🔥 Extremely Bullish | 4,30 🔥 Extremely Bullish | 2,09 Bullish | 🔥 Extremely Bearish |
| 2 (OKX) | 3,61 🔥 Extremely Bullish | 0,92 Neutral | 4,16 🔥 Extremely Bullish | 🔥 Extremely Bullish |
| 3 (Bybit) | 2,85 🔥 Extremely Bullish | 2,85 🔥 Extremely Bullish | 0,97 Neutral | 🔥 Extremely Bearish |

Ranking por activo (20 primeras filas):

| # | Activo | Precio | 24h% | Long/Short (5m) | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $58799,2 | -1,09% | 0,8389 (45,62%/54,38%) | 🔥 Ext. Bearish | 3,69 | 🔥 Ext. Bullish | 3,61 | 🔥 Ext. Bearish |
| 2 | ETH | $1639,06 | -0,07% | 1,5826 (61,28%/38,72%) | 🔥 Ext. Bearish | 2,79 | Bullish | 4,29 | 🔥 Ext. Bearish |
| 3 | SOL | $71,04 | +0,51% | 0,7581 (43,12%/56,88%) | 🔥 Ext. Bearish | 3,85 | 🔥 Ext. Bearish | 2,81 | 🔥 Ext. Bearish |
| 4 | HYPE | $64,909 | +1,20% | 1,3827 (58,03%/41,97%) | Bullish | 1,71 | Neutral | 1,97 | 🔥 Ext. Bearish |
| 5 | ZEC | $775,14 | +6,05% | 0,9869 (49,67%/50,33%) | 🔥 Ext. Bullish | 0,87 | Bullish | 0,72 | - |
| 6 | XRP | $0,9312 | -0,08% | 1,1777 (54,08%/45,92%) | 🔥 Ext. Bearish | 2,93 | 🔥 Ext. Bullish | 3,20 | 🔥 Ext. Bearish |
| 7 | XAU | $3633,12 | -0,90% | 1,8843 (65,33%/34,67%) | 🔥 Ext. Bearish | 1,79 | 🔥 Ext. Bearish | 3,05 | - |
| 8 | SOXL | $39,43 | +3,27% | 0,8532 (46,04%/53,96%) | 🔥 Ext. Bullish | 1,60 | 🔥 Ext. Bearish | 2,66 | - |
| 9 | NVDA | $151,58 | +0,91% | 0,5232 (34,35%/65,65%) | 🔥 Ext. Bearish | 4,89 | 🔥 Ext. Bearish | 5,01 | - |
| 10 | SPCX | $136,97 | +2,75% | 0,7227 (41,95%/58,05%) | 🔥 Ext. Bearish | 3,43 | Bullish | 2,91 | - |
| 11 | BNB | $549,94 | -0,15% | 1,9078 (65,61%/34,39%) | 🔥 Ext. Bearish | 2,69 | Neutral | 1,61 | - |
| 12 | ANT | $105,96 | +14,31% | 1,3305 (57,09%/42,91%) | Bearish | 1,22 | - | - | - |
| 13 | DOGE | $0,05803 | +2,11% | 2,1046 (67,79%/32,21%) | 🔥 Ext. Bearish | 2,64 | 🔥 Ext. Bearish | 2,59 | 🔥 Ext. Bearish |
| 14 | NEAR | $2,972 | +1,50% | 1,7693 (63,89%/36,11%) | Bullish | 1,28 | Bullish | 2,36 | - |
| 15 | GOOGL | $294,47 | +5,43% | 1,266 (55,87%/44,13%) | 🔥 Ext. Bearish | 4,52 | 🔥 Ext. Bearish | 6,45 | - |
| 16 | EVAA | $17,4154 | +144,18% | 0,8639 (46,35%/53,65%) | 🔥 Ext. Bullish | 0,28 | - | - | - |
| 17 | SKHYNIX | $935,16 | +7,17% | 1,4337 (58,91%/41,09%) | Bullish | 0,21 | Bullish | 0,68 | - |
| 18 | MU | $690,07 | +4,20% | 0,5434 (35,21%/64,79%) | 🔥 Ext. Bullish | 2,04 | Bullish | 1,44 | - |
| 19 | XAUT | $3617,83 | -0,87% | 0,7238 (41,99%/58,01%) | 🔥 Ext. Bullish | 1,18 | - | - | - |
| 20 | SNDK | $89,08 | +0,86% | 0,7516 (42,91%/57,09%) | Bearish | 2,36 | Bearish | 2,05 | - |

Hoy el ranking sí vino como <table> (a diferencia de corridas anteriores), por lo que se leyó con __md() y se confirmó con __txt('Ranking'). 14 páginas de ranking disponibles; se transcriben las 20 primeras filas.

## A6 · Fear & Greed

https://www.coinglass.com/pro/i/FearGreedIndex · captura 2026-11-30T21:38:22Z

Valor actual: 20 — Extreme Fear (tomado de A1; no está en el DOM de esta página).

Distribución histórica de regímenes:

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 430 | 13,43% |
| Fear | 1.012 | 31,61% |
| Neutral | 821 | 25,64% |
| Greed | 790 | 24,67% |
| Extreme Greed | 149 | 4,65% |

Total 3.202 días.

## A7 · Coinbase Premium

https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index · captura 2026-11-30T21:38:41Z

Current Premium: −0,16% (+0,01%)

30D Average: −0,14% (−0,04%)

1-Year Average: −0,06% (−0,07%)

1-Year Percentile: 31,78%

Z-Score (1Y): −0,52 — "Normal"

Negative Streak: 68 días, desde 2026-09-22

Distribución histórica del premium: Negative 37,20% (372 días) · Near-Zero 44,50% (445 días) · Positive 18,30% (183 días)

Historical Premium Extremes:

| Fecha | Premium | BTC Price | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0,27% | $77.782,75 | -23,74% |
| 2024-03-10 | +0,24% | $68.480,01 | +4,58% |
| 2025-01-01 | -0,24% | $93.347,6 | +12,20% |
| 2026-10-31 | -0,24% | $77.180,42 | - |
| 2024-03-09 | +0,24% | $68.289,16 | +1,55% |
| 2026-11-21 | -0,23% | $58.815,33 | - |
| 2026-02-05 | -0,23% | $72.998 | -6,70% |
| 2025-01-02 | -0,22% | $94.383,59 | +8,51% |
| 2026-11-22 | -0,22% | $60.086 | - |
| 2026-11-01 | -0,20% | $77.423,98 | - |
| 2024-10-26 | -0,20% | $66.564,51 | +47,30% |
| 2026-02-06 | -0,19% | $62.788,28 | +7,12% |
| 2026-06-04 | -0,19% | $64.018,86 | -2,34% |
| 2024-06-29 | -0,19% | $60.312,36 | +13,15% |
| 2024-12-30 | -0,19% | $93.563,35 | +8,26% |
| 2024-12-31 | -0,18% | $92.620,7 | +12,02% |
| 2026-11-03 | -0,18% | $76.674,12 | - |
| 2024-12-29 | -0,18% | $95.125,59 | +7,29% |
| 2025-10-11 | +0,18% | $112.976,01 | -7,34% |
| 2026-05-28 | -0,18% | $74.316,71 | -19,26% |

## Verificaciones cruzadas (A)

| Métrica | Fuente 1 | Fuente 2 | Divergencia |
|---|---|---|---|
| Liquidaciones 24h | A1 barra $333.446.247 (21:36 UTC) | C1 $331,49M (21:44 UTC) | 0,59% ✔ |
| Volumen futuros 24h | A1 barra $194.941.162.997 (21:36 UTC) | A2 $194,92B (21:37 UTC) | 0,01% ✔ |
| OI total | A1 barra $107.435.226.345 (21:36 UTC) | A3 barra $107.333.657.761 (21:37 UTC) | 0,09% ✔ |

Ninguna supera el 5%.
