# Régimen macro — MRI · FCI · DXY Macro Narrator

Fecha y hora de extracción: 2026-11-30 18:22 (hora local, UTC-3)

Layout: "Dashboard regimen" (TradingView, chart G20ibDmu)

Símbolo y temporalidad por indicador:

Macro Regime Indicator — SPY · 1W

Financial Conditions Index v3.1 — SPY · 1W

DXY Macro Narrator v4.2.8.1 — SPY · 1D

Método de extracción: lectura del texto literal de las celdas en el modelo del estudio (graphics()._primitivesCollection.dwgtablecells → tableCells._primitivesDataById). Sin OCR, sin capturas de pantalla.

Anomalías: ninguna en este archivo. 0 estudios con isFailed. Los tres paneles materializaron todas sus celdas. MRI y FCI son semanales y hoy es lunes: la barra 1W está en curso (WIP). Restauración a SPY 1W verificada.

## 1. Macro Regime Indicator (SPY · 1W)

### Régimen actual

| Campo | Valor |
|---|---|
| Régimen | SLOWDOWN |
| Score | -40.3 · EMA3 |
| Contexto TF | TF 1W · Desde NEUTRAL → SLOWDOWN hace 1W · Timeframe óptimo · W/M |
| Confianza | CONF 97.4% HIGH |
| Health | 60.3/100 HEALTHY |
| Amplitud | 2/5 ANGOSTA |
| Frescura / cobertura / banda | FRESH MIXTO · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| Sesgo | BIAS RISK-OFF CAUTIOUS · Info only (info only) |

### Vector y divergencia

| Campo | Valor |
|---|---|
| VECTOR RAW | ↓↑ RAW FRENANDO · EMA DETERIORANDO |
| Trayectoria | ~2W \| break SLOWDOWN FLOOR → CONTRACTION |
| Tasa | rate RAW -3.98/W · EMA -4.44/W |
| DIV FIN/REAL | 21.3 LEVE ADELANTO |
| Curva | 2Y–10Y 19.2 bps · obs 30-nov |
| CPI | CPI oct-26 · 3.9% YoY · pen -24.7 ⚠ |
| PERSIST | 1/2 W UNCONFIRMED |
| DUR AVG | 1W / avg 5W EARLY |
| PROXY | W SLOWDOWN / SMOOTH SLOWDOWN |
| TREND | CONFIRMED |
| Nota CPI | CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2 |

### ¿Por qué? — Componentes

| Componente | Estado | Score | Percentil · ventana |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 1.9% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | 1.9 | 1.9% ░░░░░░░░ · 52W · OAS 3.68% |
| Fortaleza DXY | ↘ LEVE − | -18.3 | 46.5% ████░░░░ · 260W · DXY 104.04 |
| Yield Curve | ▼ PLANA · B0 | -49.4 / A -25 | 1.9% ░░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 44.6 / M 44.6 | 53.8% ████░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W.

### ¿Qué produce? — Consecuencias de mercado

Rotación defensiva en curso — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.

Curva de rendimientos señaliza desaceleración — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.

Desinflación posible si momentum sigue cayendo — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### Conclusión — CONFIRMADO

SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 60.3/100 HEALTHY · Conf 97.4% HIGH · Amplitud 2/5 ANGOSTA.

ESCENARIO BASE: Slowdown continúa mientras RAW/EMA sigan negativos

ESCENARIO RIESGO: Deterioro a Contracción en ~2W

### Plan de acción (Info only · no es asesoramiento financiero)

CONSIDERAR: ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente

EVITAR: ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum

TRIGGER: Si score cruza bajo -50 → máxima defensiva

ETA próximo umbral RAW: ~2W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -3.98/W · EMA -4.44/W

Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

Series ploteadas (último valor): score RAW -40.26 · EMA -42.87 · n=400 barras.

## 2. Financial Conditions Index v3.1 — Producción Final (SPY · 1W)

| Campo | Valor |
|---|---|
| LECTURA FCI | MIXTO · COMPLETA — Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden). |

### Razones — qué está empujando el índice y hacia dónde va

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### Contexto — qué tan inusual es este nivel y cuánto lleva

