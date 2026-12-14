---
schema: 2
doc: mercado
fecha: 2026-11-19
captura_utc_inicio: 2026-11-19T21:36:26Z
captura_utc_fin: 2026-11-19T21:38:26Z
btc_precio: 61575.6
btc_24h_pct: -1.42
btc_funding_pct: 0.0050
btc_dominance_pct: 58.57
fear_greed: 11
avg_rsi: 39.83
altcoin_season_index: 56
vol_futuros_24h: 218741110504
vol_spot_24h: 17420000000
vol_btc_futuros_24h: 76870000000
vol_btc_spot_24h: 5990000000
oi_total: 108671251250
oi_total_24h_pct: -1.71
oi_btc_total: 41330000000
oi_btc_24h_pct: -1.35
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
long_short_global: "50.57/49.43"
coinbase_premium_pct: -0.12
coinbase_premium_30d_pct: -0.14
coinbase_premium_zscore: -0.95
coinbase_racha_negativa_dias: 57
etf_ultimo_dia: 2026-11-18
etf_flujo_ultimo_dia_btc: -4720
etf_dias_negativos_ultimos_10: 8
anomalias:
---


"A1: el flujo ETF del 2026-11-19 figura como 0 en todas las columnas; es fila sin dato aun publicado, no un dia de flujo neto cero. No usar como dato."

"A1: ANT registra OI 24h +64.67% y volumen 24h +1964.75% con market cap declarado de solo 3.16M USD. Dato de activo, no de venue; no se cita como evidencia."

"A1: XAUT registra OI 24h -27.83%. Por debajo del umbral de 30% pero cerca; se deja registrado."

"A1: no aparecen MSTR, COIN, CRCL, BMNR, IREN ni CRWV en el top-20 por OI. CRCL si aparece en el heatmap de liquidaciones (C1) pero sin cifra legible en el DOM. Las acciones cripto/semis disponibles hoy son NVDA, SOXL, MU, SNDK, GOOGL y SKHYNIX."

"A6: el valor actual del indice Fear & Greed no esta en el DOM de /pro/i/FearGreedIndex (0 tablas, 2 canvas). El 11 se tomo de A1, segun metodo."

"A4: la matriz de funding solo expone las 20 filas del top-20; el resto de los activos virtualiza fuera del DOM. Parcial por diseno de la pagina."

# CoinGlass · Mercado · 2026-11-19

Hora local (UTC-3): 18:36

Ventana UTC de captura: 21:36:26 – 21:38:26

Metodo: extraccion por JavaScript sobre el DOM, viewport 1600x1200. Sin OCR ni captura de pantalla.

Anomalias: 6 registradas en el frontmatter. Ningun dato marcado como anomalia se usa como evidencia abajo.

## Para el War Room

BTC 61.575,60 USD, -1,42% en 24h. El mercado cripto no cierra: esto es una foto de las 18:36 ET-3, no un cierre de vela.

ETF spot de BTC: -4.720 BTC el 2026-11-18, el ultimo dia con dato publicado. 8 de los ultimos 10 dias de la serie fueron negativos. El fondo que mas drena es IBIT, con -2.290 BTC ese dia y la salida diaria mas grande del periodo.

Coinbase Premium en -0,12%, con 57 dias consecutivos en negativo desde el 2026-09-22 (promedio 30D -0,14%, percentil 1Y 18,9%, Z-score 1Y -0,95). Como proxy de demanda institucional estadounidense, es una ausencia sostenida de bid domestico, no un evento de un dia.

Dominancia de BTC 58,57% (-0,24%) y Altcoin Season Index en 56 (NEUTRAL). Capital sin rotar decididamente hacia altcoins ni concentrarse del todo en BTC.

Fear & Greed en 11 (Extreme Fear). Historicamente el regimen Extreme Fear ocupa 419 dias, el 13,13% de la serie: es el regimen menos frecuente despues de Extreme Greed (4,67%).

Acciones cripto y semis en la tabla de OI: SOXL -10,11%, NVDA -3,96%, SNDK -3,64%, GOOGL -3,46%, MU -3,22%, SKHYNIX -1,37%.

Oro y plata tambien ceden: XAU -2,70%, XAG -4,69%. No es un movimiento aislado de cripto.

## Sintesis de mercado

