---
schema: 3
doc: onchain
fecha: 2026-12-14
captura_utc_inicio: 2026-12-14T21:44:16Z
captura_utc_fin: 2026-12-14T21:46:38Z
btc_precio: 46334.3
viewport: 1600x1200
oc_fecha_dato: 2026-12-13
oc_active_addresses: 569393
oc_active_addresses_1d_pct: -9.06
oc_new_addresses: 258604
oc_new_addresses_1d_pct: -8.42
oc_addresses_in_profit_pct: 55.49
oc_addresses_in_profit_percentil_4y: 2
oc_accumulation_balance: 2089895.4294
oc_whales: 1394
oc_exchange_deposit_addresses: 40761
oc_exchange_withdrawal_addresses: 45900
oc_supply_1y_plus: 64.11
oc_highly_liquid_supply: 4309751.741
oc_highly_liquid_percentil_4y: 99
oc_addresses_in_loss: 25478350
oc_addresses_in_loss_1d_pct: 0.22
oc_addresses_in_loss_percentil_4y: 100
anomalias: []
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · On-chain — 2026-12-14

- **Hora local de captura (UTC-3):** 18:44 – 18:46
- **Ventana UTC:** 2026-12-14T21:44:16Z / 2026-12-14T21:46:38Z
- **Fecha del dato on-chain: 2026-12-13** (un día de atraso respecto de la captura, latencia estructural de 1 a 2 días; no es error).
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200. Las 10 URLs respondieron con panel completo.
- **Anomalías:** ninguna.

## Síntesis on-chain

- **El uso de la red está en mínimos del ciclo de 4 años:** Active Addresses 569.393 en **percentil 4Y 4%** (−9,06% 1D, −20,35% 7D, −17,60% 30D) y New Addresses 258.604 en **percentil 4Y 6%** (−8,42% 1D, −19,67% 7D). Las dos caen en las tres ventanas a la vez.
- **Addresses in Profit 55,49%, percentil 4Y 2%**, tras un derrumbe de **−22,22% en 30 días** (venía de 71,34%). Casi la mitad de las direcciones están bajo el agua y el nivel es el segundo percentil del ciclo.
- Su espejo lo confirma: **Addresses in Loss 25,48M, percentil 4Y 100% y all-history 100%**, +55,37% en 30 días (venía de 16,4M). El ATH de la serie es del **2026-12-05**, hace nueve días: estamos a −7,20% de ese máximo, no lejos.
- **La acumulación, en cambio, no se rompió:** Accumulation Balance 2.089.895 BTC, +0,08% 1D, +1,27% 7D y **+6,01% 30D**, en el máximo de su rango de 1 año (1,87M – 2,09M). Y **Number of Whales 1.394, +2,13% en 7D**, también en lo alto del rango 1Y (1.336 – 1.401). Las direcciones de acumulación y las ballenas suman mientras el retail sale.
- **El flujo hacia exchanges se secó:** Depositing Addresses 40.761 en **percentil 4Y 0%** y en el piso exacto de su rango de 1 año, con −24,30% en 1D y −38,50% en 30D. Withdrawing Addresses 45.900 (percentil 4Y 66%) **supera a las de depósito**: salen más direcciones de las que entran.
- **Supply Last Active 1y+ 64,11%** (percentil 4Y 49%, all-history 85%) cede −2,73% en 7D: algo de moneda vieja se movió esta semana, pero el nivel sigue alto.
- **Highly Liquid Supply 4,31M BTC en percentil 4Y 99% y all-history 99%**, a solo −2,32% del ATH de 2022-06-14. Es la lectura más incómoda del bloque: hay una cantidad récord de oferta en manos líquidas, es decir, disponible para vender.
- La combinación es coherente con el bloque de mercado: capitulación de direcciones pequeñas y uso de red en mínimos, con acumulación institucional/ballena sosteniendo por debajo y una oferta líquida en máximos que limita cualquier rebote.

## Tabla maestra

