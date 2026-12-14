---
schema: 3
doc: mercado
fecha: 2026-12-07
captura_utc_inicio: 2026-12-07T21:35:59
captura_utc_fin: 2026-12-07T21:38:22
btc_precio: 47599
viewport: 1600x1200
btc_24h_pct: +1.90
btc_funding_pct: +0.0033
btc_dominance_pct: 55.36
fear_greed: 7
avg_rsi: 46.11
altcoin_season_index: 58
vol_futuros_24h: 219194295771
vol_spot_24h: 22860000000
vol_btc_futuros_24h: 89270000000
vol_btc_spot_24h: 9160000000
oi_total: 93146869627
oi_total_24h_pct: -0.33
oi_btc_total: 37200000000
oi_btc_24h_pct: +1.99
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 35340000000
options_oi_24h_pct: null
long_short_global: "49.83/50.17"
coinbase_premium_pct: -0.05
coinbase_premium_30d_pct: -0.13
coinbase_premium_zscore: -0.86
coinbase_premium_percentil_1y: 22.19
coinbase_racha_negativa_dias: 75
etf_ultimo_dia: 2026-12-04
etf_flujo_ultimo_dia_btc: -10140
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -10000
etf_dias_negativos_ultimos_10: 8
etf_fila_hoy_publicada: false
anomalias:
  - "sesión de CoinGlass cerrada: la barra de navegación muestra 'Login' en todas las páginas; afecta a C2 ('Liquidated in 24h' bloqueado)"
  - "Options Open Interest se publica sin cambio 24h en el panel de derivados: options_oi_24h_pct = null (no es artefacto de panel, el dato no está)"
  - "etf_dias_negativos_ultimos_10 = 8 sobre 9 días publicados visibles (no 10): la fila 2026-12-07 está sin publicar y la tabla salta fines de semana"
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Mercado · 2026-12-07

- Hora local de captura: 18:36–18:38 (UTC-3)
- Ventana UTC: 2026-12-07T21:35:59 / 2026-12-07T21:38:22
- Método: extracción por JavaScript sobre el DOM (sin captura de pantalla ni OCR, sin llamadas a la API interna). Viewport 1600×1200.
- Anomalías: 3 (sesión de CoinGlass cerrada; Options OI sin cambio 24h; denominador de días ETF = 9, no 10).

## Para el War Room

- BTC cotiza 47.599 USD, +1,90% en 24 h — un rebote menor dentro de un desplome mayor: el evento de liquidaciones del 2026-12-03 (3,67 B USD) es el 5.º más grande de la historia registrada por CoinGlass.
- Flujo ETF spot: el último día **publicado** es el 2026-12-04 con **−10.140 BTC**; 8 de los 9 días publicados visibles son negativos (solo el 12-02 fue positivo, +3.190 BTC). El fondo que más drena es **IBIT, −10.000 BTC** ese día. La fila del 12-07 aún no está publicada.
- Coinbase Premium: **−0,05%**, percentil 1 año **22,19%**, z-score −0,86, y **75 días consecutivos en negativo** desde el 2026-09-22 — la demanda institucional estadounidense sigue pagando por debajo del offshore.
- Dominancia de BTC **55,36%** (+0,84%) y Altcoin Season Index **58** (Neutral): el capital no está rotando a altcoins.
- Fear & Greed **7 — Extreme Fear**. Ese régimen cubre solo **13,62% de la historia** (437 de 3.209 días medidos).
- Acciones cripto y semis presentes en la tabla de OI: **NVDA −7,40%**, **SOXL −16,91%**, **MU −9,52%**, **GOOGL +0,02%**, **SPCX −5,14%**, **SNDK −13,58%** (de A5). MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen hoy entre los 20 primeros por OI.

## Síntesis de mercado

