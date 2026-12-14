# Régimen Macro — MRI · FCI · DXY Macro Narrator

Fecha y hora de extracción: 2026-11-24 18:22 (UTC-3)

Layout: "Dashboard regimen" (TradingView, chart G20ibDmu)

Contexto por indicador:

Macro Regime Indicator → SPY · 1W

Financial Conditions Index v3.1 → SPY · 1W

DXY Macro Narrator v4.2.8.1 → SPY · 1D

Método de extracción: lectura directa del modelo del estudio (tableCells → _primitivesDataById) vía javascript_tool en el navegador. Transcripción literal de celdas, sin OCR ni capturas.

Anomalías: ninguna. failed = 0 en los tres estados; todas las tablas materializaron celdas. MRI y FCI están en barra semanal en curso (martes) → semanal WIP. Restauración a SPY 1W verificada.

## 1. Macro Regime Indicator (SPY · 1W)

128 celdas · 1 tabla. Plot último valor: score = -37.638, serie secundaria -46.249, n = 400 barras.

### RÉGIMEN ACTUAL

| Campo | Valor literal |
|---|---|
| Régimen | SLOWDOWN |
| Score | -37.6 · EMA3 |
| Transición | TF 1W · Desde NEUTRAL → SLOWDOWN hace 1W · live/no confirmado · Timeframe óptimo · W/M |
| CONF | 76.4% HIGH |
| HEALTH | 59.9/100 FRAGILE |
| AMPLITUD | 2/5 ANGOSTA |
| Frescura / cobertura | FRESH LIVE · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| BIAS | DEFENSIVE · Deteriorating regime (info only) |

### Vector y estructura

| Campo | Valor literal |
|---|---|
| VECTOR RAW | ↓↓ RAW DETERIORANDO · EMA DETERIORANDO |
| ETA | <1W · break SLOWDOWN FLOOR → CONTRACTION |
| Rate | RAW -6.55/W · EMA -4.9/W |
| DIV FIN/REAL | 22 LEVE ADELANTO · 2Y–10Y 24.5 bps · obs 24-nov · CPI oct-26 · 3.9% YoY pen -24.7 ⚠ |
| PERSIST | 8/2 W CONFIRMED |
| DUR AVG | 8W / avg 14W MID |
| PROXY | W SLOWDOWN / SMOOTH SLOWDOWN |
| TREND | CONFIRMED |
| Nota CPI | CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2 |

### ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -63.2 | 0% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | -0.5 | 0% ░░░░░░░░ · 52W · OAS 3.76% |
| Fortaleza DXY | ↘ LEVE − | -15.7 | 48.8% ████░░░░ · 260W · DXY 103.84 |
| Yield Curve | ▼ PLANA · B0 | -47.1 / A -25 | 1.9% ░░░░░░░░ · 52W |
| Momentum Eco. | ↗ real / SPX OFF · real | R 30.9 / M 30.9 | 42.3% ███░░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

Rotación defensiva en curso — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.

Curva de rendimientos señaliza desaceleración — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.

Desinflación posible si momentum sigue cayendo — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### CONCLUSIÓN — CONFIRMADO

SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 59.9/100 FRAGILE · Conf 76.4% HIGH · Amplitud 2/5 ANGOSTA.

ESCENARIO BASE: Slowdown continúa mientras RAW/EMA sigan negativos

ESCENARIO RIESGO: Deterioro a Contracción en <1W

### PLAN DE ACCIÓN (info only · no es asesoramiento financiero)

CONSIDERAR: ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente

EVITAR: ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum

TRIGGER: Si score cruza bajo -50 → máxima defensiva

ETA próximo umbral RAW: <1W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -6.55/W · EMA -4.9/W

Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

## 2. Financial Conditions Index v3.1 — Producción Final (SPY · 1W)

34 celdas · 1 tabla. Plots último valor: FCI -0.91341, componentes -0.70678 / -0.22374 / -0.15523 / -0.11626 / -0.12344, n = 400.

### LECTURA FCI — LIVE · COMPLETA

Condiciones tensas; domina Equity. Tendencia: deterioro en el margen, mayoría de frentes cediendo.