Las tres verificaciones cruzadas pasan: liquidaciones 24h A1 527.768.319 (21:36) vs C1 531.452.175 (21:40) = +0,70%; volumen de futuros 24h A1 218.741.110.504 vs A2 218,76B = +0,01%; OI total A1 108.671.251.250 (21:36) vs barra de A3 108.708.808.169 (21:37) = +0,03%. Todas por debajo del 5%.

La aritmetica de OI por exchange cierra exacta: la suma de los 22 venues da 41,33B USD contra 41,33B declarado, y las cuotas suman 99,88% (tolerancia 1 punto).

Ningun exchange supera +-30% de cambio de OI en 24h. El extremo es LBank con -8,45%. No hay concentracion en un solo venue hoy.

Coinciden a la baja: precio, OI total (-1,71%), funding comprimido cerca de cero en BTC (0,0050% predicho) y flujo ETF negativo. Es un desapalancamiento ordenado, no una expansion de riesgo.

Se contradicen: el volumen de futuros sube +15,36% en 24h mientras el OI baja -1,71%. Mas rotacion con menos posicion abierta es cierre, no apertura.

Se contradicen tambien: el retail de Binance y OKX esta en long/short 3,41 y 3,31 (extremadamente alcista) mientras el ratio global de posiciones esta en 50,57/49,43, practicamente neutro. El sesgo alcista es de cuentas chicas, no de tamano.

Funding negativo en DOGE (-0,0079%), NEAR (-0,0019%) y SOL en varios venues, contra funding claramente positivo en los semis tokenizados (SOXL 0,0413%, SNDK 0,0210%, NVDA 0,0155%). Los longs pagan por exposicion a semis y cobran por exposicion a altcoins.

SKHYNIX muestra funding de -0,1103% a -0,2309% segun venue. Es el valor mas negativo de toda la matriz y no se parece al resto; dato de un instrumento tokenizado de poca profundidad, a leer con cautela.

Advertencia de dato: la matriz de funding de A4 solo expone el top-20 de activos; el resto no esta en el DOM.

Advertencia de dato: el valor del Fear & Greed se tomo de A1 porque la pagina del indice no lo expone. La distribucion de regimenes si es de A6.

El Fear & Greed en 11 con premium de Coinbase en el percentil 18,9% y 64,49% de direcciones en ganancia (ver archivo on-chain) describen posicionamiento defensivo, no capitulacion medida on-chain.

## A1 · Panorama global

URL: https://www.coinglass.com/

Captura: 2026-11-19T21:36:26Z – 21:36:30Z

### Barra superior

| Metrica | Valor | 24h |
|---|---|---|
| 24h Volume | $218,741,110,504 | +15.36% |
| Open Interest | $108,671,251,250 | -1.71% |
| 24h Liquidation | $527,768,319 | +30.07% |
| 24h Long/Short | 50.57% / 49.43% | - |

### Indices y sentimiento

| Indicador | Valor | Cambio |
|---|---|---|
| Open Interest | 108.62B | -1.76% |
| Liquidation | 527.77M | +30.07% |
| AVG RSI | 39.83 (WEAK) | - |
| Altcoin Season Index | 56 (NEUTRAL) | - |
| Gold Futures | $3631.84 | -2.50% |
| U.S. Dollar Index | $103.860 | +0.07% |
| Bitcoin Dominance | 58.57% | -0.24% |
| Bitcoin Exchange Balance | 2.59M BTC | -33.00 |
| Fear & Greed Index | 11 (Extreme Fear) | - |

### Derivados (panel)

| Metrica | Valor | Cambio |
|---|---|---|
| Open Interest | $108.67B | -1.71% |
| Futures Volume (24h) | $218.74B | +15.36% |
| 24h Liquidation | $527.77M | +30.07% |
| Options Open Interest | $39.72B | +763.75% |
| CME BTC Open Interest | $6.19B | +0.69% |

### Funding rate (panel de portada)

| Mercado | Funding |
|---|---|
| Binance BTC/USDT (USDⓈ-M) | 0.0076% |
| Binance BTC/USD (Token-M) | 0.0049% |
| Bybit BTC/USDT (Token-M) | 0.0038% |
| OKX BTC/USDT (USDⓈ-M) | 0.0046% |

### Long/Short (panel de portada)