- La foto es de un mercado golpeado que rebota sin participación institucional estadounidense: precio +1,90% pero Coinbase Premium negativo por 75.º día y ETF con 8 de 9 días de salidas.
- Coinciden en bajista: Extreme Fear (7), Addresses in Profit en percentil 2 de 4 años (ver on-chain), ETF drenando, premium negativo.
- Coinciden en estabilización táctica: funding BTC levemente positivo (+0,0033%), OI BTC +1,99% en 24 h, dominancia subiendo (fuga a BTC dentro de cripto).
- Se contradicen: el ranking de Long/Short muestra retail largo (Binance Retail BTC 2,14) contra etiquetas de "Extremely Bearish" en los paneles de ballenas. Las etiquetas del sitio son contradictorias entre paneles y no se citan como dirección; los ratios numéricos sí.
- Advertencia de dato: la sesión de CoinGlass está cerrada, por lo que los campos de C2 que requieren login van en `null`. El cambio 24 h de Options OI no se publica hoy.
- Advertencia de dato: el volumen de futuros 24 h subió +32,37% y el spot +8,99%; ambos están dentro de rango citable (nada superó ±100%).
- La aritmética de A3 cierra: suma de OI por exchange 37,17 B vs total declarado 37,18 B (0,03%); suma de cuotas 99,90% (tolerancia 1 punto). Ningún venue supera ±30% de cambio de OI 24 h, así que no hay concentración en un solo venue.
- Verificación cruzada: liquidaciones 24 h A1 545,56 M (21:36 UTC) vs C1 546,15 M (21:43 UTC) → 0,1%. Volumen futuros 24 h A1 219,19 B vs A2 219,17 B → 0,01%. OI BTC A1 37,20 B vs A3 37,18 B → 0,05%. Ninguna divergencia supera 5%.

## A1 · Panorama global

URL: https://www.coinglass.com/ · Captura: 2026-12-07T21:36 UTC

**Barra superior:** 24h Volume 219.194.295.771 (+32,37%) · Open Interest 93.146.869.627 (−0,33%) · 24h Liquidation 545.555.947 (+6,52%) · 24h Long/Short 49,83%/50,17%

**Índices:** AVG RSI 46,11 (NEUTRAL) · Altcoin Season Index 58 (NEUTRAL) · Gold Futures 3.778,23 (−0,45%) · U.S. Dollar Index 104,340 (−0,20%) · Bitcoin Dominance 55,36% (+0,84%) · Bitcoin Exchange Balance 2,63 M BTC (−2,91 K) · **Fear & Greed Index 7 — Extreme Fear**

**Derivados:** Open Interest 93,15 B (−0,33%) · Futures Volume 24h 219,19 B (+32,37%) · 24h Liquidation 545,56 M (+6,52%) · **Options Open Interest 35,34 B (sin cambio 24 h publicado)** · CME BTC Open Interest 4,62 B (+1,28%)

**Funding (paneles de cabecera):** Binance BTC/USDT USDⓈ-M −0,0003% · Binance BTC/USD Token-M −0,0017% · Bybit BTC/USDT Token-M +0,0091% · OKX BTC/USDT USDⓈ-M −0,0002%

**Long/Short (paneles de cabecera):** Binance BTC/USDT Top Trader Positions 1,52 (−18,81%) · Binance BTC/USDT Top Trader Accounts 2,46 (−21,44%) · OKX BTC Accounts 2,03 (−15,42%) · Binance BTC/USDT Accounts 2,14 (−22,09%)

**Top Gainers (4h):** BB 0,004715 +27,37% · ANSEM 0,021 +22,81% · PORTAL 0,01122 +19,15% · ZETA 0,05412 +14,32% · KAITO 0,1238 +11,63%

**OI Change (4h):** BB 7,40 M +246,31% · PORTAL 7,67 M +36,80% · ZETA 41,03 M +29,41% · KAITO 10,98 M +16,80% · MOG 136,05 K +12,16%

**RSI 4h (top 5):** ZETA 88,81 · ARC 81,25 · RBLX 77,05 · DASHSTOCK 76,89 · AXON 75,53

**Liquidación 24h (top 5):** ETH 1,87 M · BTC 1,69 M · SOL 313,81 K · ZETA 241,28 K · ZEC 224,62 K *(panel de ventana 1h del widget; los totales de 24 h están en el archivo de liquidaciones)*

