---
schema: 2
doc: mercado
fecha: 2026-11-17
captura_utc_inicio: 2026-11-17T21:36:05Z
captura_utc_fin: 2026-11-17T21:45:21Z
btc_precio: 64506.2
btc_24h_pct: -1.02
btc_funding_pct: 0.0052
btc_dominance_pct: 59.24
fear_greed: 13
avg_rsi: 45
altcoin_season_index: 54
vol_futuros_24h: 200810000000
vol_spot_24h: 17470000000
vol_btc_futuros_24h: 64950000000
vol_btc_spot_24h: 6170000000
oi_total: 110671832817
oi_total_24h_pct: 1.42
oi_btc_total: 41510000000
oi_btc_24h_pct: -1.24
oi_venue_anomalo: Hotcoin
oi_venue_anomalo_pct: 2260.49
long_short_global: 1.0329
coinbase_premium_pct: -0.10
coinbase_premium_30d_pct: -0.14
coinbase_premium_zscore: 0.11
coinbase_racha_negativa_dias: 55
etf_ultimo_dia: 2026-11-16
etf_flujo_ultimo_dia_btc: 120.96
etf_dias_negativos_ultimos_10: 7
anomalias:
---


"Concentracion en un solo venue: Hotcoin reporta OI BTC 24h +2260.49% (556420000 USD, cuota 1.34%). Evento real dentro de la ventana de 24h, no glitch. No citable como evidencia."

"Liquidaciones 24h: barra superior A1 364038283 (21:36:05Z) vs C1 362206764 (21:41:31Z). Divergencia -0.50%, bajo el umbral del 5%."

"Volumen futuros 24h: barra A1 200752851482 (21:36:05Z) vs A2 200810000000 (21:36:35Z). Divergencia +0.03%."

"OI total: barra A1 110671832817 (21:36:05Z) vs barra A3 110650903455 (21:36:51Z) y tabla A3 41510000000 para BTC vs 41500000000 en A1. Divergencias bajo 0.1%."

"ETF spot: el DOM solo expone 9 filas diarias con dato (2026-11-04 a 2026-11-16). 2026-11-17 figura con 0 / sin dato. etf_dias_negativos_ultimos_10 cuenta 7 negativos sobre esas 9 filas, no sobre 10."

"Tabla top-20 de OI (A1) no incluye MSTR, COIN, CRCL, BMNR, IREN ni CRWV: hoy no entran al top 20 por OI. Si aparecen en el War Room: NVDA, SPCX, SOXL, SNDK, SKHYNIX, MU, GOOGL."

"Valor actual del Fear & Greed no esta en el DOM de A6: tomado de A1 (13, Extreme Fear)."

# CoinGlass · Bloque A · Mercado — 2026-11-17

Hora local (UTC-3): 18:36 a 18:45

Ventana UTC de captura: 21:36:05Z a 21:45:21Z

Metodo: extraccion por JavaScript sobre el DOM (sin captura de pantalla ni OCR), viewport 1600x1200

Anomalias: 7 registradas en el frontmatter (ver anomalias)

## Para el War Room

BTC 64506 USD, -1.02% en 24h. El mercado cripto no cierra: esto es una foto de las 18:36-18:45 ET-ish (21:36-21:45 UTC), no un cierre de vela.

ETF spot de BTC: el ultimo dia con dato es 2026-11-16 con +120.96 BTC netos, el primer dia positivo tras una racha larga de salidas; 7 de los 9 dias habiles disponibles en el panel (04-11 al 16-11) fueron negativos. El fondo que mas drena es IBIT (-3.66K BTC el 11-11, -5.30K el 11-06, -2.85K el 11-09).

Coinbase Premium en -0.10% con 55 dias consecutivos en negativo desde 2026-09-22, Z-Score 1Y 0.11 (percentil 50.96%): la demanda institucional estadounidense sigue pagando por debajo del mercado offshore, de forma persistente pero no extrema.