| Mercado | Metrica | Valor | Cambio |
|---|---|---|---|
| Binance BTC/USDT | Top Trader Long/Short (Positions) | 1.86 | -1.27% |
| Binance BTC/USDT | Top Trader Long/Short (Accounts) | 3.88 | -3.89% |
| OKX BTC | Longs/Shorts (Accounts) | 3.31 | -3.24% |
| Binance BTC/USDT | Longs/Shorts (Accounts) | 3.41 | -1.48% |

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $61575.6 | -1.42% | 0.0050% | $76.87B | +25.00% | $1.24T | $41.28B | -0.64% | -1.45% | $189.54M |
| 2 | ETH | $1742.64 | -1.22% | 0.0034% | $35.24B | +15.15% | $212.98B | $22.52B | -0.77% | -0.77% | $80.39M |
| 3 | SOL | $72.27 | -1.22% | -0.0007% | $4.92B | +0.72% | $42.94B | $4.05B | -0.61% | +0.46% | $11.16M |
| 4 | HYPE | $66.351 | -0.62% | -0.0098% | $1.94B | +11.96% | $16.89B | $2.78B | -0.54% | -3.45% | $1.68M |
| 5 | XAU | $3634.69 | -2.70% | 0.0094% | $5.77B | -5.81% | - | $1.92B | -2.89% | -5.10% | $28.45M |
| 6 | XRP | $0.9543 | -1.81% | 0.0019% | $2.39B | -2.20% | $60.76B | $1.86B | -0.51% | -5.94% | $4.78M |
| 7 | ZEC | $884.53 | -3.32% | 0.0071% | $4.66B | +2.26% | $15.04B | $1.79B | -0.30% | -4.59% | $7.33M |
| 8 | NVDA | $145.23 | -3.96% | 0.0116% | $3.72B | -31.86% | $3.52T | $1.26B | -3.22% | -11.33% | $12.06M |
| 9 | BNB | $577.19 | -0.21% | 0.0035% | $535.44M | +5.92% | $75.86B | $948.95M | -0.18% | -0.67% | $654.14K |
| 10 | SOXL | $44.45 | -10.11% | 0.0231% | $13.56B | +8.19% | $7.03B | $883.19M | +1.16% | +1.69% | $20.31M |
| 11 | SPCX | $137.35 | -4.31% | 0.0000% | $3.24B | +27.14% | $1.88T | $868.68M | +0.55% | -13.75% | $1.92M |
| 12 | DOGE | $0.05759 | -2.04% | -0.0053% | $769.61M | +9.16% | $9.04B | $772.72M | -0.46% | -1.32% | $1.66M |
| 13 | NEAR | $3.185 | -2.99% | -0.0051% | $951.83M | +8.10% | $4.21B | $734.24M | -1.56% | -4.18% | $2.15M |
| 14 | MU | $683.03 | -3.22% | 0.0094% | $2.58B | +9.21% | $781.18B | $650.10M | -0.58% | +15.00% | $3.18M |
| 15 | XAUT | $3622.32 | -2.71% | 0.0018% | $260.61M | +4.45% | $2.72B | $618.06M | -2.29% | -27.83% | $1.89M |
| 16 | SNDK | $749.67 | -3.64% | 0.0559% | $4.89B | -6.63% | $107.45B | $572.63M | -9.57% | -18.99% | $12.55M |
| 17 | ANT | $94.41 | -5.59% | -0.0000% | $5.86B | +1964.75% | $3.16M | $571.42M | -4.19% | +64.67% | $7.82M |
| 18 | XAG | $43.1 | -4.69% | 0.0116% | $1.99B | -13.01% | - | $559.79M | -2.45% | -5.83% | $17.54M |
| 19 | GOOGL | $273.8 | -3.46% | 0.0081% | $683.12M | +78.85% | $3.33T | $530.42M | -0.29% | -2.04% | $1.78M |
| 20 | SKHYNIX | $828.65 | -1.37% | -0.1139% | $2.67B | -2.39% | - | $519.86M | +3.76% | -6.47% | $681.77K |

### Flujos ETF spot de BTC (BTC netos por dia)

