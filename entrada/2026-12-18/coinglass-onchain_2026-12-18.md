---
schema: 4
doc: onchain
fecha: 2026-12-18
captura_utc_inicio: 2026-12-18T21:45:15Z
captura_utc_fin: 2026-12-18T21:47:52Z
btc_precio: 45586.7
viewport: 1600x1200
oc_fecha_dato: 2026-12-17
oc_active_addresses: 754156
oc_active_addresses_1d_pct: 10.57
oc_new_addresses: 306174
oc_new_addresses_1d_pct: -7.37
oc_addresses_in_profit_pct: 53.58
oc_addresses_in_profit_percentil_4y: 1
oc_accumulation_balance: 2118213.4871
oc_whales: 1390
oc_exchange_deposit_addresses: 102032
oc_exchange_withdrawal_addresses: 44637
oc_supply_1y_plus: 63.49
oc_highly_liquid_supply: 4327623.931
oc_highly_liquid_percentil_4y: 100
oc_addresses_in_loss: 26510868
oc_addresses_in_loss_1d_pct: -1.31
oc_addresses_in_loss_percentil_4y: 100
anomalias:
  - "D6 Exchange Depositing Addresses: 1D +94,39% (102,03 K contra 52,49 K previo). El panel es internamente consistente (7D +72,94%, 30D +88,60%, percentil 4Y 78%) y el valor esta dentro del rango 1Y (41,54 K - 134,99 K), pero el salto diario es extremo. Se registra; no se cita como senal."
  - "D10 reemplaza al MVRV Z-Score, no extraible en 5 sesiones (canvas / 404). Addresses in Loss usa el mismo panel y es la medida de 'bajo el agua' disponible."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos
# `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran
# `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a
# `null` cuando el muro esta a mas de 10% del precio; los campos `etf_*` que ya
# estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y
# los nuevos viven solo en `doc: institucional`.
---

# CoinGlass — On-chain (Bloque D) · 2026-12-18

- **Fecha:** 2026-12-18 · **Hora local del sitio:** 18:45–18:47 (UTC-3) · **Ventana UTC:** 2026-12-18T21:45:15Z / 2026-12-18T21:47:52Z
- **Fecha del dato on-chain: 2026-12-17** en las diez métricas (latencia estructural de un día respecto del precio; no es error).
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200. Sesión activa en las diez páginas; ninguna devolvió 404 ni panel vacío.
- **Anomalías:** 2 (ver frontmatter).

## Síntesis on-chain

1. **El dolor de tenedores está en máximo histórico y la red no.** Addresses in Loss: **26,51 M**, percentil 4Y **100%** y all-history **100%**, a solo −3,44% de su ATH del 2026-12-05. En paralelo, solo el **53,58%** de las direcciones está en ganancia, percentil 4Y **1%** — el suelo del rango de cuatro años. El 30D de "in profit" es **−21,14%** (desde 67,95%).
2. **Pero la actividad de red está sana, no capitulando.** Active Addresses **754,16 K** con **+10,57% en 1 día**, +15,11% en 7 días y +10,59% en 30 días, percentil 4Y 51%. New Addresses 306,17 K, −7,37% en el día pero +3,17% en 30 días. La red no se está vaciando.
3. **Los acumuladores siguen comprando el dolor.** Accumulation Address Balance en **2,12 M BTC**, +0,57% en 1 día, +1,53% en 7 días y **+5,75% en 30 días** — en el tope de su rango de 1 año (1,87 M – 2,12 M). Las ballenas ≥1k BTC suben a **1.390**, +1,53% en 30 días, también cerca del tope del rango 1Y.
4. **La oferta se está moviendo hacia manos líquidas.** Supply Last Active 1y+ baja a **63,49%** (−2,01% en 30 días): monedas viejas despertando. Y Highly Liquid Supply está en **4,33 M BTC**, percentil 4Y y all-history en **100%**, a −1,93% de su ATH. Es la foto de la oferta más disponible para vender en cuatro años.
5. **El flujo hacia exchanges se desbalanceó fuerte.** Depositing Addresses **102,03 K** (+94,39% en 1 día, +88,60% en 30 días) contra Withdrawing Addresses **44,64 K** (−3,91% en 1 día, **−10,79% en 30 días**). Ratio depósito/retiro = 2,29. Más direcciones mandando a exchange, menos sacando.
6. **La contradicción central:** acumuladores y ballenas agregan mientras la oferta líquida está en máximo de cuatro años y las direcciones que depositan en exchanges casi se duplican en un día. Son cohortes distintas haciendo cosas opuestas, no un dato inconsistente.
7. **Advertencia de dato:** el +94,39% diario de D6 se registra pero **no se cita como señal**; el resto del panel lo acompaña, aunque un salto de ese tamaño en un día pide confirmación en la corrida siguiente.
8. **Latencia:** las diez métricas tienen fecha 2026-12-17 y el precio de la captura es del 2026-12-18. Nunca se cruzan como si fueran el mismo día.