Dominancia de BTC 59.24% (-0.49% en 24h) y Altcoin Season Index 54 (NEUTRAL): sin rotacion clara hacia altcoins.

Fear & Greed en 13 (Extreme Fear). El regimen "Extreme Fear" solo ocupa 417 dias de la serie, 13.08% de la historia: es un estado estadisticamente raro, no el estado base.

Acciones y semis con contrato perpetuo en el top 20 de OI: SOXL +5.13%, SKHYNIX +3.21%, SPCX +3.70%, NVDA +1.57%, SNDK +1.60%, MU +0.58%, GOOGL -1.05%. MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen en la tabla hoy.

Oro 3856.86 (+0.01%), DXY 103.430 (-0.04%), plata 47.64 (+1.15%).

## Sintesis de mercado

Coinciden en tono defensivo: Fear & Greed 13, 67.67% de direcciones en ganancia (minimo de 1Y en 62.15%), premium de Coinbase negativo 55 dias seguidos y OI de BTC cayendo -1.24% en 24h.

Se contradicen el posicionamiento y el flujo: el Long/Short global esta casi plano (50.81/49.19) pero el retail de Binance y OKX marca 3.10 y 3.12 (extremadamente alcista), mientras las liquidaciones de 24h son 71.2% long. El retail sigue comprado y pagando.

El funding de BTC es levemente positivo y muy bajo (0.0052% agregado; 0.0037% Binance, 0.0001% OKX): no hay apalancamiento long caro. SOL, XRP y DOGE tienen funding negativo en casi todos los venues.

Lo caro esta en las acciones tokenizadas, no en cripto: SKHYNIX con funding de 0.1427% a 0.2522% segun venue y SOXL en 0.0449%. Esos perpetuos de equities son los que pagan carry hoy.

El OI total subio +1.42% mientras el de BTC cayo -1.24%: el crecimiento viene de los perpetuos de acciones y semis (NVDA +10.45%, SOXL +28.79%, SKHYNIX +15.03%, SPCX +11.07%), no de cripto.

Advertencia de dato: la cifra de Hotcoin (+2260.49% de OI en 24h) es concentracion en un solo venue y no se usa como evidencia en ninguna conclusion.

Advertencia de dato: la verificacion aritmetica de OI por exchange cierra (suma 41499 M vs 41510 M declarados, 0.03%) y las cuotas suman 99.89% sobre 100%: la lectura de A3 esta completa.

## A1 · Panorama global

URL: https://www.coinglass.com/ — captura 2026-11-17T21:36:05Z

Barra superior: 24h Volume 200752851482 (+6.86%) · Open Interest 110671832817 (+1.42%) · 24h Liquidation 364038283 (+24.38%) · 24h Long/Short 50.81%/49.19%

Indices: Gold Futures 3856.86 (+0.01%) · U.S. Dollar Index 103.430 (-0.04%) · Bitcoin Dominance 59.24% (-0.49%) · Bitcoin Exchange Balance 2.59M BTC (-9.68K) · Fear & Greed Index 13 (Extreme Fear) · AVG RSI 45 (NEUTRAL) · Altcoin Season Index 54 (NEUTRAL)

Derivatives: Open Interest 110.67B (+1.42%) · Futures Volume 24h 200.75B (+6.86%) · 24h Liquidation 364.04M (+24.38%) · Options Open Interest 38.92B (+789.59%) · CME BTC Open Interest 6.27B (-5.63%)

Funding Rate (destacados): Binance BTC/USDT USDⓈ-M 0.0037% · Binance BTC/USD Token-M 0.0015% · Bybit BTC/USDT Token-M 0.0040% · OKX BTC/USDT USDⓈ-M 0.0001%