**Funding más alto (top 5):** TSTBSC/USDT 0,3200% · BROCCOLIF3B/USDT 0,2298% · ZEST/USDT 0,1982% · CLO/USDT 0,1888% · ON/USDT 0,1326%

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47599 | +1.90% | 0.0033% | $89.27B | +13.11% | $957.81B | $37.20B | -0.09% | +1.99% | $300.27M |
| 2 | ETH | $1452.45 | +0.50% | 0.0004% | $36.99B | +5.61% | $177.72B | $18.36B | -0.03% | -0.35% | $87.80M |
| 3 | SOL | $59.49 | -3.92% | 0.0017% | $6.88B | +8.44% | $35.42B | $3.22B | +0.24% | -5.64% | $15.11M |
| 4 | HYPE | $58.118 | -7.64% | 0.0048% | $2.61B | +30.48% | $14.58B | $2.37B | +1.49% | -7.35% | $3.67M |
| 5 | XAU | $3781.63 | -0.52% | 0.0037% | $5.87B | +710.56% | - | $1.63B | +1.22% | +4.19% | $4.16M |
| 6 | ZEC | $740.9 | -10.24% | 0.0061% | $6.84B | +0.29% | $12.65B | $1.45B | +2.27% | -9.26% | $14.61M |
| 7 | XRP | $0.7894 | +1.60% | -0.0086% | $2.88B | +27.56% | $50.22B | $1.34B | +0.25% | +2.90% | $5.46M |
| 8 | NVDA | $130.06 | -7.40% | 0.0094% | $3.29B | +136.24% | $3.16T | $1.04B | -0.44% | +5.90% | $6.33M |
| 9 | ANT | $113.34 | -9.70% | -0.0003% | $1.92B | +367.92% | $427.83B | $1.03B | -3.00% | -19.13% | $877.82K |
| 10 | BNB | $451.66 | -2.46% | 0.0019% | $785.49M | -4.96% | $59.32B | $851.01M | +0.02% | -4.55% | $1.91M |
| 11 | SOXL | $33.22 | -16.91% | 0.0022% | $8.40B | +452.83% | $7.03B | $787.43M | -0.56% | -8.14% | $11.83M |
| 12 | SPCX | $127.83 | -5.14% | 0.0001% | $1.41B | +794.61% | $1.74T | $741.88M | -0.86% | -8.34% | $2.07M |
| 13 | XAUT | $3751.5 | -0.37% | -0.0013% | $261.68M | +226.88% | $2.81B | $688.04M | -0.20% | +2.92% | $48.98K |
| 14 | NEAR | $2.861 | -3.18% | 0.0091% | $1.02B | +18.80% | $3.77B | $640.72M | +0.03% | +3.34% | $1.78M |
| 15 | DOGE | $0.04912 | -0.53% | 0.0056% | $1.24B | -13.19% | $7.72B | $584.22M | -0.13% | -3.42% | $2.28M |
| 16 | GOOGL | $287.96 | +0.02% | 0.0032% | $476.77M | +292.30% | $3.49T | $564.42M | -0.18% | -3.09% | $127.61K |
| 17 | MU | $676.35 | -9.52% | 0.0013% | $1.64B | +444.58% | $769.62B | $537.09M | +0.40% | -5.86% | $1.26M |
| 18 | SP500 | $7220.1 | -1.12% | 0.0006% | $383.10M | +389.30% | - | $483.24M | -1.24% | -2.54% | $71.75 |
| 19 | CL | $81.13 | -2.98% | -0.0653% | $712.18M | +1120.80% | - | $471.02M | -0.05% | -0.85% | $842.67K |
| 20 | XAG | $45.39 | -2.30% | 0.0047% | $1.88B | +987.26% | - | $386.70M | +0.10% | -3.63% | $1.34M |

