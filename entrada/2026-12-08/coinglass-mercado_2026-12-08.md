---
schema: 3
doc: mercado
fecha: 2026-12-08
captura_utc_inicio: 2026-12-08T21:36:12Z
captura_utc_fin: 2026-12-08T21:38:26Z
btc_precio: 47412
viewport: 1600x1200
btc_24h_pct: -0.44
btc_funding_pct: 0.0023
btc_dominance_pct: 55.40
fear_greed: 6
avg_rsi: 49.48
altcoin_season_index: 70
vol_futuros_24h: 166120000000
vol_spot_24h: 16080000000
vol_btc_futuros_24h: 65070000000
vol_btc_spot_24h: 5950000000
oi_total: 91941161218
oi_total_24h_pct: -1.26
oi_btc_total: 35750000000
oi_btc_24h_pct: -3.49
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 35200000000
options_oi_24h_pct: null
long_short_global: 50.12
coinbase_premium_pct: -0.09
coinbase_premium_30d_pct: -0.13
coinbase_premium_zscore: -0.23
coinbase_premium_percentil_1y: 43.01
coinbase_racha_negativa_dias: 76
etf_ultimo_dia: 2026-12-07
etf_flujo_ultimo_dia_btc: 4610
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -2580
etf_dias_negativos_ultimos_10: 7
etf_fila_hoy_publicada: false
anomalias:
  - "Options Open Interest (A1): el panel muestra el nivel ($35.20B) pero no expone cambio 24h en el DOM; options_oi_24h_pct va null."
  - "ETF Net Inflow (A1): la fila 2026-12-08 viene con todos los fondos en guion y Total 0 -> fila sin publicar, no flujo cero."
  - "ETF Net Inflow (A1): la ultima fila de la tabla aparece con dos fechas fusionadas ('2026-11-23 2024-01-11'): es la fila acumulada desde el lanzamiento, no un dia. No se usa como dato diario."
  - "oi_btc_24h_pct: A1 (tabla top-20) marca -3.88% y A3 (cabecera de exchanges) -3.49%. Se usa A3, que es la pagina dedicada. Divergencia 11% relativa: el porcentaje de OI BTC 24h no se cita como cifra exacta."
  - "Solo se transcriben las 20 primeras filas del ranking de Long/Short (A5); la pagina tiene 14 paginas."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias);
# cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las
# vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# estan en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Mercado · 2026-12-08

- Fecha (America/New_York al inicio de la captura): 2026-12-08
- Hora local del navegador: 18:36–18:38 (UTC-3)
- Ventana UTC de este bloque: 2026-12-08T21:36:12Z – 2026-12-08T21:38:26Z
- Método: extracción por JavaScript sobre el DOM (sin captura de pantalla, sin OCR, sin API interna). Viewport 1600×1200.
- Anomalías: 5 (ver frontmatter). La sesión de CoinGlass aparece **cerrada** (la barra superior muestra "Login"); afecta a C2 en el archivo de liquidaciones, no a este bloque.

## Para el War Room

- **BTC $47.412, −0,44% en 24 h.** Precio de referencia de la corrida; entre secciones se movió entre 47.396 y 47.540 (normal en una corrida de 12 minutos).
- **ETF spot de BTC: el último día publicado es el 2026-12-07, con entrada neta de +4.610 BTC** (la fila del 2026-12-08 todavía no se publicó). Aun así, **7 de los 9 días publicados de los últimos 10 son negativos**, y el fondo que más drena sigue siendo **IBIT (−2.580 BTC el 12-07, −10.000 el 12-04, −7.140 el 12-03)**. Un día verde dentro de una racha de salidas no cambia el signo del mes.
- **Coinbase Premium −0,09%, percentil 43% a un año, Z-score −0,23 y 76 días consecutivos en negativo desde el 2026-09-22.** La demanda institucional estadounidense sigue pagando por debajo del mercado offshore, pero el descuento está en la zona media de su rango anual, no en extremo.
- **Dominancia BTC 55,40% (−0,13%) y Altcoin Season Index 70 (Neutral).** El dinero no está rotando a alts con fuerza, pero tampoco está huyendo hacia BTC.
- **Fear & Greed 6 — Extreme Fear.** Régimen históricamente raro: "Extreme Fear" ocupa 438 de 3.210 días de registro (13,64%). El sitio no publica el percentil del valor 6 en sí.
- **Acciones cripto y semis en la tabla de OI:** NVDA $130,35 (+0,20%), SOXL $32,66 (−1,77%), MU $666,30 (−1,49%), SNDK $89,40 (−1,02%), GOOGL $284,47 (−1,20%), SKHYNIX (sin fila en el top-20 de OI; aparece en volumen con $2,31B). MSTR, COIN, CRCL, BMNR, IREN y CRWV no figuran en el top-20 de OI de hoy.

