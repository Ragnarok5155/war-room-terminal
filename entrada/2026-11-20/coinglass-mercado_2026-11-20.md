---
schema: 2
doc: mercado
fecha: 2026-11-20
captura_utc_inicio: 2026-11-20T21:36:26Z
captura_utc_fin: 2026-11-20T21:38:52Z
btc_precio: 58814.4
btc_24h_pct: -4.45
btc_funding_pct: 0.0017
btc_dominance_pct: 58.67
fear_greed: 11
avg_rsi: 31.22
altcoin_season_index: 58
vol_futuros_24h: 308750000000
vol_spot_24h: 28450000000
vol_btc_futuros_24h: 110310000000
vol_btc_spot_24h: 10550000000
oi_total: 104630094844
oi_total_24h_pct: -3.59
oi_btc_total: 40020000000
oi_btc_24h_pct: -2.93
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
long_short_global: 48.13
coinbase_premium_pct: -0.20
coinbase_premium_30d_pct: -0.14
coinbase_premium_zscore: -1.25
coinbase_racha_negativa_dias: 58
etf_ultimo_dia: 2026-11-19
etf_flujo_ultimo_dia_btc: -9240
etf_dias_negativos_ultimos_10: 8
anomalias:
---


"A5 Long/Short: la tabla de ranking por activo (Long/Short 5m, whale bias y retail por exchange) quedo vacia tras dos lecturas con 6 s y 11 s de espera y scroll. Transcripta como parcial; los tres paneles por exchange (Binance/OKX/Bybit) si cargaron completos."

"A1 flujos ETF: la fila 2026-11-20 muestra 0 total y guion en los doce fondos; el dia no esta reportado aun. El ultimo dia con dato real es 2026-11-19. Por eso etf_dias_negativos_ultimos_10 = 8 sobre un denominador de 9 dias con dato (2026-11-09 a 2026-11-19), no de 10."

"A1 flujos ETF: la fila etiquetada '2026-11-06 2024-01-11' no es un dia sino el agregado del rango historico de la tabla; no se usa como observacion diaria."

"A6 Fear & Greed: el valor actual del indice no esta en el DOM de esa pagina, como preve el metodo. fear_greed = 11 viene de la barra de A1 (21:36 UTC)."

# CoinGlass · Mercado · 2026-11-20

Fecha: 2026-11-20

Hora local (UTC-3): 18:36 – 18:38

Ventana UTC: 21:36:26Z – 21:38:52Z

Metodo: extraccion por JavaScript sobre el DOM (sin captura de pantalla ni OCR), viewport 1600x1200, navegador integrado.

Anomalias: 4 registradas en el frontmatter (A5 tabla por activo vacia; fila ETF del dia en curso sin dato; fila agregada de la tabla ETF; valor de Fear & Greed tomado de A1).

## Para el War Room

BTC cotiza 58.814 USD, -4,45% en 24 h, dentro de una sesion de riesgo global negativa: oro -2,81%, Nasdaq y semis muy castigados (NVDA -11,46%, MU -11,53%, SOXL -26,30%).

Flujo ETF spot de bitcoin: el ultimo dia reportado (2026-11-19) salieron 9.240 BTC netos, el mayor drenaje de la serie reciente; IBIT aporto -8.580 BTC, el fondo que mas drena por lejos.

De los 9 dias con dato entre 2026-11-09 y 2026-11-19, 8 fueron de salida neta; el unico positivo fue 2026-11-16 (+121 BTC). El dia 2026-11-20 todavia no esta reportado.

Coinbase Premium en -0,20%, con racha negativa de 58 dias desde 2026-09-22, percentil 1 ano de 12% y Z-Score (1Y) de -1,25: la demanda institucional estadounidense sigue estructuralmente ausente, no es un dato de un dia.

Dominancia de BTC 58,67% (+0,12%) y Altcoin Season Index en 58 (neutral): la caida es de todo el complejo, no una rotacion hacia alts.

Fear & Greed en 11 (Extreme Fear). Historicamente el regimen Extreme Fear ocupa 420 dias o 13,16% de la serie, el segundo menos frecuente despues de Extreme Greed (4,67%): es una lectura de cola.

