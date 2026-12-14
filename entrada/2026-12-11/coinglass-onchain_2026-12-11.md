---
schema: 3
doc: onchain
fecha: 2026-12-11
captura_utc_inicio: 2026-12-11T21:46:22Z
captura_utc_fin: 2026-12-11T21:48:58Z
btc_precio: 46672.6
viewport: 1600x1200
oc_fecha_dato: 2026-12-10
oc_active_addresses: 655140
oc_active_addresses_1d_pct: 0.34
oc_new_addresses: 305148
oc_new_addresses_1d_pct: 0.80
oc_addresses_in_profit_pct: 54.61
oc_addresses_in_profit_percentil_4y: 2
oc_accumulation_balance: 2084666.5052
oc_whales: 1385
oc_exchange_deposit_addresses: 57313
oc_exchange_withdrawal_addresses: 50658
oc_supply_1y_plus: 64.86
oc_highly_liquid_supply: 4297691.2459
oc_highly_liquid_percentil_4y: 100
oc_addresses_in_loss: 25986306
oc_addresses_in_loss_1d_pct: 6.15
oc_addresses_in_loss_percentil_4y: 100
anomalias: []
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — On-chain (Bloque D)

**Fecha:** 2026-12-11 · **Hora local de inicio:** 18:46 (UTC-3) · **Ventana UTC:** 21:46:22 – 21:48:58
**Método:** extracción por JavaScript sobre el DOM, viewport 1600x1200. Las 10 métricas comparten el mismo panel.
**Fecha del dato on-chain: 2026-12-10** en las 10 métricas — un día de atraso respecto de la captura, latencia estructural normal, no un error.
**Anomalías:** ninguna. Las 10 URLs respondieron con panel completo.

## Síntesis on-chain

- **El mercado está masivamente bajo el agua.** Addresses in Loss en **25,99M, percentil 100 de 4 años y 100 de toda la historia**, +6,15% en un día y **+80,54% en 30 días**. Su ATH es del 2026-12-05, hace seis días: estamos en la zona de máxima tenencia en pérdida de la historia de Bitcoin.
- El espejo: **Addresses in Profit en 54,61%, percentil 2 de 4 años y 23 de toda la historia**, −27,03% en 30 días. Casi la mitad de las direcciones están en pérdida; a 30 días atrás eran una cuarta parte (74,83%).
- **Los acumuladores siguen comprando la caída:** Accumulation Address Balance en **2,085M BTC, +0,17% en 1 día, +2,83% en 7 días y +5,59% en 30 días**, en el techo de su rango de 1 año (1,87M–2,08M). No hay distribución desde direcciones de acumulación.
- **Las ballenas no se van:** 1.385 entidades con ≥1.000 BTC, −0,14% en el día pero **+1,09% en 7 días**, en la mitad de su rango anual.
- **Actividad de red en retroceso:** Active Addresses 655K (percentil 23 de 4 años, −23,27% en 7 días) y New Addresses 305K (−17,06% en 7 días). La caída semanal de ambos es fuerte, pero el día cerró en alza (+0,34% y +0,80%): hay señales de estabilización, no de capitulación en curso.
- **El flujo hacia los exchanges se enfría:** direcciones depositando 57,3K (**−33,09% en 7 días, percentil 7 de 4 años**) y retirando 50,7K (−33,40% en 7 días, pero **percentil 77 de 4 años**). Menos presión de venta entrante, y el retiro sigue relativamente alto en términos históricos.
- **Riesgo estructural:** Highly Liquid Supply en **4,30M BTC, percentil 100 de 4 años y 99 de toda la historia**, a solo −2,60% de su ATH de 2022. Hay más oferta disponible para vender rápido que casi nunca. Al mismo tiempo Supply Last Active 1y+ cayó a 64,86% (−4,58% en 7 días): monedas viejas se están moviendo.

## Tabla maestra