| Campo | Valor |
|---|---|
| Nivel | FCI -1.14 ▼ — percentil 14: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva 7 barras (reciente) |
| Frescura | Data as of 2026-11-24 · Fuentes MIXTO · Curva 2026-11-24 · STALE; Credito 2026-11-25 · D-1 normal; Vol 2026-11-25 · STALE; DXY 2026-11-25 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |
| RÉGIMEN | RESTRICTIVO · deteriorando |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |

Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos. FCI = termometro de contexto, no senial de entrada/salida.

Series ploteadas (último valor): FCI -1.1397 · subcomponentes -0.3168 / -0.2161 / -0.4596 / -0.4477 / -0.1470 · n=400.

## 3. DXY Macro Narrator v4.2.8.1 (SPY · 1D)

Estado de frescura: 🟢 LIVE (no STALE — el indicador se leyó en diario, su temporalidad válida).

### DXY Diario Context

| Campo | Valor |
|---|---|
| Estado | 🟢 LIVE |
| USD STRENGTH | FUERTE |
| Distancia / Z | +4.19 pts · +1.16σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.04 |
| Tendencia | CONTRACCION |
| VIX | 23.81 ALERTA · 2026-11-27 |
| Bandas σ | ±1σ +3.62 · ±2σ +7.24 |
| Media (252) | 97.32 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-27 |
| DATA AS OF | FX 2026-11-27 · DXY 2026-11-27 · VIX 2026-11-27 — Fuentes alineadas con el último período confirmado |

### Contribución por par (🟢 LIVE · 2026-11-27)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +56% | ↑ | ✗ | ✗ | █▁██▄ |
| CNY | ░░███░░░░░ | -31% | ↓ | ✗ | ✗ | █▄▄▃▁ |
| CAD | ░░░░░█░░░░ | +7% | ↑ | ✓ | ✓ | ▇█▃▁▁ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | ▁▄▆▆█ |
| GBP | ░░░░░░░░░░ | +1% | ↔ | ✗ | ✗ | ▅▁█▇▆ |
| AUD | ░░░░░░░░░░ | -2% | ↔ | ✗ | ✗ | ▁▄▇▅█ |

SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### Setups tácticos (ILUSTRATIVO — no es señal del framework)

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⏸ NEUTRO | 1.0934 | 1.1063 | 1.0739 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| AUD/USD | ↓ SHORT | 0.6644 | 0.6753 | 0.648 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ⏸ NEUTRO | 1.3093 | 1.324 | 1.2871 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/CNY | ↓ SHORT | 6.6537 | 6.6711 | 6.6276 | 1.5:1 | ✅ ACTIVO | CONFLICTO |
| USD/CAD | ↑ LONG | 1.4241 | 1.411 | 1.4437 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 159.54 | 161.21 | 157.04 | 1.5:1 | ⏳ ESPERA | NEUTRO |

ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-11-27 · DXY 2026-11-27 · VIX 2026-11-27

### Lectura del dólar — Diario (🟢 LIVE · FX 2026-11-27)

🟢 SITUACIÓN (Dist +4.19 pts | Z +1.16σ): El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

🔵 POR QUÉ (Líder EUR +56% | MACD +0.04): El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

🟡 EXTENSIÓN (1σ 3.62 pts | 2σ 7.24 pts): La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR (Z +1.16σ | SIGNIFICATIVO): El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.

⏱ HORIZONTE (DIARIO | Tendencia CONTRACCION): En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

🟡 RÉGIMEN (VIX 23.81 | ALERTA | 2026-11-27): VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

🟢 CONCLUSIÓN: Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+56%) | Impulso MACD: +0.04 | Tendencia: CONTRACCION | DXY oficial: ✓ confirma

🟢 CONFIRMACIÓN PARCIAL · Confirmación sobre índice custom — RSI14 58 · MACD-hist +0.04 · ADX 18 (rango) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-11-27 · DXY 2026-11-27 · VIX 2026-11-27

Series ploteadas (último valor): índice custom 101.512 · media 252 97.318 · otros 100.936 / 93.700 / 104.554 / 90.082 · n=400.
