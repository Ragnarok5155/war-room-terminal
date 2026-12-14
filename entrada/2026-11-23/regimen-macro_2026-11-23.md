# Régimen macro — 2026-11-23

Fecha y hora de extracción: 2026-11-23 18:22 (UTC-3) Layout: "Dashboard regimen" (TradingView, chart G20ibDmu) Método de extracción: lectura literal del modelo del estudio (graphics()._primitivesCollection.dwgtablecells → tableCells._primitivesDataById). Transcripción exacta de celdas, sin OCR ni captura de pantalla. Símbolo y temporalidad por indicador:

| Indicador | Símbolo | TF |
|---|---|---|
| Macro Regime Indicator (MRI v3.3.9) | SPY | 1W |
| Financial Conditions Index v3.1 | SPY | 1W |
| DXY Macro Narrator v4.2.8.1 | SPY | 1D |

Anomalías: ninguna en estos tres indicadores. 0 estudios isFailed, todos los paneles materializaron celdas al primer intento. Nota de contexto: MRI y FCI son semanales y hoy es lunes → barra 1W en curso (lecturas LIVE / no confirmadas donde el panel lo indique).

## 1. Macro Regime Indicator (MRI v3.3.9) — SPY 1W

128 celdas · 1 tabla

### ▌ RÉGIMEN ACTUAL

SLOWDOWN — Score  -33.8 · EMA3

TF 1W  ·  Desde NEUTRAL  →  SLOWDOWN  hace 1W · live/no confirmado  ·  Timeframe óptimo · W/M

CONF  37.7%  MEDIUM | HEALTH  56.4/100  FRAGILE | AMPLITUD  3/5  SANA | FRESH MIXTO · COB 100% · BANDA -50 / -30

Info only | BIAS  DEFENSIVE  ·  Deteriorating regime | info only

VECTOR RAW — ↓↓  RAW DETERIORANDO · EMA FRENANDO · ~3W | break SLOWDOWN FLOOR → CONTRACTION · rate RAW -4.62/W · EMA -3.94/W

DIV FIN/REAL — 14.8  ALINEADO · 2Y–10Y 25.3 bps · obs 23-nov · CPI oct-26 · 3.9% YoY  pen -24.7  ⚠

PERSIST  8/2 W  CONFIRMED | DUR AVG  8W / avg 14W  MID | PROXY  W SLOWDOWN / SMOOTH SLOWDOWN | TREND CONFIRMED

CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ▌ ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -63.2 | 0% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | -0.9 | 0% ░░░░░░░░ · 52W · OAS 3.76% |
| Fortaleza DXY | ↘ LEVE − | -15.7 | 48.8% ████░░░░ · 260W · DXY 103.84 |
| Yield Curve | → POSITIVA BAJA · B+ | 5 / A 15 | 53.8% ████░░░░ · 52W |
| Momentum Eco. | ↗ real / SPX OFF · real | R 30.9 / M 30.9 | 42.3% ███░░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

01  Rotación defensiva en curso — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.

02  Curva de rendimientos señaliza desaceleración — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.

03  Desinflación posible si momentum sigue cayendo — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### ▌ CONCLUSIÓN — DEGRADADO

SLOWDOWN PERDIENDO CONSISTENCIA. El nivel sigue en Slowdown, pero el vector o la estructura no confirman continuidad bajista. RAW DETERIORANDO · EMA FRENANDO. Health 56.4/100  FRAGILE · Conf 37.7%  MEDIUM · Amplitud 3/5 SANA.

ESCENARIO BASE: Estabilización posible, todavía sin señal suficiente de salida

ESCENARIO RIESGO: Rebote táctico falso o nueva aceleración bajista sin confirmación

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

CONSIDERAR: ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente

EVITAR: ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum

TRIGGER  Si score cruza bajo -50 → máxima defensiva

ETA próximo umbral RAW: ~3W  →  CONTRACTION · break  SLOWDOWN FLOOR · rate RAW -4.62/W · EMA -3.94/W

Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

### Series ploteadas (último valor, n=400)

[1795444200, null, null, null, null, -33.77230629601945, 4, -38.51777261091982, null, null, 5, 28, 0, 4, null, null, null, null, null, 0, 0, 0, 0, 0, 0, 0, 0]

## 2. Financial Conditions Index v3.1 — Producción Final — SPY 1W

34 celdas · 1 tabla

LECTURA FCI — LIVE · COMPLETA: Condiciones tensas; domina Equity. Tendencia: deterioro en el margen, mayoria de frentes cediendo.

### RAZONES — qué está empujando el índice y hacia dónde va

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▲ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se comprimen, relajando las condiciones. |
| ▲ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad cede, relajando las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### CONTEXTO — qué tan inusual es este nivel y cuánto lleva

