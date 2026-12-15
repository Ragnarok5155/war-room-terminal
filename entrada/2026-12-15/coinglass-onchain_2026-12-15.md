---
schema: 3
doc: onchain
fecha: 2026-12-15
captura_utc_inicio: 2026-12-15T21:43
captura_utc_fin: 2026-12-15T21:46
btc_precio: 45342.6
viewport: 1600x1200
oc_fecha_dato: 2026-12-14
oc_active_addresses: 689331
oc_active_addresses_1d_pct: 21.06
oc_new_addresses: 300002
oc_new_addresses_1d_pct: 16.01
oc_addresses_in_profit_pct: 53.73
oc_addresses_in_profit_percentil_4y: 1
oc_accumulation_balance: 2085411.4108
oc_whales: 1397
oc_exchange_deposit_addresses: 56839
oc_exchange_withdrawal_addresses: 49417
oc_supply_1y_plus: 64.01
oc_highly_liquid_supply: 4310351.8846
oc_highly_liquid_percentil_4y: 99
oc_addresses_in_loss: 26460530
oc_addresses_in_loss_1d_pct: 3.85
oc_addresses_in_loss_percentil_4y: 100
anomalias: []
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);
# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las
# vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están
# en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · On-chain · 2026-12-15

- **Hora local de captura:** 18:43 – 18:46 (UTC-3)
- **Ventana UTC:** 2026-12-15T21:43 / 2026-12-15T21:46
- **Fecha del dato on-chain:** 2026-12-14 (un día de atraso respecto de la captura; latencia estructural, no error)
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200.
- **Anomalías:** ninguna. Las 10 URLs respondieron con panel completo.

## Síntesis on-chain

- **Addresses in Loss en 26,46M, percentil 4Y 100% y percentil de toda la historia 100%, +37,51% en 30 días.** Es el máximo histórico efectivo del indicador (el ATH de 27,45M es del 2026-12-05, a −3,62%). Nunca hubo tantas direcciones bajo el agua como en estas dos semanas.
- El espejo de eso: **Percent of Addresses in Profit en 53,73%, percentil 4Y 1%**, −19,05% en 30 días. Prácticamente ninguno de los últimos cuatro años tuvo una cohorte tan grande en pérdida. El rango 1Y va de 52,05% a 86,3%: estamos a dos puntos del piso del año.
- **Pero el dinero largo no se está moviendo.** Accumulation Address Balance en 2,085M BTC, +5,54% en 30 días y a solo 0,22% del máximo del año. Number of Whales (≥1k BTC) en 1.397, +1,90% en 30 días y a 0,14% del techo del rango 1Y. Mientras la masa de direcciones entra en pérdida, las entidades grandes siguen sumando.
- **Supply Last Active 1y+ en 64,01%, bajando −2,65% en 7 días** y −1,17% en 30: algo de moneda vieja sí se está moviendo. Es el dato que más tensiona la lectura anterior.
- **Highly Liquid Supply en 4,31M BTC, percentil 4Y 99% y all-history 99%**, a −2,31% de su ATH de 2022. Hay una cantidad casi récord de oferta en manos que la mueven rápido: combustible para volatilidad en cualquier dirección.
- Actividad de red repuntando desde base baja: Active Addresses 689,33K (+21,06% en 1D) y New Addresses 300K (+16,01% en 1D), pero ambos con percentil 4Y bajo (32% y 34%) y en caída semanal (−6,63% y −0,95%). El salto de un día no cambia la tendencia.
- **Flujo a exchanges: depósitos 56,84K (+37,08% en 1D) contra retiros 49,42K (+8,31%).** Más direcciones depositando que retirando, y creciendo más rápido. Pero el percentil cuenta otra historia: depósitos en percentil 4Y **6%** (histórico muy bajo) contra retiros en percentil 4Y **74%**. En términos de los últimos cuatro años, hay poca presión de depósito y bastante retiro.

## Tabla maestra

