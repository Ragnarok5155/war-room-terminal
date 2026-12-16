---
schema: 3
doc: onchain
fecha: 2026-12-16
captura_utc_inicio: 2026-12-16T21:44:31Z
captura_utc_fin: 2026-12-16T21:46:51Z
btc_precio: 43966.1
viewport: 1600x1200
oc_fecha_dato: 2026-12-15
oc_active_addresses: 697457
oc_active_addresses_1d_pct: +1.18
oc_new_addresses: 335311
oc_new_addresses_1d_pct: +11.77
oc_addresses_in_profit_pct: 53.09
oc_addresses_in_profit_percentil_4y: 1
oc_accumulation_balance: 2093848.043
oc_whales: 1389
oc_exchange_deposit_addresses: 50797
oc_exchange_withdrawal_addresses: 50296
oc_supply_1y_plus: 63.85
oc_highly_liquid_supply: 4302302.304
oc_highly_liquid_percentil_4y: 99
oc_addresses_in_loss: 26830194
oc_addresses_in_loss_1d_pct: +1.40
oc_addresses_in_loss_percentil_4y: 100
anomalias:
  - "Sesion de CoinGlass cerrada (la barra muestra 'Login'). No afecta a ningun campo de este archivo: las 10 paginas on-chain sirvieron el panel completo."
  - "Las 10 URLs de D respondieron con panel completo. Ninguna devolvio 404 ni panel vacio."
  - "Latencia estructural confirmada: oc_fecha_dato = 2026-12-15, un dia por detras de la fecha de captura (2026-12-16). No es error."
# --- Cambios de schema 2 -> 3 ---
# cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias);
# cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan
# las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# estan en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · On-chain — 2026-12-16

- **Fecha:** 2026-12-16 (America/New_York al inicio de la captura)
- **Hora local de captura:** 18:44–18:46 (UTC-3)
- **Ventana UTC:** 2026-12-16T21:44:31Z / 2026-12-16T21:46:51Z
- **Fecha del dato on-chain:** 2026-12-15 (un día por detrás de la captura; latencia estructural, no error)
- **Método:** extracción por JavaScript sobre el DOM. Las 10 métricas comparten el mismo panel.
- **Viewport:** 1600×1200
- **Anomalías:** 3 (ver frontmatter). Ninguna página de D falló.

## Síntesis on-chain

- **El dato dominante es Addresses in Loss: 26,83M de direcciones bajo el agua, percentil 100 de 4 años y 100 de toda la historia.** Subió +47,77% en 30 días y está a solo 2,27% de su máximo histórico, que es del 5-dic de este mismo año. Nunca hubo tantas direcciones en pérdida.
- **Su espejo lo confirma: Addresses in Profit cayó a 53,09%, percentil 1 de 4 años** y 22 de toda la historia, con −22,27% en 30 días. El rango de 1 año va de 52,05% a 86,30%: está prácticamente en el piso del año.
- **Pero la actividad de red está subiendo, no colapsando.** Active Addresses 697.457 (+1,18% en 1D, **+22,10% en 30D**) y New Addresses 335.311 (+11,77% en 1D, **+24,91% en 30D**). Las direcciones nuevas están en percentil 60 de 4 años. Eso no es comportamiento de capitulación con red vaciándose.
- **Los acumuladores están comprando la caída.** Accumulation Balance 2.093.848 BTC, +0,40% en 1D y **+5,92% en 30D**, en el techo de su rango de 1 año (1,87M – 2,09M). Las direcciones de acumulación están en su nivel más alto del año exactamente mientras el precio hace mínimos.
- **Las ballenas, en cambio, no se mueven.** 1.389 entidades con ≥1k BTC: −0,36% en 1D, +1,61% en 7D, +1,46% en 30D. Plano, percentil 42 de 4 años.
- **El flujo de exchanges está equilibrado y es bajo.** Depósitos 50.797 (−12,38% en 1D, percentil 2 de 4 años) contra retiros 50.296 (+2,48% en 1D, percentil 76). El desplome de depósitos al percentil 2 dice que casi nadie está mandando monedas a vender: la presión de venta on-chain no está en la cadena, está en el flujo de futuros y en los ETF.
- **La oferta líquida sigue en el extremo alto.** Highly Liquid Supply 4.302.302 BTC, percentil 99 de 4 años y 99 de toda la historia, a 2,50% de su ATH. Mucha oferta en manos capaces de venderla rápido. Supply Last Active 1y+ en 63,85%, percentil 49 de 4 años: los tenedores de largo plazo no están distribuyendo con fuerza (−2,83% en 7D es el único movimiento).
- Contradicción central del bloque: **dolor extremo de precio (percentil 100 de direcciones en pérdida) conviviendo con crecimiento de red y acumulación en máximos anuales.** Las dos cosas son datos duros y apuntan a cosas opuestas.

## Tabla maestra