Acciones y semis en la tabla de interes abierto, variacion 24 h: SOXL -26,30%, NVDA -11,46%, MU -11,53%, SKHYNIX -9,14%, GOOGL -1,60%. SNDK aparece en el mapa de volumen y en el de liquidaciones (30,90 M USD liquidados) pero no entra al top 20 de OI. MSTR, COIN, CRCL, BMNR, IREN y CRWV no figuran hoy en esa tabla.

El indice del dolar quedo plano (-0,02%, 103,820) mientras el oro cedio 2,81%: no hubo refugio claro en la sesion.

## Sintesis de mercado

Coincide todo hacia riesgo negativo: precio -4,45%, OI total -3,59%, liquidaciones 24 h +254% y Fear & Greed en 11. La caida vino con desapalancamiento, no con apertura de posicion nueva.

El funding de BTC esta practicamente neutro-negativo (predicho -0,0042% en Binance, -0,0035% OKX, -0,0026% Bybit) y el de ETH claramente negativo (-0,0195% Binance). En un desplome, funding negativo mas OI en baja es purga de largos, no construccion de cortos.

La contradiccion visible esta en el posicionamiento: Binance retail long/short 3,42 y whale accounts 3,98 (ambos extremadamente sesgados a largo) con Smart Money Sentiment en Extremely Bearish, y en OKX whale position 11,14 contra whale accounts 0,82. Posicionamiento minorista largo contra mercado bajando.

Coinbase Premium en -0,20% con 58 dias de racha negativa es el dato con mas contenido estructural del bloque: los extremos historicos comparables (2026-10-30 en -0,27%, 2026-10-31 en -0,24%) son todos de este mismo trimestre, es decir el regimen actual ya produjo los extremos de la serie.

El funding positivo alto esta en los sinteticos de acciones, no en cripto: SOXL 0,0552%, NVDA 0,0203%, XAG 0,0288%. SKHYNIX muestra -0,2309% en OKX, un outlier de un solo venue.

Advertencia de dato: la tabla de ranking Long/Short por activo no cargo, de modo que el posicionamiento por activo mas alla de BTC no esta cubierto hoy.

Advertencia de dato: el flujo ETF del propio 2026-11-20 no esta publicado; cualquier lectura del dia de hoy sobre ETFs es prematura.

Verificaciones cruzadas pasadas: liquidaciones 24 h 1.900.610.315 USD en A1 (21:36) contra 1.895.868.433 USD en C1 (21:42), -0,25%; volumen de futuros 24 h 308,71 B en A1 contra 308,75 B en A2; OI total 104,63 B en A1 contra 104,57 B en A3. Las tres por debajo del umbral de 5%.

Verificacion aritmetica pasada: la suma de OI por exchange en A3 da 40,03 B contra 40,02 B declarado (0,03%) y las cuotas suman 99,88% (tolerancia 1 punto). Ningun venue supera +-30% de cambio de OI 24 h: el maximo es MEXC +15,53%.

## A1 · Panorama global

URL: https://www.coinglass.com/

Captura: 2026-11-20T21:36:26Z

Barra superior (21:36 UTC):

| Metrica | Valor | 24h |
|---|---|---|
| 24h Volume | 308.711.350.458 USD | +41,22% |
| Open Interest | 104.630.094.844 USD | -3,59% |
| 24h Liquidation | 1.900.610.315 USD | +254,73% |
| 24h Long/Short | 48,13% / 51,87% | - |

Indices y agregados de cabecera:

| Metrica | Valor | Variacion |
|---|---|---|
| Open Interest | 104,63 B | -3,59% |
| Liquidation 24h | 1,90 B | +254,73% |
| AVG RSI | 31,22 (WEAK) | - |
| Altcoin Season Index | 58 (NEUTRAL) | - |
| Gold Futures | 3.523,39 USD | -2,81% |
| U.S. Dollar Index | 103,820 | -0,02% |
| Bitcoin Dominance | 58,67% | +0,12% |
| Bitcoin Exchange Balance | 2,60 M BTC | +8,88 K |
| Fear & Greed Index | 11 | Extreme Fear |

Derivados (panel de cabecera):