## Síntesis de mercado

- El cuadro es de **mercado apagado, no de pánico activo**: volumen de futuros 24 h −24,2%, volumen spot −73,3%, OI total −1,26% y liquidaciones 24 h −53,8%. La purga del 03-12 (el 5.º evento de liquidación más grande del registro, $3,67B) ya pasó.
- **Coinciden** tres lecturas de retirada estructural: ETF con 7 de 9 días publicados negativos, Coinbase Premium en 76 días negativos, y OI de BTC bajando (−3,49% en 24 h) con precio casi plano. Posición que se deshace, no que se cubre.
- **Se contradicen** los paneles de posicionamiento: el ratio global 50,12/49,88 es neutro, el retail de Binance está en 2,16 (largo) y el "Whale bias" del sitio marca "Extremely Bearish" para BTC. Las etiquetas del sitio (Smart Money Sentiment, Whale bias, Extremely Bullish/Bearish) son contradictorias entre paneles: **no citables como dirección**. Lo citable son los ratios numéricos.
- Fear & Greed 6 con precio casi plano en el día es la divergencia más llamativa: el sentimiento está en un extremo que el tape no acompaña hoy.
- **Advertencias de dato:** el cambio 24 h del Options OI no está en el DOM (no se cita); el porcentaje de OI BTC 24 h difiere entre A1 y A3 (11% relativo) y no se cita como cifra exacta; la fila ETF de hoy no está publicada.
- Funding de BTC prácticamente nulo y mixto por venue (Binance +0,0008%, OKX −0,0009%, Bitget −0,0021%, WhiteBIT −0,0045%): no hay prima por estar largo ni por estar corto.

## A1 · Panorama global

URL: https://www.coinglass.com/ — captura 2026-12-08T21:36:16Z

**Barra superior:** 24h Volume $166.098.513.257 (−24,22%) · Open Interest $91.941.161.218 (−1,26%) · 24h Liquidation $263.143.131 (−53,75%) · 24h Long/Short 50,12%/49,88%

**Índices:** AVG RSI 49,48 (NEUTRAL) · Altcoin Season Index 70 (NEUTRAL) · Gold Futures $3.757,79 (−0,62%) · U.S. Dollar Index $104,370 (+0,06%) · Bitcoin Dominance 55,40% (−0,13%) · Bitcoin Exchange Balance 2,63M BTC (−1,40K) · Fear & Greed Index 6 (Extreme Fear)

**Derivados:** Open Interest $91,94B (−1,26%) · Futures Volume 24h $166,10B (−24,22%) · 24h Liquidation $263,14M (−53,75%) · Options Open Interest $35,20B (sin cambio 24h en el DOM) · CME BTC Open Interest $4,62B (+0,00%)

**Funding de cabecera:** Binance BTC/USDT (USDⓈ-M) 0,0008% · Binance BTC/USD (Token-M) 0,0041% · Bybit BTC/USDT (Token-M) 0,0010% · OKX BTC/USDT (USDⓈ-M) −0,0009%

**Long/Short de cabecera:** Binance BTC/USDT Top Trader L/S (Positions) 1,60 (+4,85%) · Binance BTC/USDT Top Trader L/S (Accounts) 2,53 (+3,35%) · OKX BTC L/S (Accounts) 2,00 (−0,99%) · Binance BTC/USDT L/S (Accounts) 2,16 (+1,50%)

**Top Gainers (4h):** 1 ENA $0,1105 +16,77% · 2 BSV $16,18 +14,37% · 3 SAGA $0,01355 +11,90% · 4 Q $0,02798 +11,33% · 5 RLS $0,0008897 +11,21%

**OI Change % (4h):** 1 BSV $8,29M +52,94% · 2 ENA $304,29M +34,73% · 3 HEI $4,97M +24,07% · 4 SAGA $8,54M +20,64% · 5 USO $443,78K +16,62%

