# Riesgo y crédito — Risk Learning · CORI · RRP

- **Fecha y hora de extracción:** 2026-12-16, 18:22 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo / temporalidad por indicador:**
  - Risk Learning Dashboard v9.0: **SPY · 1W** (temporalidad exigida, VÁLIDA)
  - CORI v2.0: **SPY · 1W** (gate cumplido, VALIDATED)
  - Real Rates Panel (RRP): **SPY · 1D**
- **Método de extracción:** lectura directa del texto literal de las celdas en el modelo del estudio (`graphics()._primitivesCollection.dwgtablecells`). Sin OCR, sin capturas de pantalla.
- **Anomalías:** RRP materializó únicamente el **PANEL 1 DE 3** (lectura esperable y documentada). Risk Learning y CORI están en **semana WIP** (miércoles): scores provisionales hasta el cierre semanal. 0 estudios en `isFailed`.

---

## 1. Risk Learning Dashboard v9.0 — SPY 1W

*(versión completa: `v9.0 E8A-R P02-F1 FRESH-F1.2 G5-F1.3R3 G6-F1 TR01-F1 GOV-F1 — Percentile Only`)*
**2 tablas · 254 celdas**

### Tabla principal

| Campo | Valor | Detalle | Extra |
|---|---|---|---|
| RISK LEARNING | DASHBOARD | v9.0 P02-F1/FRESH-F1.2/G5-F1.3R3/G6-F1/TR01-F1/GOV-F1 | SPY |
| TEMPORALIDAD | 1W | WEEKLY ONLY | **VÁLIDA** |
| ESTADO SEMANAL | **SEMANA WIP** | Scores provisionales | hasta cierre semanal |
| CALIDAD DATOS | **DATA OK** | 4 fuentes controladas · FF informativo | Fuentes monitorizadas dentro de tolerancia |
| FRESCURA | **MIXTO · 3 FUENTES** | Snapshot 1W pendiente | HY OAS, IG OAS, SOFR |
| CONFIABILIDAD | **FUENTES MIXTAS** | Snapshot 1W aún no incorpora: HY OAS, IG OAS, SOFR. | WIP |

#### Bloques

| | CREDIT HEALTH | SYS. LIQUIDITY | TRANSMISSION |
|---|---|---|---|
| **Score WIP** | **9.2 ↑** | **3.8 ↓** | **100 →** |
| Comp. 1 | HY Spread: 3.8 · OK · SNAPSHOT 1W · DIARIO MÁS NUEVO | STLFSI4: -0.22 · OK | HYG-LQD: 0.55 |
| Comp. 2 | IG Spread: 0.99 · OK · SNAPSHOT 1W · DIARIO MÁS NUEVO | SOFR: 4.13 · OK · SNAPSHOT 1W · DIARIO MÁS NUEVO | HYG-KBE: 0.36 |
| Comp. 3 | HYG Mom: -0.33% | SOFR-FF: 0.127 · OK · SNAPSHOT 1W · DIARIO MÁS NUEVO | HYG-SPY: 0.39 |
| Comp. 4 | HYG: 76.08 · OK | FEDFUNDS: 3.88 · SIN CAMBIO 10W · INFO | LQD/KBE/SPY: 103.7/56.1/696.2 |
| Semana -1 | 7.7 | 16 | 100 |
| Semana -2 | 5.8 | 2.8 | 100 |
| Semana -4 | 14.2 | 64 | 100 |
| NETO 4W (↑ mejora · ↓ deterioro) | C -5 · ESTABLE | L -60.3 · SEVERO | T 0 · ESTABLE |
| VECTOR 2W (↑ mejora · ↓ deterioro) | C +3.5 · ESTABLE | L +1 · ESTABLE | T 0 · ESTABLE |
| COHERENCIA 4W vs 2W | COHERENTE | COHERENTE | COHERENTE |
| LECTURA | Crédito crítico | Liquidez crítica · 4W deterioro severo | Sin contagio |