| Métrica | Último | Fecha | 1D | 7D | 30D | Percentil 4Y | ATH | Dist. ATH | Rango 1Y |
|---|---|---|---|---|---|---|---|---|---|
| D1 Active Addresses | 655.14K | 2026-12-10 | +0.34% | -23.27% | -8.47% | 23% (hist. 56%) | 1.36M (2021-04-15) | -51.93% | 494.66K – 978.99K |
| D2 New Addresses | 305.15K | 2026-12-10 | +0.80% | -17.06% | +2.55% | 38% (hist. 57%) | 800.18K (2017-12-14) | -61.87% | 227.53K – 522.29K |
| D3 Addresses in Profit (%) | 54.61% | 2026-12-10 | -4.58% | -4.41% | -27.03% | 2% (hist. 23%) | 99.99% (2017-09-01) | -45.39% | 52.05% – 86.3% |
| D4 Accumulation Balance | 2.08M BTC | 2026-12-10 | +0.17% | +2.83% | +5.59% | 36% (hist. 30%) | 3M (2015-08-19) | -30.56% | 1.87M – 2.08M |
| D5 Number of Whales (≥1k BTC) | 1.385K | 2026-12-10 | -0.14% | +1.09% | +0.51% | 37% (hist. 30%) | 1.902K (2016-06-29) | -27.18% | 1.336K – 1.401K |
| D6 Exchange Depositing Addresses | 57.31K | 2026-12-10 | +6.23% | -33.09% | -0.82% | 7% (hist. 54%) | 290.67K (2018-01-04) | -80.28% | 42.54K – 134.99K |
| D7 Exchange Withdrawing Addresses | 50.66K | 2026-12-10 | +0.35% | -33.40% | +0.27% | 77% (hist. 89%) | 105.37K (2023-06-06) | -51.93% | 29.4K – 83.9K |
| D8 Supply Last Active 1y+ | 64.86% | 2026-12-10 | -1.20% | -4.58% | +0.59% | 53% (hist. 86%) | 70.54% (2023-11-29) | -8.05% | 58.37% – 68.51% |
| D9 Highly Liquid Supply | 4.3M BTC | 2026-12-10 | -0.41% | -0.45% | +1.31% | 100% (hist. 99%) | 4.41M (2022-06-14) | -2.60% | 3.96M – 4.36M |
| D10 Addresses in Loss | 25.99M | 2026-12-10 | +6.15% | +5.83% | +80.54% | 100% (hist. 100%) | 27.45M (2026-12-05) | -5.35% | 7.58M – 27.45M |

## D1 · Active Addresses
`https://www.coinglass.com/pro/onchain/bitcoin-daily-active-addresses` · captura 21:46:22 UTC

Latest **655.14K** — 2026-12-10 · 655.140
1D change **+0.34%** (Prev. 652.92K) · 7D change **-23.27%** (Prev. 853.77K) · 30D change **-8.47%** (Prev. 715.78K)
4Y percentile **23%** · All history **56%**
All-time high **1.36M** — 2021-04-15 · **-51.93%**
1Y range **494.66K – 978.99K** · Since 2009-01-03

## D2 · New Addresses
`https://www.coinglass.com/pro/onchain/bitcoin-daily-new-addresses` · captura 21:46:42 UTC

Latest **305.15K** — 2026-12-10 · 305.148
1D change **+0.80%** (Prev. 302.73K) · 7D change **-17.06%** (Prev. 367.9K) · 30D change **+2.55%** (Prev. 297.56K)
4Y percentile **38%** · All history **57%**
All-time high **800.18K** — 2017-12-14 · **-61.87%**
1Y range **227.53K – 522.29K** · Since 2009-01-03

## D3 · Percent of Addresses in Profit
`https://www.coinglass.com/pro/onchain/bitcoin-addresses-in-profit-percentage` · captura 21:46:59 UTC

Latest **54.61%** — 2026-12-10 · 0.546
1D change **-4.58%** (Prev. 57.23%) · 7D change **-4.41%** (Prev. 57.13%) · 30D change **-27.03%** (Prev. 74.83%)
4Y percentile **2%** · All history **23%**
All-time high **99.99%** — 2017-09-01 · **-45.39%**
1Y range **52.05% – 86.3%** · Since 2009-01-03

## D4 · Accumulation Address Balance
`https://www.coinglass.com/pro/onchain/bitcoin-accumulation-address-holdings` · captura 21:47:17 UTC