| Metrica | Valor | Variacion |
|---|---|---|
| Open Interest | 104,62 B | -3,60% |
| Futures Volume 24h | 308,78 B | +41,25% |
| 24h Liquidation | 1,90 B | +254,73% |
| Options Open Interest | 35,68 B | +697,06% |
| CME BTC Open Interest | 5,74 B | -7,32% |

Funding de cabecera: Binance BTC/USDT (USDⓈ-M) -0,0043%; Binance BTC/USD (Token-M) 0,0000%; Bybit BTC/USDT (Token-M) -0,0026%; OKX BTC/USDT (USDⓈ-M) -0,0034%.

Long/Short de cabecera: Binance BTC/USDT Top Trader Long/Short (Positions) 1,71 (-8,57%); Binance BTC/USDT Top Trader Long/Short (Accounts) 3,98 (+3,35%); OKX BTC Longs/Shorts (Accounts) 3,03 (-8,46%); Binance BTC/USDT Longs/Shorts (Accounts) 3,42 (+1,33%).

Top gainers (ventana 5m): 1 PIEVERSE 2,9706 USD +14,28%; 2 ZS 226,19 USD +13,79%; 3 CORE 0,010568 USD +10,72%; 4 CAD 0,769 USD +9,87%; 5 USUAL 0,011065 USD +9,27%.

Top OI change (%) (5m): 1 ESE 11,93 K +64,48%; 2 QQQX 1,12 M +59,68%; 3 GLXY 37,90 K +56,98%; 4 BOME 19,43 M +26,31%; 5 ELSA 12,28 M +16,58%.

RSI 4 h, top: 1 CAD 0,769 USD 95,61; 2 USDBRL 5,9975 84,71; 3 TZA 57,97 USD 84,22; 4 US10Y 100,54 81,49; 5 UVXY 29,5 USD 80,59.

Liquidaciones top (ventana 1h): 1 ETH 6,60 M USD; 2 ZEC 3,09 M; 3 BTC 2,96 M; 4 SOL 2,26 M; 5 SOXL 2,13 M.

Funding top: 1 牛逼/USDT 0,3819%; 2 H100/USDT 0,2573%; 3 FOLKS/USDT 0,1921%; 4 USDBRL/USDT 0,1857%; 5 FOLKS/USDT 0,1534%.

Top 20 por interes abierto:

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | 58814,4 | -4,45% | 0,0017% | 110,30B | +43,59% | 1,18T | 40,06B | +1,45% | -2,83% | 726,45M |
| 2 | ETH | 1617,73 | -7,12% | -0,0155% | 61,71B | +75,25% | 196,55B | 21,75B | +2,55% | -3,32% | 426,34M |
| 3 | SOL | 68,17 | -5,65% | -0,0096% | 7,56B | +53,57% | 40,14B | 3,93B | +2,23% | -2,73% | 43,35M |
| 4 | HYPE | 60,842 | -8,27% | 0,0044% | 2,86B | +47,64% | 15,30B | 2,59B | +0,75% | -6,84% | 19,57M |
| 5 | XAU | 3535,99 | -2,67% | 0,0048% | 10,14B | +76,02% | - | 1,85B | +0,13% | -3,15% | 56,86M |
| 6 | XRP | 0,9003 | -5,63% | -0,0002% | 3,14B | +31,55% | 56,88B | 1,77B | +2,32% | -4,81% | 19,00M |
| 7 | ZEC | 740,33 | -16,30% | 0,0053% | 6,29B | +35,03% | 12,48B | 1,56B | -0,59% | -12,50% | 38,95M |
| 8 | NVDA | 128,53 | -11,46% | 0,0128% | 5,07B | +36,49% | 3,03T | 1,26B | +4,50% | +0,26% | 29,21M |
| 9 | SOXL | 32,8 | -26,30% | 0,0320% | 19,40B | +43,08% | 7,03B | 900,54M | +10,12% | +2,25% | 37,84M |
| 10 | BNB | 538,06 | -6,76% | 0,0003% | 1,12B | +108,57% | 70,36B | 895,58M | +1,03% | -5,57% | 14,22M |
| 11 | SPCX | 128,68 | -6,30% | 0,0009% | 3,37B | +4,16% | 1,74T | 733,53M | -0,88% | -15,57% | 5,73M |
| 12 | DOGE | 0,05348 | -7,10% | -0,0025% | 1,33B | +73,54% | 8,32B | 719,76M | +1,87% | -6,78% | 11,40M |
| 13 | NEAR | 2,804 | -11,99% | 0,0043% | 1,10B | +15,65% | 3,65B | 663,46M | +1,56% | -9,64% | 9,06M |
| 14 | MU | 604,45 | -11,53% | 0,0117% | 3,67B | +42,26% | 672,64B | 635,46M | +8,88% | -2,15% | 13,49M |
| 15 | ANT | 88,19 | -6,76% | -0,0083% | 4,16B | -29,07% | 345,74B | 587,46M | +1,96% | +2,56% | 6,88M |
| 16 | XAUT | 3522,41 | -2,72% | 0,0053% | 434,75M | +67,00% | 2,63B | 584,83M | -0,26% | -5,40% | 4,04M |
| 17 | XAG | 41,24 | -4,34% | 0,0225% | 3,94B | +97,85% | - | 543,15M | -0,63% | -2,95% | 26,48M |
| 18 | CL | 83,81 | +0,67% | 0,0003% | 1,38B | +44,62% | - | 541,76M | +1,74% | +12,52% | 1,57M |
| 19 | SKHYNIX | 752,96 | -9,14% | -0,0448% | 2,82B | +5,60% | - | 482,19M | -6,03% | -7,11% | 6,92M |
| 20 | GOOGL | 269,22 | -1,60% | 0,0025% | 933,94M | +36,81% | 3,25T | 475,50M | +0,76% | -10,27% | 5,37M |

