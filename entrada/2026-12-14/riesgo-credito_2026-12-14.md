# Riesgo y crédito — Risk Learning · CORI · RRP

- **Fecha y hora de extracción:** 2026-12-14, 16:20 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo/temporalidad por indicador:**
  - Risk Learning Dashboard v9.0 — SPY · 1W
  - CORI v2.0 — SPY · 1W
  - Real Rates Panel (RRP) v1.2-dev — SPY · 1D
- **Método de extracción:** lectura literal de celdas desde el modelo del estudio (`graphics()._primitivesCollection.dwgtablecells`). Sin OCR, sin capturas.
- **Anomalías:** RRP materializó únicamente el `PANEL 1 DE 3` (lectura esperable según contexto de dominio). Ningún estudio con `isFailed`. Risk Learning reporta frescura `STALE · 1 FUENTES (STLFSI4)` — es la lectura del indicador, no un fallo de extracción.
- **FINAL vs WIP:** lunes 2026-12-14. Risk Learning declara `SEMANA WIP · Scores provisionales hasta cierre semanal`; CORI declara `OPEN WEEK` con cierre confirmado `2026-12-11`.

---

## 1. Risk Learning Dashboard v9.0 — SPY · 1W

`v9.0 E8A-R P02-F1 FRESH-F1.2 G5-F1.3R3 G6-F1 TR01-F1 GOV-F1 — Percentile Only`
**Celdas materializadas:** 254 · 2 tablas · plot activo (`n=1206`; Overall 27.5214, Credit 9.2308, Liquidity 11.8269, Transmission 100)

### Tabla A — Dashboard principal

| Campo | Valor literal |
|---|---|
| Cabecera | `RISK LEARNING` · `DASHBOARD` · `v9.0 P02-F1/FRESH-F1.2/G5-F1.3R3/G6-F1/TR01-F1/GOV-F1` · `SPY` |
| TEMPORALIDAD | `1W` · `WEEKLY ONLY` · `VÁLIDA` |
| ESTADO SEMANAL | `SEMANA WIP` · `Scores provisionales` · `hasta cierre semanal` |
| CALIDAD DATOS | `DATA OK` · `4 fuentes controladas · FF informativo` · `Fuentes monitorizadas dentro de tolerancia` |
| FRESCURA | `STALE · 1 FUENTES` · `Excede cadencia esperada` · `STLFSI4` |
| CONFIABILIDAD | `FUENTES STALE` · `Exceden su cadencia esperada: STLFSI4.` · `WIP` |

**Bloques**

| | CREDIT HEALTH | SYS. LIQUIDITY | TRANSMISSION |
|---|---|---|---|
| Score WIP | `9.2 ↑` | `11.8 ↓` | `100 →` |
| Comp. 1 | `HY Spread: 3.8 · OK` | `STLFSI4: -0.45 · OK · STALE` | `HYG-LQD: 0.55` |
| Comp. 2 | `IG Spread: 0.99 · OK` | `SOFR: 4.13 · OK` | `HYG-KBE: 0.37` |
| Comp. 3 | `HYG Mom: -0.3%` | `SOFR-FF: 0.127 · OK` | `HYG-SPY: 0.39` |
| Comp. 4 | `HYG: 76.1 · OK` | `FEDFUNDS: 3.88 · SIN CAMBIO 10W · INFO` | `LQD/KBE/SPY: 104/56.9/697.4` |
| Semana -1 | `7.7` | `16` | `100` |
| Semana -2 | `5.8` | `2.8` | `100` |
| Semana -4 | `14.2` | `64` | `100` |