| Métrica | Último | Fecha | 1D | 7D | 30D | Percentil 4Y | ATH | Dist. ATH | Rango 1Y |
|---|---|---|---|---|---|---|---|---|---|
| Active Addresses | 569,39K (569.393) | 2026-12-13 | -9,06% | -20,35% | -17,60% | 4% (all 46%) | 1,36M (2021-04-15) | -58,22% | 494,66K – 978,99K |
| New Addresses | 258,6K (258.604) | 2026-12-13 | -8,42% | -19,67% | -18,65% | 6% (all 45%) | 800,18K (2017-12-14) | -67,68% | 227,53K – 522,29K |
| Addresses in Profit (%) | 55,49% | 2026-12-13 | -0,18% | +1,82% | -22,22% | 2% (all 24%) | 99,99% (2017-09-01) | -44,51% | 52,05% – 86,3% |
| Accumulation Balance | 2,09M BTC (2.089.895,4294) | 2026-12-13 | +0,08% | +1,27% | +6,01% | 36% (all 30%) | 3M (2015-08-19) | -30,39% | 1,87M – 2,09M |
| Number of Whales (≥1k BTC) | 1,394K (1.394) | 2026-12-13 | +0,14% | +2,13% | +1,46% | 45% (all 32%) | 1,902K (2016-06-29) | -26,71% | 1,336K – 1,401K |
| Exchange Depositing Addresses | 40,76K (40.761) | 2026-12-13 | -24,30% | -35,29% | -38,50% | 0% (all 46%) | 290,67K (2018-01-04) | -85,98% | 40,76K – 134,99K |
| Exchange Withdrawing Addresses | 45,9K (45.900) | 2026-12-13 | -6,65% | -20,75% | -27,41% | 66% (all 84%) | 105,37K (2023-06-06) | -56,44% | 29,4K – 83,89K |
| Supply Last Active 1y+ | 64,11% | 2026-12-13 | -0,28% | -2,73% | -0,85% | 49% (all 85%) | 70,54% (2023-11-29) | -9,11% | 58,57% – 68,51% |
| Highly Liquid Supply | 4,31M BTC (4.309.751,741) | 2026-12-13 | -0,05% | -1,15% | +1,43% | 99% (all 99%) | 4,41M (2022-06-14) | -2,32% | 3,96M – 4,36M |
| Addresses in Loss | 25,48M (25.478.350) | 2026-12-13 | +0,22% | -2,22% | +55,37% | 100% (all 100%) | 27,45M (2026-12-05) | -7,20% | 7,58M – 27,45M |

## D1 · Active Addresses

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-daily-active-addresses
- **Captura:** 2026-12-14T21:44:16Z

Latest **569,39K** — 2026-12-13 · 569.393 · 1D change **-9,06%** (Prev. 626,15K) · 7D change **-20,35%** (Prev. 714,84K) · 30D change **-17,60%** (Prev. 690,97K) · **4Y percentile 4%** · All history 46% · All-time high **1,36M** (2021-04-15 · -58,22%) · 1Y range **494,66K – 978,99K** · Since 2009-01-03

## D2 · New Addresses

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-daily-new-addresses
- **Captura:** 2026-12-14T21:44:32Z

Latest **258,6K** — 2026-12-13 · 258.604 · 1D change **-8,42%** (Prev. 282,39K) · 7D change **-19,67%** (Prev. 321,94K) · 30D change **-18,65%** (Prev. 317,89K) · **4Y percentile 6%** · All history 45% · All-time high **800,18K** (2017-12-14 · -67,68%) · 1Y range **227,53K – 522,29K** · Since 2009-01-03

## D3 · Addresses in Profit (%)

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-addresses-in-profit-percentage
- **Captura:** 2026-12-14T21:44:48Z

Latest **55,49%** — 2026-12-13 · 0,5548 · 1D change **-0,18%** (Prev. 55,59%) · 7D change **+1,82%** (Prev. 54,49%) · 30D change **-22,22%** (Prev. 71,34%) · **4Y percentile 2%** · All history 24% · All-time high **99,99%** (2017-09-01 · -44,51%) · 1Y range **52,05% – 86,3%** · Since 2009-01-03

## D4 · Accumulation Balance

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-accumulation-address-holdings
- **Captura:** 2026-12-14T21:45:04Z