Long/Short BTC: Binance Top Trader (Positions) 1.83 (+4.46%) · Binance Top Trader (Accounts) 3.55 (+13.70%) · OKX Accounts 3.12 (+17.74%) · Binance Accounts 3.1 (+15.27%)

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | 64506.2 | -1.02% | 0.0052% | 64.94B | +3.17% | 1.29T | 41.50B | +0.67% | -1.25% | 114.00M |
| 2 | ETH | 1811.09 | -0.69% | 0.0028% | 37.05B | +3.91% | 220.84B | 22.79B | +0.37% | +1.84% | 70.60M |
| 3 | SOL | 73.71 | +2.72% | -0.0076% | 5.78B | +8.22% | 43.51B | 4.07B | +0.87% | -0.78% | 11.40M |
| 4 | HYPE | 68.976 | -0.23% | 0.0069% | 2.43B | -5.95% | 17.37B | 3.04B | +0.92% | -0.37% | 2.30M |
| 5 | XRP | 0.974 | +1.86% | -0.0035% | 2.21B | -9.55% | 61.79B | 2.01B | +0.57% | +1.03% | 3.47M |
| 6 | ZEC | 937.43 | +3.51% | 0.0073% | 5.78B | +3.76% | 15.71B | 1.95B | +0.57% | +4.51% | 9.11M |
| 7 | XAU | 3862.95 | +0.05% | 0.0109% | 3.72B | -14.93% | - | 1.79B | +0.46% | +6.74% | 3.32M |
| 8 | NVDA | 159.21 | +1.57% | 0.0179% | 5.30B | +25.25% | 3.75T | 1.49B | +0.10% | +10.45% | 8.26M |
| 9 | SPCX | 142.54 | +3.70% | 0.0002% | 2.65B | -7.72% | 1.92T | 1.01B | +1.49% | +11.07% | 672.70K |
| 10 | BNB | 593.06 | -0.08% | 0.0017% | 464.52M | -13.09% | 77.76B | 976.25M | +0.26% | +1.90% | 396.97K |
| 11 | SOXL | 51.62 | +5.13% | 0.0275% | 13.50B | +36.20% | 7.03B | 910.21M | +7.83% | +28.79% | 15.89M |
| 12 | XAUT | 3843.01 | +0.06% | 0.0060% | 193.11M | -1.44% | 2.88B | 879.90M | +0.14% | -1.91% | 93.57K |
| 13 | DOGE | 0.05963 | +0.39% | -0.0018% | 818.38M | -24.58% | 9.34B | 790.65M | +0.75% | +5.39% | 1.90M |
| 14 | NEAR | 3.302 | +4.00% | 0.0058% | 875.72M | +15.75% | 4.29B | 778.21M | +2.38% | +7.74% | 1.77M |
| 15 | SNDK | 826.96 | +1.60% | 0.0023% | 6.44B | +47.77% | 113.44B | 763.37M | +2.20% | +1.16% | 14.83M |
| 16 | SKHYNIX | 851.96 | +3.21% | 0.1354% | 2.54B | +18.01% | - | 649.46M | +0.01% | +15.03% | 2.27M |
| 17 | MU | 726.89 | +0.58% | 0.0090% | 2.08B | +18.40% | 806.05B | 581.28M | +15.69% | +2.05% | 3.94M |
| 18 | XAG | 47.64 | +1.15% | 0.0010% | 1.14B | -36.75% | - | 544.00M | -0.05% | +9.37% | 658.00K |
| 19 | GOOGL | 281.35 | -1.05% | 0.0106% | 441.46M | -6.84% | 3.41T | 538.89M | +0.40% | +5.01% | 666.98K |
| 20 | CL | 84.37 | +0.38% | 0.0005% | 1.02B | -6.33% | - | 494.26M | -0.42% | +1.31% | 639.93K |

### Flujos ETF spot de BTC (BTC netos)