| Campo | Valor literal |
|---|---|
| OVERALL | `27.5` · `→ ESTABLE` · `W-4 42.3 \| O -14.8 · RELEVANTE` |
| ESLABÓN DÉBIL | `BLOQUE CRÍTICO: CREDIT 9.2 · CRÍTICO` · `CRÍTICO` · `Score 9.2` |
| NETO 4W (`↑ mejora · ↓ deterioro`) | `C -5 · ESTABLE` · `L -52.2 · SEVERO` · `T 0 · ESTABLE` |
| VECTOR 2W (`↑ mejora · ↓ deterioro`) | `C +3.5 · ESTABLE` · `L +9 · MEJORA` · `T 0 · ESTABLE` |
| COHERENCIA 4W vs 2W | `COHERENTE` · `GIRO A MEJORA` · `COHERENTE` |
| LECTURA | `Crédito crítico` · `Liquidez crítica · 4W deterioro severo · 2W mejora · GIRO A MEJORA` · `Sin contagio` |
| RÉGIMEN | `CONFIRMADO: STRESSED` · `WIP: STRESSED` · `SIN CAMBIO PENDIENTE` |
| ACCIÓN | `Fuentes stale: STLFSI4. No utilizar el régimen como señal operativa hasta actualizar o revisar los datos.` |

### Tabla B — 🔬 PANEL DE DIAGNÓSTICO (`1W ONLY` · `453 sem`)

**A · ESTADO ACTUAL** (`valor` / `pos. en rango hist.`)

| | valor | pos. en rango hist. |
|---|---|---|
| Credit | `9.2` | `9% [0-99]` |
| Liquidity | `11.8` | `12% [0-98]` |
| Transmission | `100` | `100% [19-100]` |
| Overall | `27.5` | `21% [10-95]` |

**B · CALIBRACIÓN · VENTANA -2/+4** (`Overall mínimo · fecha` / `peor régimen · cobertura`)

| | Overall mín · fecha | peor régimen · cobertura |
|---|---|---|
| CAL · COVID 03/2020 | `9.8 · 16/03/20` | `CONTAGION · 7/7 · COMPLETA` |
| ↳ C/L/T mínimos | `0/17.3/19.5` | `LAT -1W · ESTRÉS 6W` |
| CAL · SVB 03/2023 | `30.3 · 20/03/23` | `STRESSED · 7/7 · COMPLETA · CALIDAD 4W` |
| ↳ C/L/T mínimos | `18.8/11.3/98.9` | `LAT +3W · ESTRÉS 2W` |
| CAL · Carry 08/2024 | `29.1 · 05/08/24` | `STRESSED · 7/7 · COMPLETA` |
| ↳ C/L/T mínimos | `38.5/1.5/100` | `LAT -2W · ESTRÉS 3W` |

**C · VALIDACIÓN RESERVADA** (`no recalibrar con estos eventos`)

| | Overall mín · fecha | régimen · cobertura |
|---|---|---|
| VAL · Repo 09/2019 | `46 · 07/10/19` | `TRANSITION · 7/7 · COMPLETA` |
| ↳ C/L/T mínimos | `29.4/36.8/100` | `LAT -2W · ESTRÉS 0W` |
| VAL · Tightening 06/2022 | `17.2 · 27/06/22` | `STRESSED · 7/7 · COMPLETA` |
| ↳ C/L/T mínimos | `0.4/0/80.3` | `LAT -2W · ESTRÉS 7W` |

**D · DISTRIBUCIÓN Y DURACIÓN** (`semanas · entradas` / `media / máx. / actual`)

| | semanas · entradas | media / máx. / actual |
|---|---|---|
| `CALM · 43%` | `195W · 19 ent.` | `10.3W / 45W / 0W` |
| `TRANSITION · 24.1%` | `109W · 25 ent.` | `4.4W / 16W / 0W` |
| `STRESSED · 30.9%` | `140W · 17 ent.` | `8.1W / 52W / 10W` |
| `CONTAGION · 2%` | `9W · 1 ent.` | `9W / 9W / 0W` |
| Cambios confirmados | `61` | `7/año · 453W` |

**E · EPISODIOS DE ESTRÉS · 8W**

| | | |
|---|---|---|
| Episodios totales | `13 · 13/0` | `Confirmados 76.9%` |
| Resultado | `Ant. 3 · Coinc. 7` | `Sin confirmación 3` |
| CONTAGION resuelto | `1` | `Sin confirmación 0` |
| Latencia media | `1.2W` | `0W = coincidente` |
| DD medio posterior | `SPY 4.9% · HYG 2.2%` | `KBE 5.8%` |
| Episodio activo | `SIN EPISODIO ACTIVO` | `—` |