| Métrica | Último | Fecha | 1D | 7D | 30D | Percentil 4Y | ATH | Dist. ATH | Rango 1Y |
|---|---|---|---|---|---|---|---|---|---|
| Active Addresses | 689.33K | 2026-12-14 | +21.06% | -6.63% | +6.45% | 32% | 1.36M (2021-04-15) | -49.42% | 494.66K – 978.99K |
| New Addresses | 300K | 2026-12-14 | +16.01% | -0.95% | +3.97% | 34% | 800.18K (2017-12-14) | -62.51% | 227.53K – 522.29K |
| Addresses in Profit (%) | 53.73% | 2026-12-14 | -3.16% | -2.68% | -19.05% | 1% | 99.99% (2017-09-01) | -46.26% | 52.05% – 86.3% |
| Accumulation Balance | 2.09M BTC | 2026-12-14 | -0.22% | +0.84% | +5.54% | 36% | 3M (2015-08-19) | -30.54% | 1.87M – 2.09M |
| Number of Whales (≥1k BTC) | 1.397K | 2026-12-14 | +0.43% | +2.27% | +1.90% | 47% | 1.902K (2016-06-29) | -26.55% | 1.334K – 1.399K |
| Exchange Depositing Addresses | 56.84K | 2026-12-14 | +37.08% | -2.96% | -5.62% | 6% | 290.67K (2018-01-04) | -80.45% | 41.46K – 134.99K |
| Exchange Withdrawing Addresses | 49.42K | 2026-12-14 | +8.31% | -13.76% | -14.69% | 74% | 105.37K (2023-06-06) | -53.10% | 29.4K – 83.89K |
| Supply Last Active 1y+ | 64.01% | 2026-12-14 | -0.15% | -2.65% | -1.17% | 49% | 70.54% (2023-11-29) | -9.25% | 58.59% – 68.51% |
| Highly Liquid Supply | 4.31M BTC | 2026-12-14 | -0.21% | -1.15% | +1.38% | 99% | 4.41M (2022-06-14) | -2.31% | 3.97M – 4.37M |
| Addresses in Loss | 26.46M | 2026-12-14 | +3.85% | +3.25% | +37.51% | 100% | 27.45M (2026-12-05) | -3.62% | 7.58M – 27.45M |

## D1 · Active Addresses

`https://www.coinglass.com/pro/onchain/bitcoin-daily-active-addresses` · captura 2026-12-15T21:43Z

- **Latest:** 689,33K — 2026-12-14 · 689.331
- **1D change:** +21,06% (prev. 569,39K)
- **7D change:** −6,63% (prev. 738,24K)
- **30D change:** +6,45% (prev. 647,59K)
- **Percentil 4Y:** 32% · **All history:** 60%
- **All-time high:** 1,36M — 2021-04-15 · −49,42%
- **Rango 1Y:** 494,66K – 978,99K
- Serie desde 2009-01-03

## D2 · New Addresses

`https://www.coinglass.com/pro/onchain/bitcoin-daily-new-addresses` · captura 2026-12-15T21:43Z

- **Latest:** 300K — 2026-12-14 · 300.002
- **1D change:** +16,01% (prev. 258,6K)
- **7D change:** −0,95% (prev. 302,88K)
- **30D change:** +3,97% (prev. 288,55K)
- **Percentil 4Y:** 34% · **All history:** 55%
- **All-time high:** 800,18K — 2017-12-14 · −62,51%
- **Rango 1Y:** 227,53K – 522,29K

## D3 · Addresses in Profit (%)

`https://www.coinglass.com/pro/onchain/bitcoin-addresses-in-profit-percentage` · captura 2026-12-15T21:44Z

- **Latest:** 53,73% — 2026-12-14 · 0,5373
- **1D change:** −3,16% (prev. 55,49%)
- **7D change:** −2,68% (prev. 55,21%)
- **30D change:** −19,05% (prev. 66,38%)
- **Percentil 4Y:** **1%** · **All history:** 22%
- **All-time high:** 99,99% — 2017-09-01 · −46,26%
- **Rango 1Y:** 52,05% – 86,3%

## D4 · Accumulation Balance

`https://www.coinglass.com/pro/onchain/bitcoin-accumulation-address-holdings` · captura 2026-12-15T21:44Z