| Fecha | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-18 | -312.69 | -2.29K | -1.07K | -297.28 | -563.76 | 0 | -27.73 | 0 | 0 | 0 | -161.74 | 0 | -4.72K |
| 2026-11-17 | -272.91 | -3.23K | 0 | -201.99 | 0 | 0 | 0 | -55.51 | 0 | 0 | +16.96 | +44.71 | -3.70K |
| 2026-11-16 | -529.78 | +1.17K | -173.02 | -65.84 | 0 | -99.53 | 0 | 0 | -58.18 | 0 | -101.06 | -22.97 | +120.96 |
| 2026-11-13 | 0 | -2.01K | -586.64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2.60K |
| 2026-11-12 | 0 | - | - | -250.07 | -356.85 | 0 | -82.45 | 0 | 0 | 0 | 0 | +44.61 | -644.76 |
| 2026-11-11 | -530.08 | -3.66K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +122.01 | -4.06K |
| 2026-11-10 | 0 | -1.04K | -488.54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +265.51 | -1.26K |
| 2026-11-09 | 0 | -2.85K | 0 | -132.31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +295.36 | -2.69K |
| 2026-11-06 | -145.96 | -5.30K | +562.79 | -264.30 | -269.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -5.42K |
| Acum. desde 2024-01-11 | -454.43K | +817.15K | +185.03K | +34.70K | +41.06K | +5.10K | +13.30K | +9.60K | +5.57K | +2.16K | +36.13K | +10.96K | +706.34K |
| Total | -456.22K | +797.95K | +183.28K | +33.49K | +39.87K | +5.00K | +13.19K | +9.54K | +5.51K | +2.16K | +35.89K | +11.70K | +681.37K |

### Top gainers (4h) y OI change (4h)

| # | Top gainer | Precio | 24h% |  | # | OI change | OI | % |
|---|---|---|---|---|---|---|---|---|
| 1 | CYBERLEEK | $0.002475 | +92.16% |  | 1 | ESIM | $28.59K | +43.21% |
| 2 | SKY | $0.04865 | +22.08% |  | 2 | ETN | $299.68K | +43.00% |
| 3 | VEIL | $0.00029 | +16.00% |  | 3 | ARTY | $69.40K | +41.69% |
| 4 | RARE | $0.01273 | +12.15% |  | 4 | RARE | $10.09M | +23.04% |
| 5 | UVXY | $25.31 | +10.09% |  | 5 | SKY | $33.25M | +17.21% |

### RSI 4h (top 5) · Liquidacion 24h (top 5) · Funding (top 5)

| # | RSI 4h | Precio | RSI |  | Liq 24h | USD |  | Funding | Rate |
|---|---|---|---|---|---|---|---|---|---|
| 1 | CTR | $0.018317 | 89.36 |  | BTC | $35.75M |  | ANTA/USDT | 0.5807% |
| 2 | BITO | $16.33 | 85.66 |  | ETH | $20.82M |  | H100/USDT | 0.4489% |
| 3 | NESA | $0.2987 | 83.29 |  | XAU | $13.75M |  | 牛逼/USDT | 0.3186% |
| 4 | USDBRL | $5.9452 | 83.17 |  | XAG | $12.46M |  | ABNB/USDT | 0.2225% |
| 5 | NES | $0.299 | 82.64 |  | NVDA | $5.75M |  | BSP/USDT | 0.1742% |

## A2 · Volumen

URL: https://www.coinglass.com/volume

Captura: 2026-11-19T21:36:53Z

### Volume Overview (24h)

| Metrica | Valor | Cambio | Nota |
|---|---|---|---|
| Futures Volume | $218.76B | +15.37% | - |
| Spot Volume | $17.42B | +2.07% | - |
| BTC Futures Volume | $76.87B | +25.01% | 35.14% del volumen de futuros |
| BTC Spot Volume | $5.99B | +6.90% | 34.40% del volumen spot |

### Ranking de futuros 24h

| Simbolo | Volumen | Cuota |
|---|---|---|
| BTC | 76.87B | 35.14% |
| ETH | 35.24B | 16.11% |
| SOXL | 13.57B | 6.20% |
| ANT | 5.87B | 2.68% |
| XAU | 5.77B | 2.64% |
| SOL | 4.92B | 2.25% |
| SNDK | 4.89B | 2.23% |
| ZEC | 4.66B | 2.13% |
| NVDA | 3.72B | 1.70% |
| SPCX | 3.24B | 1.48% |

### Volume gainers 30d

| # | Simbolo | Precio | 24h% | Vol 24h | Vol 24h% | Vol 30d% |
|---|---|---|---|---|---|---|
| 1 | ABBV | $283.43 | -1.37% | $429.48K | -9.18% | +61029.26% |
| 2 | VEIL | $0.00029 | +20.83% | $261.93K | +5.27% | +51387.08% |
| 3 | XLF | $55.707 | -1.27% | $4.94M | -45.37% | +17566.47% |
| 4 | IRYS | $0.02227 | +27.86% | $547.31M | +340.85% | +5482.74% |
| 5 | BIRB | $0.06978 | +9.44% | $40.96M | +299.70% | +4010.11% |
| 6 | STM | $43.64 | -2.65% | $4.08M | +1352.38% | +3856.80% |
| 7 | IDOL | $0.021403 | +10.44% | $34.57M | +79.73% | +3098.70% |
| 8 | ORDER | $0.02878 | +1.02% | $6.26M | +7.64% | +2630.07% |
| 9 | PG | $167.72 | -1.53% | $1.54M | +10.20% | +2612.11% |
| 10 | IBKR | $75.29 | -1.53% | $2.65M | +41.04% | +1982.81% |

