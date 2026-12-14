# Régimen macro — MRI · FCI · DXY Macro Narrator

Fecha y hora de extracción: 2026-11-25 18:23 (UTC-3)

Símbolo / temporalidad por indicador:

Macro Regime Indicator (MRI) — SPY · 1W

Financial Conditions Index v3.1 (FCI) — SPY · 1W

DXY Macro Narrator v4.2.8.1 — SPY · 1D

Método de extracción: lectura literal del modelo del estudio en TradingView (graphics()._primitivesCollection.dwgtablecells → _primitivesDataById), complementada con los valores de las series ploteadas (study.data()._items). Sin OCR ni capturas.

Anomalías: ninguna en este grupo. 0 estudios en isFailed. Al abrir el layout había 1 pane maximizado (estado heredado); se restauró a 0 antes de extraer. Nota: MRI y FCI son semanales y la barra en curso es WIP (miércoles).

## 1. Macro Regime Indicator (MRI) — SPY 1W

Estado: barra semanal en curso → lectura live / no confirmada (WIP). Tabla única, 36 celdas. Transcripción literal:

|  |  |
|---|---|
| ▌ RÉGIMEN ACTUAL |  |
| SLOWDOWN | Score -38.6 · EMA3 |
| TF 1W · Desde NEUTRAL → SLOWDOWN hace 1W · live/no confirmado · Timeframe óptimo · W/M |  |
| CONF 86% HIGH | HEALTH 62.8/100 HEALTHY · AMPLITUD 2/5 ANGOSTA · FRESH LIVE · COB 100% · BANDA -50 / -30 |
| Weak breadth | BIAS RISK-OFF CAUTIOUS · Info only (info only) |
| VECTOR RAW | ↓↓ RAW DETERIORANDO · EMA DETERIORANDO — <1W — break SLOWDOWN FLOOR → CONTRACTION — rate RAW -7.03/W · EMA -5.14/W |
| DIV FIN/REAL | 20.2 LEVE ADELANTO — 2Y–10Y 21.6 bps · obs 25-nov — CPI oct-26 · 3.9% YoY pen -24.7 ⚠ |
| PERSIST 8/2 W CONFIRMED | DUR AVG 8W / avg 14W MID — PROXY W SLOWDOWN / SMOOTH SLOWDOWN — TREND CONFIRMED |
| CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2 |  |

Series ploteadas (última barra, ts 1795444200): [null, null, null, null, -38.59997593038786, 4, -48.17311187965664, null, null, 5, 28, 0, 4, null, null, null, null, null, 0, 0, 0, 0, 0, 0, 0, 0] — n = 400 barras. Lecturas identificables: score EMA3 -38.60, score RAW -48.17.

## 2. Financial Conditions Index v3.1 — Producción Final — SPY 1W

Estado: LIVE · COMPLETA. Semanal → barra en curso (WIP). Tabla única, 34 celdas. Transcripción literal:

LECTURA FCI

LIVE · COMPLETA — "Condiciones tensas; domina Equity. Tendencia: deterioro en el margen, mayoria de frentes cediendo."

RAZONES — que esta empujando el indice y hacia donde va

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▲ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se comprimen, relajando las condiciones. |
| ▲ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad cede, relajando las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

CONTEXTO — que tan inusual es este nivel y cuanto lleva

| Campo | Valor |
|---|---|
| Nivel | FCI -0.91 ▼ — percentil 18: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva 6 barras (reciente) |
| Frescura | Data as of 2026-11-18 · Fuentes LIVE · Curva 2026-11-18; Credito 2026-11-18 · D-1 normal; Vol 2026-11-19; DXY 2026-11-18 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |

| Campo | Valor |
|---|---|
| REGIMEN | RESTRICTIVO · deteriorando |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |
| (nota) | Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos. |
| (nota) | FCI = termometro de contexto, no senial de entrada/salida. |