**F · VALIDACIÓN FORWARD** (`desde 20/07/2026` · `referencia G7`)

| | | |
|---|---|---|
| Cobertura efectiva | `MODELO 2019+` | `SOFR + warm-up limitan historia` |
| Freeze | `20/07/2026` | `No recalibrar con datos posteriores` |
| Semanas forward | `21` | `cerradas y operativas` |
| Episodios forward | `1 · 1/0` | `Confirmados 100% · Sin conf. 0` |
| Configuración | `REFERENCIA G7/PCTL` | `Forward comparable` |

**G · CALIDAD DE DATOS**

| | estado | sin cambio observado |
|---|---|---|
| Calidad consolidada | `DATA OK` | `Fuentes monitorizadas dentro de tolerancia` |
| Contadores FRED | `0/4 flags` | `HY 0W \| IG 0W \| STL 1W \| SOFR 0W \| FF 10W` |
| Corr. blend rango | `0.45` | `hoy \| hist [0.11, 0.93]` |
| Trans. z\|lvl | `z=-1.43` | `level=0 z_str=0` |

**H · SENSIBILIDAD PESOS**

| | Overall | régimen / escenario |
|---|---|---|
| Base | `27.5` | `STRESSED` |
| Rango local | `21.7–33.3` | `Δ 11.6 \| ±0.10` |
| Peor escenario | `21.7` | `TRANSMISSION -0.10 → STRESSED` |
| Mejor escenario | `33.3` | `TRANSMISSION +0.10 → STRESSED` |
| Veredicto local | `OK` | `ROBUSTEZ LOCAL OK` |

**I · GOBERNANZA FORWARD** (`RL-01 / RL-02` · `REGLAS NO OPTIMIZABLES`)

| | | |
|---|---|---|
| Modelo congelado | `20/07/2026` | `PARÁMETROS FORWARD · NO RECALIBRAR` |
| Validación reservada | `REPO 09/2019` | `NO AJUSTAR PESOS, FUENTES NI UMBRALES` |
| Cobertura histórica | `MODELO 2019+` | `2008 SIN COBERTURA · PROXY NO AUTORIZADO` |
| Estado forward | `EPISODIOS RESUELTOS` | `1 resueltos · confirmación 100%` |
| Layout diagnóstico | `UNIFICADO · RECOMENDADO` | `P-02 + Frescura comparten panel auxiliar` |

---

## 2. CORI v2.0 — Capitulation / Oversold Regime Index · SPY · 1W

**Celdas materializadas:** 101 · 2 tablas · plot activo (`n=1206`; cierre 41.3194, live 42.0139, umbrales 56.25 / 64.58)

### Tabla principal

`CORI v2.0 — PRODUCTION · OFFICIAL CAPITULATION / OVERSOLD` — `41.3%` — `NORMAL`

| Campo | Valor | Estado |
|---|---|---|
| DOMAIN | `SPY · 1W` | `VALIDATED` |
| LIVE / PROVISIONAL | `42%` | `PROVISIONAL` |
| LAST WEEKLY CLOSE | `41.3%` | `NORMAL` |
| WEEKLY CLOSE DATE | `2026-12-11` | `Coverage 14/14` |
| WEEKLY DRIFT | `+0,69 puntos` | `OPEN WEEK` |
| THRESHOLDS (EFFECTIVE) | `W 56,25 / D 64,58` | `OK` |
| Operational alerts | `DISABLED` | `Manual enable required` |

**CATEGORY (LIVE)**

| CATEGORY | SCORE / DATA | STATUS |
|---|---|---|
| Macroeconomic | `63% (4/4)` | `RISK` |
| Technical Analysis | `58% (4/4)` | `NEUTRAL` |
| Market Sentiment | `38% (2/2)` | `CAUTIOUS` |
| Market Breadth | `38% (4/4)` | `HEALTHY` |
| Data Coverage | `14/14` | `FULL` |
| Feed freshness | `LIVE` | `Usable 8/8 · stale 0 · unknown 0` |
| Contrarian read | `No stress` | `Risk-on regime` |