| Fecha | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-17 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-16 | -529.78 | +1.17K | -173.02 | -65.84 | 0 | -99.53 | 0 | 0 | -58.18 | 0 | -101.06 | -22.97 | +120.96 |
| 2026-11-13 | 0 | -2.01K | -586.64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2.60K |
| 2026-11-12 | 0 | - | - | -250.07 | -356.85 | 0 | -82.45 | 0 | 0 | 0 | 0 | +44.61 | -644.76 |
| 2026-11-11 | -530.08 | -3.66K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +122.01 | -4.06K |
| 2026-11-10 | 0 | -1.04K | -488.54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +265.51 | -1.26K |
| 2026-11-09 | 0 | -2.85K | 0 | -132.31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +295.36 | -2.69K |
| 2026-11-06 | -145.96 | -5.30K | +562.79 | -264.30 | -269.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -5.42K |
| 2026-11-05 | -620.13 | -1.30K | -2.48K | -234.88 | 0 | 0 | -293.29 | 0 | -408.87 | 0 | 0 | 0 | -5.35K |
| 2026-11-04 | 0 | -2.60K | +3.06K | +256.97 | +196.28 | +51.65 | 0 | 0 | 0 | 0 | 0 | 0 | +963.31 |
| Acumulado 2024-01-11 a 2026-11-03 | -453.81K | +821.06K | +184.46K | +34.68K | +40.86K | +5.05K | +13.60K | +9.60K | +5.98K | +2.16K | +36.13K | +10.96K | +710.72K |
| Total historico | -455.63K | +803.47K | +184.35K | +33.99K | +40.43K | +5.00K | +13.22K | +9.60K | +5.51K | +2.16K | +36.03K | +11.66K | +689.79K |

### Top Gainers (4h) y OI Change (4h)

Top Gainers: ICNT 0.2631 (+13.24%) · MVLL 10 (+9.91%) · BREV 0.10747 (+9.46%) · SNXX 3.086 (+9.33%) · TLM 0.001032 (+9.09%)

OI Change: MXL 261.40K (+76.86%) · HUM 53.38K (+55.25%) · TLM 3.87M (+27.89%) · COINX 446.24K (+25.22%) · RGTI 209.18K (+21.45%)

RSI 4h mas altos: BREV 90.26 · WEN 79.27 · CROSS 76.71 · FF 76.49 · TZA 76.11

Liquidacion 24h por activo (top 5): BTC 8.05M · ETH 4.21M · NVDA 1.55M · SNDK 1.40M · SOXL 1.23M (ventana 1h segun el selector activo del panel)

Funding mas alto: H100/USDT 0.4923% · CSOPSAMSUNG2L/USDT 0.2895% · CSOPSKHYNIX2L/USDT 0.2847% · CSOPSK2LHKD/USDT 0.2668% · SKHYNIX/USDT 0.2477%

## A2 · Volumen

URL: https://www.coinglass.com/volume — captura 2026-11-17T21:36:35Z

Futures Volume 24h: 200810000000 (+6.89%)

Spot Volume 24h: 17470000000 (+0.21%)

BTC Futures Volume: 64950000000 (+3.19%), 32.35% del volumen de futuros

BTC Spot Volume: 6170000000 (+1.59%), 35.35% del volumen spot

Ranking de futuros 24h: BTC 64.97B (32.36%) · ETH 37.06B (18.45%) · SOXL 13.51B (6.73%) · SNDK 6.44B (3.21%) · ZEC 5.79B (2.88%) · SOL 5.78B (2.88%) · NVDA 5.32B (2.65%) · XAU 3.72B (1.85%) · SPCX 2.65B (1.32%) · SOXS 2.62B (1.30%)

Volume Gainers 30d (top 5): ABBV +59246.44% · TSTOCK +5426.27% · IRYS +5007.63% · BIRB +3795.77% · IDOL +3032.07%

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC — captura 2026-11-17T21:36:51Z

