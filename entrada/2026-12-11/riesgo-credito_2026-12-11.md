# Riesgo y crédito — Risk Learning · CORI · RRP

**Fecha y hora de extracción:** 2026-12-11, 18:22 (UTC-3)
**Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)

| Indicador | Símbolo | Temporalidad |
|---|---|---|
| Risk Learning Dashboard v9.0 | SPY | 1W |
| CORI v2.0 | SPY | 1W |
| Real Rates Panel — RRP v1.2-dev | SPY | 1D |

**Método de extracción:** lectura directa del modelo del estudio en TradingView (`graphics()._primitivesCollection.dwgtablecells` → `tableCells._primitivesDataById`), transcripción literal de celdas. Sin OCR, sin capturas de pantalla.

**Anomalías:** ninguna de tarea. 0 estudios en `isFailed`. Lecturas esperables declaradas por los propios indicadores: Risk Learning en **SEMANA WIP** con scores provisionales y frescura **MIXTO · 3 FUENTES**; CORI con semana abierta **PROVISIONAL**; RRP materializa solo **PARTE 1 DE 3** y reporta **DATOS ATRASADOS** con la descomposición del 10Y **no habilitada**. Restauración final a SPY 1W verificada.

---

## 1. Risk Learning Dashboard v9.0 — SPY · 1W

> Versión completa: `v9.0 E8A-R P02-F1 FRESH-F1.2 G5-F1.3R3 G6-F1 TR01-F1 GOV-F1 — Percentile Only`

### Encabezado
| Campo | Valor | Detalle | Detalle 2 |
|---|---|---|---|
| RISK LEARNING | DASHBOARD | v9.0 P02-F1/FRESH-F1.2/G5-F1.3R3/G6-F1/TR01-F1/GOV-F1 | SPY |
| TEMPORALIDAD | 1W | WEEKLY ONLY | **VÁLIDA** |
| ESTADO SEMANAL | **SEMANA WIP** | Scores provisionales | hasta cierre semanal |
| CALIDAD DATOS | **DATA OK** | 4 fuentes controladas · FF informativo | Fuentes monitorizadas dentro de tolerancia |
| FRESCURA | **MIXTO · 3 FUENTES** | Snapshot 1W pendiente | HY OAS, IG OAS, SOFR |
| CONFIABILIDAD | **FUENTES MIXTAS** | Snapshot 1W aún no incorpora: HY OAS, IG OAS, SOFR. | WIP |

### Bloques
| | CREDIT HEALTH | SYS. LIQUIDITY | TRANSMISSION |
|---|---|---|---|
| **Score WIP** | **7.7 ↑** | **16 ↑** | **100 →** |
| Comp. 1 | HY Spread: 3.55 · OK · SNAPSHOT 1W · DIARIO MÁS NUEVO | STLFSI4: -0.45 · OK | HYG-LQD: 0.54 |
| Comp. 2 | IG Spread: 0.94 · OK · SNAPSHOT 1W · DIARIO MÁS NUEVO | SOFR: 3.91 · OK · SNAPSHOT 1W · DIARIO MÁS NUEVO | HYG-KBE: 0.39 |
| Comp. 3 | HYG Mom: -1.07% | SOFR-FF: 0.057 · OK · SNAPSHOT 1W · DIARIO MÁS NUEVO | HYG-SPY: 0.41 |
| Comp. 4 | HYG: 76.12 · OK | FEDFUNDS: 3.88 · SIN CAMBIO 9W · INFO | LQD/KBE/SPY: 103.8/57.8/705.3 |
| Semana -1 | 5.8 | 2.8 | 100 |
| Semana -2 | 4.2 | 6.3 | 100 |
| Semana -4 | 14.2 | 22.6 | 100 |
| NETO 4W (↑ mejora · ↓ deterioro) | C -6.5 · ESTABLE | L -6.6 · ESTABLE | T 0 · ESTABLE |
| VECTOR 2W (↑ mejora · ↓ deterioro) | C +3.5 · ESTABLE | L +9.7 · MEJORA | T 0 · ESTABLE |
| COHERENCIA 4W vs 2W | COHERENTE | MEJORA RECIENTE | COHERENTE |
| LECTURA | Crédito crítico | Liquidez crítica · 2W mejora · MEJORA RECIENTE | Sin contagio |

- **OVERALL:** **27.6** — ↑ MEJORANDO — W-4 32.9 | O -5.3 · ESTABLE
- **ESLABÓN DÉBIL:** BLOQUE CRÍTICO: CREDIT 7.7 · CRÍTICO — CRÍTICO — Score 7.7
- **RÉGIMEN:** **CONFIRMADO: STRESSED** | WIP: STRESSED | SIN CAMBIO PENDIENTE
- **ACCIÓN:** Estrés confirmado. Reducir exposición y evitar nuevas incorporaciones de riesgo. Fuentes mixtas: el snapshot 1W aún no incorpora HY OAS, IG OAS, SOFR. Lectura provisional hasta el cierre semanal.