**INDICATOR (LIVE)**

| INDICATOR | VALUE | SIGNAL |
|---|---|---|
| Yield Curve (10Y−2Y) | `0.15%` | `NORMAL` |
| High Yield OAS | `3.8%` | `ELEVATED` |
| Price vs SMA(200W) | `19.5%` | `ABOVE` |
| MACD Local / HTF | `L -5.98 / M 53.93` | `L:BEAR / M:BEAR` |
| Volatility Index | `24.8` | `ELEVATED` |
| Drawdown vs 252W High | `-10.4%` | `MINIMAL` |
| A/D Ratio — NYSE · CORI 1W | `51%` | `HEALTHY` |
| McClellan — NYSE · CORI 1W | `-17` | `NEUTRAL` |
| New Highs/Lows — NYSE · CORI 1W | `9%` | `DETERIORATING` |
| RSI (14-period) | `39.8` | `NEUTRAL` |

### Tabla secundaria — LECTURA EN LENGUAJE SIMPLE

- **NIVELES CALIBRADOS:** `Advertencia: 56,25% a menos de 64,58%. Peligro: desde 64,58%.` / `Válido solo para SPY semanal, cobertura mínima 13/14 y datos dentro de calendario.` / `El lavado confirmado es una condición externa al indicador; CORI no la calcula.`
- **ESTADO CONFIRMADO:** `El último cierre semanal mantiene al mercado en un régimen normal.` / `No se observa una combinación amplia de estrés entre crédito, precio, volatilidad, sentimiento y amplitud.`
- **ORIGEN DE LA TENSIÓN:** `La mayor presión proviene de «Macroeconomía», con 63%.` / `Esto refleja presión en variables macroeconómicas y de liquidez.` / `En segundo lugar aparece «Análisis técnico», con 58%.` / `«Sentimiento del mercado» aporta 50%; «Amplitud del mercado» registra 38%.`
- **FACTORES DE CONTENCIÓN:** `La contención es parcial.` / `El precio continúa por encima de su media de largo plazo.` / `Las áreas sin respaldo deben vigilarse.`
- **EVOLUCIÓN RECIENTE:** `Frente a cuatro semanas atrás, el índice de tensión aumentó 12,15 puntos.` / `Subió en 3 de 4 transiciones semanales y bajó en 0.` / `La dirección es predominantemente ascendente, aunque no fue continua.` / `Este movimiento describe la evolución del estrés; no predice el precio.` / `La semana abierta permanece provisionalmente en régimen normal (42,01%).` / `El régimen confirmado no cambia hasta el cierre semanal.`
- **DISTANCIA AL PRÓXIMO RÉGIMEN:** `El último cierre confirmado permanece lejos de Advertencia: 14,93 puntos.` / `Sería necesario un deterioro mucho más amplio para cambiar el régimen confirmado.`
- **VEREDICTO:** `El mercado permanece en un régimen normal; no hay evidencia de capitulación.` / `El último cierre confirmado permanece lejos de Advertencia.` / `La tensión reciente está aumentando, aunque el movimiento no fue continuo.` / `Presión principal: «Macroeconomía».` / `Contención parcial: deben vigilarse las áreas sin respaldo.` / `Semana abierta: continúa provisionalmente en régimen normal; falta el cierre semanal.`
- **ALCANCE DEL MODELO:** `Indicador coincidente y descriptivo, no predictivo.` / `CORI reemplaza oficialmente al anterior panel Oversold/Capitulación.` / `No existe un segundo panel separado para esa función.` / `El umbral de despliegue del 40% pertenecía al panel anterior. Un estudio sobre 935 cierres semanales no demostró continuidad de escala con CORI v2.` / `La referencia fue retirada y no existe un equivalente operativo autorizado.` / `El lavado confirmado pertenece al protocolo externo y no es calculado por CORI.` / `Amplitud NYSE evaluada dentro del contexto semanal de CORI.` / `No sustituye el gatillo diario de amplitud NYSE del semáforo.` / `No identifica techos o suelos ni garantiza reversiones.` / `Validado exclusivamente para SPY en temporalidad semanal.`