Flujos ETF spot de bitcoin (BTC netos por fondo y dia):

| Fecha | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-20 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-19 | -220,51 | -8,58K | -728,14 | -496,53 | 0 | 0 | 0 | 0 | 0 | +4,76 | 0 | +786,84 | -9,24K |
| 2026-11-18 | -312,69 | -2,29K | -1,07K | -297,28 | -563,76 | 0 | -27,73 | 0 | 0 | 0 | -161,74 | 0 | -4,72K |
| 2026-11-17 | -272,91 | -3,23K | 0 | -201,99 | 0 | 0 | 0 | -55,51 | 0 | 0 | +16,96 | +44,71 | -3,70K |
| 2026-11-16 | -529,78 | +1,17K | -173,02 | -65,84 | 0 | -99,53 | 0 | 0 | -58,18 | 0 | -101,06 | -22,97 | +120,96 |
| 2026-11-13 | 0 | -2,01K | -586,64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2,60K |
| 2026-11-12 | 0 | - | - | -250,07 | -356,85 | 0 | -82,45 | 0 | 0 | 0 | 0 | +44,61 | -644,76 |
| 2026-11-11 | -530,08 | -3,66K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +122,01 | -4,06K |
| 2026-11-10 | 0 | -1,04K | -488,54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +265,51 | -1,26K |
| 2026-11-09 | 0 | -2,85K | 0 | -132,31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +295,36 | -2,69K |
| 2026-11-06 / 2024-01-11 (agregado) | -454,57K | +811,85K | +185,60K | +34,44K | +40,79K | +5,10K | +13,30K | +9,60K | +5,57K | +2,16K | +36,13K | +10,96K | +700,92K |
| Total | -456,44K | +789,37K | +182,55K | +32,99K | +39,87K | +5,00K | +13,19K | +9,54K | +5,51K | +2,16K | +35,89K | +12,49K | +672,13K |

## A2 · Volumen

URL: https://www.coinglass.com/volume

Captura: 2026-11-20T21:36:55Z

| Metrica | Valor | 24h |
|---|---|---|
| Futures Volume | 308,75 B USD | +41,24% |
| Spot Volume | 28,45 B USD | +27,85% |
| BTC Futures Volume | 110,31 B USD (35,73% del total de futuros) | +43,60% |
| BTC Spot Volume | 10,55 B USD (37,07% del total spot) | +75,65% |

Ranking de volumen de futuros 24 h:

