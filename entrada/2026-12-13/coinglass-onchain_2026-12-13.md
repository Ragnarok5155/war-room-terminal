---
schema: 3
doc: onchain
fecha: 2026-12-13
captura_utc_inicio: 2026-12-13T22:20:55Z
captura_utc_fin: 2026-12-13T22:23:17Z
btc_precio: 47663.5
viewport: 1600x1200
oc_fecha_dato: 2026-12-12
oc_active_addresses: 626147
oc_active_addresses_1d_pct: -11.62
oc_new_addresses: 282394
oc_new_addresses_1d_pct: -9.04
oc_addresses_in_profit_pct: 55.59
oc_addresses_in_profit_percentil_4y: 2
oc_accumulation_balance: 2088117.3915
oc_whales: 1392
oc_exchange_deposit_addresses: 52429
oc_exchange_withdrawal_addresses: 49397
oc_supply_1y_plus: 64.29
oc_highly_liquid_supply: 4311221.5806
oc_highly_liquid_percentil_4y: 99
oc_addresses_in_loss: 25423461
oc_addresses_in_loss_1d_pct: -1.49
oc_addresses_in_loss_percentil_4y: 100
anomalias: []
# --- cambios de schema 2 -> 3 ---
# cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita;
# se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*,
# liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss;
# libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*;
# entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · On-chain — 2026-12-13

- Hora local de captura: 19:20–19:23 (UTC-3)
- Ventana UTC: 2026-12-13T22:20:55Z / 2026-12-13T22:23:17Z
- Método: extracción por JavaScript sobre el DOM. Viewport 1600×1200.
- **Fecha del dato on-chain: 2026-12-12** — las 10 métricas comparten la misma fecha, un día por detrás de la captura. Es latencia estructural, no error.
- Anomalías: ninguna. Las 10 URLs respondieron con panel completo.

## Síntesis on-chain

- El dato que manda es Addresses in Loss: 25,42 M de direcciones bajo el agua, percentil 100 de los últimos 4 años y 100 de toda la historia, con +70,08% en 30 días. El máximo histórico de la serie es de hace ocho días (27,45 M, 2026-12-05). Esto es un mercado en pérdida generalizada, no un retroceso.
- Su espejo lo confirma: Addresses in Profit en 55,59%, percentil 2 del último cuatrienio y 24 de toda la historia, con −24,73% en 30 días. Casi la mitad de las direcciones están en rojo.
- Pero las dos series de "bajo el agua" ya giraron: Addresses in Loss cae −1,49% en 1 día y −7,40% en 7 días, y Addresses in Profit sube +1,20% en 1 día y +6,81% en 7. El deterioro se frenó en la última semana, aunque desde un nivel extremo.
- La actividad de red está en mínimos del ciclo: Active Addresses 626.147 (percentil 4Y 14%, −28,91% en 7 días) y New Addresses 282.394 (percentil 4Y 19%, −26,65% en 7 días). Nadie está entrando.
- Lo que no se rompe es la acumulación: Accumulation Address Balance 2,09 M BTC, +0,12% en 1 día, +1,51% en 7 y +6,02% en 30 días, con un rango de 1 año de 1,87 M–2,09 M. Está en el techo del año. Las direcciones que solo acumulan siguieron comprando toda la caída.
- Las ballenas tampoco se van: 1.392 entidades con ≥1k BTC, sin cambio en 1 día, +1,90% en 7 y +1,02% en 30, cerca del techo del rango anual (1.401K).
- El flujo a exchanges se está secando por los dos lados: direcciones depositando 52.429 (percentil 4Y 3%, −34,09% en 7 días) y retirando 49.397 (percentil 4Y 74%, −41,12% en 7 días). Depósitos en mínimos de cuatro años es ausencia de presión vendedora on-chain.
- Las dos señales se contradicen en el plazo largo: Supply Last Active 1y+ cae a 64,29% (−5,06% en 7 días) y Highly Liquid Supply está en 4,31 M BTC, percentil 99 de 4 años y 99 de toda la historia. Monedas viejas moviéndose y oferta líquida casi en máximos: hay distribución de tenedores largos hacia manos de corto plazo.
- En conjunto: capitulación de precio con acumulación de base y sin oferta llegando a exchanges, pero con oferta líquida en máximos. Es la foto de un suelo en construcción, no de uno confirmado, y la latencia de un día significa que nada de esto describe las últimas 24 h de precio.

## Tabla maestra