## Tabla maestra

| Métrica | Último | Fecha | 1D | 7D | 30D | Percentil 4Y | ATH | Dist. ATH | Rango 1Y |
|---|---|---|---|---|---|---|---|---|---|
| D1 · Active Addresses | **754,16K** (754.156) | 2026-12-17 | **+10,57%** (prev. 682,05K) | +15,11% (prev. 655,14K) | +10,59% (prev. 681,94K) | 51% (all 69%) | 1,36M · 2021-04-15 | −44,66% | 494,66K – 978,99K |
| D2 · New Addresses | **306,17K** (306.174) | 2026-12-17 | −7,37% (prev. 330,53K) | +0,34% (prev. 305,15K) | +3,17% (prev. 296,75K) | 39% (all 57%) | 800,18K · 2017-12-14 | −61,74% | 227,53K – 522,29K |
| D3 · Addresses in Profit (%) | **53,58%** (0,5358) | 2026-12-17 | +1,02% (prev. 53,04%) | −1,87% (prev. 54,61%) | **−21,14%** (prev. 67,95%) | **1%** (all 22%) | 99,99% · 2017-09-01 | −46,41% | 52,05% – 86,3% |
| D4 · Accumulation Balance | **2,12M BTC** (2.118.213,4871) | 2026-12-17 | +0,57% (prev. 2,11M) | +1,53% (prev. 2,09M) | **+5,75%** (prev. 2M) | 36% (all 30%) | 3M · 2015-08-19 | −29,44% | 1,87M – 2,12M |
| D5 · Number of Whales (≥1k BTC) | **1,39K** (1.390) | 2026-12-17 | +0,29% (prev. 1,386K) | +0,94% (prev. 1,377K) | +1,53% (prev. 1,369K) | 43% (all 32%) | 1,903K · 2016-06-29 | −26,96% | 1,334K – 1,4K |
| D6 · Exchange Depositing Addresses | **102,03K** (102.032) | 2026-12-17 | **+94,39%** (prev. 52,49K) | +72,94% (prev. 59K) | +88,60% (prev. 54,1K) | 78% (all 83%) | 290,67K · 2018-01-04 | −64,90% | 41,54K – 134,99K |
| D7 · Exchange Withdrawing Addresses | **44,64K** (44.637) | 2026-12-17 | −3,91% (prev. 46,45K) | −11,36% (prev. 50,36K) | −10,79% (prev. 50,04K) | 63% (all 83%) | 105,37K · 2023-06-06 | −57,64% | 29,4K – 83,87K |
| D8 · Supply Last Active 1y+ | **63,49%** (0,6349) | 2026-12-17 | −0,31% (prev. 63,69%) | −2,11% (prev. 64,86%) | −2,01% (prev. 64,79%) | 47% (all 84%) | 70,54% · 2023-11-29 | −9,99% | 58,88% – 68,51% |
| D9 · Highly Liquid Supply | **4,33M BTC** (4.327.623,931) | 2026-12-17 | +0,41% (prev. 4,31M) | +0,41% (prev. 4,31M) | +1,58% (prev. 4,26M) | **100%** (all 100%) | 4,41M · 2022-06-14 | −1,93% | 3,97M – 4,37M |
| D10 · Addresses in Loss | **26,51M** (26.510.868) | 2026-12-17 | −1,31% (prev. 26,86M) | +2,02% (prev. 25,99M) | **+44,44%** (prev. 18,35M) | **100%** (all 100%) | 27,45M · 2026-12-05 | −3,44% | 7,58M – 27,45M |

## D1 · Active Addresses

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-daily-active-addresses` · **Captura:** 2026-12-18T21:45:15Z

Latest **754,16K** · 2026-12-17 · 754.156 | 1D change **+10,57%** (Prev. 682,05K) | 7D change **+15,11%** (Prev. 655,14K) | 30D change **+10,59%** (Prev. 681,94K) | 4Y percentile **51%** · All history **69%** | All-time high **1,36M** · 2021-04-15 · **−44,66%** | 1Y range **494,66K – 978,99K** | Serie desde 2009-01-03.

## D2 · New Addresses

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-daily-new-addresses` · **Captura:** 2026-12-18T21:45:32Z

Latest **306,17K** · 2026-12-17 · 306.174 | 1D change **−7,37%** (Prev. 330,53K) | 7D change **+0,34%** (Prev. 305,15K) | 30D change **+3,17%** (Prev. 296,75K) | 4Y percentile **39%** · All history **57%** | All-time high **800,18K** · 2017-12-14 · **−61,74%** | 1Y range **227,53K – 522,29K** | Serie desde 2009-01-03.