### 🔬 Panel de diagnóstico (1W ONLY · 452 sem)

**A · Estado actual**
| | valor | pos. en rango hist. |
|---|---|---|
| Credit | 7.7 | 8% [0-99] |
| Liquidity | 16 | 16% [0-98] |
| Transmission | 100 | 100% [19-100] |
| Overall | 27.6 | 21% [10-95] |

**B · Calibración · ventana -2/+4**
| | Overall mínimo · fecha | peor régimen · cobertura |
|---|---|---|
| CAL · COVID 03/2020 | 9.8 · 16/03/20 | CONTAGION · 7/7 · COMPLETA |
| ↳ C/L/T mínimos | 0/17.3/19.5 | LAT -1W · ESTRÉS 6W |
| CAL · SVB 03/2023 | 30.3 · 20/03/23 | STRESSED · 7/7 · COMPLETA · CALIDAD 4W |
| ↳ C/L/T mínimos | 18.8/11.3/98.9 | LAT +3W · ESTRÉS 2W |
| CAL · Carry 08/2024 | 29.1 · 05/08/24 | STRESSED · 7/7 · COMPLETA |
| ↳ C/L/T mínimos | 38.5/1.5/100 | LAT -2W · ESTRÉS 3W |

**C · Validación reservada** (no recalibrar con estos eventos)
| | Overall mínimo · fecha | régimen · cobertura |
|---|---|---|
| VAL · Repo 09/2019 | 46 · 07/10/19 | TRANSITION · 7/7 · COMPLETA |
| ↳ C/L/T mínimos | 29.4/36.8/100 | LAT -2W · ESTRÉS 0W |
| VAL · Tightening 06/2022 | 17.2 · 27/06/22 | STRESSED · 7/7 · COMPLETA |
| ↳ C/L/T mínimos | 0.4/0/80.3 | LAT -2W · ESTRÉS 7W |

**D · Distribución y duración**
| Régimen | semanas · entradas | media / máx. / actual |
|---|---|---|
| CALM · 43.1% | 195W · 19 ent. | 10.3W / 45W / 0W |
| TRANSITION · 24.1% | 109W · 25 ent. | 4.4W / 16W / 0W |
| STRESSED · 30.8% | 139W · 17 ent. | 8.1W / 52W / **9W** |
| CONTAGION · 2% | 9W · 1 ent. | 9W / 9W / 0W |
| Cambios confirmados | 61 | 7/año · 452W |

**E · Episodios de estrés · 8W**
| | resueltos / pendientes | confirmación SPY/HYG/KBE |
|---|---|---|
| Episodios totales | 13 · 13/0 | Confirmados 76.9% |
| Resultado | Ant. 3 · Coinc. 7 | Sin confirmación 3 |
| CONTAGION resuelto | 1 | Sin confirmación 0 |
| Latencia media | 1.2W | 0W = coincidente |
| DD medio posterior | SPY 4.9% · HYG 2.2% | KBE 5.8% |
| Episodio activo | **SIN EPISODIO ACTIVO** | — |

**F · Validación forward** (desde 20/07/2026 · referencia G7)
| | | |
|---|---|---|
| Cobertura efectiva | MODELO 2019+ | SOFR + warm-up limitan historia |
| Freeze | 20/07/2026 | No recalibrar con datos posteriores |
| Semanas forward | 20 | cerradas y operativas |
| Episodios forward | 1 · 1/0 | Confirmados 100% · Sin conf. 0 |
| Configuración | REFERENCIA G7/PCTL | Forward comparable |

**G · Calidad de datos**
| | estado | sin cambio observado |
|---|---|---|
| Calidad consolidada | DATA OK | Fuentes monitorizadas dentro de tolerancia |
| Contadores FRED | 0/4 flags | HY 0W | IG 0W | STL 0W | SOFR 0W | FF 9W |
| Corr. blend rango | 0.46 | hoy | hist [0.11, 0.93] |
| Trans. z|lvl | z=-1.43 | level=0 z_str=0 |

**H · Sensibilidad pesos**
| | Overall | régimen / escenario |
|---|---|---|
| Base | 27.6 | STRESSED |
| Rango local | 21.8–33.3 | Δ 11.5 | ±0.10 |
| Peor escenario | 21.8 | TRANSMISSION -0.10 → STRESSED |
| Mejor escenario | 33.3 | TRANSMISSION +0.10 → STRESSED |
| Veredicto local | OK | ROBUSTEZ LOCAL OK |