| Métrica | Último | Fecha | 1D | 7D | 30D | Percentil 4Y | ATH | Dist. ATH | Rango 1Y |
|---|---|---|---|---|---|---|---|---|---|
| D1 Active Addresses | 626,147 | 2026-12-12 | -11.62% | -28.91% | -4.57% | 14% (hist. 52%) | 1.36M (2021-04-15) | -54.05% | 494.66K – 978.99K |
| D2 New Addresses | 282,394 | 2026-12-12 | -9.04% | -26.65% | +2.08% | 19% (hist. 50%) | 800.18K (2017-12-14) | -64.71% | 227.53K – 522.29K |
| D3 Addresses in Profit (%) | 55.59% | 2026-12-12 | +1.20% | +6.81% | -24.73% | 2% (hist. 24%) | 99.99% (2017-09-01) | -44.41% | 52.05% – 86.3% |
| D4 Accumulation Balance | 2,088,117.3915 BTC | 2026-12-12 | +0.12% | +1.51% | +6.02% | 36% (hist. 30%) | 3M (2015-08-19) | -30.45% | 1.87M – 2.09M |
| D5 Number of Whales (≥1k BTC) | 1,392 | 2026-12-12 | 0.00% | +1.90% | +1.02% | 43% (hist. 32%) | 1.902K (2016-06-29) | -26.81% | 1.336K – 1.401K |
| D6 Exchange Depositing Addresses | 52,429 | 2026-12-12 | -22.93% | -34.09% | -11.66% | 3% (hist. 51%) | 290.67K (2018-01-04) | -81.96% | 42.55K – 134.99K |
| D7 Exchange Withdrawing Addresses | 49,397 | 2026-12-12 | -8.27% | -41.12% | -0.50% | 74% (hist. 88%) | 105.37K (2023-06-06) | -53.12% | 29.4K – 83.89K |
| D8 Supply Last Active 1y+ | 64.29% | 2026-12-12 | -0.72% | -5.06% | -0.50% | 50% (hist. 85%) | 70.54% (2023-11-29) | -8.86% | 58.52% – 68.51% |
| D9 Highly Liquid Supply | 4,311,221.5806 BTC | 2026-12-12 | -0.01% | -1.22% | +1.32% | 99% (hist. 99%) | 4.41M (2022-06-14) | -2.29% | 3.96M – 4.36M |
| D10 Addresses in Loss | 25,423,461 | 2026-12-12 | -1.49% | -7.40% | +70.08% | 100% (hist. 100%) | 27.45M (2026-12-05) | -7.40% | 7.58M – 27.45M |

## D1 · Active Addresses

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-daily-active-addresses`
- Captura: 2026-12-13T22:20:55Z

| Campo | Valor |
|---|---|
| Latest | 626.15K — 2026-12-12 · 626,147 |
| 1D change | -11.62% (Prev. 708.51K) |
| 7D change | -28.91% (Prev. 880.79K) |
| 30D change | -4.57% (Prev. 656.13K) |
| 4Y percentile | 14% |
| All history percentile | 52% |
| All-time high | 1.36M — 2021-04-15 · -54.05% |
| 1Y range | 494.66K – 978.99K |
| Serie desde | 2009-01-03 |

## D2 · New Addresses

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-daily-new-addresses`
- Captura: 2026-12-13T22:21:15Z

| Campo | Valor |
|---|---|
| Latest | 282.39K — 2026-12-12 · 282,394 |
| 1D change | -9.04% (Prev. 310.46K) |
| 7D change | -26.65% (Prev. 384.99K) |
| 30D change | +2.08% (Prev. 276.64K) |
| 4Y percentile | 19% |
| All history percentile | 50% |
| All-time high | 800.18K — 2017-12-14 · -64.71% |
| 1Y range | 227.53K – 522.29K |
| Serie desde | 2009-01-03 |

## D3 · Addresses in Profit (%)

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-addresses-in-profit-percentage`
- Captura: 2026-12-13T22:21:30Z

| Campo | Valor |
|---|---|
| Latest | 55.59% — 2026-12-12 · 0.5559 |
| 1D change | +1.20% (Prev. 54.93%) |
| 7D change | +6.81% (Prev. 52.05%) |
| 30D change | -24.73% (Prev. 73.85%) |
| 4Y percentile | 2% |
| All history percentile | 24% |
| All-time high | 99.99% — 2017-09-01 · -44.41% |
| 1Y range | 52.05% – 86.3% |
| Serie desde | 2009-01-03 |

## D4 · Accumulation Balance

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-accumulation-address-holdings`
- Captura: 2026-12-13T22:21:45Z