> Nota de inconsistencia interna del propio panel (transcrita tal cual): la tabla de categorías reporta `Market Sentiment 38%`, mientras la lectura en lenguaje simple dice `«Sentimiento del mercado» aporta 50%`.

---

## 3. Real Rates Panel — RRP v1.2-dev · N3.0 Narrative Panels · SPY · 1D

**Celdas materializadas:** 140 · 1 tabla (`PANEL 1 DE 3`) · plot `n=703`, último valor `0`

`PANEL DE TASAS REALES (TIPS) — MAPA ACTUAL`
`PARTE 1 DE 3 · ¿DÓNDE ESTAMOS? · Tasas de interés reales, inflación implícita y Treasury a 10 años`
`CIERRE CONFIRMADO · 2026-12-10 · DATOS ATRASADOS`

**QUÉ MIDE ESTE PANEL**
- `PROPÓSITO`: `Mide la curva de tasas de interés reales de los TIPS de EE. UU., la inflación implícita del mercado y cómo ambos componentes explican el movimiento del Treasury nominal a 10 años.`
- `LECTURA`: `Los TIPS son bonos del Tesoro protegidos contra inflación. Su rendimiento permite observar la tasa real que exige el mercado, separada de la compensación por inflación implícita.`

**TASAS DE INTERÉS REALES — CURVA TIPS**

| VENCIMIENTO | NIVEL | CAMBIO 5 OBS. | CAMBIO 20 OBS. | INTERPRETACIÓN |
|---|---|---|---|---|
| Tasa real a 5 años | `2.64%` | `-13 pb` | `+8 pb` | `Tasa real positiva` |
| Tasa real a 10 años | `2.80%` | `-15 pb` | `+2 pb` | `Tasa real positiva` |
| Tasa real a 30 años | `3.18%` | `-12 pb` | `+1 pb` | `Tasa real positiva` |

- `PENDIENTE`: `10 años − 5 años: +16 pb · 30 años − 5 años: +54 pb`
- `CRUCE DE CERO 10 AÑOS`: `CRUCE DE CERO AL ALZA · 2022-04-29`

**EXPECTATIVAS DE INFLACIÓN IMPLÍCITAS EN EL MERCADO**

| MEDIDA | NIVEL | CAMBIO 5 OBS. | CAMBIO 20 OBS. | QUÉ REPRESENTA |
|---|---|---|---|---|
| Inflación implícita a 5 años | `2.14%` | `-1 pb` | `-11 pb` | `Compensación por inflación exigida a 5 años` |
| Inflación implícita a 10 años | `2.13%` | `0 pb` | `-7 pb` | `Compensación por inflación exigida a 10 años` |
| Inflación implícita 5 años dentro de 5 años | `2.12%` | `+1 pb` | `-3 pb` | `Expectativa de inflación de largo plazo` |

`CLAVE DE LECTURA`: `Inflación implícita = rendimiento nominal − rendimiento real. La medida 5 años dentro de 5 años reduce parte del ruido del ciclo inmediato.`

**TREASURY A 10 AÑOS — DESCOMPOSICIÓN DEL MOVIMIENTO**

| Campo | Valor literal |
|---|---|
| DESCOMPOSICIÓN | `No habilitada por los controles de calidad/frescura del motor validado.` |
| CALIDAD DE IDENTIDAD | `ALINEADO` |
| ACTUALIZACIÓN | `DATOS ATRASADOS` |
| DATOS NECESARIOS | `Disponibles, pero la atribución está congelada` |
| DIFERENCIA ARITMÉTICA | `0.00 pb` |
| DOMINANCIA MECÁNICA | `NO SE EMITE` |
| ECUACIÓN | `No se publica una atribución cuando los controles no la habilitan.` |

`PANEL 1 · MAPA ACTUAL · Evidencia cuantitativa y descomposición mecánica; sin predicción de precio.`