| Campo | Valor |
|---|---|
| **OVERALL** | **23.8** — ↓ EMPEORANDO — W-4 42.3 \| O -18.5 · SEVERO |
| **ESLABÓN DÉBIL** | BLOQUE CRÍTICO: LIQUIDITY 3.8 · CRÍTICO · Score 3.8 |
| **RÉGIMEN** | CONFIRMADO: **STRESSED** · WIP: **STRESSED** · SIN CAMBIO PENDIENTE |
| **ACCIÓN** | Estrés confirmado. Reducir exposición y evitar nuevas incorporaciones de riesgo. Fuentes mixtas: el snapshot 1W aún no incorpora HY OAS, IG OAS, SOFR. Lectura provisional hasta el cierre semanal. |

### Tabla 2 — 🔬 PANEL DE DIAGNÓSTICO (1W ONLY · 453 sem)

**A · ESTADO ACTUAL**

| | valor | pos. en rango hist. |
|---|---|---|
| Credit | 9.2 | 9% [0-99] |
| Liquidity | 3.8 | 4% [0-98] |
| Transmission | 100 | 100% [19-100] |
| Overall | 23.8 | 16% [10-95] |

**B · CALIBRACIÓN · VENTANA -2/+4**

| Evento | Overall mínimo · fecha | peor régimen · cobertura |
|---|---|---|
| CAL · COVID 03/2020 | 9.8 · 16/03/20 | CONTAGION · 7/7 · COMPLETA |
| ↳ C/L/T mínimos | 0/17.3/19.5 | LAT -1W · ESTRÉS 6W |
| CAL · SVB 03/2023 | 30.3 · 20/03/23 | STRESSED · 7/7 · COMPLETA · CALIDAD 4W |
| ↳ C/L/T mínimos | 18.8/11.3/98.9 | LAT +3W · ESTRÉS 2W |
| CAL · Carry 08/2024 | 29.1 · 05/08/24 | STRESSED · 7/7 · COMPLETA |
| ↳ C/L/T mínimos | 38.5/1.5/100 | LAT -2W · ESTRÉS 3W |

**C · VALIDACIÓN RESERVADA** (no recalibrar con estos eventos)

| Evento | Overall mínimo · fecha | régimen · cobertura |
|---|---|---|
| VAL · Repo 09/2019 | 46 · 07/10/19 | TRANSITION · 7/7 · COMPLETA |
| ↳ C/L/T mínimos | 29.4/36.8/100 | LAT -2W · ESTRÉS 0W |
| VAL · Tightening 06/2022 | 17.2 · 27/06/22 | STRESSED · 7/7 · COMPLETA |
| ↳ C/L/T mínimos | 0.4/0/80.3 | LAT -2W · ESTRÉS 7W |

**D · DISTRIBUCIÓN Y DURACIÓN**

| Régimen | semanas · entradas | media / máx. / actual |
|---|---|---|
| CALM · 43% | 195W · 19 ent. | 10.3W / 45W / 0W |
| TRANSITION · 24.1% | 109W · 25 ent. | 4.4W / 16W / 0W |
| STRESSED · 30.9% | 140W · 17 ent. | 8.1W / 52W / **10W** |
| CONTAGION · 2% | 9W · 1 ent. | 9W / 9W / 0W |
| Cambios confirmados | 61 | 7/año · 453W |

**E · EPISODIOS DE ESTRÉS · 8W**

| | resueltos / pendientes | confirmación SPY/HYG/KBE |
|---|---|---|
| Episodios totales | 13 · 13/0 | Confirmados 76.9% |
| Resultado | Ant. 3 · Coinc. 7 | Sin confirmación 3 |
| CONTAGION resuelto | 1 | Sin confirmación 0 |
| Latencia media | 1.2W | 0W = coincidente |
| DD medio posterior | SPY 4.9% · HYG 2.2% | KBE 5.8% |
| Episodio activo | **SIN EPISODIO ACTIVO** | — |