**RSI (4 hour), top 5:** EDEN $0,08356 → 90,83 · AXON $397,93 → 82,31 · STAR $0,03616 → 82,29 · TRUST $0,06746 → 80,62 · SNXX $16,13 → 80,57

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47412 | -0.44% | 0.0023% | $65.06B | -27.11% | $954.19B | $35.74B | -0.36% | -3.88% | $127.80M |
| 2 | ETH | $1430.06 | -1.57% | 0.0046% | $27.39B | -25.96% | $175.08B | $18.04B | -0.69% | -1.64% | $48.50M |
| 3 | SOL | $59.75 | +0.32% | 0.0039% | $4.95B | -28.01% | $35.60B | $3.22B | -0.13% | +0.16% | $7.19M |
| 4 | HYPE | $59.477 | +2.37% | 0.0075% | $1.54B | -41.16% | $14.94B | $2.38B | -0.40% | +0.85% | $607.51K |
| 5 | XAU | $3760.72 | -0.54% | 0.0035% | $4.09B | -30.23% | - | $1.49B | -1.35% | -8.72% | $1.58M |
| 6 | ZEC | $762.68 | +2.96% | 0.0051% | $4.52B | -33.92% | $12.98B | $1.42B | +0.22% | -2.12% | $4.71M |
| 7 | NVDA | $130.35 | +0.20% | 0.0275% | $2.90B | -11.66% | $3.14T | $1.36B | +1.16% | +30.49% | $1.49M |
| 8 | XRP | $0.7893 | -0.09% | 0.0050% | $1.85B | -35.86% | $50.21B | $1.33B | -0.10% | -0.69% | $1.50M |
| 9 | ANT | $115.69 | +1.80% | -0.0037% | $1.76B | -8.38% | $444.36B | $1.01B | +0.30% | -1.75% | $932.75K |
| 10 | SOXL | $32.66 | -1.77% | 0.0064% | $6.90B | -17.82% | $7.03B | $921.08M | -0.33% | +17.12% | $5.61M |
| 11 | BNB | $446.99 | -1.08% | 0.0050% | $563.97M | -28.21% | $58.76B | $863.28M | -0.35% | +1.49% | $823.74K |
| 12 | SPCX | $134.32 | +4.97% | 0.0003% | $735.39M | -47.72% | $1.84T | $798.06M | +0.24% | +7.48% | $261.91K |
| 13 | NEAR | $2.979 | +4.16% | 0.0092% | $919.38M | -10.22% | $3.92B | $658.54M | +0.23% | +2.83% | $1.10M |
| 14 | XAUT | $3736.86 | -0.38% | 0.0033% | $195.93M | -25.12% | $2.80B | $640.06M | +0.55% | -6.96% | $16.46K |
| 15 | GOOGL | $284.47 | -1.20% | 0.0034% | $306.58M | -35.72% | $3.44T | $580.69M | -0.08% | +2.88% | $61.16K |
| 16 | DOGE | $0.04872 | -0.92% | 0.0061% | $859.88M | -30.63% | $7.68B | $563.14M | -0.51% | -3.53% | $650.20K |
| 17 | MU | $666.3 | -1.49% | 0.0104% | $1.18B | -28.42% | $754.90B | $529.53M | +0.85% | -1.40% | $562.51K |
| 18 | CL | $82 | +1.07% | -0.0607% | $508.06M | -28.71% | - | $488.81M | +0.88% | +3.77% | $249.14K |
| 19 | SP500 | $7245.5 | +0.39% | 0.0006% | $221.38M | -42.35% | - | $461.34M | -0.91% | -4.52% | $0 |
| 20 | SNDK | $89.4 | -1.02% | 0.0014% | $2.86B | -8.69% | $101.99B | $389.98M | -2.71% | +4.20% | $5.12M |