### Heatmap de volumen (1h)

| Activo | Vol 1h% | Vol 1h |
|---|---|---|
| BTC | -0.60% | 461.24M |
| ETH | -0.87% | 306.58M |
| SOL | -0.74% | 36.42M |
| HYPE | -0.50% | 9.70M |
| XAU | -1.12% | 64.67M |
| XRP | -0.69% | 16.48M |
| ZEC | +0.00% | 0 |
| NVDA | -1.54% | 57.34M |
| BNB | -0.65% | 3.48M |
| SOXL | -2.93% | 397.53M |
| SPCX | +0.39% | 12.62M |
| DOGE | -0.98% | 7.54M |
| NEAR | -1.51% | 14.38M |
| MU | -2.00% | 51.61M |
| XAUT | -1.10% | 2.87M |
| SNDK | -2.00% | 97.71M |
| ANT | -1.00% | 58.66M |
| XAG | -2.40% | 47.85M |
| GOOGL | -0.31% | 2.12M |
| SKHYNIX | -1.54% | 41.14M |
| CL | +0.31% | 2.96M |
| SP500 | -0.40% | 2.66M |
| SUI | -1.03% | 3.76M |

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC

Captura: 2026-11-19T21:37:09Z

Barra superior en esta pagina: 24h Volume $218,781,113,185 (+15.38%) · OI $108,708,808,169 (-1.68%) · 24h Liquidation $529,297,832 (+30.51%) · 24h Long/Short 50.58%/49.42%

| # | Exchange | OI (BTC) | OI (USD) | Cuota | OI 1h | OI 4h | OI 24h | OI/Vol 24h |
|---|---|---|---|---|---|---|---|---|
| - | All | 670.93K BTC | $41.33B | 100% | -0.54% | -1.45% | -1.35% | 0.5373 |
| 1 | CME | 100.74K BTC | $6.20B | 15% | -0.51% | -2.81% | +0.80% | 1.4257 |
| 2 | Binance | 142.29K BTC | $8.76B | 21.19% | -0.24% | -1.15% | -0.44% | 0.4502 |
| 3 | OKX | 46.05K BTC | $2.84B | 6.86% | -0.60% | -1.16% | -1.70% | 0.3064 |
| 4 | Bybit | 82.34K BTC | $5.07B | 12.27% | -0.83% | -3.13% | -3.93% | 0.799 |
| 5 | KuCoin | 12.85K BTC | $791.37M | 1.91% | +3.04% | +5.42% | +5.15% | 1.3493 |
| 6 | Gate | 58.66K BTC | $3.61B | 8.74% | +0.18% | +0.41% | -5.09% | 0.6744 |
| 7 | Bitget | 23.24K BTC | $1.43B | 3.46% | -0.96% | -3.19% | -3.26% | 0.4592 |
| 8 | BingX | 9.97K BTC | $613.95M | 1.48% | -0.31% | +1.41% | +0.14% | 0.2962 |
| 9 | MEXC | 45.78K BTC | $2.82B | 6.81% | -2.35% | -6.81% | -3.94% | 0.8586 |
| 10 | Bitunix | 9.24K BTC | $568.56M | 1.37% | +0.55% | -2.05% | +5.22% | 0.1917 |
| 11 | Hyperliquid | 40.70K BTC | $2.51B | 6.06% | +0.13% | +5.34% | +0.23% | 0.5354 |
| 12 | LBank | 2.71K BTC | $166.75M | 0.4% | -1.21% | -6.71% | -8.45% | 0.4993 |
| 13 | Hotcoin | 8.92K BTC | $549.05M | 1.32% | -8.13% | -2.71% | +3.51% | 0.1844 |
| 14 | Crypto.com | 11.23K BTC | $698.80M | 1.69% | -0.53% | -2.23% | -0.82% | 1.1915 |
| 15 | WhiteBIT | 20.40K BTC | $1.26B | 3.03% | -0.63% | +2.33% | -0.99% | 0.185 |
| 16 | HTX | 11.38K BTC | $700.46M | 1.69% | -0.93% | -3.85% | -5.57% | 2.1763 |
| 17 | dYdX | 198.08 BTC | $12.19M | 0.02% | -1.20% | -2.26% | -1.65% | 6.9834 |
| 18 | Deribit | 22.24K BTC | $1.37B | 3.32% | +0.26% | +0.58% | +2.49% | 0.8146 |
| 19 | Bitfinex | 8.87K BTC | $546.55M | 1.32% | -0.45% | -2.56% | -1.31% | 6.9239 |
| 20 | Kraken | 2.34K BTC | $144.26M | 0.34% | +1.04% | +0.41% | -4.25% | 0.3452 |
| 21 | Aster | 6.23K BTC | $383.56M | 0.92% | -0.19% | -1.66% | -2.18% | 0.474 |
| 22 | Lighter | 4.57K BTC | $281.61M | 0.68% | +0.32% | -0.12% | +2.73% | 0.1968 |