Series ploteadas (última barra, ts 1795444200): [609244143, -0.9134126130493706, 4283454447, -0.7067755243536826, -0.2237385013227054, -0.1552340451452307, -0.1162611850596306, -0.12343808773699172, 0, 0, 0, 0, 0] — n = 400. FCI = -0.9134; segunda serie -0.7068; contribuciones -0.2237 / -0.1552 / -0.1163 / -0.1234.

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

Estado: 🟢 LIVE. Leído en diario (único TF válido; en semanal muestra banda STALE permanente). 169 celdas en 4 tablas. Transcripción literal:

### Tabla 1 — DXY DIARIO CONTEXT (🟢 LIVE)

| Campo | Valor |
|---|---|
| USD STRENGTH | FUERTE |
| Distancia / Z | +3.89 pts · +1.08σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.08 |
| Tendencia | CONTRACCION |
| VIX | 26.37 ALERTA · 2026-11-24 |
| Bandas σ | ±1σ +3.6 · ±2σ +7.21 |
| Media (252) | 97.27 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-24 |
| DATA AS OF | FX 2026-11-24 · DXY 2026-11-24 · VIX 2026-11-24 |
| (nota) | Fuentes alineadas con el último período confirmado |

### Tabla 22 — Contribución por par (🟢 LIVE · 2026-11-24)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +52% | ↑ | ✗ | ✗ | █▇▇▁▇ |
| CNY | ░░███░░░░░ | -34% | ↓ | ✗ | ✗ | ▃▃█▁▁ |
| CAD | ░░░░░█░░░░ | +9% | ↑ | ✓ | ✓ | ▅▆▆█▁ |
| JPY | ░░░░░░░░░░ | +3% | ↑ | ✓ | ✓ | ▆█▁▄▅ |
| GBP | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | █▄▄▁▆ |
| AUD | ░░░░░░░░░░ | -2% | ↔ | ✗ | ✗ | █▄▁▂▃ |

Pie: SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### Tabla 87 — Setups tácticos (ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK)

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0965 | 1.1102 | 1.0759 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6639 | 0.6745 | 0.6481 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.3114 | 1.3273 | 1.2876 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↓ SHORT | 6.6635 | 6.6782 | 6.6414 | 1.5:1 | ✅ ACTIVO | CONFLICTO |
| USD/CAD | ↑ LONG | 1.4269 | 1.4136 | 1.4469 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 159.25 | 161.06 | 156.53 | 1.5:1 | ⏳ ESPERA | NEUTRO |

Pie: ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-11-24 · DXY 2026-11-24 · VIX 2026-11-24

### Tabla 152 — 📊 LECTURA DEL DÓLAR — DIARIO (🟢 LIVE · FX 2026-11-24)

🟢 SITUACIÓN — Dist +3.89 pts | Z +1.08σ 🔵 POR QUÉ — Líder EUR +52% | MACD +0.08 🟡 EXTENSIÓN — 1σ 3.6 pts | 2σ 7.21 pts

El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD. El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas. La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR — Z +1.08σ | SIGNIFICATIVO ⏱ HORIZONTE — DIARIO | Tendencia CONTRACCION 🟡 RÉGIMEN — VIX 26.37 | ALERTA | 2026-11-24

El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule. En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE. VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

🟢 CONCLUSIÓN: "Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime." Líder: EUR (+52%) | Impulso MACD: +0.08 | Tendencia: CONTRACCION | DXY oficial: ✓ confirma

🟢 CONFIRMACIÓN PARCIAL · Confirmación sobre índice custom — RSI14 53 · MACD-hist +0.08 · ADX 19 (rango) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-11-24 · DXY 2026-11-24 · VIX 2026-11-24

Series ploteadas (última barra, ts 1795617000): [101.16257328292755, 97.27147616859754, 100.87544796896566, 93.66750436822943, 104.47941976933377, 90.06353256786132, 0, 0, 0, 0] — n = 400. Índice custom 101.163; media(252) 97.271; bandas 100.875 / 93.668 / 104.479 / 90.064.