- **Latest:** 2,09M BTC — 2026-12-14 · 2.085.411,4108 BTC
- **1D change:** −0,22% (prev. 2,09M)
- **7D change:** +0,84% (prev. 2,07M)
- **30D change:** +5,54% (prev. 1,98M)
- **Percentil 4Y:** 36% · **All history:** 30%
- **All-time high:** 3M — 2015-08-19 · −30,54%
- **Rango 1Y:** 1,87M – 2,09M

## D5 · Number of Whales (≥1k BTC)

`https://www.coinglass.com/pro/onchain/bitcoin-whale-entity-count` · captura 2026-12-15T21:44Z

- **Latest:** 1,397K — 2026-12-14 · 1.397
- **1D change:** +0,43% (prev. 1,391K)
- **7D change:** +2,27% (prev. 1,366K)
- **30D change:** +1,90% (prev. 1,371K)
- **Percentil 4Y:** 47% · **All history:** 32%
- **All-time high:** 1,902K — 2016-06-29 · −26,55%
- **Rango 1Y:** 1,334K – 1,399K

## D6 · Exchange Depositing Addresses

`https://www.coinglass.com/pro/onchain/bitcoin-exchange-deposit-addresses` · captura 2026-12-15T21:45Z

- **Latest:** 56,84K — 2026-12-14 · 56.839
- **1D change:** +37,08% (prev. 41,46K)
- **7D change:** −2,96% (prev. 58,57K)
- **30D change:** −5,62% (prev. 60,22K)
- **Percentil 4Y:** **6%** · **All history:** 54%
- **All-time high:** 290,67K — 2018-01-04 · −80,45%
- **Rango 1Y:** 41,46K – 134,99K

## D7 · Exchange Withdrawing Addresses

`https://www.coinglass.com/pro/onchain/bitcoin-exchange-withdrawal-addresses` · captura 2026-12-15T21:45Z

- **Latest:** 49,42K — 2026-12-14 · 49.417
- **1D change:** +8,31% (prev. 45,63K)
- **7D change:** −13,76% (prev. 57,3K)
- **30D change:** −14,69% (prev. 57,92K)
- **Percentil 4Y:** 74% · **All history:** 88%
- **All-time high:** 105,37K — 2023-06-06 · −53,10%
- **Rango 1Y:** 29,4K – 83,89K

## D8 · Supply Last Active 1+ Years Ago

`https://www.coinglass.com/pro/onchain/bitcoin-coins-unmoved-1-year-plus` · captura 2026-12-15T21:45Z

- **Latest:** 64,01% — 2026-12-14 · 0,6401
- **1D change:** −0,15% (prev. 64,11%)
- **7D change:** −2,65% (prev. 65,75%)
- **30D change:** −1,17% (prev. 64,77%)
- **Percentil 4Y:** 49% · **All history:** 85%
- **All-time high:** 70,54% — 2023-11-29 · −9,25%
- **Rango 1Y:** 58,59% – 68,51%

## D9 · Highly Liquid Supply

`https://www.coinglass.com/pro/onchain/bitcoin-highly-liquid-entity-supply` · captura 2026-12-15T21:45Z

- **Latest:** 4,31M BTC — 2026-12-14 · 4.310.351,8846 BTC
- **1D change:** −0,21% (prev. 4,32M)
- **7D change:** −1,15% (prev. 4,36M)
- **30D change:** +1,38% (prev. 4,25M)
- **Percentil 4Y:** **99%** · **All history:** 99%
- **All-time high:** 4,41M — 2022-06-14 · −2,31%
- **Rango 1Y:** 3,97M – 4,37M

## D10 · Addresses in Loss

`https://www.coinglass.com/pro/onchain/bitcoin-unrealized-loss-address-count` · captura 2026-12-15T21:46Z

- **Latest:** 26,46M — 2026-12-14 · 26.460.530
- **1D change:** +3,85% (prev. 25,48M)
- **7D change:** +3,25% (prev. 25,63M)
- **30D change:** +37,51% (prev. 19,24M)
- **Percentil 4Y:** **100%** · **All history:** 100%
- **All-time high:** 27,45M — 2026-12-05 · −3,62%
- **Rango 1Y:** 7,58M – 27,45M

(D10 reemplaza al MVRV Z-Score, no extraíble: `/pro/i/bitcoin-mvrv-zscore` sirve solo canvas y `/pro/onchain/bitcoin-mvrv-z-score` da 404.)