| # | Simbolo | Volumen | Cuota |
|---|---|---|---|
| 1 | BTC | 110,31B | 35,73% |
| 2 | ETH | 61,73B | 19,99% |
| 3 | SOXL | 19,40B | 6,28% |
| 4 | XAU | 10,13B | 3,28% |
| 5 | SOL | 7,56B | 2,45% |
| 6 | ZEC | 6,29B | 2,04% |
| 7 | NVDA | 5,07B | 1,64% |
| 8 | SOXS | 4,47B | 1,45% |
| 9 | ANT | 4,15B | 1,35% |
| 10 | XAG | 3,94B | 1,28% |

Crypto Volume Gainers (30d):

| # | Simbolo | Precio | 24h% | Vol 24h | Vol 24h% | Vol 30d% |
|---|---|---|---|---|---|---|
| 1 | HLT | 357,31 | -1,53% | 286,80K | +62,30% | +673795,39% |
| 2 | PREDICT | 1,0776 | -4,65% | 2,20M | -16,52% | +91075,02% |
| 3 | ABBV | 287,2 | +1,33% | 379,95K | -10,28% | +52966,76% |
| 4 | XLF | 54,814 | -1,77% | 4,90M | -0,86% | +16444,79% |
| 5 | AXIS | 0,08497 | -7,78% | 13,54M | +23,10% | +9985,94% |
| 6 | IDOL | 0,023519 | +10,10% | 34,44M | -0,39% | +3142,94% |
| 7 | ORDER | 0,02654 | -7,82% | 7,14M | +13,94% | +2694,73% |
| 8 | PG | 169,03 | +0,99% | 457,82K | -70,24% | +2641,36% |
| 9 | IRYS | 0,02085 | -6,29% | 365,14M | -33,25% | +2501,90% |
| 10 | PFE | 27,45 | -0,51% | 1,17M | -34,09% | +1687,66% |

Heatmap de volumen, variacion 1 h y volumen 1 h por activo (orden del panel): BTC +0,85% / 937,64M; ETH +1,80% / 1,11B; SOL +1,08% / 81,63M; HYPE +0,62% / 17,75M; XAU +0,67% / 67,89M; XRP +1,50% / 47,12M; ZEC -0,50% / 31,45M; NVDA +1,05% / 53,25M; SOXL +6,42% / 1,25B; BNB +1,00% / 11,17M; SPCX +0,11% / 3,71M; DOGE +1,35% / 18,02M; NEAR +1,19% / 13,05M; MU +1,96% / 71,87M; ANT +2,69% / 111,77M; XAUT +0,64% / 2,78M; XAG +0,63% / 24,80M; CL +0,00% / 0; SKHYNIX +1,38% / 38,89M; GOOGL +1,11% / 10,36M; SP500 +0,38% / 2,93M; SNDK +1,66%; SUI +1,31%; UNI +2,22%; XYZ100 +0,79%; LINK +1,75%; QQQ +0,76%; SILVER +0,73%; ASTER +0,60%; TRX +0,18%.

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC

Captura: 2026-11-20T21:37:11Z