### ETF Bitcoin spot — flujo neto (BTC), 10 filas completas

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-08 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-07 | 0 | -2.58K | +7.34K | +646.50 | 0 | - | +73.27 | 0 | 0 | 0 | 0 | -866.31 | +4.61K |
| 2026-12-04 | -213.91 | -10.00K | 0 | +126.83 | -198.77 | 0 | 0 | 0 | 0 | 0 | +81.40 | +66.26 | -10.14K |
| 2026-12-03 | -1.01K | -7.14K | -3.46K | -81.49 | -302.21 | 0 | 0 | 0 | -50.93 | 0 | -188.45 | +76.40 | -12.15K |
| 2026-12-02 | 0 | +3.71K | -283.23 | 0 | -108.94 | 0 | 0 | 0 | 0 | 0 | -132.40 | 0 | +3.19K |
| 2026-12-01 | +703.18 | -6.69K | +352.43 | 0 | -302.08 | 0 | 0 | 0 | 0 | 0 | +568.92 | +87.27 | -5.28K |
| 2026-11-30 | 0 | -6.84K | 0 | -225.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.06K |
| 2026-11-27 | -379.89 | -5.40K | -343.55 | -94.15 | -203.16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.43K |
| 2026-11-25 | -232.44 | -5.51K | -108.69 | -249.16 | -304.34 | 0 | -162.20 | 0 | 0 | 0 | -1.00K | 0 | -7.58K |
| 2026-11-24 | 0 | -2.86K | -718.48 | -258.00 | -168.19 | 0 | 0 | 0 | +112.67 | 0 | +65.32 | +50.62 | -3.78K |
| *(acumulado desde lanzamiento)* | -456.97K | +769.51K | +181.16K | +32.99K | +39.55K | +5.00K | +13.19K | +9.54K | +5.49K | +2.16K | +34.68K | +12.53K | +648.84K |
| **Total** | -458.10K | +726.20K | +183.94K | +32.86K | +37.96K | +5.00K | +13.10K | +9.54K | +5.55K | +2.16K | +34.07K | +11.94K | +604.23K |

La fila del 2026-12-08 tiene todos los fondos en guion y Total 0: **fila sin publicar**, no flujo cero. La fila acumulada aparece en el DOM con dos fechas fusionadas ("2026-11-23 2024-01-11"); se rotula acá como acumulado desde el lanzamiento.

## A2 · Volumen

URL: https://www.coinglass.com/volume — captura 2026-12-08T21:36:51Z

- Futures Volume 24h: **$166,12B (−24,21%)**
- Spot Volume 24h: **$16,08B (−73,26%)** — dentro de ±100%, el porcentaje es citable
- BTC Futures Volume 24h: **$65,07B (−27,11%)**, 39,17% del volumen de futuros
- BTC Spot Volume 24h: **$5,95B (−35,05%)**, 37,03% del volumen spot

**Ranking de futuros 24h:** BTC 65,07B (39,17%) · ETH 27,39B (16,49%) · SOXL 6,90B (4,15%) · SOL 4,95B (2,98%) · ZEC 4,52B (2,72%) · XAU 4,10B (2,47%) · NVDA 2,90B (1,75%) · SNDK 2,86B (1,72%) · ZETA 2,34B (1,41%) · SKHYNIX 2,31B (1,39%)