### RAZONES (qué está empujando el índice y hacia dónde va)

| Frente | Lectura literal |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▲ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se comprimen, relajando las condiciones. |
| ▲ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad cede, relajando las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### CONTEXTO (qué tan inusual es este nivel y cuánto lleva)

| Campo | Valor literal |
|---|---|
| Nivel | FCI -0.91 ▼ — percentil 18: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva 6 barras (reciente) |
| Frescura | Data as of 2026-11-18 · Fuentes LIVE · Curva 2026-11-18; Credito 2026-11-18 · D-1 normal; Vol 2026-11-19; DXY 2026-11-18 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |

### RÉGIMEN

RESTRICTIVO · deteriorando

Riesgo: Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.

Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos. FCI = termometro de contexto, no senial de entrada/salida.

## 3. DXY Macro Narrator v4.2.8.1 (SPY · 1D)

169 celdas · 4 tablas. Plots último valor: índice custom 101.574, media(252) 97.251, bandas 100.848 / 93.655 / 104.444 / 90.059, n = 400. Nota de dominio: este indicador sólo es válido en diario; por eso se extrajo en estado SPY 1D (en semanal muestra banda STALE permanente). Aquí reporta 🟢 LIVE.

### DXY DIARIO CONTEXT — 🟢 LIVE

| Campo | Valor literal |
|---|---|
| USD STRENGTH | FUERTE |
| Distancia / Z | +4.32 pts · +1.2σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.13 |
| Tendencia | CONTRACCION |
| VIX | 26.61 ALERTA · 2026-11-23 |
| Bandas σ | ±1σ +3.6 · ±2σ +7.19 |
| Media (252) | 97.25 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-23 |
| DATA AS OF | FX 2026-11-23 · DXY 2026-11-23 · VIX 2026-11-23 — Fuentes alineadas con el último período confirmado |

### Contribución por par (🟢 LIVE · 2026-11-23)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +53% | ↑ | ✗ | ✗ | █▆▆▆▁ |
| CNY | ░░███░░░░░ | -31% | ↓ | ✗ | ✗ | ▂▃▂█▁ |
| CAD | ░░░░░█░░░░ | +12% | ↑ | ✓ | ✓ | ▁▅▆▆█ |
| JPY | ░░░░░░░░░░ | +1% | ↔ | ✓ | ✓ | ▆▆█▁▄ |
| GBP | ░░░░░░░░░░ | +1% | ↔ | ✗ | ✗ | █▆▃▃▁ |
| AUD | ░░░░░░░░░░ | -2% | ↔ | ✗ | ✗ | █▇▃▁▂ |

SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### SETUP TÁCTICO (ilustrativo — no es señal del framework)

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0902 | 1.1037 | 1.07 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6628 | 0.6736 | 0.6465 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.303 | 1.3186 | 1.2796 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↓ SHORT | 6.6638 | 6.679 | 6.6411 | 1.5:1 | ✅ ACTIVO | CONFLICTO |
| USD/CAD | ⏸ NEUTRO | 1.4361 | 1.4489 | 1.417 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 159 | 160.82 | 156.26 | 1.5:1 | ⏳ ESPERA | NEUTRO |

ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-11-23 · DXY 2026-11-23 · VIX 2026-11-23

### 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-11-23

🟢 SITUACIÓN (Dist +4.32 pts): El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

🔵 POR QUÉ (Líder EUR +53% | MACD +0.13): El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

🟡 EXTENSIÓN (1σ 3.6 pts | 2σ 7.19 pts): La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR (Z +1.2σ | SIGNIFICATIVO): El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.

⏱ HORIZONTE (DIARIO | Tendencia CONTRACCION): En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

🟡 RÉGIMEN (VIX 26.61 | ALERTA | 2026-11-23): VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

🟢 CONCLUSIÓN: Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+53%) | Impulso MACD: +0.13 | Tendencia: CONTRACCION | DXY oficial: ✓ confirma

🟢 CONFIRMACIÓN PARCIAL · Confirmación sobre índice custom — RSI14 60 · MACD-hist +0.13 · ADX 20 (rango) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-11-23 · DXY 2026-11-23 · VIX 2026-11-23