| # | Exchange | OI (BTC) | OI (USD) | Cuota | 1h | 4h | 24h | OI/24h Vol |
|---|---|---|---|---|---|---|---|---|
| - | All | 680,62K BTC | 40,02B | 100% | +1,35% | -0,97% | -2,93% | 0,3627 |
| 1 | CME | 97,63K BTC | 5,75B | 14,35% | +1,08% | -0,58% | -7,21% | 1,0369 |
| 2 | Binance | 140,93K BTC | 8,28B | 20,69% | +1,29% | -1,18% | -5,36% | 0,2541 |
| 3 | OKX | 46,67K BTC | 2,74B | 6,85% | -0,43% | -3,08% | -3,10% | 0,1911 |
| 4 | Bybit | 82,49K BTC | 4,85B | 12,11% | +1,26% | -1,46% | -4,02% | 0,479 |
| 5 | KuCoin | 13,27K BTC | 779,86M | 1,94% | +10,90% | +8,44% | -1,20% | 0,7319 |
| 6 | Gate | 61,89K BTC | 3,64B | 9,09% | +1,38% | -1,58% | +1,44% | 0,4013 |
| 7 | Bitget | 22,50K BTC | 1,32B | 3,30% | +1,13% | -1,72% | -7,50% | 0,2815 |
| 8 | BingX | 11,34K BTC | 667,10M | 1,66% | +1,46% | +0,09% | +8,67% | 0,2428 |
| 9 | MEXC | 55,44K BTC | 3,26B | 8,13% | +0,01% | +2,57% | +15,53% | 0,685 |
| 10 | Bitunix | 8,89K BTC | 522,92M | 1,30% | +1,19% | -3,37% | -7,59% | 0,1147 |
| 11 | Hyperliquid | 38,86K BTC | 2,28B | 5,70% | +3,63% | -2,65% | -8,69% | 0,3508 |
| 12 | LBank | 2,45K BTC | 143,91M | 0,35% | +1,03% | -18,50% | -13,46% | 0,3384 |
| 13 | Hotcoin | 8,70K BTC | 511,41M | 1,27% | -3,99% | -10,73% | -6,70% | 0,1153 |
| 14 | Crypto.com | 11,34K BTC | 674,68M | 1,68% | +1,38% | +0,30% | -3,34% | 0,8212 |
| 15 | WhiteBIT | 20,16K BTC | 1,19B | 2,96% | +0,74% | -2,89% | -5,56% | 0,5044 |
| 16 | HTX | 10,80K BTC | 634,97M | 1,58% | +0,22% | -4,01% | -9,25% | 1,5969 |
| 17 | dYdX | 203,49 BTC | 11,95M | 0,02% | +2,27% | +4,00% | -1,84% | 1,8803 |
| 18 | Deribit | 25,66K BTC | 1,51B | 3,77% | +3,97% | +4,84% | +10,25% | 0,6248 |
| 19 | Bitfinex | 8,86K BTC | 523,16M | 1,30% | +0,99% | -0,39% | -4,11% | 2,383 |
| 20 | Kraken | 2,25K BTC | 132,14M | 0,33% | +4,63% | +2,78% | -8,07% | 0,1682 |
| 21 | Aster | 6,21K BTC | 365,14M | 0,91% | +1,75% | -1,75% | -4,69% | 0,3774 |
| 22 | Lighter | 4,08K BTC | 240,12M | 0,59% | +2,05% | +2,83% | -14,75% | 0,1587 |

Barra superior en el momento de esta pagina (21:37 UTC): volumen 24 h 308.787.342.144 USD (+41,26%); OI 104.566.652.715 USD (-3,65%); liquidacion 24 h 1.900.610.315 USD (+254,73%); long/short 48,09% / 51,91%.

Aritmetica: suma de OI por exchange 40,03 B contra 40,02 B declarado (0,03%, dentro de 0,5%). Suma de cuotas 99,88% (dentro de 1 punto). Maximo cambio de OI 24 h por venue: MEXC +15,53%, por debajo del umbral de +-30%.

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate

Captura: 2026-11-20T21:37:37Z

Matriz de funding por activo y exchange. Columnas en el orden del DOM: Binance, OKX, Bybit, KuCoin, MEXC, BingX, Gate, Bitunix, Bitget, WhiteBIT, LBank, tradeXYZ, y luego el bloque Token-M: Binance, OKX, Bybit, Hotcoin. El asterisco es el marcador propio de CoinGlass en la celda.