### ETF Bitcoin spot — flujo neto (BTC), 10 filas completas

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-07 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-04 | -213.91 | -10.00K | 0 | +126.83 | -198.77 | 0 | 0 | 0 | 0 | 0 | +81.40 | +66.26 | -10.14K |
| 2026-12-03 | -1.01K | -7.14K | -3.46K | -81.49 | -302.21 | 0 | 0 | 0 | -50.93 | 0 | -188.45 | +76.40 | -12.15K |
| 2026-12-02 | 0 | +3.71K | -283.23 | 0 | -108.94 | 0 | 0 | 0 | 0 | 0 | -132.40 | 0 | +3.19K |
| 2026-12-01 | +703.18 | -6.69K | +352.43 | 0 | -302.08 | 0 | 0 | 0 | 0 | 0 | +568.92 | +87.27 | -5.28K |
| 2026-11-30 | 0 | -6.84K | 0 | -225.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.06K |
| 2026-11-27 | -379.89 | -5.40K | -343.55 | -94.15 | -203.16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.43K |
| 2026-11-25 | -232.44 | -5.51K | -108.69 | -249.16 | -304.34 | 0 | -162.20 | 0 | 0 | 0 | -1.00K | 0 | -7.58K |
| 2026-11-24 | 0 | -2.86K | -718.48 | -258.00 | -168.19 | 0 | 0 | 0 | +112.67 | 0 | +65.32 | +50.62 | -3.78K |
| 2026-11-23 | 0 | -8.32K | +217.19 | 0 | -205.76 | 0 | 0 | 0 | 0 | 0 | -997.76 | 0 | -9.30K |
| Acumulado desde 2024-01-11 | -456.97K | +777.82K | +180.94K | +32.99K | +39.75K | +5.00K | +13.19K | +9.54K | +5.49K | +2.16K | +35.68K | +12.53K | +658.14K |
| Total | -458.10K | +728.78K | +176.60K | +32.21K | +37.96K | +5.00K | +13.03K | +9.54K | +5.55K | +2.16K | +34.07K | +12.81K | +599.62K |

La fila del 2026-12-07 tiene todos los fondos en `-`/0: es **fila sin publicar**, no flujo cero. Último día con al menos un fondo distinto de 0: **2026-12-04**.

## A2 · Volumen

URL: https://www.coinglass.com/volume · Captura: 2026-12-07T21:36:45 UTC

- Futures Volume 24h: **219,17 B** (+32,35%)
- Spot Volume 24h: **22,86 B** (+8,99%)
- BTC Futures Volume: **89,27 B** (+13,11%) — 40,73% del volumen de futuros
- BTC Spot Volume: **9,16 B** (+4,50%) — 40,07% del volumen spot

El cambio 24 h del Spot Volume (+8,99%) está dentro de ±100%: es citable (a diferencia del 23-nov, cuando marcó −296%).

### Ranking de futuros 24h

| Símbolo | Volumen | Cuota |
|---|---|---|
| BTC | 89.27B | 40.73% |
| ETH | 36.99B | 16.88% |
| SOXL | 8.40B | 3.83% |
| SOL | 6.88B | 3.14% |
| ZEC | 6.83B | 3.12% |
| XAU | 5.87B | 2.68% |
| NVDA | 3.29B | 1.50% |
| SNDK | 3.13B | 1.43% |
| XRP | 2.88B | 1.31% |
| HYPE | 2.61B | 1.19% |

### Crypto Volume Gainers (30d)

| # | Símbolo | Precio | 24h% | Vol 24h | Vol 24h% | Vol 30d% |
|---|---|---|---|---|---|---|
| 1 | ANT | $113.28 | -9.58% | $1.92B | +368.13% | +18575.90% |
| 2 | FIGHT | $0.023511 | +17.37% | $121.28M | +2.20% | +5856.30% |
| 3 | IVV | $720.2 | +0.83% | $19.67K | +104.98% | +4935.95% |
| 4 | USD1 | $0.9984 | -0.08% | $214.68K | +55.97% | +3067.95% |
| 5 | IGV | $98.32 | -2.34% | $6.96M | +13.51% | +2994.47% |
| 6 | EME | $650.11 | -2.44% | $102.44K | +1.56% | +2880.26% |
| 7 | NVDL | $10.11 | -14.47% | $47.61M | +158.37% | +2554.73% |
| 8 | XLF | $56.145 | -1.18% | $2.05M | +196.06% | +2225.39% |
| 9 | MMT | $0.1042 | +3.89% | $26.06M | +5.52% | +2068.33% |
| 10 | INFY | $13.198 | +1.75% | $326.77K | +12097.40% | +1939.01% |

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC · Captura: 2026-12-07T21:37:05 UTC