## D3 · Addresses in Profit (%)

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-addresses-in-profit-percentage` · **Captura:** 2026-12-18T21:45:49Z

Latest **53,58%** · 2026-12-17 · 0,5358 | 1D change **+1,02%** (Prev. 53,04%) | 7D change **−1,87%** (Prev. 54,61%) | 30D change **−21,14%** (Prev. 67,95%) | 4Y percentile **1%** · All history **22%** | All-time high **99,99%** · 2017-09-01 · **−46,41%** | 1Y range **52,05% – 86,3%** | Serie desde 2009-01-03.

## D4 · Accumulation Balance

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-accumulation-address-holdings` · **Captura:** 2026-12-18T21:46:07Z

Latest **2,12M** · 2026-12-17 · 2.118.213,4871 BTC | 1D change **+0,57%** (Prev. 2,11M) | 7D change **+1,53%** (Prev. 2,09M) | 30D change **+5,75%** (Prev. 2M) | 4Y percentile **36%** · All history **30%** | All-time high **3M** · 2015-08-19 · **−29,44%** | 1Y range **1,87M – 2,12M** | Serie desde 2009-01-03.

## D5 · Number of Whales (≥1k BTC)

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-whale-entity-count` · **Captura:** 2026-12-18T21:46:25Z

Latest **1,39K** · 2026-12-17 · 1.390 | 1D change **+0,29%** (Prev. 1,386K) | 7D change **+0,94%** (Prev. 1,377K) | 30D change **+1,53%** (Prev. 1,369K) | 4Y percentile **43%** · All history **32%** | All-time high **1,903K** · 2016-06-29 · **−26,96%** | 1Y range **1,334K – 1,4K** | Serie desde 2009-01-03.

## D6 · Exchange Depositing Addresses

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-exchange-deposit-addresses` · **Captura:** 2026-12-18T21:46:43Z

Latest **102,03K** · 2026-12-17 · 102.032 | 1D change **+94,39%** (Prev. 52,49K) | 7D change **+72,94%** (Prev. 59K) | 30D change **+88,60%** (Prev. 54,1K) | 4Y percentile **78%** · All history **83%** | All-time high **290,67K** · 2018-01-04 · **−64,90%** | 1Y range **41,54K – 134,99K** | Serie desde 2009-01-03.

> Anomalía registrada: salto diario de +94,39%. El panel es internamente consistente y el valor cae dentro del rango de 1 año, pero **no se cita como señal** en esta corrida.

## D7 · Exchange Withdrawing Addresses

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-exchange-withdrawal-addresses` · **Captura:** 2026-12-18T21:47:00Z

Latest **44,64K** · 2026-12-17 · 44.637 | 1D change **−3,91%** (Prev. 46,45K) | 7D change **−11,36%** (Prev. 50,36K) | 30D change **−10,79%** (Prev. 50,04K) | 4Y percentile **63%** · All history **83%** | All-time high **105,37K** · 2023-06-06 · **−57,64%** | 1Y range **29,4K – 83,87K** | Serie desde 2009-01-03.

## D8 · Supply Last Active 1y+

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-coins-unmoved-1-year-plus` · **Captura:** 2026-12-18T21:47:17Z

Latest **63,49%** · 2026-12-17 · 0,6349 | 1D change **−0,31%** (Prev. 63,69%) | 7D change **−2,11%** (Prev. 64,86%) | 30D change **−2,01%** (Prev. 64,79%) | 4Y percentile **47%** · All history **84%** | All-time high **70,54%** · 2023-11-29 · **−9,99%** | 1Y range **58,88% – 68,51%** | Serie desde 2009-01-03.

## D9 · Highly Liquid Supply

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-highly-liquid-entity-supply` · **Captura:** 2026-12-18T21:47:35Z

Latest **4,33M** · 2026-12-17 · 4.327.623,931 BTC | 1D change **+0,41%** (Prev. 4,31M) | 7D change **+0,41%** (Prev. 4,31M) | 30D change **+1,58%** (Prev. 4,26M) | 4Y percentile **100%** · All history **100%** | All-time high **4,41M** · 2022-06-14 · **−1,93%** | 1Y range **3,97M – 4,37M** | Serie desde 2009-01-03.

## D10 · Addresses in Loss

**URL:** `https://www.coinglass.com/pro/onchain/bitcoin-unrealized-loss-address-count` · **Captura:** 2026-12-18T21:47:52Z

Latest **26,51M** · 2026-12-17 · 26.510.868 | 1D change **−1,31%** (Prev. 26,86M) | 7D change **+2,02%** (Prev. 25,99M) | 30D change **+44,44%** (Prev. 18,35M) | 4Y percentile **100%** · All history **100%** | All-time high **27,45M** · **2026-12-05** · **−3,44%** | 1Y range **7,58M – 27,45M** | Serie desde 2009-01-03.

> D10 reemplaza al MVRV Z-Score, no extraíble (`/pro/i/bitcoin-mvrv-zscore` sirve solo canvas; `/pro/onchain/bitcoin-mvrv-z-score` da 404).