**I · Gobernanza forward** (RL-01 / RL-02 · REGLAS NO OPTIMIZABLES)
| | | |
|---|---|---|
| Modelo congelado | 20/07/2026 | PARÁMETROS FORWARD · NO RECALIBRAR |
| Validación reservada | REPO 09/2019 | NO AJUSTAR PESOS, FUENTES NI UMBRALES |
| Cobertura histórica | MODELO 2019+ | 2008 SIN COBERTURA · PROXY NO AUTORIZADO |
| Estado forward | EPISODIOS RESUELTOS | 1 resueltos · confirmación 100% |
| Layout diagnóstico | UNIFICADO · RECOMENDADO | P-02 + Frescura comparten panel auxiliar |

**Serie ploteada:** n = 1206 · Overall **27.5736** · Credit **7.6923** · Liquidity **15.9615** · Transmission **100** · umbrales 65 / 50 / 35

---

## 2. CORI v2.0 — Capitulation / Oversold Regime Index · SPY · 1W

### Panel principal
| Campo | Valor | Estado |
|---|---|---|
| CORI v2.0 — PRODUCTION · OFFICIAL CAPITULATION / OVERSOLD | **39.2%** | **NORMAL** |
| DOMAIN | SPY · 1W | VALIDATED |
| LIVE / PROVISIONAL | **46.5%** | PROVISIONAL |
| LAST WEEKLY CLOSE | 39.2% | NORMAL |
| WEEKLY CLOSE DATE | 2026-12-04 | Coverage 14/14 |
| WEEKLY DRIFT | +7,29 puntos | OPEN WEEK |
| THRESHOLDS (EFFECTIVE) | W 56,25 / D 64,58 | OK |
| Operational alerts | DISABLED | Manual enable required |

### Categorías (LIVE)
| Categoría | Score / data | Status |
|---|---|---|
| Macroeconomic | 63% (4/4) | RISK |
| Technical Analysis | 58% (4/4) | NEUTRAL |
| Market Sentiment | 50% (2/2) | CAUTIOUS |
| Market Breadth | 100% (4/4) | DETERIORATING |
| Data Coverage | 14/14 | FULL |
| Feed freshness | LIVE | Usable 8/8 · stale 0 · unknown 0 |
| Contrarian read | No stress | Risk-on regime |

### Indicadores (LIVE)
| Indicador | Valor | Señal |
|---|---|---|
| Yield Curve (10Y−2Y) | 0.14% | NORMAL |
| High Yield OAS | 3.76% | ELEVATED |
| Price vs SMA(200W) | 21.1% | ABOVE |
| MACD Local / HTF | L -3.12 / M 53.93 | L:BEAR / M:BEAR |
| Volatility Index | 26.2 | HIGH |
| Drawdown vs 252W High | -9.4% | MINIMAL |
| A/D Ratio — NYSE · CORI 1W | 10% | WEAK |
| McClellan — NYSE · CORI 1W | -95 | BEARISH |
| New Highs/Lows — NYSE · CORI 1W | 6% | DETERIORATING |
| RSI (14-period) | 41.4 | NEUTRAL |

### Lectura en lenguaje simple
**NIVELES CALIBRADOS** — Advertencia: 56,25% a menos de 64,58%. Peligro: desde 64,58%. Válido solo para SPY semanal, cobertura mínima 13/14 y datos dentro de calendario. El lavado confirmado es una condición externa al indicador; CORI no la calcula.

**ESTADO CONFIRMADO** — El último cierre semanal mantiene al mercado en un régimen normal. No se observa una combinación amplia de estrés entre crédito, precio, volatilidad, sentimiento y amplitud.

**ORIGEN DE LA TENSIÓN** — La mayor presión proviene de «Análisis técnico», con 38%. Esto refleja debilidad en precio, momento o retroceso del índice. «Macroeconomía» y «Sentimiento del mercado» comparten el segundo lugar, con 25% cada una. «Amplitud del mercado» aporta una presión menor, con 13%.

**FACTORES DE CONTENCIÓN** — Varios factores contienen el deterioro. El crédito y la volatilidad permanecen dentro de rangos normales. El precio conserva soporte de largo plazo y la amplitud sigue saludable. El estrés todavía no es generalizado.

**EVOLUCIÓN RECIENTE** — Frente a cuatro semanas atrás, el índice de tensión aumentó 12,15 puntos. Subió en 3 de 4 transiciones semanales y bajó en 0. La dirección es predominantemente ascendente, aunque no fue continua. Este movimiento describe la evolución del estrés; no predice el precio. La semana abierta permanece provisionalmente en régimen normal (46,53%). El régimen confirmado no cambia hasta el cierre semanal.