| # | Exchange | OI (BTC) | OI (USD) | Cuota | 1h | 4h | 24h | OI/Vol 24h |
|---|---|---|---|---|---|---|---|---|
| - | All | 643.01K | 41.51B | 100% | +0.67% | +1.30% | -1.24% | 0.6385 |
| 1 | CME | 97.11K | 6.26B | 15.09% | +0.77% | +1.38% | -5.68% | 1.1812 |
| 2 | Binance | 134.88K | 8.70B | 20.96% | +0.33% | +1.37% | -1.17% | 0.4959 |
| 3 | OKX | 43.55K | 2.81B | 6.77% | +0.72% | +1.36% | +0.32% | 0.362 |
| 4 | Bybit | 81.46K | 5.26B | 12.66% | +0.75% | +1.83% | -1.81% | 0.9004 |
| 5 | KuCoin | 10.88K | 702.39M | 1.69% | +0.84% | +1.80% | -1.67% | 1.5367 |
| 6 | Gate | 55.83K | 3.60B | 8.67% | +1.14% | +0.79% | -2.82% | 0.64 |
| 7 | Bitget | 23.27K | 1.50B | 3.61% | +0.27% | +0.16% | -3.28% | 0.526 |
| 8 | BingX | 9.32K | 601.48M | 1.44% | +0.16% | +0.12% | -14.38% | 0.5197 |
| 9 | MEXC | 47.04K | 3.04B | 7.31% | +0.00% | +2.71% | -3.42% | 1.1328 |
| 10 | Bitunix | 7.70K | 496.67M | 1.19% | +1.18% | -2.58% | -12.43% | 0.2139 |
| 11 | Hyperliquid | 37.45K | 2.42B | 5.82% | +1.13% | -0.35% | -0.14% | 0.6544 |
| 12 | LBank | 2.37K | 153.13M | 0.36% | +3.96% | +9.05% | +3.95% | 0.4645 |
| 13 | Hotcoin | 8.62K | 556.42M | 1.34% | +0.81% | -2.10% | +2260.49% | 0.2072 |
| 14 | Crypto.com | 11.18K | 728.48M | 1.75% | +0.70% | +1.22% | -1.02% | 1.231 |
| 15 | WhiteBIT | 18.93K | 1.22B | 2.94% | +0.85% | +2.33% | -2.36% | 0.5871 |
| 16 | HTX | 12.11K | 781.30M | 1.88% | +0.53% | +0.84% | -3.98% | 3.2665 |
| 17 | dYdX | 203.76 | 13.15M | 0.03% | +0.85% | +0.76% | -1.37% | 6.8238 |
| 18 | Deribit | 20.07K | 1.30B | 3.13% | -0.80% | -0.60% | +0.22% | 0.7987 |
| 19 | Bitfinex | 8.86K | 571.76M | 1.37% | +0.76% | +1.40% | -1.07% | 18.1733 |
| 20 | Kraken | 2.36K | 151.98M | 0.36% | +0.13% | +0.97% | +1.02% | 0.2789 |
| 21 | Aster | 6.11K | 394.63M | 0.95% | +0.84% | +1.25% | -0.89% | 0.7387 |
| 22 | Lighter | 3.68K | 237.86M | 0.57% | +13.84% | +23.48% | +17.03% | 0.22 |

Verificacion: suma de OI por exchange 41499 M USD vs 41510 M declarados (0.03%, dentro de tolerancia). Suma de cuotas 99.89% (dentro de 1 punto).

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate — captura 2026-11-17T21:37:15Z

Columnas: Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ || Token-M: Binance | OKX | Bybit | Hotcoin