Latest **2,09M** — 2026-12-13 · 2.089.895,4294 BTC · 1D change **+0,08%** (Prev. 2,09M) · 7D change **+1,27%** (Prev. 2,06M) · 30D change **+6,01%** (Prev. 1,97M) · **4Y percentile 36%** · All history 30% · All-time high **3M** (2015-08-19 · -30,39%) · 1Y range **1,87M – 2,09M** · Since 2009-01-03

## D5 · Number of Whales

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-whale-entity-count
- **Captura:** 2026-12-14T21:45:20Z

Latest **1,394K** — 2026-12-13 · 1.394 · 1D change **+0,14%** (Prev. 1,392K) · 7D change **+2,13%** (Prev. 1,365K) · 30D change **+1,46%** (Prev. 1,374K) · **4Y percentile 45%** · All history 32% · All-time high **1,902K** (2016-06-29 · -26,71%) · 1Y range **1,336K – 1,401K** · Since 2009-01-03 · Serie: Number of Whales (≥1k BTC)

## D6 · Exchange Depositing Addresses

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-exchange-deposit-addresses
- **Captura:** 2026-12-14T21:45:35Z

Latest **40,76K** — 2026-12-13 · 40.761 · 1D change **-24,30%** (Prev. 53,84K) · 7D change **-35,29%** (Prev. 62,99K) · 30D change **-38,50%** (Prev. 66,28K) · **4Y percentile 0%** · All history 46% · All-time high **290,67K** (2018-01-04 · -85,98%) · 1Y range **40,76K – 134,99K** · Since 2009-01-03

El último dato coincide con el piso exacto del rango de 1 año.

## D7 · Exchange Withdrawing Addresses

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-exchange-withdrawal-addresses
- **Captura:** 2026-12-14T21:45:51Z

Latest **45,9K** — 2026-12-13 · 45.900 · 1D change **-6,65%** (Prev. 49,17K) · 7D change **-20,75%** (Prev. 57,92K) · 30D change **-27,41%** (Prev. 63,23K) · **4Y percentile 66%** · All history 84% · All-time high **105,37K** (2023-06-06 · -56,44%) · 1Y range **29,4K – 83,89K** · Since 2009-01-03

## D8 · Supply Last Active 1y+

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-coins-unmoved-1-year-plus
- **Captura:** 2026-12-14T21:46:07Z

Latest **64,11%** — 2026-12-13 · 0,6411 · 1D change **-0,28%** (Prev. 64,29%) · 7D change **-2,73%** (Prev. 65,91%) · 30D change **-0,85%** (Prev. 64,66%) · **4Y percentile 49%** · All history 85% · All-time high **70,54%** (2023-11-29 · -9,11%) · 1Y range **58,57% – 68,51%** · Since 2009-01-03

## D9 · Highly Liquid Supply

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-highly-liquid-entity-supply
- **Captura:** 2026-12-14T21:46:23Z

Latest **4,31M** — 2026-12-13 · 4.309.751,741 BTC · 1D change **-0,05%** (Prev. 4,31M) · 7D change **-1,15%** (Prev. 4,36M) · 30D change **+1,43%** (Prev. 4,25M) · **4Y percentile 99%** · All history 99% · All-time high **4,41M** (2022-06-14 · -2,32%) · 1Y range **3,96M – 4,36M** · Since 2009-01-03

## D10 · Addresses in Loss

- **URL:** https://www.coinglass.com/pro/onchain/bitcoin-unrealized-loss-address-count
- **Captura:** 2026-12-14T21:46:38Z
- Reemplaza al MVRV Z-Score, no extraíble (solo canvas / 404).

Latest **25,48M** — 2026-12-13 · 25.478.350 · 1D change **+0,22%** (Prev. 25,42M) · 7D change **-2,22%** (Prev. 26,06M) · 30D change **+55,37%** (Prev. 16,4M) · **4Y percentile 100%** · All history 100% · All-time high **27,45M** (2026-12-05 · -7,20%) · 1Y range **7,58M – 27,45M** · Since 2009-01-03