Verificacion aritmetica: suma de OI por exchange = 41,33B USD contra 41,33B declarado (desvio 0,00%). Suma de cuotas = 99,88% (tolerancia 1 punto). Maximo cambio de OI 24h por venue: LBank -8,45%. Ningun venue supera +-30%.

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate

Captura: 2026-11-19T21:37:29Z

Nota: BTC figura como "Predicted". Las ultimas cuatro columnas corresponden al bloque Token-M (Binance, OKX, Bybit, Hotcoin). El asterisco es marca de la pagina.

| Activo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance(T) | OKX(T) | Bybit(T) | Hotcoin(T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0075% | 0.0045% | 0.0038% | 0.0077% | 0.0076% | 0.0079% | 0.0036% | 0.0088% | 0.0035% | 0.0100% | 0.0075% | - | 0.0048% | 0.0045% | 0.0062% | 0.0018% |
| ETH | 0.0031% | 0.0035% | 0.0066% | 0.0027% | 0.0031% | 0.0069% | 0.0047% | 0.0029% | 0.0048% | -0.0046% | 0.0031% | - | -0.0002% | 0.0031% | 0.0011% | 0.0004% |
| SOL | 0.0043% | -0.0009% | -0.0054% | -0.0094% | 0.0043% | 0.0045% | -0.0034% | 0.0047% | -0.0091% | -0.0051% | 0.0045% | - | -0.0005% | 0.0070% | 0.0057% | 0.0030% |
| HYPE | 0.0014%* | -0.0069% | -0.0015% | -0.0002%* | 0.0013%* | 0.0017%* | -0.0017%* | 0.0020% | -0.0025%* | 0.0050%* | 0.0014%* | - | - | 0.0100% | 0.0050%* | - |
| XAU | 0.0088%* | 0.0146% | 0.0000% | - | 0.0138%* | - | 0.0008%* | 0.0106% | 0.0070%* | - | - | - | - | - | - | - |
| XRP | 0.0015% | -0.0020% | -0.0018% | 0.0028% | 0.0015% | 0.0038% | 0.0009% | 0.0064% | 0.0036% | 0.0100% | 0.0016% | - | 0.0061% | 0.0050% | 0.0062% | 0.0040% |
| ZEC | 0.0068% | 0.0100% | 0.0031% | 0.0061% | 0.0066% | 0.0100% | 0.0087% | 0.0060% | 0.0002% | 0.0100% | 0.0067% | - | - | - | - | - |
| NVDA | 0.0155% | 0.0084% | 0.0252% | 0.0733% | - | - | 0.0142% | 0.0161% | 0.0205% | - | 0.0155% | 0.0017%* | - | - | - | - |
| BNB | 0.0000% | 0.0071% | 0.0100% | 0.0098% | 0.0000% | 0.0100% | 0.0049% | 0.0025% | 0.0081% | 0.0100% | 0.0000% | - | 0.0000% | - | - | - |
| SOXL | 0.0413% | 0.0304% | 0.0356% | 0.0531% | 0.0412% | - | 0.0000% | 0.0405% | 0.0440% | - | 0.0413% | 0.0036%* | - | - | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0003% | 0.0000% | - | 0.0000% | -0.0010% | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| DOGE | -0.0079% | -0.0071% | -0.0096% | 0.0008% | -0.0079% | -0.0042% | -0.0044% | 0.0078% | -0.0052% | -0.0047% | -0.0079% | - | -0.0003% | -0.0138% | 0.0100% | 0.0020% |
| NEAR | -0.0019% | -0.0146% | -0.0029% | 0.0055% | -0.0017% | -0.0012% | -0.0069% | -0.0020% | -0.0083% | 0.0100% | - | - | -0.0169% | - | 0.0036% | - |
| MU | 0.0138% | 0.0033% | 0.0075% | 0.0317% | 0.0134% | - | 0.0101% | 0.0129% | 0.0093% | - | - | 0.0013%* | - | - | - | - |
| XAUT | 0.0047%* | - | -0.0010%* | 0.0050%* | 0.0044%* | - | 0.0003% | 0.0050% | -0.0043%* | 0.0050%* | - | - | - | - | - | - |
| SNDK | 0.0210% | 0.0301% | 0.0000% | - | 0.0210% | - | 0.0000% | 0.0197% | 0.0329% | - | - | -0.0032%* | - | - | - | - |
| ANT | 0.0000% | - | 0.0000% | 0.0050% | - | - | 0.0000% | - | 0.0000% | - | - | -0.0004%* | - | - | - | - |
| XAG | 0.0139%* | 0.0156% | 0.0019%* | 0.0065%* | - | - | 0.0101%* | 0.0153% | 0.0118%* | - | - | - | - | - | - | - |
| GOOGL | 0.0159% | 0.0063% | 0.0019% | 0.0386% | 0.0166% | - | 0.0059% | 0.0177% | 0.0088% | - | 0.0162% | 0.0008%* | - | - | - | - |
| SKHYNIX | -0.1103%* | -0.2309% | -0.2179% | -0.0776%* | -0.1063%* | - | -0.0598%* | -0.0281% | -0.0833%* | - | -0.1080%* | - | - | - | - | - |

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio

Captura: 2026-11-19T21:37:46Z

Barra superior en esta pagina: 24h Volume $218,961,664,679 (+15.47%) · OI $108,748,170,742 (-1.64%) · 24h Liquidation $529,297,832 (+30.51%) · 24h Long/Short 50.62%/49.38%

Taker Buy/Sell (4h): Long $8.20B (47.77%) · Short $8.96B (52.23%)

Encuesta de sentimiento BTC (plataforma): Very Bullish 33% · Bullish 23% · Neutral 20% · Bearish 15%

### Binance BTC/USDT

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 3.41 | Extremely Bullish |
| Whale Account | 3.88 | Extremely Bullish |
| Whale Position | 1.86 | Bullish |
| Smart Money Sentiment | - | Extremely Bearish |

### OKX BTC

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 3.31 | Extremely Bullish |
| Whale Account | 0.82 | Bearish |
| Whale Position | 11.56 | Extremely Bullish |
| Smart Money Sentiment | - | Extremely Bullish |

### Tercer panel (segun orden del DOM)

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 2.80 | Extremely Bullish |
| Whale Account | 2.81 | Extremely Bullish |
| Whale Position | 0.98 | Neutral |
| Smart Money Sentiment | - | Extremely Bearish |

### Tabla por activo

| # | Activo | Precio | 24h% | Long/Short (5m) | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $61612.3 | -1.27% | 1.8098 · 64.41%/35.59% | Extremely Bearish | 3.41 | Extremely Bullish | 3.31 | Extremely Bearish |
| 2 | ETH | $1743.04 | -1.14% | 1.2707 · 55.96%/44.04% | Extremely Bearish | 2.81 | Extremely Bullish | 3.42 | Extremely Bearish |
| 3 | SOL | $72.28 | -1.11% | 1.2099 · 54.75%/45.25% | Extremely Bearish | 3.60 | Bearish | 2.49 | Extremely Bearish |
| 4 | HYPE | $66.293 | -0.60% | 1.0807 · 51.94%/48.06% | Extremely Bullish | 1.62 | Neutral | 1.85 | Extremely Bearish |
| 5 | XAU | $3632.53 | -2.74% | 0.7627 · 43.27%/56.73% | Extremely Bearish | 2.39 | Extremely Bearish | 4.11 | - |
| 6 | XRP | $0.9548 | -1.59% | 1.2306 · 55.17%/44.83% | Extremely Bearish | 2.99 | Extremely Bullish | 2.30 | Extremely Bearish |
| 7 | ZEC | $884.39 | -3.30% | 1.2558 · 55.67%/44.33% | Bullish | 1.14 | Bullish | 1.06 | - |
| 8 | NVDA | $145.18 | -3.74% | 0.8929 · 47.17%/52.83% | Extremely Bearish | 8.73 | Extremely Bearish | 8.97 | - |
| 9 | BNB | $577.51 | -0.07% | 1.4919 · 59.87%/40.13% | Extremely Bearish | 2.61 | Neutral | 2.19 | - |
| 10 | SOXL | $44.37 | -9.83% | 0.9205 · 47.93%/52.07% | Extremely Bearish | 5.32 | Extremely Bearish | 5.96 | - |
| 11 | SPCX | $137.26 | -4.35% | 0.4635 · 31.67%/68.33% | Extremely Bearish | 3.11 | Bullish | 3.56 | - |
| 12 | DOGE | $0.05759 | -1.89% | 1.8877 · 65.37%/34.63% | Extremely Bearish | 2.51 | Extremely Bearish | 4.13 | Extremely Bearish |
| 13 | NEAR | $3.191 | -2.62% | 0.5056 · 33.58%/66.42% | Bullish | 1.73 | Bullish | 1.64 | - |
| 14 | MU | $682.81 | -3.11% | 1.482 · 59.71%/40.29% | Extremely Bearish | 4.48 | Neutral | 4.31 | - |
| 15 | XAUT | $3620.62 | -2.74% | 0.5843 · 36.88%/63.12% | Extremely Bullish | 0.90 | - | - | - |
| 16 | SNDK | $748.62 | -3.56% | 1.2331 · 55.22%/44.78% | Extremely Bearish | 9.42 | Extremely Bearish | 8.05 | - |
| 17 | ANT | $93.72 | -6.42% | 0.4491 · 30.99%/69.01% | Extremely Bearish | 3.49 | - | - | - |
| 18 | XAG | $43.03 | -4.82% | 0.6714 · 40.17%/59.83% | Extremely Bearish | 7.70 | Extremely Bearish | 5.05 | - |
| 19 | GOOGL | $273.49 | -3.52% | 0.7556 · 43.04%/56.96% | Extremely Bearish | 6.91 | Extremely Bearish | 7.02 | - |
| 20 | SKHYNIX | $828.3 | -1.19% | 1.4546 · 59.26%/40.74% | Extremely Bearish | 5.70 | Extremely Bearish | 3.96 | - |

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex

Captura: 2026-11-19T21:38:02Z – 21:38:10Z

Valor actual: 11 (Extreme Fear), tomado de A1 porque esta pagina no lo expone en el DOM.

### Distribucion historica de regimenes (serie completa)

| Regimen | Dias | Cuota |
|---|---|---|
| Extreme Fear | 419 | 13.13% |
| Fear | 1012 | 31.71% |
| Neutral | 821 | 25.73% |
| Greed | 790 | 24.76% |
| Extreme Greed | 149 | 4.67% |

Total de dias implicito: 3191. Suma de cuotas: 100.00%.

### Composicion del indice (declarada por la pagina)

Volatilidad 25% · Momentum y volumen 25% · Redes sociales 15% · Encuestas 15% (pausadas) · Dominancia 10% · Tendencias de busqueda 10%. Actualizacion diaria, solo Bitcoin.

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index

Captura: 2026-11-19T21:38:26Z

### Current Premium

| Metrica | Valor | Segundo valor del panel |
|---|---|---|
| Current Premium | -0.12% | -0.04% |
| 30D Average | -0.14% | -0.08% |
| 1-Year Average | -0.06% | -0.07% |
| 1-Year Percentile | 18.9% | - |
| Z-Score (1Y) | -0.95 (Normal) | - |
| Negative Streak | 57 dias | desde 2026-09-22 |

### Distribucion historica del premium

| Regimen | Cuota | Dias |
|---|---|---|
| Negative | 36.10% | 361 |
| Near-Zero | 44.80% | 448 |
| Positive | 19.10% | 191 |

### Historical Premium Extremes

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | - |
| 2024-03-10 | +0.24% | $68,480.01 | +4.58% |
| 2025-01-01 | -0.24% | $93,347.6 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | - |
| 2024-03-09 | +0.24% | $68,289.16 | +1.55% |
| 2026-02-05 | -0.23% | $72,998 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-01 | -0.20% | $77,423.98 | - |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.7 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | - |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |
| 2026-01-31 | -0.18% | $84,110.99 | -21.80% |
| 2026-10-27 | -0.18% | $80,008.79 | - |

Nota de lectura: el premium se define como la diferencia entre Coinbase BTC-USD y Binance BTC-USDT.