| Activo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | TM-Binance | TM-OKX | TM-Bybit | TM-Hotcoin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (predicted) | 0.0037% | 0.0001% | 0.0039% | 0.0083% | 0.0036% | 0.0040% | 0.0037% | 0.0032% | 0.0041% | 0.0100% | 0.0037% | - | 0.0015% | 0.0079% | 0.0043% | 0.0064% |
| ETH | 0.0050% | -0.0039% | 0.0022% | -0.0050% | 0.0049% | 0.0045% | 0.0021% | 0.0027% | 0.0047% | -0.0031% | 0.0050% | - | -0.0019% | -0.0001% | -0.0005% | 0.0021% |
| SOL | -0.0047% | -0.0066% | -0.0148% | -0.0165% | -0.0046% | -0.0038% | -0.0139% | 0.0052% | -0.0133% | -0.0056% | -0.0048% | - | -0.0069% | -0.0047% | -0.0091% | -0.0001% |
| HYPE | 0.0050% | 0.0092% | -0.0002% | 0.0042% | 0.0050% | 0.0050% | 0.0050% | 0.0050% | 0.0044% | 0.0050% | 0.0050% | - | - | 0.0100% | 0.0050% | - |
| XRP | -0.0069% | -0.0024% | -0.0013% | -0.0065% | -0.0069% | -0.0018% | -0.0039% | 0.0130% | -0.0049% | -0.0047% | -0.0069% | - | -0.0010% | 0.0027% | 0.0030% | -0.0000% |
| ZEC | 0.0100% | 0.0100% | 0.0041% | 0.0003% | 0.0100% | 0.0100% | 0.0017% | 0.0100% | 0.0049% | 0.0100% | 0.0100% | - | - | - | - | - |
| XAU | 0.0097% | 0.0097% | 0.0090% | - | 0.0145% | - | 0.0088% | 0.0085% | 0.0112% | - | - | - | - | - | - | - |
| NVDA | 0.0244% | 0.0317% | 0.0291% | 0.0561% | - | - | 0.0223% | 0.0254% | 0.0355% | - | 0.0244% | 0.0006% | - | - | - | - |
| SPCX | -0.0008% | 0.0000% | 0.0000% | 0.0000% | -0.0003% | - | 0.0000% | -0.0000% | 0.0000% | - | - | 0.0003% | - | - | - | - |
| BNB | 0.0000% | 0.0014% | 0.0031% | -0.0042% | 0.0000% | 0.0027% | 0.0032% | 0.0003% | 0.0030% | 0.0100% | 0.0000% | - | 0.0000% | - | - | - |
| SOXL | 0.0449% | 0.0443% | 0.0324% | 0.0382% | 0.0451% | - | 0.0000% | 0.0435% | 0.0417% | - | 0.0450% | 0.0019% | - | - | - | - |
| XAUT | 0.0050% | - | 0.0050% | 0.0050% | 0.0099% | - | 0.0000% | 0.0050% | -0.0054% | 0.0050% | - | - | - | - | - | - |
| DOGE | -0.0038% | -0.0011% | -0.0043% | -0.0042% | -0.0038% | -0.0009% | -0.0035% | 0.0052% | -0.0033% | -0.0045% | -0.0038% | - | -0.0018% | -0.0010% | 0.0100% | 0.0079% |
| NEAR | 0.0065% | 0.0100% | 0.0016% | 0.0093% | 0.0064% | 0.0100% | -0.0024% | 0.0062% | 0.0079% | 0.0100% | - | - | 0.0100% | - | 0.0100% | - |
| SNDK | 0.0013% | 0.0000% | 0.0000% | - | 0.0020% | - | 0.0000% | 0.0019% | 0.0174% | - | - | 0.0018% | - | - | - | - |
| SKHYNIX | 0.1427% | 0.1635% | 0.2522% | 0.1039% | 0.1346% | - | 0.0811% | 0.0056% | 0.1173% | - | 0.1404% | - | - | - | - | - |
| MU | 0.0178% | 0.0053% | 0.0000% | 0.0086% | 0.0182% | - | 0.0014% | 0.0171% | 0.0072% | - | - | 0.0012% | - | - | - | - |
| XAG | 0.0000% | 0.0072% | 0.0000% | 0.0000% | - | - | 0.0011% | 0.0009% | 0.0000% | - | - | - | - | - | - | - |
| GOOGL | 0.0228% | 0.0095% | 0.0000% | 0.0231% | 0.0233% | - | 0.0056% | 0.0214% | 0.0122% | - | 0.0231% | 0.0006% | - | - | - | - |
| CL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | -0.0200% | - | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0006% | - | - | - | - |

