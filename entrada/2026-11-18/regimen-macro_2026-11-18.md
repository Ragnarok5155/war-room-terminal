# Régimen macro — MRI · FCI · DXY Macro Narrator

Fecha de extracción: 2026-11-18 18:22 (UTC-3)

Layout: "Dashboard regimen" (TradingView, chart G20ibDmu)

Símbolo / temporalidad por indicador:

Macro Regime Indicator (MRI) — SPY · 1W

Financial Conditions Index (FCI) v3.1 — SPY · 1W

DXY Macro Narrator v4.2.8.1 — SPY · 1D

Método de extracción: lectura directa del modelo del estudio (graphics()._primitivesCollection.dwgtablecells → _primitivesDataById). Transcripción literal de celdas, sin OCR ni capturas.

Anomalías: ninguna. Los tres paneles materializaron celdas en el primer intento, 0 estudios isFailed.

Nota de estado: hoy es miércoles. Los paneles semanales (MRI, FCI) leen barra en curso (WIP), no cierre semanal final.

## 1. Macro Regime Indicator (MRI) — SPY 1W

128 celdas · 1 tabla. Serie ploteada: n = 400, último valor score -26.9065690186931, EMA -27.470437199761967.

### Régimen actual

| Campo | Valor literal |
|---|---|
| Régimen | NEUTRAL |
| Score | -26.9 · EMA3 |
| TF / transición | TF 1W · Desde RECOVERY → NEUTRAL hace 7W · Timeframe óptimo · W/M |
| Confianza | CONF 17.7% LOW · edge SLOWDOWN |
| Health | HEALTH 55.2/100 FRAGILE |
| Amplitud | AMPLITUD 3/5 SANA |
| Frescura / cobertura / banda | FRESH LIVE · COB 100% · BANDA -30 / 5 |
| Nota de borde | Borderline regime |
| Bias | BIAS NEUTRAL DEFENSIVE · Weakening neutral — info only |

### Vector y divergencia

| Campo | Valor literal |
|---|---|
| VECTOR RAW | ↓↑ RAW FRENANDO · EMA FRENANDO |
| ETA / ruptura | ~2W \| break NEUTRAL FLOOR → SLOWDOWN |
| Tasa | rate RAW -1.67/W · EMA -2.73/W |
| DIV FIN/REAL | 22.8 LEVE ADELANTO |
| Curva | 2Y–10Y 26.4 bps · obs 18-nov |
| CPI | CPI oct-26 · 3.9% YoY pen -24.7 ⚠ |
| PERSIST | 7/2 W CONFIRMED |
| DUR AVG | 7W / avg 14W MID |
| PROXY | W NEUTRAL / SMOOTH NEUTRAL |
| TREND | TREND CONFIRMED |

Pie de versión: CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ¿Por qué? — Componentes

| Componente | Estado | Score | Percentil · ventana |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -42.6 | 3.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | ↗ COMPRIMIDO ⚠ | 19.1 | 3.8% ░░░░░░░░ · 52W · OAS 3.23% |
| Fortaleza DXY | ↘ LEVE − | -11.2 | 53.8% ████░░░░ · 260W · DXY 103.41 |
| Yield Curve | → POSITIVA BAJA · B+ | 5 / A 15 | 51.9% ████░░░░ · 52W |
| Momentum Eco. | ↗ real / SPX OFF · real | R 30.9 / M 30.9 | 42.3% ███░░░░░ · 52W |

Cobertura: Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ¿Qué produce? — Consecuencias de mercado

01 Mercado en modo espera, sin dirección clara — Dispersión de retornos alta. Selección de activos más relevante que dirección macro.

02 Curva y Fed en equilibrio — sin catalizador — Sin momentum claro en ninguna dirección. Alta probabilidad de lateralización prolongada.

03 Divergencia financiero/real baja — sin burbujas — Divergencia Fin/Real en 22.8 — dentro de banda alineada. Sin presión especulativa extrema.

Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### Conclusión — DEGRADADO

NEUTRAL FRÁGIL. El nivel permanece dentro de banda, pero salud, confianza o amplitud no alcanzan confirmación estructural. RAW FRENANDO · EMA FRENANDO. Health 55.2/100 FRAGILE · Conf 17.7% LOW · edge SLOWDOWN · Amplitud 3/5 SANA.

ESCENARIO BASE: Lateralización hasta que salud, confianza y vector se alineen

ESCENARIO RIESGO: Aceleración hacia Slowdown en ~2W

### Plan de acción (Info only · no es asesoramiento financiero)

CONSIDERAR: ✓ Posicionamiento balanceado, sin sesgo fuerte · ✓ Selección sectorial sobre dirección macro · ✓ Revisar vector y amplitud semanalmente

EVITAR: ✗ Apalancamiento direccional sin confirmación · ✗ Ignorar el vector de transición · ✗ Forzar dirección sin catalizador macro

TRIGGER: Si score sale de banda [-30 / 5] → ajustar posición