| Exchange | OI (BTC) | OI (USD) | Cuota | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| **Total** | 781.45K BTC | $37.18B | 100.00% | +0.02% | -0.21% | -0.54% | +0.46% | 2.40 | 3.88% |
| 1 Binance | 162.57K | $7.73B | 20.80% | -0.01% | -0.44% | -0.75% | +0.69% | -- | 0.81% |
| 2 MEXC | 99.07K | $4.71B | 12.68% | +0.25% | +0.96% | +1.85% | -3.10% | -- | 0.49% |
| 3 CME Institutional | 97.48K | $4.62B | 12.42% | 0.00% | 0.00% | 0.00% | +2.79% | -- | 0.48% |
| 4 Bybit | 84.45K | $4.02B | 10.80% | -0.03% | -0.51% | -2.35% | +2.23% | -- | 0.42% |
| 5 Gate | 66.66K | $3.17B | 8.53% | -0.02% | -0.51% | -1.94% | +4.15% | -- | 0.33% |
| 6 OKX | 48.77K | $2.32B | 6.24% | -0.06% | -0.36% | -1.93% | +3.58% | -- | 0.24% |
| 7 Hyperliquid On-chain | 47.10K | $2.24B | 6.02% | -0.02% | -1.38% | -0.05% | -6.52% | -- | 0.23% |
| 8 Deribit Coin-margined | 35.91K | $1.71B | 4.61% | +0.09% | -0.35% | +1.15% | -7.15% | -- | 0.18% |
| 9 Bitget | 23.88K | $1.14B | 3.05% | +0.02% | +0.08% | +0.28% | +2.79% | -- | 0.12% |
| 10 BingX | 23.13K | $1.10B | 2.95% | +0.17% | -0.51% | -0.95% | +9.85% | -- | 0.11% |
| 11 WhiteBIT | 22.66K | $1.08B | 2.89% | -0.07% | -0.46% | -0.94% | +5.74% | -- | 0.11% |
| 12 KuCoin | 15.47K | $736.15M | 1.98% | +0.02% | -0.74% | +0.55% | +0.57% | -- | 0.08% |
| 13 Crypto.com | 11.32K | $546.90M | 1.47% | -0.00% | -0.00% | -0.03% | +0.68% | -- | 0.06% |
| 14 Hotcoin | 10.27K | $488.90M | 1.31% | 0.00% | +2.09% | -2.85% | +2.14% | -- | 0.05% |
| 15 Bitfinex | 10.15K | $483.49M | 1.30% | +0.00% | +0.00% | -0.03% | -3.76% | -- | 0.05% |
| 16 Bitunix | 6.93K | $329.96M | 0.88% | -0.28% | +0.14% | +0.88% | -2.57% | -- | 0.03% |
| 17 Aster On-chain | 5.68K | $270.16M | 0.72% | -0.00% | -0.15% | -1.09% | -5.74% | -- | 0.03% |
| 18 Lighter On-chain | 3.72K | $176.92M | 0.47% | -0.19% | -0.31% | -6.26% | -14.63% | -- | 0.02% |
| 19 Kraken | 2.46K | $116.99M | 0.31% | -0.07% | +0.19% | -0.55% | +0.60% | -- | 0.01% |
| 20 LBank | 2.20K | $104.61M | 0.28% | -0.01% | -0.24% | +1.05% | +5.11% | -- | 0.01% |
| 21 HTX | 1.44K | $68.44M | 0.18% | -0.11% | -0.28% | -1.65% | -3.59% | -- | <0.01% |
| 22 dYdX On-chain | 139.22 BTC | $6.62M | 0.01% | +0.00% | -0.04% | -0.38% | +4.25% | -- | <0.01% |