(El asterisco que la pagina muestra junto a algunos valores indica intervalo de funding distinto al estandar de 8h; se omite en la transcripcion.)

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio — captura 2026-11-17T21:37:30Z

Barra superior en esta captura: 24h Volume 201040983593 (+7.01%) · OI 110734223017 (+1.48%) · 24h Liquidation 364033331 (+24.38%) · 24h Long/Short 50.8%/49.2%

Taker Buy/Sell Volume 4h: Long 53.88% (3.99B) / Short 46.12% (3.41B)

Encuesta de sentimiento BTC del sitio: Very Bullish 32% · Bullish 22% · Neutral 15% · Bearish 17%

Paneles por venue (BTC):

| Tipo | Binance | OKX | Bybit |
|---|---|---|---|
| Retail | 3.10 (Extremely Bullish) | 3.12 (Extremely Bullish) | 2.82 (Extremely Bullish) |
| Whale Account | 3.55 (Extremely Bullish) | 0.72 (Extremely Bearish) | 2.79 (Extremely Bullish) |
| Whale Position | 1.83 (Bullish) | 1.77 (Bullish) | 0.98 (Neutral) |
| Smart Money Sentiment | Extremely Bearish | Extremely Bullish | Extremely Bearish |

| # | Activo | Precio | 24h% | Long/Short 5m | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | 64533 | -0.99% | 1.1515 (53.52/46.48) | Extremely Bearish | 3.10 | Extremely Bullish | 3.14 | Extremely Bearish |
| 2 | ETH | 1812.96 | -0.60% | 0.705 (41.35/58.65) | Extremely Bearish | 2.69 | Extremely Bullish | 3.37 | Extremely Bearish |
| 3 | SOL | 73.77 | +2.77% | 0.7247 (42.02/57.98) | Extremely Bearish | 3.43 | Bearish | 2.54 | Extremely Bearish |
| 4 | HYPE | 69.087 | -0.14% | 0.5931 (37.23/62.77) | Extremely Bullish | 1.59 | Bearish | 2.06 | Extremely Bearish |
| 5 | XRP | 0.9751 | +2.05% | 0.9451 (48.59/51.41) | Extremely Bearish | 2.79 | Extremely Bullish | 2.13 | Extremely Bearish |
| 6 | ZEC | 941.05 | +3.85% | 0.9001 (47.37/52.63) | Extremely Bullish | 0.83 | Extremely Bullish | 0.77 | - |
| 7 | XAU | 3862.27 | +0.01% | 1.1268 (52.98/47.02) | Extremely Bearish | 2.60 | Extremely Bearish | 4.17 | - |
| 8 | NVDA | 159.78 | +1.75% | 0.8779 (46.75/53.25) | Extremely Bearish | 9.41 | Extremely Bearish | 8.57 | - |
| 9 | SPCX | 142.59 | +3.69% | 0.4616 (31.58/68.42) | Extremely Bearish | 2.51 | Bullish | 3.61 | - |
| 10 | BNB | 593.12 | -0.08% | 0.6622 (39.84/60.16) | Extremely Bearish | 2.46 | Neutral | 2.28 | - |
| 11 | SOXL | 51.92 | +5.51% | 0.8567 (46.14/53.86) | Extremely Bearish | 4.99 | Extremely Bearish | 5.36 | - |
| 12 | XAUT | 3842.68 | +0.04% | 0.4043 (28.79/71.21) | Extremely Bullish | 1.47 | - | - | - |
| 13 | DOGE | 0.05969 | +0.56% | 1.4272 (58.80/41.20) | Extremely Bearish | 2.35 | Extremely Bearish | 4.03 | Extremely Bearish |
| 14 | NEAR | 3.306 | +4.13% | 0.9616 (49.02/50.98) | Extremely Bullish | 1.45 | Bullish | 1.18 | - |
| 15 | SNDK | 830.23 | +1.73% | 1.6406 (62.13/37.87) | Extremely Bearish | 6.50 | Extremely Bearish | 6.77 | - |
| 16 | SKHYNIX | 854.58 | +3.37% | 0.4198 (29.57/70.43) | Extremely Bearish | 9.46 | Extremely Bearish | 6.16 | - |
| 17 | MU | 729.17 | +0.75% | 1.7174 (63.20/36.80) | Extremely Bearish | 4.23 | Bearish | 4.04 | - |
| 18 | XAG | 47.62 | +1.06% | 0.8598 (46.23/53.77) | Extremely Bearish | 7.61 | Extremely Bearish | 4.33 | - |
| 19 | GOOGL | 281.64 | -1.02% | 0.6176 (38.18/61.82) | Extremely Bearish | 6.57 | Extremely Bearish | 7.33 | - |
| 20 | CL | 84.36 | +0.39% | 0.6075 (37.79/62.21) | Bearish | 1.78 | Neutral | 1.49 | - |

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex — captura 2026-11-17T21:37:54Z