| Métrica | Último | Fecha | 1D | 7D | 30D | Percentil 4Y | ATH | Dist. ATH | Rango 1Y |
|---|---|---|---|---|---|---|---|---|---|
| Active Addresses | 697,457 | 2026-12-15 | +1.18% (prev 689.33K) | +5.02% (prev 664.1K) | +22.10% (prev 571.2K) | 35% (all history 61%) | 1.36M (2021-04-15) | -48.82% | 494.66K – 978.99K |
| New Addresses | 335,311 | 2026-12-15 | +11.77% (prev 300K) | +16.80% (prev 287.09K) | +24.91% (prev 268.43K) | 60% (all history 66%) | 800.18K (2017-12-14) | -58.10% | 227.53K – 522.29K |
| Addresses in Profit (%) | 53.09% | 2026-12-15 | -1.20% (prev 53.73%) | -3.72% (prev 55.14%) | -22.27% (prev 68.3%) | **1%** (all history 22%) | 99.99% (2017-09-01) | -46.91% | 52.05% – 86.3% |
| Accumulation Balance | 2,093,848.043 BTC | 2026-12-15 | +0.40% (prev 2.09M) | +0.87% (prev 2.08M) | +5.92% (prev 1.98M) | 36% (all history 30%) | 3M (2015-08-19) | -30.26% | 1.87M – 2.09M |
| Number of Whales (≥1k BTC) | 1,389 | 2026-12-15 | -0.36% (prev 1.394K) | +1.61% (prev 1.367K) | +1.46% (prev 1.369K) | 42% (all history 31%) | 1.902K (2016-06-29) | -26.97% | 1.334K – 1.399K |
| Exchange Depositing Addresses | 50,797 | 2026-12-15 | -12.38% (prev 57.98K) | -0.45% (prev 51.03K) | +2.64% (prev 49.49K) | **2%** (all history 50%) | 290.67K (2018-01-04) | -82.52% | 41.51K – 134.99K |
| Exchange Withdrawing Addresses | 50,296 | 2026-12-15 | +2.48% (prev 49.08K) | -0.70% (prev 50.65K) | -4.43% (prev 52.63K) | 76% (all history 89%) | 105.37K (2023-06-06) | -52.27% | 29.4K – 83.89K |
| Supply Last Active 1y+ | 63.85% | 2026-12-15 | -0.25% (prev 64.01%) | -2.83% (prev 65.71%) | -1.34% (prev 64.72%) | 49% (all history 85%) | 70.54% (2023-11-29) | -9.48% | 58.65% – 68.51% |
| Highly Liquid Supply | 4,302,302.304 BTC | 2026-12-15 | -0.23% (prev 4.31M) | -0.73% (prev 4.33M) | +1.19% (prev 4.25M) | **99%** (all history 99%) | 4.41M (2022-06-14) | -2.50% | 3.97M – 4.37M |
| Addresses in Loss | 26,830,194 | 2026-12-15 | +1.40% (prev 26.46M) | +4.54% (prev 25.66M) | +47.77% (prev 18.16M) | **100%** (all history 100%) | 27.45M (2026-12-05) | -2.27% | 7.58M – 27.45M |

## D1 · Active Addresses

`https://www.coinglass.com/pro/onchain/bitcoin-daily-active-addresses` · captura 2026-12-16T21:44:31Z

| Campo | Valor |
|---|---|
| Latest | 697.46K — 2026-12-15 · 697,457 |
| 1D change | +1.18% (Prev. 689.33K) |
| 7D change | +5.02% (Prev. 664.1K) |
| 30D change | +22.10% (Prev. 571.2K) |
| 4Y percentile | 35% |
| All history percentile | 61% |
| All-time high | 1.36M — 2021-04-15 · −48.82% |
| 1Y range | 494.66K – 978.99K |
| Serie desde | 2009-01-03 |

## D2 · New Addresses

`https://www.coinglass.com/pro/onchain/bitcoin-daily-new-addresses` · captura 2026-12-16T21:44:47Z

| Campo | Valor |
|---|---|
| Latest | 335.31K — 2026-12-15 · 335,311 |
| 1D change | +11.77% (Prev. 300K) |
| 7D change | +16.80% (Prev. 287.09K) |
| 30D change | +24.91% (Prev. 268.43K) |
| 4Y percentile | 60% |
| All history percentile | 66% |
| All-time high | 800.18K — 2017-12-14 · −58.10% |
| 1Y range | 227.53K – 522.29K |
| Serie desde | 2009-01-03 |

## D3 · Addresses in Profit (%)

`https://www.coinglass.com/pro/onchain/bitcoin-addresses-in-profit-percentage` · captura 2026-12-16T21:45:02Z

| Campo | Valor |
|---|---|
| Latest | 53.09% — 2026-12-15 · 0.5309 |
| 1D change | -1.20% (Prev. 53.73%) |
| 7D change | -3.72% (Prev. 55.14%) |
| 30D change | -22.27% (Prev. 68.3%) |
| 4Y percentile | **1%** |
| All history percentile | 22% |
| All-time high | 99.99% — 2017-09-01 · −46.91% |
| 1Y range | 52.05% – 86.3% |
| Serie desde | 2009-01-03 |

## D4 · Accumulation Balance

`https://www.coinglass.com/pro/onchain/bitcoin-accumulation-address-holdings` · captura 2026-12-16T21:45:18Z