ETA próximo umbral RAW: ~2W → SLOWDOWN · break NEUTRAL FLOOR · rate RAW -1.67/W · EMA -2.73/W

Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

## 2. Financial Conditions Index v3.1 — Producción Final (SPY 1W)

34 celdas · 1 tabla. Serie ploteada: n = 400, FCI -0.7117288406346595; subcomponentes del último punto: -0.07492544983037314, -0.13566173661074524, -0.27317824606903546, -0.207361181591334, -0.0695777751128319.

### Lectura FCI

LIVE · COMPLETA — Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).

### Razones — que esta empujando el indice y hacia donde va

| Frente | Lectura literal |
|---|---|
| ▼ Equity | Equity con drawdown dentro de su rango habitual — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| → Dolar | Dolar en zona neutral — el dolar permanece estable. |

### Contexto — que tan inusual es este nivel y cuanto lleva

| Campo | Valor literal |
|---|---|
| Nivel | FCI -0.71 ▼ — percentil 21: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva 5 barras (reciente) |
| Frescura | Data as of 2026-11-11 · Fuentes LIVE · Curva 2026-11-11; Credito 2026-11-11 · D-1 normal; Vol 2026-11-12; DXY 2026-11-11 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |

### Régimen

RÉGIMEN: RESTRICTIVO · deteriorando

Riesgo: Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.

Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos. FCI = termometro de contexto, no senial de entrada/salida.

## 3. DXY Macro Narrator v4.2.8.1 (SPY 1D)

169 celdas · 4 tablas. Serie ploteada: n = 400; índice custom 101.72344745848216, media 97.15351896839468, bandas 100.71288121917738 / 93.59415671761198 / 104.27224346996009 / 90.03479446682927.

### Tabla 1 — Contexto diario

| Campo | Valor literal |
|---|---|
| Cabecera | DXY DIARIO CONTEXT · 🟢 LIVE |
| USD STRENGTH | FUERTE |
| Distancia / Z | +4.57 pts · +1.28σ → SIGNIFICATIVO |
| Impulso MACD | ↑ +0.21 |
| Tendencia | CONTRACCION |
| VIX | 25.45 ALERTA · 2026-11-17 |
| Bandas σ | ±1σ +3.56 ±2σ +7.12 |
| Media (252) | 97.15 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-17 |
| DATA AS OF | FX 2026-11-17 · DXY 2026-11-17 · VIX 2026-11-17 — Fuentes alineadas con el último período confirmado |

### Tabla 22 — Contribución por par (2026-11-17, 🟢 LIVE)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +52% | ↑ | ✗ | ✗ | █▅▃▁▁ |
| CNY | ░░███░░░░░ | -29% | ↓ | ✗ | ✗ | ▇▇█▁▃ |
| CAD | ░░░░░█░░░░ | +12% | ↑ | ✓ | ✓ | ▁▂▃█▇ |
| JPY | ░░░░░░░░░░ | +5% | ↑ | ✓ | ✓ | ▇█▆▂▁ |
| GBP | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | █▅▂▁▃ |
| AUD | ░░░░░░░░░░ | -2% | ↔ | ✗ | ✗ | █▆▃▁▁ |

SMA/RSI: ✓=OK ✗=NO SPARK=5 cierres BARRA=contrib

### Tabla 87 — Setups tácticos

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0998 | 1.1131 | 1.0797 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6734 | 0.6839 | 0.6578 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.3207 | 1.3354 | 1.2986 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↓ SHORT | 6.6659 | 6.6802 | 6.6444 | 1.5:1 | ✅ ACTIVO | CONFLICTO |
| USD/CAD | ↑ LONG | 1.429 | 1.4162 | 1.4481 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 159.35 | 161.15 | 156.64 | 1.5:1 | ⏳ ESPERA | NEUTRO |

ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-11-17 · DXY 2026-11-17 · VIX 2026-11-17

### Tabla 152 — Narrativa (📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-11-17)

🟢 SITUACIÓN (Dist +4.57 pts · Z +1.28σ) El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

🔵 POR QUÉ (Líder EUR +52% · MACD +0.21) El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

🟡 EXTENSIÓN (1σ 3.56 pts · 2σ 7.12 pts) La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR (Z +1.28σ · SIGNIFICATIVO) El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule.

⏱ HORIZONTE (DIARIO · Tendencia CONTRACCION) En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

🟡 RÉGIMEN (VIX 25.45 · ALERTA · 2026-11-17) VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

🟢 CONCLUSIÓN: Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime.

Líder: EUR (+52%) | Impulso MACD: +0.21 | Tendencia: CONTRACCION | DXY oficial: ✓ confirma

🟢 CONFIRMACIÓN PARCIAL · Confirmación sobre índice custom — RSI14 65 · MACD-hist +0.21 · ADX 18 (rango) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-11-17 · DXY 2026-11-17 · VIX 2026-11-17