Latest **2.08M** — 2026-12-10 · 2.084.666,5052 BTC
1D change **+0.17%** (Prev. 2.08M) · 7D change **+2.83%** (Prev. 2.03M) · 30D change **+5.59%** (Prev. 1.97M)
4Y percentile **36%** · All history **30%**
All-time high **3M** — 2015-08-19 · **-30.56%**
1Y range **1.87M – 2.08M** · Since 2009-01-03

## D5 · Number of Whales (≥1k BTC)
`https://www.coinglass.com/pro/onchain/bitcoin-whale-entity-count` · captura 21:47:35 UTC

Latest **1.385K** — 2026-12-10 · 1.385
1D change **-0.14%** (Prev. 1.387K) · 7D change **+1.09%** (Prev. 1.37K) · 30D change **+0.51%** (Prev. 1.378K)
4Y percentile **37%** · All history **30%**
All-time high **1.902K** — 2016-06-29 · **-27.18%**
1Y range **1.336K – 1.401K** · Since 2009-01-03

## D6 · Exchange Depositing Addresses
`https://www.coinglass.com/pro/onchain/bitcoin-exchange-deposit-addresses` · captura 21:47:51 UTC

Latest **57.31K** — 2026-12-10 · 57.313
1D change **+6.23%** (Prev. 53.95K) · 7D change **-33.09%** (Prev. 85.66K) · 30D change **-0.82%** (Prev. 57.78K)
4Y percentile **7%** · All history **54%**
All-time high **290.67K** — 2018-01-04 · **-80.28%**
1Y range **42.54K – 134.99K** · Since 2009-01-03

## D7 · Exchange Withdrawing Addresses
`https://www.coinglass.com/pro/onchain/bitcoin-exchange-withdrawal-addresses` · captura 21:48:09 UTC

Latest **50.66K** — 2026-12-10 · 50.658
1D change **+0.35%** (Prev. 50.48K) · 7D change **-33.40%** (Prev. 76.06K) · 30D change **+0.27%** (Prev. 50.52K)
4Y percentile **77%** · All history **89%**
All-time high **105.37K** — 2023-06-06 · **-51.93%**
1Y range **29.4K – 83.9K** · Since 2009-01-03

## D8 · Supply Last Active 1+ Years Ago
`https://www.coinglass.com/pro/onchain/bitcoin-coins-unmoved-1-year-plus` · captura 21:48:25 UTC

Latest **64.86%** — 2026-12-10 · 0.6485
1D change **-1.20%** (Prev. 65.65%) · 7D change **-4.58%** (Prev. 67.97%) · 30D change **+0.59%** (Prev. 64.48%)
4Y percentile **53%** · All history **86%**
All-time high **70.54%** — 2023-11-29 · **-8.05%**
1Y range **58.37% – 68.51%** · Since 2009-01-03

## D9 · Highly Liquid Supply
`https://www.coinglass.com/pro/onchain/bitcoin-highly-liquid-entity-supply` · captura 21:48:42 UTC

Latest **4.3M** — 2026-12-10 · 4.297.691,2459 BTC
1D change **-0.41%** (Prev. 4.32M) · 7D change **-0.45%** (Prev. 4.32M) · 30D change **+1.31%** (Prev. 4.24M)
4Y percentile **100%** · All history **99%**
All-time high **4.41M** — 2022-06-14 · **-2.60%**
1Y range **3.96M – 4.36M** · Since 2009-01-03

## D10 · Addresses in Loss
`https://www.coinglass.com/pro/onchain/bitcoin-unrealized-loss-address-count` · captura 21:48:58 UTC

Latest **25.99M** — 2026-12-10 · 25.986.306
1D change **+6.15%** (Prev. 24.48M) · 7D change **+5.83%** (Prev. 24.55M) · 30D change **+80.54%** (Prev. 14.39M)
4Y percentile **100%** · All history **100%**
All-time high **27.45M** — 2026-12-05 · **-5.35%**
1Y range **7.58M – 27.45M** · Since 2009-01-03

*D10 reemplaza al MVRV Z-Score, no extraíble en 5 sesiones: `/pro/i/bitcoin-mvrv-zscore` sirve solo canvas y `/pro/onchain/bitcoin-mvrv-z-score` da 404.*