| Campo | Valor |
|---|---|
| Latest | 2.09M — 2026-12-12 · 2,088,117.3915 BTC |
| 1D change | +0.12% (Prev. 2.09M) |
| 7D change | +1.51% (Prev. 2.06M) |
| 30D change | +6.02% (Prev. 1.97M) |
| 4Y percentile | 36% |
| All history percentile | 30% |
| All-time high | 3M — 2015-08-19 · -30.45% |
| 1Y range | 1.87M – 2.09M |
| Serie desde | 2009-01-03 |

## D5 · Number of Whales (≥1k BTC)

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-whale-entity-count`
- Captura: 2026-12-13T22:22:00Z

| Campo | Valor |
|---|---|
| Latest | 1.392K — 2026-12-12 · 1,392 |
| 1D change | 0.00% (Prev. 1.392K) |
| 7D change | +1.90% (Prev. 1.366K) |
| 30D change | +1.02% (Prev. 1.378K) |
| 4Y percentile | 43% |
| All history percentile | 32% |
| All-time high | 1.902K — 2016-06-29 · -26.81% |
| 1Y range | 1.336K – 1.401K |
| Serie desde | 2009-01-03 |

## D6 · Exchange Depositing Addresses

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-exchange-deposit-addresses`
- Captura: 2026-12-13T22:22:16Z

| Campo | Valor |
|---|---|
| Latest | 52.43K — 2026-12-12 · 52,429 |
| 1D change | -22.93% (Prev. 68.03K) |
| 7D change | -34.09% (Prev. 79.55K) |
| 30D change | -11.66% (Prev. 59.35K) |
| 4Y percentile | 3% |
| All history percentile | 51% |
| All-time high | 290.67K — 2018-01-04 · -81.96% |
| 1Y range | 42.55K – 134.99K |
| Serie desde | 2009-01-03 |

## D7 · Exchange Withdrawing Addresses

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-exchange-withdrawal-addresses`
- Captura: 2026-12-13T22:22:31Z

| Campo | Valor |
|---|---|
| Latest | 49.4K — 2026-12-12 · 49,397 |
| 1D change | -8.27% (Prev. 53.85K) |
| 7D change | -41.12% (Prev. 83.89K) |
| 30D change | -0.50% (Prev. 49.64K) |
| 4Y percentile | 74% |
| All history percentile | 88% |
| All-time high | 105.37K — 2023-06-06 · -53.12% |
| 1Y range | 29.4K – 83.89K |
| Serie desde | 2009-01-03 |

## D8 · Supply Last Active 1y+

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-coins-unmoved-1-year-plus`
- Captura: 2026-12-13T22:22:46Z

| Campo | Valor |
|---|---|
| Latest | 64.29% — 2026-12-12 · 0.6428 |
| 1D change | -0.72% (Prev. 64.75%) |
| 7D change | -5.06% (Prev. 67.71%) |
| 30D change | -0.50% (Prev. 64.62%) |
| 4Y percentile | 50% |
| All history percentile | 85% |
| All-time high | 70.54% — 2023-11-29 · -8.86% |
| 1Y range | 58.52% – 68.51% |
| Serie desde | 2009-01-03 |

## D9 · Highly Liquid Supply

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-highly-liquid-entity-supply`
- Captura: 2026-12-13T22:23:01Z

| Campo | Valor |
|---|---|
| Latest | 4.31M — 2026-12-12 · 4,311,221.5806 BTC |
| 1D change | -0.01% (Prev. 4.31M) |
| 7D change | -1.22% (Prev. 4.36M) |
| 30D change | +1.32% (Prev. 4.26M) |
| 4Y percentile | 99% |
| All history percentile | 99% |
| All-time high | 4.41M — 2022-06-14 · -2.29% |
| 1Y range | 3.96M – 4.36M |
| Serie desde | 2009-01-03 |

## D10 · Addresses in Loss

- URL: `https://www.coinglass.com/pro/onchain/bitcoin-unrealized-loss-address-count`
- Captura: 2026-12-13T22:23:16Z
- Reemplaza al MVRV Z-Score, no extraíble (`/pro/i/bitcoin-mvrv-zscore` sirve solo canvas; `/pro/onchain/bitcoin-mvrv-z-score` da 404).

| Campo | Valor |
|---|---|
| Latest | 25.42M — 2026-12-12 · 25,423,461 |
| 1D change | -1.49% (Prev. 25.81M) |
| 7D change | -7.40% (Prev. 27.45M) |
| 30D change | +70.08% (Prev. 14.95M) |
| 4Y percentile | 100% |
| All history percentile | 100% |
| All-time high | 27.45M — 2026-12-05 · -7.40% |
| 1Y range | 7.58M – 27.45M |
| Serie desde | 2009-01-03 |