Valor actual: 13 (Extreme Fear), tomado de A1 porque esta pagina no lo expone en el DOM.

Distribucion historica de regimenes (serie completa):

| Regimen | Dias | % de la historia |
|---|---|---|
| Extreme Fear | 417 | 13.08 |
| Fear | 1012 | 31.73 |
| Neutral | 821 | 25.74 |
| Greed | 790 | 24.77 |
| Extreme Greed | 149 | 4.67 |

Total implicito: 3189 dias. Suma de porcentajes 99.99%.

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index — captura 2026-11-17T21:38:12Z

Current Premium: -0.10% (variacion -0.01%)

30D Average: -0.14% (variacion -0.09%)

1-Year Average: -0.06% (variacion -0.07%)

1-Year Percentile: 50.96%

Z-Score (1Y): 0.11 (Normal)

Negative Streak: 55 dias, desde 2026-09-22

Distribucion historica del premium: Negative 36.00% (360 dias) · Near-Zero 44.90% (449 dias) · Positive 19.10% (191 dias)

Extremos historicos del premium:

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | 77782.75 | - |
| 2024-03-10 | +0.24% | 68480.01 | +4.58% |
| 2025-01-01 | -0.24% | 93347.6 | +12.20% |
| 2026-10-31 | -0.24% | 77180.42 | - |
| 2024-03-09 | +0.24% | 68289.16 | +1.55% |
| 2026-02-05 | -0.23% | 72998 | -6.70% |
| 2025-01-02 | -0.22% | 94383.59 | +8.51% |
| 2026-11-01 | -0.20% | 77423.98 | - |
| 2024-10-26 | -0.20% | 66564.51 | +47.30% |
| 2026-02-06 | -0.19% | 62788.28 | +7.12% |
| 2026-06-04 | -0.19% | 64018.86 | -2.34% |
| 2024-06-29 | -0.19% | 60312.36 | +13.15% |
| 2024-12-30 | -0.19% | 93563.35 | +8.26% |
| 2024-12-31 | -0.18% | 92620.7 | +12.02% |
| 2026-11-03 | -0.18% | 76674.12 | - |
| 2024-12-29 | -0.18% | 95125.59 | +7.29% |
| 2025-10-11 | +0.18% | 112976.01 | -7.34% |
| 2026-05-28 | -0.18% | 74316.71 | -19.26% |
| 2026-01-31 | -0.18% | 84110.99 | -21.80% |
| 2026-10-27 | -0.18% | 80008.79 | - |

Nota: cuatro de los seis premiums mas negativos de toda la serie son de las ultimas tres semanas (2026-10-27 al 2026-11-03). Las filas de 2026-10/11 no tienen retorno 30D porque la ventana aun no cerro.