| Campo | Valor |
|---|---|
| Latest | 2.09M BTC — 2026-12-15 · 2,093,848.043 BTC |
| 1D change | +0.40% (Prev. 2.09M) |
| 7D change | +0.87% (Prev. 2.08M) |
| 30D change | +5.92% (Prev. 1.98M) |
| 4Y percentile | 36% |
| All history percentile | 30% |
| All-time high | 3M — 2015-08-19 · −30.26% |
| 1Y range | 1.87M – 2.09M |
| Serie desde | 2009-01-03 |

## D5 · Number of Whales

`https://www.coinglass.com/pro/onchain/bitcoin-whale-entity-count` · captura 2026-12-16T21:45:33Z

| Campo | Valor |
|---|---|
| Latest | 1.389K — 2026-12-15 · 1,389 (entidades con ≥1k BTC) |
| 1D change | -0.36% (Prev. 1.394K) |
| 7D change | +1.61% (Prev. 1.367K) |
| 30D change | +1.46% (Prev. 1.369K) |
| 4Y percentile | 42% |
| All history percentile | 31% |
| All-time high | 1.902K — 2016-06-29 · −26.97% |
| 1Y range | 1.334K – 1.399K |
| Serie desde | 2009-01-03 |

## D6 · Exchange Depositing Addresses

`https://www.coinglass.com/pro/onchain/bitcoin-exchange-deposit-addresses` · captura 2026-12-16T21:45:49Z

| Campo | Valor |
|---|---|
| Latest | 50.8K — 2026-12-15 · 50,797 |
| 1D change | -12.38% (Prev. 57.98K) |
| 7D change | -0.45% (Prev. 51.03K) |
| 30D change | +2.64% (Prev. 49.49K) |
| 4Y percentile | **2%** |
| All history percentile | 50% |
| All-time high | 290.67K — 2018-01-04 · −82.52% |
| 1Y range | 41.51K – 134.99K |
| Serie desde | 2009-01-03 |

## D7 · Exchange Withdrawing Addresses

`https://www.coinglass.com/pro/onchain/bitcoin-exchange-withdrawal-addresses` · captura 2026-12-16T21:46:04Z

| Campo | Valor |
|---|---|
| Latest | 50.3K — 2026-12-15 · 50,296 |
| 1D change | +2.48% (Prev. 49.08K) |
| 7D change | -0.70% (Prev. 50.65K) |
| 30D change | -4.43% (Prev. 52.63K) |
| 4Y percentile | 76% |
| All history percentile | 89% |
| All-time high | 105.37K — 2023-06-06 · −52.27% |
| 1Y range | 29.4K – 83.89K |
| Serie desde | 2009-01-03 |

## D8 · Supply Last Active 1y+

`https://www.coinglass.com/pro/onchain/bitcoin-coins-unmoved-1-year-plus` · captura 2026-12-16T21:46:20Z

| Campo | Valor |
|---|---|
| Latest | 63.85% — 2026-12-15 · 0.6385 |
| 1D change | -0.25% (Prev. 64.01%) |
| 7D change | -2.83% (Prev. 65.71%) |
| 30D change | -1.34% (Prev. 64.72%) |
| 4Y percentile | 49% |
| All history percentile | 85% |
| All-time high | 70.54% — 2023-11-29 · −9.48% |
| 1Y range | 58.65% – 68.51% |
| Serie desde | 2009-01-03 |

## D9 · Highly Liquid Supply

`https://www.coinglass.com/pro/onchain/bitcoin-highly-liquid-entity-supply` · captura 2026-12-16T21:46:35Z

| Campo | Valor |
|---|---|
| Latest | 4.3M BTC — 2026-12-15 · 4,302,302.304 BTC |
| 1D change | -0.23% (Prev. 4.31M) |
| 7D change | -0.73% (Prev. 4.33M) |
| 30D change | +1.19% (Prev. 4.25M) |
| 4Y percentile | **99%** |
| All history percentile | 99% |
| All-time high | 4.41M — 2022-06-14 · −2.50% |
| 1Y range | 3.97M – 4.37M |
| Serie desde | 2009-01-03 |

## D10 · Addresses in Loss

`https://www.coinglass.com/pro/onchain/bitcoin-unrealized-loss-address-count` · captura 2026-12-16T21:46:51Z

Reemplaza al MVRV Z-Score, no extraíble (solo canvas en `/pro/i/bitcoin-mvrv-zscore`, 404 en `/pro/onchain/bitcoin-mvrv-z-score`).

| Campo | Valor |
|---|---|
| Latest | 26.83M — 2026-12-15 · 26,830,194 |
| 1D change | +1.40% (Prev. 26.46M) |
| 7D change | +4.54% (Prev. 25.66M) |
| 30D change | **+47.77%** (Prev. 18.16M) |
| 4Y percentile | **100%** |
| All history percentile | **100%** |
| All-time high | 27.45M — **2026-12-05** · −2.27% |
| 1Y range | 7.58M – 27.45M |
| Serie desde | 2009-01-03 |

El ATH de esta serie es de hace once días: el máximo histórico de direcciones en pérdida se fijó en este mismo ciclo de caída.