**F · VALIDACIÓN FORWARD** (desde 20/07/2026 · referencia G7)

| | | |
|---|---|---|
| Cobertura efectiva | MODELO 2019+ | SOFR + warm-up limitan historia |
| Freeze | 20/07/2026 | No recalibrar con datos posteriores |
| Semanas forward | 21 | cerradas y operativas |
| Episodios forward | 1 · 1/0 | Confirmados 100% · Sin conf. 0 |
| Configuración | REFERENCIA G7/PCTL | Forward comparable |

**G · CALIDAD DE DATOS**

| | estado | sin cambio observado |
|---|---|---|
| Calidad consolidada | DATA OK | Fuentes monitorizadas dentro de tolerancia |
| Contadores FRED | 0/4 flags | HY 0W \| IG 0W \| STL 0W \| SOFR 0W \| FF 10W |
| Corr. blend rango | 0.44 | hoy \| hist [0.11, 0.93] |
| Trans. z\|lvl | z=-1.48 | level=0 z_str=0 |

**H · SENSIBILIDAD PESOS**

| | Overall | régimen / escenario |
|---|---|---|
| Base | 23.8 | STRESSED |
| Rango local | 17.7–29.8 | Δ 12.2 \| ±0.10 |
| Peor escenario | 17.7 | TRANSMISSION -0.10 → STRESSED |
| Mejor escenario | 29.8 | TRANSMISSION +0.10 → STRESSED |
| Veredicto local | OK | ROBUSTEZ LOCAL OK |

**I · GOBERNANZA FORWARD** (RL-01 / RL-02 · REGLAS NO OPTIMIZABLES)

| | | |
|---|---|---|
| Modelo congelado | 20/07/2026 | PARÁMETROS FORWARD · NO RECALIBRAR |
| Validación reservada | REPO 09/2019 | NO AJUSTAR PESOS, FUENTES NI UMBRALES |
| Cobertura histórica | MODELO 2019+ | 2008 SIN COBERTURA · PROXY NO AUTORIZADO |
| Estado forward | EPISODIOS RESUELTOS | 1 resueltos · confirmación 100% |
| Layout diagnóstico | UNIFICADO · RECOMENDADO | P-02 + Frescura comparten panel auxiliar |

### Serie ploteada (última barra)

`n = 400` · timestamp 1797258600 · Overall 23.765624999999996 · Credit 9.230769230769226 · Liquidity 3.75 · Transmission 100 · umbrales 65 / 50 / 35

---

## 2. CORI v2.0 — Capitulation / Oversold Regime Index — SPY 1W

**2 tablas · 101 celdas**

### Tabla principal

| Campo | Valor | Estado |
|---|---|---|
| CORI v2.0 — PRODUCTION · OFFICIAL CAPITULATION / OVERSOLD | **41.3%** | **NORMAL** |
| DOMAIN | SPY · 1W | VALIDATED |
| LIVE / PROVISIONAL | 47.2% | PROVISIONAL |
| LAST WEEKLY CLOSE | 41.3% | NORMAL |
| WEEKLY CLOSE DATE | 2026-12-11 | Coverage 14/14 |
| WEEKLY DRIFT | +5,9 puntos | OPEN WEEK |
| THRESHOLDS (EFFECTIVE) | W 56,25 / D 64,58 | OK |
| Operational alerts | DISABLED | Manual enable required |

**CATEGORY (LIVE)**

| Categoría | SCORE / DATA | STATUS |
|---|---|---|
| Macroeconomic | 63% (4/4) | RISK |
| Technical Analysis | 58% (4/4) | NEUTRAL |
| Market Sentiment | 38% (2/2) | CAUTIOUS |
| Market Breadth | 100% (4/4) | DETERIORATING |
| Data Coverage | 14/14 | FULL |
| Feed freshness | LIVE | Usable 8/8 · stale 0 · unknown 0 |
| Contrarian read | No stress | Risk-on regime |

**INDICATOR (LIVE)**