Verificación: suma de OI(USD) = 37,17 B vs total 37,18 B (0,03%, dentro de 0,5%). Suma de cuotas = 99,90% (dentro de 1 punto). Ningún venue supera ±30% en 24 h — no hay concentración en un solo venue. Nota: la columna 24 h de esta tabla está en monedas (+0,46%), mientras el +1,99% de A1 está en USD; no son el mismo dato.

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate · Captura: 2026-12-07T21:37:32 UTC

Matriz de funding por activo y exchange (BTC es "Predicted"; `*` = marca del sitio; columnas finales = contratos Token-M de Binance/OKX/Bybit/Hotcoin):

| Activo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance T-M | OKX T-M | Bybit T-M | Hotcoin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (Pred.) | -0.0002% | -0.0001% | 0.0091% | 0.0066% | -0.0003% | 0.0087% | 0.0056% | -0.0006% | 0.0028% | -0.0124% | -0.0003% | - | -0.0016% | 0.0032% | 0.0100% | -0.0082% |
| ETH | -0.0018% | 0.0017% | 0.0009% | -0.0017% | -0.0018% | 0.0016% | 0.0042% | -0.0020% | -0.0044% | 0.0075% | -0.0019% | - | -0.0035% | -0.0006% | -0.0005% | -0.0038% |
| SOL | -0.0017% | 0.0029% | 0.0004% | -0.0006% | -0.0017% | 0.0030% | 0.0049% | -0.0021% | -0.0025% | 0.0100% | -0.0018% | - | 0.0002% | 0.0066% | -0.0014% | 0.0008% |
| HYPE | -0.0054%* | 0.0075% | 0.0049% | 0.0050%* | -0.0054%* | 0.0038%* | -0.0021%* | 0.0056% | 0.0029%* | 0.0050%* | -0.0055%* | - | - | 0.0100% | -0.0297%* | - |
| XAU | 0.0050%* | 0.0000% | 0.0000% | - | 0.0050%* | - | 0.0000% | 0.0052% | 0.0035%* | - | - | - | - | - | - | - |
| ZEC | 0.0024% | 0.0053% | 0.0100% | 0.0091% | 0.0023% | 0.0100% | 0.0056% | 0.0025% | 0.0100% | 0.0100% | 0.0023% | - | - | - | - | - |
| XRP | -0.0058% | -0.0096% | -0.0166% | -0.0005% | -0.0057% | -0.0045% | -0.0055% | 0.0102% | -0.0080% | -0.0037% | -0.0058% | - | -0.0123% | -0.0083% | -0.0317% | -0.0121% |
| NVDA | 0.0100% | 0.0137% | 0.0014% | 0.0381% | - | - | 0.0147% | 0.0096% | 0.0336% | - | 0.0101% | 0.0012%* | - | - | - | - |
| ANT | -0.0004% | - | -0.0015% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| BNB | 0.0000% | -0.0003% | 0.0024% | 0.0079% | 0.0000% | -0.0001% | 0.0053% | -0.0006% | 0.0016% | -0.0049% | 0.0000% | - | 0.0000% | - | - | - |
| SOXL | 0.0031% | 0.0089% | 0.0000% | 0.0000% | 0.0034% | - | 0.0000% | 0.0067% | 0.0025% | - | 0.0034% | 0.0006%* | - | - | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0127% | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| XAUT | 0.0018%* | - | -0.0015%* | -0.0211%* | -0.0015%* | - | 0.0000% | 0.0019% | 0.0017%* | 0.0050%* | - | - | - | - | - | - |
| NEAR | 0.0074% | 0.0100% | 0.0100% | 0.0100% | 0.0072% | 0.0100% | 0.0100% | 0.0027% | 0.0100% | 0.0100% | - | - | 0.0067% | - | 0.0100% | - |
| DOGE | 0.0062% | 0.0053% | 0.0081% | 0.0052% | 0.0062% | 0.0082% | 0.0062% | 0.0064% | 0.0057% | -0.0009% | 0.0062% | - | -0.0114% | 0.0023% | -0.0236% | 0.0205% |
| GOOGL | 0.0051% | 0.0000% | 0.0000% | 0.0000% | 0.0050% | - | 0.0000% | 0.0045% | 0.0286% | - | 0.0050% | 0.0008%* | - | - | - | - |
| MU | 0.0017% | 0.0000% | 0.0000% | 0.0000% | 0.0017% | - | 0.0000% | 0.0015% | 0.0055% | - | - | 0.0010%* | - | - | - | - |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| CL | -0.0926%* | -0.0857%* | -0.1616% | -0.0828%* | 0.0129% | - | -0.0751% | -0.0913% | -0.0697%* | - | - | -0.0169%* | - | - | - | - |
| XAG | 0.0064%* | 0.0081% | 0.0005%* | 0.0026%* | - | - | 0.0012%* | 0.0063% | 0.0092%* | - | - | - | - | - | - | - |

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio · Captura: 2026-12-07T21:37:48 UTC

