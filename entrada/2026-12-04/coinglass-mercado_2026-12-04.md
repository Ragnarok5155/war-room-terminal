---
schema: 3
doc: "mercado"
fecha: "2026-12-04"
captura_utc_inicio: "2026-12-04T22:01:59Z"
captura_utc_fin: "2026-12-04T22:24:03Z"
btc_precio: 48013.5
viewport: "1600x1200"
btc_24h_pct: -10.86
btc_funding_pct: 0.0096
btc_dominance_pct: 55.14
fear_greed: 7
avg_rsi: 37.32
altcoin_season_index: 70
vol_futuros_24h: 337260000000
vol_spot_24h: 36510000000
vol_btc_futuros_24h: 149110000000
vol_btc_spot_24h: 17430000000
oi_total: 99294970845
oi_total_24h_pct: -5.92
oi_btc_total: 39140000000
oi_btc_24h_pct: -6.43
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: null
options_oi_24h_pct: null
long_short_global: "48.79/51.21"
coinbase_premium_pct: -0.25
coinbase_premium_30d_pct: -0.13
coinbase_premium_zscore: -1.03
coinbase_premium_percentil_1y: 17.81
coinbase_racha_negativa_dias: 72
etf_ultimo_dia: "2026-12-03"
etf_flujo_ultimo_dia_btc: -12150
etf_fondo_mayor_salida: "IBIT"
etf_fondo_mayor_salida_btc: -7140
etf_dias_negativos_ultimos_10: 8
etf_fila_hoy_publicada: false
anomalias:
  - "A1: la fila ETF del 2026-12-04 tiene todos los fondos sin publicar; el total 0 no se interpreta como flujo cero."
  - "A1: la fila ETF 2026-11-19 muestra una segunda fecha 2024-01-11 en la primera celda y totales históricos desproporcionados; se cuenta como positiva según su total visible, con reserva por el defecto de celda."
  - "A1/A2/A3: las lecturas se tomaron en horas distintas; las cabeceras de volumen 335.82B vs 337.26B y OI global 99.29B vs 99.24B difieren menos de 5%."
  - "A3: variación de OI BTC en monedas +4.79% frente a −6.43% en USD de A1: denominadores distintos; no se equiparan."
  - "A3: no se verificó suma de cuotas por venue porque la transcripción de la tabla fue parcial."
  - "A4/A5: primeras cargas mostraron esqueletos; se registraron los paneles recargados a 22:08 UTC."
  - "A6: el valor actual 7 fue corroborado en la portada a 22:24 UTC; la distribución histórica se releyó a 22:23 UTC."
  - "Options OI no apareció en la lectura del DOM de A1."
# Schema 2 → 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Mercado · 2026-12-04

Hora local de inicio: 19:01 UTC-3. Ventana: 22:01:59–22:08:38 UTC. Método: texto y tablas visibles del DOM a 1600×1200. Anomalías: ver frontmatter.

## Para el War Room

BTC: $48,013.5 y −10.86% en 24 h en A1. El último flujo ETF publicado es el 3 de diciembre: −12.15K BTC; ocho de las diez filas recientes publicadas son negativas. IBIT registra −7.14K BTC.
Coinbase Premium −0.25%, percentil anual 17.81%, con 72 días negativos. Dominancia BTC 55.14%; Altcoin Season Index 70; Fear & Greed 7 (miedo extremo), régimen con 434 días y 13.54% de la muestra histórica del sitio.
En la tabla de OI de A1, NVDA −14.82%, SOXL −10.30%, MU −5.11% y SNDK −8.53% en 24 h. Son instrumentos que CoinGlass presenta junto a cripto; no se equiparan a la cotización bursátil primaria.

## Síntesis de mercado

La caída de BTC, el miedo extremo y las salidas del ETF coinciden. La prima Coinbase negativa aporta otra medida de debilidad de demanda estadounidense. La señal de flujo ETF es del último día **publicado**; la fila de hoy sigue pendiente. Los ratios de derivados se archivan para contexto, sin inferir entradas ni salidas.

## A1 · Panorama global

https://www.coinglass.com/ · 22:01:59 UTC. Barra: volumen 24 h $335,818,023,775 (−22.85%); OI $99,294,970,845 (−5.92%); liquidaciones $1,257,625,236 (−55.46%); long/short 48.79%/51.21%. Índices: AVG RSI 37.32, Altcoin Season Index 70, dominancia BTC 55.14%, Fear & Greed 7.

| Activo | Precio | 24 h | Funding | Volumen 24 h | OI | OI 24 h | Liquidaciones 24 h |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | $48,013.5 | −10.86% | 0.0096% | $148.21B | $39.13B | −6.43% | $755.06M |
| ETH | $1,498.74 | −8.64% | 0.0073% | $52.91B | $19.38B | −4.82% | $160.47M |
| NVDA | $137.33 | −8.91% | 0.0024% | $4.13B | $972.79M | −14.82% | $9.42M |
| SOXL | $38.03 | −20.29% | 0.0039% | $15.56B | $876.14M | −10.30% | $18.02M |
| MU | $728.07 | −5.14% | 0.0057% | $2.01B | $543.38M | −5.11% | $2.04M |
| SNDK | $102.08 | −3.08% | 0.0005% | $5.77B | $449.67M | −8.53% | $11.41M |

