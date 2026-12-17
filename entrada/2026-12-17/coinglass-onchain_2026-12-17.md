---
schema: 4
doc: onchain
fecha: 2026-12-17
captura_utc_inicio: 2026-12-17T22:18:18
captura_utc_fin: 2026-12-17T22:21:03
btc_precio: 45864.7
viewport: 1600x1200
oc_fecha_dato: 2026-12-16
oc_active_addresses: 682051
oc_active_addresses_1d_pct: -2.21
oc_new_addresses: 330527
oc_new_addresses_1d_pct: -1.43
oc_addresses_in_profit_pct: 53.04
oc_addresses_in_profit_percentil_4y: 1
oc_accumulation_balance: 2105969.3347
oc_whales: 1387
oc_exchange_deposit_addresses: 51191
oc_exchange_withdrawal_addresses: 46715
oc_supply_1y_plus: 63.69
oc_highly_liquid_supply: 4305281.0649
oc_highly_liquid_percentil_4y: 99
oc_addresses_in_loss: 26862554
oc_addresses_in_loss_1d_pct: +0.12
oc_addresses_in_loss_percentil_4y: 100
anomalias: []
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con sus campos `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran `muro_cercano_bid_*` y `muro_cercano_ask_*`. Los cambios de schema 2 -> 3 siguen vigentes.
---

# CoinGlass · On-chain · 2026-12-17

- Fecha (America/New_York al inicio de la captura): 2026-12-17
- Hora local del sitio (UTC-3): 19:18 – 19:21
- Ventana UTC: 2026-12-17T22:18:18 / 2026-12-17T22:21:03
- Método: extracción por JavaScript sobre el DOM, viewport 1600x1200, sesión verificada activa.
- **Fecha del dato on-chain: 2026-12-16** en las diez métricas, un día por detrás de la captura. Es latencia estructural, no error.
- Anomalías: ninguna.

## Síntesis on-chain

- El daño de precio ya está grabado en la cadena: **26,86 M de direcciones en pérdida**, percentil **100%** a 4 años y en toda la historia, +45,05% en 30 días. El máximo histórico (27,45 M) es del 2026-12-05, hace doce días.
- Su espejo: sólo **53,04% de direcciones en ganancia**, percentil **1%** a 4 años, −21,61% en 30 días y a dos décimas del piso del rango anual (52,05%).
- Pero la base de tenedores no está capitulando: **Accumulation Address Balance 2,11 M BTC**, +0,58% en el día, +5,28% en 30 días y en el techo del rango anual (1,87 M – 2,11 M). Las **ballenas (≥1k BTC) son 1.387**, sin cambio diario y +1,09% en 30 días, también cerca del techo anual.
- El flujo hacia exchanges se seca por los dos lados: direcciones depositando **51,19 K** (−11,01% en 30 d, percentil 3% a 4 años) y retirando **46,72 K** (−7,70% en 30 d, percentil 68%). Menos presión de venta entrante, pero también menos retiro a frío.
- La actividad de red se sostiene floja: direcciones activas **682,05 K** (percentil 30% a 4 años, −49,95% bajo el ATH de 2021) y nuevas **330,53 K**, aunque ambas suben en 7 y 30 días.
- La oferta líquida está en máximos de régimen: **Highly Liquid Supply 4,31 M BTC**, percentil **99%** tanto a 4 años como en toda la historia, a sólo 2,43% de su ATH. Hay mucho BTC en manos dispuestas a moverlo.
- Señal de fondo contraria a la acumulación: **Supply Last Active 1y+ cae a 63,69%** (−2,99% en 7 días): monedas viejas se están moviendo mientras las direcciones de acumulación engordan.

## Tabla maestra

| Métrica | Último | Fecha | 1D | 7D | 30D | Percentil 4Y | ATH | Dist. ATH | Rango 1Y |
|---|---|---|---|---|---|---|---|---|---|
| D1 Active Addresses | 682.05K | 2026-12-16 | -2.21% (prev. 697.46K) | +4.46% (prev. 652.92K) | +2.99% (prev. 662.26K) | 30% (all history 59%) | 1.36M (2021-04-15) | -49.95% | 494.66K – 978.99K |
| D2 New Addresses | 330.53K | 2026-12-16 | -1.43% (prev. 335.31K) | +9.18% (prev. 302.73K) | +14.47% (prev. 288.75K) | 58% (all history 65%) | 800.18K (2017-12-14) | -58.69% | 227.53K – 522.29K |
| D3 Addresses in Profit (%) | 53.04% | 2026-12-16 | -0.09% (prev. 53.09%) | -7.31% (prev. 57.23%) | -21.61% (prev. 67.67%) | 1% (all history 22%) | 99.99% (2017-09-01) | -46.95% | 52.05% – 86.3% |
| D4 Accumulation Balance | 2.11M BTC | 2026-12-16 | +0.58% (prev. 2.09M) | +1.14% (prev. 2.08M) | +5.28% (prev. 2M) | 36% (all history 30%) | 3M (2015-08-19) | -29.85% | 1.87M – 2.11M |
| D5 Number of Whales (≥1k BTC) | 1.387K | 2026-12-16 | 0.00% (prev. 1.387K) | +0.58% (prev. 1.379K) | +1.09% (prev. 1.372K) | 40% (all history 31%) | 1.902K (2016-06-29) | -27.08% | 1.334K – 1.4K |
| D6 Exchange Depositing Addresses | 51.19K | 2026-12-16 | -1.28% (prev. 51.85K) | -5.27% (prev. 54.04K) | -11.01% (prev. 57.52K) | 3% (all history 50%) | 290.67K (2018-01-04) | -82.39% | 41.53K – 134.99K |
| D7 Exchange Withdrawing Addresses | 46.72K | 2026-12-16 | -6.65% (prev. 50.04K) | -7.32% (prev. 50.41K) | -7.70% (prev. 50.61K) | 68% (all history 85%) | 105.37K (2023-06-06) | -55.67% | 29.4K – 83.87K |
| D8 Supply Last Active 1y+ | 63.69% | 2026-12-16 | -0.26% (prev. 63.85%) | -2.99% (prev. 65.65%) | -1.58% (prev. 64.71%) | 48% (all history 85%) | 70.54% (2023-11-29) | -9.71% | 58.71% – 68.51% |
| D9 Highly Liquid Supply | 4.31M BTC | 2026-12-16 | -0.00% (prev. 4.31M) | -0.43% (prev. 4.32M) | +1.00% (prev. 4.26M) | 99% (all history 99%) | 4.41M (2022-06-14) | -2.43% | 3.97M – 4.37M |
| D10 Addresses in Loss | 26.86M | 2026-12-16 | +0.12% (prev. 26.83M) | +9.73% (prev. 24.48M) | +45.05% (prev. 18.52M) | 100% (all history 100%) | 27.45M (2026-12-05) | -2.16% | 7.58M – 27.45M |

## D1 · Active Addresses

- URL: https://www.coinglass.com/pro/onchain/bitcoin-daily-active-addresses
- Captura: 2026-12-17T22:18:18 UTC

Latest **682,05K** (2026-12-16 · 682.051) · 1D change −2,21% (prev. 697,46K) · 7D change +4,46% (prev. 652,92K) · 30D change +2,99% (prev. 662,26K) · 4Y percentile **30%** (All history 59%) · All-time high 1,36M (2021-04-15 · −49,95%) · 1Y range 494,66K – 978,99K · Since 2009-01-03

## D2 · New Addresses

- URL: https://www.coinglass.com/pro/onchain/bitcoin-daily-new-addresses
- Captura: 2026-12-17T22:18:38 UTC

Latest **330,53K** (2026-12-16 · 330.527) · 1D change −1,43% (prev. 335,31K) · 7D change +9,18% (prev. 302,73K) · 30D change +14,47% (prev. 288,75K) · 4Y percentile **58%** (All history 65%) · All-time high 800,18K (2017-12-14 · −58,69%) · 1Y range 227,53K – 522,29K · Since 2009-01-03

## D3 · Addresses in Profit (%)

- URL: https://www.coinglass.com/pro/onchain/bitcoin-addresses-in-profit-percentage
- Captura: 2026-12-17T22:18:56 UTC

Latest **53,04%** (2026-12-16 · 0,5304) · 1D change −0,09% (prev. 53,09%) · 7D change −7,31% (prev. 57,23%) · 30D change −21,61% (prev. 67,67%) · 4Y percentile **1%** (All history 22%) · All-time high 99,99% (2017-09-01 · −46,95%) · 1Y range 52,05% – 86,3% · Since 2009-01-03

## D4 · Accumulation Balance

- URL: https://www.coinglass.com/pro/onchain/bitcoin-accumulation-address-holdings
- Captura: 2026-12-17T22:19:14 UTC

Latest **2,11M BTC** (2026-12-16 · 2.105.969,3347 BTC) · 1D change +0,58% (prev. 2,09M) · 7D change +1,14% (prev. 2,08M) · 30D change +5,28% (prev. 2M) · 4Y percentile **36%** (All history 30%) · All-time high 3M (2015-08-19 · −29,85%) · 1Y range 1,87M – 2,11M · Since 2009-01-03

## D5 · Number of Whales (≥1k BTC)

- URL: https://www.coinglass.com/pro/onchain/bitcoin-whale-entity-count
- Captura: 2026-12-17T22:19:32 UTC

Latest **1,387K** (2026-12-16 · 1.387) · 1D change 0,00% (prev. 1,387K) · 7D change +0,58% (prev. 1,379K) · 30D change +1,09% (prev. 1,372K) · 4Y percentile **40%** (All history 31%) · All-time high 1,902K (2016-06-29 · −27,08%) · 1Y range 1,334K – 1,4K · Since 2009-01-03

## D6 · Exchange Depositing Addresses

- URL: https://www.coinglass.com/pro/onchain/bitcoin-exchange-deposit-addresses
- Captura: 2026-12-17T22:19:50 UTC

Latest **51,19K** (2026-12-16 · 51.191) · 1D change −1,28% (prev. 51,85K) · 7D change −5,27% (prev. 54,04K) · 30D change −11,01% (prev. 57,52K) · 4Y percentile **3%** (All history 50%) · All-time high 290,67K (2018-01-04 · −82,39%) · 1Y range 41,53K – 134,99K · Since 2009-01-03

## D7 · Exchange Withdrawing Addresses

- URL: https://www.coinglass.com/pro/onchain/bitcoin-exchange-withdrawal-addresses
- Captura: 2026-12-17T22:20:08 UTC

Latest **46,72K** (2026-12-16 · 46.715) · 1D change −6,65% (prev. 50,04K) · 7D change −7,32% (prev. 50,41K) · 30D change −7,70% (prev. 50,61K) · 4Y percentile **68%** (All history 85%) · All-time high 105,37K (2023-06-06 · −55,67%) · 1Y range 29,4K – 83,87K · Since 2009-01-03

## D8 · Supply Last Active 1y+

- URL: https://www.coinglass.com/pro/onchain/bitcoin-coins-unmoved-1-year-plus
- Captura: 2026-12-17T22:20:27 UTC

Latest **63,69%** (2026-12-16 · 0,6368) · 1D change −0,26% (prev. 63,85%) · 7D change −2,99% (prev. 65,65%) · 30D change −1,58% (prev. 64,71%) · 4Y percentile **48%** (All history 85%) · All-time high 70,54% (2023-11-29 · −9,71%) · 1Y range 58,71% – 68,51% · Since 2009-01-03

## D9 · Highly Liquid Supply

- URL: https://www.coinglass.com/pro/onchain/bitcoin-highly-liquid-entity-supply
- Captura: 2026-12-17T22:20:45 UTC

Latest **4,31M BTC** (2026-12-16 · 4.305.281,0649 BTC) · 1D change −0,00% (prev. 4,31M) · 7D change −0,43% (prev. 4,32M) · 30D change +1,00% (prev. 4,26M) · 4Y percentile **99%** (All history 99%) · All-time high 4,41M (2022-06-14 · −2,43%) · 1Y range 3,97M – 4,37M · Since 2009-01-03

## D10 · Addresses in Loss

- URL: https://www.coinglass.com/pro/onchain/bitcoin-unrealized-loss-address-count
- Captura: 2026-12-17T22:21:03 UTC

Latest **26,86M** (2026-12-16 · 26.862.554) · 1D change +0,12% (prev. 26,83M) · 7D change +9,73% (prev. 24,48M) · 30D change +45,05% (prev. 18,52M) · 4Y percentile **100%** (All history 100%) · All-time high 27,45M (2026-12-05 · −2,16%) · 1Y range 7,58M – 27,45M · Since 2009-01-03

Esta métrica reemplaza al MVRV Z-Score, no extraíble en cinco sesiones.

Ninguna sección de este archivo recomienda operaciones, precios objetivo, entradas ni salidas.