| Simbolo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance TM | OKX TM | Bybit TM | Hotcoin TM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (predicho) | -0,0042% | -0,0035% | -0,0026% | 0,0002% | -0,0043% | -0,0022% | -0,0049% | 0,0023% | -0,0028% | 0,0100% | -0,0042% | - | 0,0001% | 0,0100% | 0,0080% | 0,0059% |
| ETH | -0,0195% | -0,0217% | -0,0152% | -0,0180% | -0,0196% | -0,0105% | -0,0194% | 0,0194% | -0,0134% | 0,0009% | -0,0195% | - | -0,0149% | -0,0133% | -0,0137% | 0,0036% |
| SOL | -0,0200% | -0,0138% | -0,0118% | -0,0139% | -0,0200% | 0,0100% | -0,0155% | 0,0203% | 0,0100% | -0,0015% | -0,0200% | - | 0,0003% | 0,0026% | 0,0100% | -0,0069% |
| HYPE | -0,0036%* | 0,0023% | 0,0100% | 0,0045%* | -0,0039%* | 0,0050%* | -0,0071%* | -0,0017% | 0,0033%* | 0,0050%* | -0,0036%* | - | - | 0,0100% | 0,0050%* | - |
| XAU | 0,0063%* | 0,0000% | 0,0000% | - | 0,0014%* | - | 0,0113%* | 0,0063% | 0,0193%* | - | - | - | - | - | - | - |
| XRP | -0,0033% | 0,0001% | -0,0007% | -0,0043% | -0,0033% | 0,0001% | -0,0002% | 0,0080% | -0,0011% | 0,0092% | -0,0033% | - | 0,0030% | 0,0055% | 0,0099% | 0,0039% |
| ZEC | 0,0044% | 0,0042% | 0,0100% | -0,0008% | 0,0041% | 0,0100% | 0,0026% | 0,0029% | -0,0016% | 0,0100% | 0,0044% | - | - | - | - | - |
| NVDA | 0,0203% | 0,0104% | 0,0267% | 0,0145% | - | - | 0,0138% | 0,0055% | 0,0350% | - | 0,0203% | 0,0062%* | - | - | - | - |
| SOXL | 0,0552% | 0,0576% | 0,0344% | 0,0509% | 0,0550% | - | 0,0000% | 0,0478% | 0,0609% | - | 0,0552% | 0,0089%* | - | - | - | - |
| BNB | 0,0000% | -0,0016% | 0,0038% | -0,0064% | 0,0000% | 0,0040% | -0,0010% | 0,0006% | 0,0006% | 0,0100% | 0,0000% | - | 0,0000% | - | - | - |
| SPCX | 0,0000% | 0,0000% | 0,0000% | 0,0135% | 0,0000% | - | 0,0000% | -0,0010% | 0,0000% | - | - | 0,0012%* | - | - | - | - |
| DOGE | -0,0044% | -0,0060% | -0,0059% | -0,0118% | -0,0045% | -0,0039% | 0,0019% | 0,0060% | -0,0073% | -0,0077% | -0,0044% | - | -0,0034% | -0,0024% | 0,0100% | 0,0072% |
| NEAR | 0,0054% | 0,0052% | 0,0100% | -0,0022% | 0,0052% | 0,0100% | 0,0027% | 0,0041% | -0,0008% | 0,0100% | - | - | 0,0100% | - | 0,0100% | - |
| MU | 0,0158% | 0,0118% | 0,0094% | 0,0313% | 0,0157% | - | 0,0000% | 0,0146% | 0,0312% | - | - | 0,0030%* | - | - | - | - |
| ANT | -0,0096% | - | -0,0180% | 0,0000% | - | - | 0,0000% | - | 0,0000% | - | - | -0,0082%* | - | - | - | - |
| XAUT | 0,0050%* | - | 0,0050%* | 0,0050%* | 0,0099%* | - | 0,0000% | 0,0050% | 0,0010%* | 0,0050%* | - | - | - | - | - | - |
| XAG | 0,0288%* | 0,0324% | 0,0284%* | 0,0189%* | - | - | 0,0046%* | 0,0301% | 0,0361%* | - | - | - | - | - | - | - |
| CL | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0117% | - | 0,0000% | 0,0000% | 0,0021%* | - | - | 0,0006%* | - | - | - | - |
| SKHYNIX | -0,0275%* | -0,2309% | -0,0976% | -0,0313%* | -0,0296%* | - | 0,0000% | -0,0241% | -0,0128%* | - | -0,0275%* | - | - | - | - | - |
| GOOGL | 0,0047% | 0,0000% | 0,0000% | 0,0244% | 0,0045% | - | 0,0000% | 0,0026% | 0,0120% | - | 0,0047% | 0,0010%* | - | - | - | - |

Para BTC, la celda de Gate trae dos valores (-0,0049% / -0,0049%): el DOM muestra el actual y el predicho en la misma celda.

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio

Captura: 2026-11-20T21:37:54Z

Taker Buy/Sell Volume, ventana 4 h: long 46,84% (10,71 B USD), short 53,16% (12,16 B USD).

Encuesta de sentimiento BTC del sitio: Very Bullish 34%, Bullish 21%, Neutral 20%, Bearish 12%, Very Bearish 13%.

Binance BTC Long/Short:

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 3,42 | Extremely Bullish |
| Whale Account | 3,98 | Extremely Bullish |
| Whale Position | 1,71 | Bullish |
| Smart Money Sentiment | - | Extremely Bearish |