| Indicador | VALUE | SIGNAL |
|---|---|---|
| Yield Curve (10Y−2Y) | 0.14% | NORMAL |
| High Yield OAS | 3.91% | ELEVATED |
| Price vs SMA(200W) | 19.2% | ABOVE |
| MACD Local / HTF | L -6.08 / M 53.93 | L:BEAR / M:BEAR |
| Volatility Index | 23.8 | ELEVATED |
| Drawdown vs 252W High | -10.6% | MINIMAL |
| A/D Ratio — NYSE · CORI 1W | 19% | WEAK |
| McClellan — NYSE · CORI 1W | -75 | BEARISH |
| New Highs/Lows — NYSE · CORI 1W | 4% | DETERIORATING |
| RSI (14-period) | 39.6 | NEUTRAL |

### Tabla 2 — LECTURA EN LENGUAJE SIMPLE

**NIVELES CALIBRADOS**
> Advertencia: 56,25% a menos de 64,58%. Peligro: desde 64,58%.
> Válido solo para SPY semanal, cobertura mínima 13/14 y datos dentro de calendario.
> El lavado confirmado es una condición externa al indicador; CORI no la calcula.

**ESTADO CONFIRMADO**
> El último cierre semanal mantiene al mercado en un régimen normal.
> No se observa una combinación amplia de estrés entre crédito, precio, volatilidad, sentimiento y amplitud.

**ORIGEN DE LA TENSIÓN**
> La mayor presión proviene de «Macroeconomía», con 63%.
> Esto refleja presión en variables macroeconómicas y de liquidez.
> En segundo lugar aparece «Análisis técnico», con 58%.
> «Sentimiento del mercado» aporta 50%; «Amplitud del mercado» registra 38%.

**FACTORES DE CONTENCIÓN**
> La contención es parcial.
> El precio continúa por encima de su media de largo plazo.
> Las áreas sin respaldo deben vigilarse.

**EVOLUCIÓN RECIENTE**
> Frente a cuatro semanas atrás, el índice de tensión aumentó 12,15 puntos.
> Subió en 3 de 4 transiciones semanales y bajó en 0.
> La dirección es predominantemente ascendente, aunque no fue continua.
> Este movimiento describe la evolución del estrés; no predice el precio.
> La semana abierta permanece provisionalmente en régimen normal (47,22%).
> El régimen confirmado no cambia hasta el cierre semanal.

**DISTANCIA AL PRÓXIMO RÉGIMEN**
> El último cierre confirmado permanece lejos de Advertencia: 14,93 puntos.
> Sería necesario un deterioro mucho más amplio para cambiar el régimen confirmado.

**VEREDICTO**
> El mercado permanece en un régimen normal; no hay evidencia de capitulación.
> El último cierre confirmado permanece lejos de Advertencia.
> La tensión reciente está aumentando, aunque el movimiento no fue continuo.
> Presión principal: «Macroeconomía».
> Contención parcial: deben vigilarse las áreas sin respaldo.
> Semana abierta: continúa provisionalmente en régimen normal; falta el cierre semanal.

**ALCANCE DEL MODELO**
> Indicador coincidente y descriptivo, no predictivo.
> CORI reemplaza oficialmente al anterior panel Oversold/Capitulación.
> No existe un segundo panel separado para esa función.
> El umbral de despliegue del 40% pertenecía al panel anterior. Un estudio sobre 935 cierres semanales no demostró continuidad de escala con CORI v2.
> La referencia fue retirada y no existe un equivalente operativo autorizado.
> El lavado confirmado pertenece al protocolo externo y no es calculado por CORI.
> Amplitud NYSE evaluada dentro del contexto semanal de CORI.
> No sustituye el gatillo diario de amplitud NYSE del semáforo.
> No identifica techos o suelos ni garantiza reversiones.
> Validado exclusivamente para SPY en temporalidad semanal.