**Crypto Volume Gainers (30d), top 5:** ANT +18.313,89% · FIGHT +6.016,97% · IVV +5.037,32% · USD1 +3.041,84% · IGV +3.015,56%

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC — captura 2026-12-08T21:37:09Z

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|
| **Total** | 753.97K | $35.75B | 100.00% | +0.01% | +0.07% | -0.81% | -3.49% | 3.75% |
| 1 Binance | 158.41K | $7.51B | 21.00% | -0.01% | -0.33% | -1.81% | -2.57% | 0.79% |
| 2 CME Institutional | 97.48K | $4.62B | 12.92% | 0.00% | 0.00% | 0.00% | 0.00% | 0.48% |
| 3 MEXC | 91.31K | $4.33B | 12.10% | +0.01% | +0.22% | +2.28% | -7.67% | 0.45% |
| 4 Bybit | 80.38K | $3.81B | 10.66% | -0.02% | -0.06% | -1.07% | -4.81% | 0.40% |
| 5 Gate | 65.62K | $3.11B | 8.70% | +0.08% | -0.31% | -1.85% | -1.54% | 0.33% |
| 6 Hyperliquid On-chain | 46.46K | $2.20B | 6.16% | -0.00% | -0.06% | -3.03% | -1.33% | 0.23% |
| 7 OKX | 45.05K | $2.14B | 5.97% | +0.03% | +0.01% | -1.43% | -7.63% | 0.22% |
| 8 Deribit Coin-margined | 36.05K | $1.71B | 4.79% | +0.06% | +0.44% | -1.63% | +0.47% | 0.18% |
| 9 Bitget | 23.44K | $1.11B | 3.10% | +0.01% | -0.27% | +0.40% | -1.86% | 0.12% |
| 10 WhiteBIT | 21.90K | $1.04B | 2.90% | -0.02% | -0.32% | -1.87% | -3.35% | 0.11% |
| 11 BingX | 19.19K | $909.60M | 2.54% | +0.05% | +0.27% | +4.43% | -17.00% | 0.10% |
| 12 KuCoin | 14.12K | $669.45M | 1.87% | -0.01% | +0.13% | -0.54% | -8.74% | 0.07% |
| 13 Crypto.com | 11.28K | $536.46M | 1.50% | +0.01% | +0.01% | +0.21% | -0.36% | 0.06% |
| 14 Hotcoin | 10.75K | $509.90M | 1.42% | 0.00% | +11.10% | -1.28% | +4.68% | 0.05% |
| 15 Bitfinex | 9.96K | $472.68M | 1.32% | -0.00% | -0.08% | -0.92% | -1.92% | 0.05% |
| 16 Bitunix | 7.06K | $334.41M | 0.93% | -0.08% | -0.64% | -0.43% | +1.59% | 0.04% |
| 17 Aster On-chain | 5.57K | $264.21M | 0.73% | +0.03% | +0.08% | -0.94% | -1.87% | 0.03% |
| 18 Lighter On-chain | 3.78K | $179.31M | 0.50% | -0.61% | +0.54% | -6.36% | +1.73% | 0.02% |
| 19 LBank | 2.31K | $109.56M | 0.30% | +0.04% | +0.33% | -12.00% | +5.12% | 0.01% |
| 20 Kraken | 2.30K | $109.12M | 0.30% | +0.03% | +0.23% | -0.68% | -6.42% | 0.01% |
| 21 HTX | 1.40K | $66.27M | 0.18% | -0.05% | +0.08% | -1.03% | -2.82% | <0.01% |
| 22 dYdX On-chain | 138.94 BTC | $6.59M | 0.01% | 0.00% | +0.11% | -0.22% | -0.20% | <0.01% |

**Verificación aritmética:** suma de OI por exchange $35,7476B vs total declarado $35,75B → 0,007% (tolerancia 0,5%) ✔. Suma de cuotas 99,90% vs 100% → 0,10 puntos (tolerancia 1 punto) ✔. Ningún venue supera ±30% de cambio de OI en 24 h (máximo BingX −17,00%): sin concentración en un solo venue.

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate — captura 2026-12-08T21:37:34Z