Nivel: FCI -0.91 ▼ — percentil 18: mas tenso que lo normal

Persist.: el sesgo negativo lleva 6 barras (reciente)

Frescura: Data as of 2026-11-18 · Fuentes LIVE · Curva 2026-11-18; Credito 2026-11-18 · D-1 normal; Vol 2026-11-19; DXY 2026-11-18

Estado tecn.: Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado

Comparab.: Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.

### RÉGIMEN

RESTRICTIVO · deteriorando

Riesgo: Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.

Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.

FCI = termometro de contexto, no senial de entrada/salida.

### Series ploteadas (último valor, n=400)

[1795444200, 609243887, -0.9132151189099431, 4283454447, -0.7067755243536826, -0.2236055530911174, -0.1552340451452307, -0.1162611850596306, -0.12343808773699172, 0, 0, 0, 0, 0]

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

169 celdas · 4 tablas

### Tabla 1 — DXY DIARIO CONTEXT · 🟢 LIVE

| Campo | Valor |
|---|---|
| USD STRENGTH | FUERTE |
| Distancia / Z | +4.23 pts · +1.18σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.16 |
| Tendencia | CONTRACCION |
| VIX | 35.9 CRISIS · 2026-11-20 |
| Bandas σ | ±1σ +3.59 ±2σ +7.17 |
| Media (252) | 97.23 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-20 |
| DATA AS OF | FX 2026-11-20 · DXY 2026-11-20 · VIX 2026-11-20 / Fuentes alineadas con el último período confirmado |

### Tabla 2 — Contribución por par (🟢 LIVE · 2026-11-20)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +52% | ↑ | ✗ | ✗ | ██▃▂▁ |
| CNY | ░░███░░░░░ | -31% | ↓ | ✓ | ✓ | ▁▂▃▃█ |
| CAD | ░░░░░█░░░░ | +14% | ↑ | ✓ | ✓ | ▂▁▆██ |
| JPY | ░░░░░░░░░░ | +1% | ↔ | ✗ | ✗ | ▆▆▆█▁ |
| GBP | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | ▇█▅▁▁ |
| AUD | ░░░░░░░░░░ | -1% | ↔ | ✗ | ✗ | ██▇▃▁ |

SMA/RSI: ✓=OK ✗=NO  SPARK=5 cierres  BARRA=contrib

### Tabla 3 — Setups tácticos (ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK)

| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⏸ NEUTRO | 1.0964 | 1.109 | 1.0775 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| AUD/USD | ↓ SHORT | 0.6616 | 0.6724 | 0.6455 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.3081 | 1.3229 | 1.286 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↑ LONG | 6.6765 | 6.6623 | 6.6978 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CAD | ⏸ NEUTRO | 1.4341 | 1.4467 | 1.4152 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 158.52 | 160.32 | 155.81 | 1.5:1 | ⏳ ESPERA | NEUTRO |

ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS  ·  DATOS 🟢 LIVE · FX 2026-11-20 · DXY 2026-11-20 · VIX 2026-11-20

### Tabla 4 — 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-11-20

🟢 SITUACIÓN — Dist +4.23 pts | Z +1.18σ

El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

🔵 POR QUÉ — Líder EUR +52% | MACD +0.16

El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

🟡 EXTENSIÓN — 1σ 3.59 pts | 2σ 7.17 pts

La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR — Z +1.18σ | SIGNIFICATIVO

El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule.

⏱ HORIZONTE — DIARIO | Tendencia CONTRACCION

En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

🔴 RÉGIMEN — VIX 35.9 | CRISIS | 2026-11-20

VIX por encima de 30 (ESTRÉS). En crisis, el USD actúa como refugio y las correlaciones normales se rompen; tomá las lecturas con cautela extra.

Veredicto: 🟡 FAVORABLE BAJO ESTRÉS: Sesgo alcista con respaldo, pero bajo estrés sistémico: VIX 35.9 en régimen de CRISIS. Las correlaciones pueden volverse inestables; la lectura admite únicamente tamaño reducido y gestión estricta. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+52%)  |  Impulso MACD: +0.16  |  Tendencia: CONTRACCION  |  DXY oficial: ✓ confirma  |  VIX: CRISIS · TAMAÑO REDUCIDO

🟢 CONFIRMACIÓN PARCIAL  ·  Confirmación sobre índice custom — RSI14 59 · MACD-hist +0.16 · ADX 20 (rango) · Score 2/3  ·  DATOS 🟢 LIVE · FX 2026-11-20 · DXY 2026-11-20 · VIX 2026-11-20

### Series ploteadas (último valor, n=400)

[1795444200, 101.45982017028619, 97.22936847101768, 100.81613664188221, 93.64260030015315, 104.40290481274674, 90.05583212928862, 0, 0, 0, 0]