**Paneles de cabecera (BTC, tres venues):**

| Panel | Tipo | Long/Short | Sentimiento (etiqueta del sitio) |
|---|---|---|---|
| 1 (Binance) | Retail | 2.14 | Bullish |
| 1 | Whale Account | 2.46 | Bullish |
| 1 | Whale Position | 1.52 | Bullish |
| 1 | Smart Money Sentiment | - | 🔥 Extremely Bearish |
| 2 (OKX) | Retail | 2.02 | Bullish |
| 2 | Whale Account | 0.59 | 🔥 Extremely Bearish |
| 2 | Whale Position | 0.29 | 🔥 Extremely Bearish |
| 2 | Smart Money Sentiment | - | Bearish |
| 3 (Bybit) | Retail | 2.34 | Bullish |
| 3 | Whale Account | 2.34 | Bullish |
| 3 | Whale Position | 0.99 | Neutral |
| 3 | Smart Money Sentiment | - | 🔥 Extremely Bearish |

Las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` son **etiquetas del sitio, contradictorias entre paneles: no citables como dirección**. Lo citable son los ratios numéricos.

**Ranking por activo (20 primeras filas; esta sección no es `<table>`, se leyó con `__txt`):**

| # | Activo | Precio | 24h% | L/S (5m) | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47544.4 | +1.89% | 0.7662 | 43.38% | 56.62% | 🔥 Ext. Bearish | 2.14 | Bearish | 2.02 | 🔥 Ext. Bearish |
| 2 | ETH | $1449.46 | +0.49% | 0.5323 | 34.74% | 65.26% | 🔥 Ext. Bearish | 1.77 | 🔥 Ext. Bullish | 2.70 | 🔥 Ext. Bearish |
| 3 | SOL | $59.27 | -4.16% | 0.8155 | 44.92% | 55.08% | 🔥 Ext. Bearish | 3.07 | Bearish | 2.79 | 🔥 Ext. Bearish |
| 4 | HYPE | $57.975 | -7.68% | 0.7126 | 41.61% | 58.39% | 🔥 Ext. Bearish | 2.04 | Neutral | 2.27 | 🔥 Ext. Bearish |
| 5 | XAU | $3781.79 | -0.53% | 0.5485 | 35.42% | 64.58% | 🔥 Ext. Bullish | 1.25 | 🔥 Ext. Bearish | 1.84 | - |
| 6 | ZEC | $739.27 | -9.94% | 0.7307 | 42.22% | 57.78% | Bullish | 1.32 | Bullish | 1.91 | - |
| 7 | XRP | $0.7885 | +1.66% | 1.0951 | 52.27% | 47.73% | 🔥 Ext. Bearish | 2.35 | Bullish | 2.55 | 🔥 Ext. Bearish |
| 8 | NVDA | $129.89 | -7.47% | 0.4245 | 29.80% | 70.20% | 🔥 Ext. Bearish | 6.40 | 🔥 Ext. Bearish | 6.06 | - |
| 9 | ANT | $113.25 | -9.65% | 0.5284 | 34.57% | 65.43% | Bullish | 0.32 | - | - | - |
| 10 | BNB | $451.01 | -2.44% | 0.514 | 33.95% | 66.05% | 🔥 Ext. Bearish | 2.30 | Neutral | 1.59 | - |
| 11 | SOXL | $33.13 | -17.00% | 0.9662 | 49.14% | 50.86% | 🔥 Ext. Bearish | 3.74 | 🔥 Ext. Bearish | 4.55 | - |
| 12 | SPCX | $127.78 | -5.12% | 0.3454 | 25.67% | 74.33% | 🔥 Ext. Bearish | 3.35 | Bullish | 4.48 | - |
| 13 | XAUT | $3751.74 | -0.37% | 0.4728 | 32.10% | 67.90% | 🔥 Ext. Bullish | 1.14 | - | - | - |
| 14 | NEAR | $2.855 | -3.12% | 0.6526 | 39.49% | 60.51% | Bearish | 1.37 | Bullish | 2.40 | - |
| 15 | DOGE | $0.04903 | -0.53% | 0.4449 | 30.79% | 69.21% | 🔥 Ext. Bearish | 1.97 | 🔥 Ext. Bearish | 2.76 | 🔥 Ext. Bearish |
| 16 | GOOGL | $287.88 | +0.00% | 1.2391 | 55.34% | 44.66% | 🔥 Ext. Bearish | 3.92 | Neutral | 6.16 | - |
| 17 | MU | $675.02 | -9.59% | 0.6385 | 38.97% | 61.03% | 🔥 Ext. Bearish | 2.39 | Bullish | 1.59 | - |
| 18 | CL | $81.11 | -2.98% | 3.583 | 78.18% | 21.82% | 🔥 Ext. Bearish | 2.60 | Neutral | 1.62 | - |
| 19 | XAG | $45.4 | -2.28% | 0.3723 | 27.13% | 72.87% | 🔥 Ext. Bearish | 4.68 | 🔥 Ext. Bearish | 3.34 | - |
| 20 | SNDK | $90.07 | -13.58% | 0.665 | 39.94% | 60.06% | Bearish | 2.51 | 🔥 Ext. Bearish | 2.58 | - |

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex · Captura: 2026-12-07T21:38:03 UTC

El valor actual del índice no está en el DOM de esta página: **7 (Extreme Fear)**, tomado de A1.

**Distribución histórica de regímenes:**

| Régimen | Días | % de la historia |
|---|---|---|
| Extreme Fear | 437 | 13.62% |
| Fear | 1012 | 31.54% |
| Neutral | 821 | 25.58% |
| Greed | 790 | 24.62% |
| Extreme Greed | 149 | 4.64% |

Total medido: 3.209 días (suma de los cinco regímenes).

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index · Captura: 2026-12-07T21:38:22 UTC

- Current Premium: **−0,05%** (cambio mostrado +0,04%)
- 30D Average: **−0,13%** (+0,00%)
- 1-Year Average: −0,07% (−0,07%)
- 1-Year Percentile: **22,19%**
- Z-Score (1Y): **−0,86** (etiqueta "Normal")
- Negative Streak: **75 días**, desde 2026-09-22

**Distribución histórica del premium:** Negative 37,90% (379 días) · Near-Zero 44,50% (445 días) · Positive 17,60% (176 días)

**Historical Premium Extremes:**

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | -23.74% |
| 2025-01-01 | -0.24% | $93,347.6 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | -23.19% |
| 2026-11-21 | -0.23% | $58,815.33 | - |
| 2026-02-05 | -0.23% | $72,998 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-22 | -0.22% | $60,086 | - |
| 2026-11-01 | -0.20% | $77,423.98 | -23.10% |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2026-12-04 | -0.19% | $52,753.09 | - |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.7 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | -23.24% |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |
| 2026-01-31 | -0.18% | $84,110.99 | -21.80% |

Cuatro de los 20 extremos históricos del premium son de los últimos 17 días (11-21, 11-22, 12-04) o de hace cinco semanas (11-03): el régimen de descuento estadounidense es actual, no histórico.