OKX BTC Long/Short:

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 3,03 | Extremely Bullish |
| Whale Account | 0,82 | Bearish |
| Whale Position | 11,14 | Extremely Bullish |
| Smart Money Sentiment | - | Extremely Bullish |

Bybit BTC Long/Short:

| Tipo | Long/Short | Sentimiento |
|---|---|---|
| Retail | 2,87 | Extremely Bullish |
| Whale Account | 2,86 | Extremely Bullish |
| Whale Position | 0,97 | Neutral |
| Smart Money Sentiment | - | Extremely Bearish |

Tabla de ranking por activo (Long/Short 5m, whale bias y retail por exchange): PARCIAL. La cabecera declara las columnas Ranking, Assets, Price, Price (24h%), Long/Short (5m), Binance Whale bias, Binance Retail, OKX Whale bias, OKX Retail, Bybit Whale bias, pero el cuerpo vino sin filas tras dos lecturas. No se transcribe ningun valor.

Barra superior en el momento de esta pagina (21:37 UTC): volumen 24 h 308.757.380.300 USD (+41,24%); OI 104.630.580.438 USD (-3,59%); liquidacion 24 h 1.900.348.775 USD (+253,68%); long/short 48,06% / 51,94%.

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex

Captura: 2026-11-20T21:38:31Z

Distribucion historica de regimenes (serie completa):

| Regimen | Dias | Cuota |
|---|---|---|
| Extreme Fear | 420 | 13,16% |
| Fear | 1012 | 31,70% |
| Neutral | 821 | 25,72% |
| Greed | 790 | 24,75% |
| Extreme Greed | 149 | 4,67% |

Valor actual del indice: 11, Extreme Fear. No esta en el DOM de esta pagina; tomado de la barra de A1 (21:36 UTC), conforme al metodo.

Composicion declarada del indice: volatilidad 25%, momentum y volumen 25%, redes sociales 15%, encuestas 15% (actualmente pausadas), dominancia 10%, tendencias de busqueda 10%. Actualizacion diaria, solo bitcoin.

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index

Captura: 2026-11-20T21:38:52Z

| Metrica | Valor | Secundario |
|---|---|---|
| Current Premium | -0,20% | -0,02% |
| 30D Average | -0,14% | -0,08% |
| 1-Year Average | -0,06% | -0,07% |
| 1-Year Percentile | 12,05% | - |
| Z-Score (1Y) | -1,25 | Relatively Low |
| Negative Streak | 58 dias | desde 2026-09-22 |

Distribucion historica del premium: Negative 36,20% (362 dias); Near-Zero 44,70% (447 dias); Positive 19,10% (191 dias).

Extremos historicos del premium:

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0,27% | 77.782,75 | - |
| 2024-03-10 | +0,24% | 68.480,01 | +4,58% |
| 2025-01-01 | -0,24% | 93.347,60 | +12,20% |
| 2026-10-31 | -0,24% | 77.180,42 | - |
| 2024-03-09 | +0,24% | 68.289,16 | +1,55% |
| 2026-02-05 | -0,23% | 72.998,00 | -6,70% |
| 2025-01-02 | -0,22% | 94.383,59 | +8,51% |
| 2026-11-01 | -0,20% | 77.423,98 | - |
| 2024-10-26 | -0,20% | 66.564,51 | +47,30% |
| 2026-02-06 | -0,19% | 62.788,28 | +7,12% |
| 2026-06-04 | -0,19% | 64.018,86 | -2,34% |
| 2024-06-29 | -0,19% | 60.312,36 | +13,15% |
| 2024-12-30 | -0,19% | 93.563,35 | +8,26% |
| 2024-12-31 | -0,18% | 92.620,70 | +12,02% |
| 2026-11-03 | -0,18% | 76.674,12 | - |
| 2024-12-29 | -0,18% | 95.125,59 | +7,29% |
| 2025-10-11 | +0,18% | 112.976,01 | -7,34% |
| 2026-05-28 | -0,18% | 74.316,71 | -19,26% |
| 2026-01-31 | -0,18% | 84.110,99 | -21,80% |
| 2026-10-27 | -0,18% | 80.008,79 | - |