> **Nota de inconsistencia interna del panel:** la tabla de categorías publica Market Sentiment 38% y Market Breadth 100%, mientras que el bloque narrativo «ORIGEN DE LA TENSIÓN» dice «Sentimiento del mercado» 50% y «Amplitud del mercado» 38%. Ambas lecturas se transcriben tal como el indicador las emite.

### Serie ploteada (última barra)

`n = 400` · timestamp 1797258600 · cierre confirmado 41.31944444444444 · live 47.22222222222222 · umbrales 56.25 / 64.58

---

## 3. Real Rates Panel — RRP v1.2-dev · N3.0 Narrative Panels — SPY 1D

**1 tabla materializada · 140 celdas · PARTE 1 DE 3** (las partes 2 y 3 no se materializan — lectura esperable)

**PANEL DE TASAS REALES (TIPS) — MAPA ACTUAL**
*PARTE 1 DE 3 · ¿DÓNDE ESTAMOS? · Tasas de interés reales, inflación implícita y Treasury a 10 años*
**CIERRE CONFIRMADO · 2026-12-14 · DATOS ATRASADOS**

### QUÉ MIDE ESTE PANEL

- **PROPÓSITO:** Mide la curva de tasas de interés reales de los TIPS de EE. UU., la inflación implícita del mercado y cómo ambos componentes explican el movimiento del Treasury nominal a 10 años.
- **LECTURA:** Los TIPS son bonos del Tesoro protegidos contra inflación. Su rendimiento permite observar la tasa real que exige el mercado, separada de la compensación por inflación implícita.

### TASAS DE INTERÉS REALES — CURVA TIPS

| VENCIMIENTO | NIVEL | CAMBIO 5 OBS. | CAMBIO 20 OBS. | INTERPRETACIÓN |
|---|---|---|---|---|
| Tasa real a 5 años | 2.63% | -10 pb | -5 pb | Tasa real positiva |
| Tasa real a 10 años | 2.78% | -11 pb | -13 pb | Tasa real positiva |
| Tasa real a 30 años | 3.15% | -9 pb | -13 pb | Tasa real positiva |

- **PENDIENTE:** 10 años − 5 años: +15 pb · 30 años − 5 años: +52 pb
- **CRUCE DE CERO 10 AÑOS:** CRUCE DE CERO AL ALZA · 2022-04-29

### EXPECTATIVAS DE INFLACIÓN IMPLÍCITAS EN EL MERCADO

| MEDIDA | NIVEL | CAMBIO 5 OBS. | CAMBIO 20 OBS. | QUÉ REPRESENTA |
|---|---|---|---|---|
| Inflación implícita a 5 años | 2.07% | -4 pb | -23 pb | Compensación por inflación exigida a 5 años |
| Inflación implícita a 10 años | 2.08% | -4 pb | -16 pb | Compensación por inflación exigida a 10 años |
| Inflación implícita 5 años dentro de 5 años | 2.09% | -4 pb | -9 pb | Expectativa de inflación de largo plazo |

*CLAVE DE LECTURA: Inflación implícita = rendimiento nominal − rendimiento real. La medida 5 años dentro de 5 años reduce parte del ruido del ciclo inmediato.*

### TREASURY A 10 AÑOS — DESCOMPOSICIÓN DEL MOVIMIENTO

| Campo | Valor |
|---|---|
| DESCOMPOSICIÓN | **No habilitada por los controles de calidad/frescura del motor validado.** |
| CALIDAD DE IDENTIDAD | ALINEADO |
| ACTUALIZACIÓN | **DATOS ATRASADOS** |
| DATOS NECESARIOS | Disponibles, pero la atribución está congelada |
| DIFERENCIA ARITMÉTICA | 0.00 pb |
| DOMINANCIA MECÁNICA | **NO SE EMITE** |
| ECUACIÓN | No se publica una atribución cuando los controles no la habilitan. |

*PANEL 1 · MAPA ACTUAL · Evidencia cuantitativa y descomposición mecánica; sin predicción de precio.*

### Serie ploteada (última barra)

`n = 400` · timestamp 1797431400 · valor 0