Matriz de funding por activo y exchange (USDⓈ-M a la izquierda; las cuatro últimas columnas son Token-M de Binance, OKX, Bybit y Hotcoin). `*` = marca del sitio; `-` = sin mercado.

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance TM | OKX TM | Bybit TM | Hotcoin TM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0008% | -0.0009% | 0.0010% | 0.0000% | 0.0007% | 0.0010% | -0.0007% | 0.0007% | -0.0021% | -0.0045% | 0.0008% | - | 0.0041% | 0.0041% | 0.0046% | -0.0101% |
| ETH | 0.0057% | 0.0055% | 0.0010% | 0.0040% | 0.0058% | 0.0060% | 0.0036% | 0.0060% | 0.0002% | 0.0100% | 0.0057% | - | 0.0021% | 0.0044% | 0.0046% | -0.0006% |
| SOL | 0.0082% | 0.0055% | 0.0013% | -0.0016% | 0.0082% | 0.0082% | 0.0034% | -0.0082% | -0.0037% | 0.0099% | 0.0082% | - | 0.0002% | -0.0035% | -0.0004% | 0.0057% |
| HYPE | 0.0050%* | 0.0100% | 0.0100% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0028%* | 0.0050% | 0.0048%* | 0.0050%* | 0.0050%* | - | - | 0.0026% | 0.0050%* | - |
| XAU | 0.0062%* | 0.0000% | 0.0000% | - | 0.0062%* | - | 0.0000% | 0.0061% | 0.0065%* | - | - | - | - | - | - | - |
| ZEC | 0.0023% | 0.0038% | 0.0100% | 0.0100% | 0.0022% | 0.0100% | 0.0040% | 0.0010% | -0.0006% | 0.0100% | 0.0023% | - | - | - | - | - |
| NVDA | 0.0365% | 0.0347% | 0.0255% | 0.0218% | - | - | 0.0435% | 0.0366% | 0.0512% | - | 0.0366% | 0.0036%* | - | - | - | - |
| XRP | 0.0046% | 0.0056% | 0.0100% | 0.0035% | 0.0046% | 0.0100% | 0.0065% | 0.0099% | 0.0016% | 0.0100% | 0.0047% | - | 0.0041% | 0.0052% | 0.0035% | -0.0014% |
| ANT | -0.0045% | - | -0.0076% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | -0.0027%* | - | - | - | - |
| SOXL | 0.0094% | 0.0109% | 0.0001% | 0.0472% | 0.0095% | - | 0.0000% | 0.0132% | 0.0227% | - | 0.0096% | 0.0006%* | - | - | - | - |
| BNB | 0.0005% | 0.0081% | 0.0055% | 0.0100% | 0.0005% | 0.0002% | 0.0100% | 0.0003% | 0.0100% | 0.0012% | 0.0006% | - | 0.0000% | - | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0127% | 0.0000% | - | - | -0.0009%* | - | - | - | - |
| NEAR | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | - | - | -0.0088% | - | 0.0100% | - |
| XAUT | 0.0011%* | - | 0.0050%* | 0.0002%* | 0.0050%* | - | 0.0000% | 0.0003% | 0.0032%* | 0.0050%* | - | - | - | - | - | - |
| GOOGL | 0.0050% | 0.0075% | 0.0127% | 0.0000% | 0.0050% | - | 0.0000% | 0.0024% | 0.0090% | - | 0.0051% | 0.0016%* | - | - | - | - |
| DOGE | 0.0060% | 0.0036% | 0.0100% | 0.0072% | 0.0060% | 0.0100% | 0.0061% | 0.0063% | 0.0060% | 0.0100% | 0.0060% | - | -0.0043% | 0.0100% | 0.0100% | 0.0088% |
| MU | 0.0180% | 0.0118% | 0.0070% | 0.0280% | 0.0182% | - | 0.0019% | 0.0188% | 0.0157% | - | - | 0.0024%* | - | - | - | - |
| CL | -0.0838%* | -0.0742%* | -0.1402% | -0.0883%* | -0.0200% | - | -0.0842% | -0.0826% | -0.0630%* | - | - | -0.0149%* | - | - | - | - |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| SNDK | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0001% | 0.0039% | - | - | 0.0006%* | - | - | - | - |

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio — captura 2026-12-08T21:37:51Z

**Paneles de cabecera (tres mercados de BTC):**

| Panel | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| 1 | 2.16 Bullish | 2.53 Extremely Bullish | 1.60 Bullish | Extremely Bearish |
| 2 | 2.00 Bullish | 0.61 Extremely Bearish | 0.21 Extremely Bearish | Bearish |
| 3 | 2.17 Bullish | 2.17 Bullish | 0.98 Neutral | Extremely Bearish |

Las etiquetas `Smart Money Sentiment`, `Whale bias`, `Extremely Bullish/Bearish` son **etiquetas del sitio, contradictorias entre paneles: no citables como dirección**. Lo citable son los ratios numéricos.

**Ranking por activo (20 primeras filas; la sección no es `<table>`, se leyó con `__txt`):**