**DISTANCIA AL PRÓXIMO RÉGIMEN** — El último cierre confirmado permanece lejos de Advertencia: 17,01 puntos. Sería necesario un deterioro mucho más amplio para cambiar el régimen confirmado.

**VEREDICTO** — El mercado permanece en un régimen normal; no hay evidencia de capitulación. El último cierre confirmado permanece lejos de Advertencia. La tensión reciente está aumentando, aunque el movimiento no fue continuo. Presión principal: «Análisis técnico». Contención: varios factores siguen activos; el deterioro no es generalizado. Semana abierta: continúa provisionalmente en régimen normal; falta el cierre semanal.

**ALCANCE DEL MODELO** — Indicador coincidente y descriptivo, no predictivo. CORI reemplaza oficialmente al anterior panel Oversold/Capitulación. No existe un segundo panel separado para esa función. El umbral de despliegue del 40% pertenecía al panel anterior. Un estudio sobre 935 cierres semanales no demostró continuidad de escala con CORI v2. La referencia fue retirada y no existe un equivalente operativo autorizado. El lavado confirmado pertenece al protocolo externo y no es calculado por CORI. Amplitud NYSE evaluada dentro del contexto semanal de CORI. No sustituye el gatillo diario de amplitud NYSE del semáforo. No identifica techos o suelos ni garantiza reversiones. Validado exclusivamente para SPY en temporalidad semanal.

**Serie ploteada:** n = 1206 · cierre confirmado **39.2361** · live **46.5278** · umbrales **56.25 / 64.58**

---

## 3. Real Rates Panel — RRP v1.2-dev · N3.0 Narrative Panels · SPY · 1D

> Solo materializa **PARTE 1 DE 3** (lectura esperable del indicador).
> **CIERRE CONFIRMADO · 2026-12-09 · DATOS ATRASADOS**

### Qué mide este panel
- **PROPÓSITO:** Mide la curva de tasas de interés reales de los TIPS de EE. UU., la inflación implícita del mercado y cómo ambos componentes explican el movimiento del Treasury nominal a 10 años.
- **LECTURA:** Los TIPS son bonos del Tesoro protegidos contra inflación. Su rendimiento permite observar la tasa real que exige el mercado, separada de la compensación por inflación implícita.

### Tasas de interés reales — curva TIPS
| Vencimiento | Nivel | Cambio 5 obs. | Cambio 20 obs. | Interpretación |
|---|---|---|---|---|
| Tasa real a 5 años | 2.64% | -8 pb | +22 pb | Tasa real positiva |
| Tasa real a 10 años | 2.81% | -10 pb | +15 pb | Tasa real positiva |
| Tasa real a 30 años | 3.18% | -10 pb | +10 pb | Tasa real positiva |

- **PENDIENTE:** 10 años − 5 años: +17 pb · 30 años − 5 años: +54 pb
- **CRUCE DE CERO 10 AÑOS:** CRUCE DE CERO AL ALZA · 2022-04-29

### Expectativas de inflación implícitas en el mercado
| Medida | Nivel | Cambio 5 obs. | Cambio 20 obs. | Qué representa |
|---|---|---|---|---|
| Inflación implícita a 5 años | 2.14% | -5 pb | -11 pb | Compensación por inflación exigida a 5 años |
| Inflación implícita a 10 años | 2.11% | -5 pb | -11 pb | Compensación por inflación exigida a 10 años |
| Inflación implícita 5 años dentro de 5 años | 2.08% | -5 pb | -11 pb | Expectativa de inflación de largo plazo |

- **CLAVE DE LECTURA:** Inflación implícita = rendimiento nominal − rendimiento real. La medida 5 años dentro de 5 años reduce parte del ruido del ciclo inmediato.

### Treasury a 10 años — descomposición del movimiento
| Campo | Valor |
|---|---|
| DESCOMPOSICIÓN | **No habilitada por los controles de calidad/frescura del motor validado.** |
| CALIDAD DE IDENTIDAD | ALINEADO |
| ACTUALIZACIÓN | **DATOS ATRASADOS** |
| DATOS NECESARIOS | Disponibles, pero la atribución está congelada |
| DIFERENCIA ARITMÉTICA | 0.00 pb |
| DOMINANCIA MECÁNICA | **NO SE EMITE** |
| ECUACIÓN | No se publica una atribución cuando los controles no la habilitan. |

> PANEL 1 · MAPA ACTUAL · Evidencia cuantitativa y descomposición mecánica; sin predicción de precio.

**Serie ploteada:** n = 703 · último valor 0