ETF spot BTC: columnas GBTC, IBIT, FBTC, ARKB, BITB, BTCO, HODL, BRRR, EZBC, BTCW, BTC, MSBT y total. Importes en BTC; K indica miles, conservado tal como lo muestra la tabla.

| Fecha UTC | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026-12-04 | - | - | - | - | - | - | - | - | - | - | - | - | 0 (sin publicar) |
| 2026-12-03 | -1.01K | -7.14K | -3.46K | -81.49 | -302.21 | 0 | 0 | 0 | -50.93 | 0 | -188.45 | +76.40 | -12.15K |
| 2026-12-02 | 0 | +3.71K | -283.23 | 0 | -108.94 | 0 | 0 | 0 | 0 | 0 | -132.40 | 0 | +3.19K |
| 2026-12-01 | +703.18 | -6.69K | +352.43 | 0 | -302.08 | 0 | 0 | 0 | 0 | 0 | +568.92 | +87.27 | -5.28K |
| 2026-11-30 | 0 | -6.84K | 0 | -225.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.06K |
| 2026-11-27 | -379.89 | -5.40K | -343.55 | -94.15 | -203.16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.43K |
| 2026-11-25 | -232.44 | -5.51K | -108.69 | -249.16 | -304.34 | 0 | -162.20 | 0 | 0 | 0 | -1.00K | 0 | -7.58K |
| 2026-11-24 | 0 | -2.86K | -718.48 | -258.00 | -168.19 | 0 | 0 | 0 | +112.67 | 0 | +65.32 | +50.62 | -3.78K |
| 2026-11-23 | 0 | -8.32K | +217.19 | 0 | -205.76 | 0 | 0 | 0 | 0 | 0 | -997.76 | 0 | -9.30K |
| 2026-11-20 | -529.38 | -8.79K | -1.17K | 0 | -112.98 | 0 | 0 | 0 | -27.44 | 0 | -208.20 | +37.12 | -10.80K |
| 2026-11-19 (celda también indica 2024-01-11) | -456.44K | +786.61K | +182.11K | +32.99K | +39.87K | +5.00K | +13.19K | +9.54K | +5.51K | +2.16K | +35.89K | +12.49K | +668.94K |

## A2 · Volumen

https://www.coinglass.com/volume · 22:08:24 UTC. Futuros 24 h $337.26B (−22.50%); spot $36.51B (−44.47%); BTC futuros $149.11B (−28.20%, 44.21% del total); BTC spot $17.43B (−25.97%, 47.74% del spot). Ranking futuros: BTC 149.11B, ETH 53.24B, SOXL 15.57B, ZEC 12.22B, SOL 9.58B, XAU 6.85B, SNDK 5.76B, SKHYNIX 4.71B, XRP 4.33B, NVDA 4.15B.

## A3 · Open Interest BTC

https://www.coinglass.com/open-interest/BTC · 22:02:25 UTC. Total 815.38K BTC / $39.14B; cuota 100.00%; cambio en monedas 24 h +4.79%. Binance 173.74K BTC ($8.34B, 21.29%, +2.93%); MEXC 98.97K ($4.75B, 12.13%, −1.49%); CME institucional 94.83K ($4.55B, 11.62%, +9.69%). La tabla contiene más venues; las filas restantes no se transcribieron al archivo.

## A4 · Funding Rate

https://www.coinglass.com/FundingRate · 22:08:31 UTC. Funding ponderado por OI: BTC 0.0098%, ETH 0.0077%; ponderado por volumen: BTC 0.0098%, ETH 0.0071%. Matriz por activo y exchange: lectura parcial; no se infieren valores faltantes.

## A5 · Long/Short Ratio

https://www.coinglass.com/LongShortRatio · 22:08:38 UTC. Taker 4 h: long 48.64% ($16.15B), short 51.36% ($17.05B). Binance BTC: Retail 4.31, Whale Account 5.26, Whale Position 2.15. Las etiquetas Smart Money Sentiment, Whale bias y Extremely Bullish/Bearish son etiquetas del sitio, contradictorias entre paneles: no citables como dirección. Ranking por activo: lectura parcial.

## A6 · Fear & Greed

https://www.coinglass.com/pro/i/FearGreedIndex · releído 22:23:40 UTC. Distribución histórica, pestaña All: Extreme Fear 434 días (13.54%), Fear 1,012 (31.57%), Neutral 821 (25.61%), Greed 790 (24.64%), Extreme Greed 149 (4.65%). El valor actual **7, Extreme Fear** se verificó en la portada https://www.coinglass.com/ a las 22:24:03 UTC; el panel histórico A6 no muestra el valor actual en el DOM. El régimen es una categoría del índice, no una probabilidad de reversión.

## A7 · Coinbase Premium

https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index · 22:03:02 UTC. Prima actual −0.25%; media 30D −0.13%; media anual −0.07%; percentil 1Y 17.81%; z-score −1.03; racha negativa 72 días desde 2026-09-22. Distribución histórica: negativa 37.60% (376 días), casi cero 44.50% (445), positiva 17.90% (179). Extremos visibles: 2026-10-30 −0.27%; 2024-03-10 +0.24%; 2025-01-01 −0.24%.