| # | Activo | Precio | 24h% | L/S 5m | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47420.9 | -0.30% | 0.7976 | 44.37% | 55.63% | Extremely Bearish | 2.16 | Bearish | 2.00 | Extremely Bearish |
| 2 | ETH | $1430.77 | -1.37% | 0.5354 | 34.87% | 65.13% | Extremely Bearish | 1.93 | Extremely Bullish | 3.09 | Extremely Bearish |
| 3 | SOL | $59.77 | +0.74% | 0.5509 | 35.52% | 64.48% | Extremely Bearish | 3.05 | Bearish | 2.92 | Extremely Bearish |
| 4 | HYPE | $59.459 | +2.50% | 0.4126 | 29.21% | 70.79% | Bullish | 1.45 | Neutral | 2.40 | Extremely Bearish |
| 5 | XAU | $3760.29 | -0.57% | 0.3845 | 27.77% | 72.23% | Bearish | 1.59 | Extremely Bearish | 1.95 | - |
| 6 | ZEC | $763.17 | +3.15% | 1.5893 | 61.38% | 38.62% | Extremely Bullish | 1.13 | Bullish | 1.64 | - |
| 7 | NVDA | $130.36 | +0.38% | 2.1133 | 67.88% | 32.12% | Extremely Bearish | 8.58 | Extremely Bearish | 6.86 | - |
| 8 | XRP | $0.7893 | +0.03% | 0.6906 | 40.85% | 59.15% | Extremely Bearish | 2.21 | Extremely Bullish | 2.41 | Extremely Bearish |
| 9 | ANT | $115.71 | +2.19% | 0.6046 | 37.68% | 62.32% | Bullish | 0.42 | - | - | - |
| 10 | SOXL | $32.68 | -1.48% | 1.3326 | 57.13% | 42.87% | Extremely Bearish | 4.51 | Extremely Bearish | 4.96 | - |
| 11 | BNB | $447.15 | -0.91% | 0.5576 | 35.80% | 64.20% | Extremely Bearish | 2.16 | Neutral | 1.54 | - |
| 12 | SPCX | $134.33 | +5.12% | 0.7851 | 43.98% | 56.02% | Extremely Bearish | 2.96 | Bullish | 4.26 | - |
| 13 | NEAR | $2.982 | +4.41% | 0.7235 | 41.98% | 58.02% | Bearish | 1.52 | Bullish | 2.13 | - |
| 14 | XAUT | $3736.09 | -0.42% | 0.634 | 38.80% | 61.20% | Extremely Bullish | 1.15 | - | - | - |
| 15 | GOOGL | $284.59 | -1.15% | 1.5329 | 60.52% | 39.48% | Extremely Bearish | 4.74 | Neutral | 6.40 | - |
| 16 | DOGE | $0.04874 | -0.65% | 0.9818 | 49.54% | 50.46% | Extremely Bearish | 1.82 | Extremely Bearish | 2.75 | Extremely Bearish |
| 17 | MU | $667.14 | -1.24% | 1.9257 | 65.82% | 34.18% | Extremely Bearish | 2.64 | Bullish | 1.84 | - |
| 18 | CL | $82 | +1.06% | 1.2467 | 55.49% | 44.51% | Extremely Bearish | 2.92 | Bearish | 1.90 | - |
| 19 | SNDK | $89.43 | -0.84% | 2.7244 | 73.15% | 26.85% | Extremely Bearish | 3.36 | Extremely Bearish | 2.90 | - |
| 20 | XAG | $45.12 | -0.62% | 0.5516 | 35.55% | 64.45% | Extremely Bearish | 4.65 | Bearish | 3.26 | - |

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex — captura 2026-12-08T21:38:07Z

Valor actual: **6 (Extreme Fear)** — tomado de A1; el valor no está en el DOM de esta página.

**Distribución histórica de regímenes (todo el registro, 3.210 días):**

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 438 | 13.64% |
| Fear | 1012 | 31.53% |
| Neutral | 821 | 25.58% |
| Greed | 790 | 24.61% |
| Extreme Greed | 149 | 4.64% |

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index — captura 2026-12-08T21:38:26Z

- Current Premium: **−0,09%** (cambio +0,04%)
- 30D Average: **−0,13%** (+0,01%)
- 1-Year Average: **−0,07%** (−0,07%)
- 1-Year Percentile: **43,01%**
- Z-Score (1Y): **−0,23** (Normal)
- Negative Streak: **76 días**, desde 2026-09-22

**Distribución histórica del premium:** Negative 38,00% (380 días) · Near-Zero 44,40% (444 días) · Positive 17,60% (176 días)

**Historical Premium Extremes (20 filas):**

| Fecha | Premium | BTC Price | 30D Return |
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

## Verificación cruzada entre páginas

| Dato | A1 (barra, 21:36Z) | Otra página | Divergencia |
|---|---|---|---|
| Liquidaciones 24h | $263,14M | C1: $263,40M (21:43Z) | 0,10% ✔ |
| Volumen futuros 24h | $166,10B | A2: $166,12B (21:36Z) | 0,01% ✔ |
| OI BTC total | $35,74B | A3: $35,75B (21:37Z) | 0,03% ✔ |

Ninguna divergencia supera el 5%.
