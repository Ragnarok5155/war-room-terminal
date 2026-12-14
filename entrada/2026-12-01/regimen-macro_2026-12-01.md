# Régimen Macro — MRI · FCI · DXY Macro Narrator

Fecha y hora de extracción: 2026-12-01 18:22 (UTC-3)

Layout: "Dashboard regimen" (TradingView, chart G20ibDmu)

Símbolo y temporalidad por indicador:

Macro Regime Indicator (MRI) — SPY · 1W

Financial Conditions Index v3.1 (FCI) — SPY · 1W

DXY Macro Narrator v4.2.8.1 — SPY · 1D

Método de extracción: lectura directa del modelo del estudio en el chart (texto literal de las celdas de tabla vía graphics()._primitivesCollection.dwgtablecells). Sin OCR, sin capturas. Complemento numérico desde study.data()._items.

Anomalías: ninguna en este archivo. 0 estudios en isFailed. Semana en curso (martes): MRI y FCI son lecturas WIP sobre barra semanal abierta. FCI reporta fuentes en estado MIXTO con dos componentes STALE (Curva 2026-11-24, Vol 2026-11-25) — es la lectura del propio indicador, no un fallo de extracción.

## 1. Macro Regime Indicator (MRI) — SPY 1W

Barra semanal en curso (WIP).

RÉGIMEN ACTUAL

| Campo | Valor literal |
|---|---|
| Régimen | SLOWDOWN |
| Score | -38.9 · EMA3 |
| Contexto TF | TF 1W · Desde NEUTRAL → SLOWDOWN hace 1W · Timeframe óptimo · W/M |
| CONF | 89.5% HIGH |
| HEALTH | 57.2/100 FRAGILE |
| AMPLITUD | 2/5 ANGOSTA |
| Frescura / cobertura / banda | FRESH LIVE · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| BIAS | DEFENSIVE · Deteriorating regime (info only) |

VECTOR RAW

↓↑ RAW FRENANDO · EMA FRENANDO

~3W

break SLOWDOWN FLOOR → CONTRACTION

rate RAW -3.32/W · EMA -4.12/W

DIV FIN/REAL

25.1 LEVE ADELANTO

2Y–10Y 21.7 bps · obs 1-dic

CPI oct-26 · 3.9% YoY · pen -24.7 ⚠

PERSISTENCIA

PERSIST 1/2 W UNCONFIRMED

DUR AVG 1W / avg 5W EARLY

PROXY W SLOWDOWN / SMOOTH SLOWDOWN

TREND CONFIRMED

Nota de fuente: CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 1.9% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | ↗ LEVE + | 14.2 | 5.8% ░░░░░░░░ · 52W · OAS 3.68% |
| Fortaleza DXY | ↘ LEVE − | -18.3 | 46.5% ████░░░░ · 260W · DXY 104.04 |
| Yield Curve | ▼ PLANA · B0 | -49.4 / A -25 | 1.9% ░░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

Rotación defensiva en curso — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.

Curva de rendimientos señaliza desaceleración — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.

Desinflación posible si momentum sigue cayendo — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

CONCLUSIÓN — CONFIRMADO

SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 57.2/100 FRAGILE · Conf 89.5% HIGH · Amplitud 2/5 ANGOSTA.

ESCENARIO BASE: Slowdown continúa mientras RAW/EMA sigan negativos

ESCENARIO RIESGO: Deterioro a Contracción en ~3W

PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

CONSIDERAR: ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente

EVITAR: ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum

TRIGGER: Si score cruza bajo -50 → máxima defensiva

ETA próximo umbral RAW: ~3W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -3.32/W · EMA -4.12/W

Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

Series ploteadas (último valor): score RAW -38.948056280211176 · EMA3 -40.244925230834944 · (n = 400 barras)

## 2. Financial Conditions Index v3.1 — Producción Final — SPY 1W

Barra semanal en curso (WIP).

LECTURA FCI: MIXTO · COMPLETA

Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).

RAZONES — qué está empujando el índice y hacia dónde va

| Frente | Lectura literal |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

CONTEXTO — qué tan inusual es este nivel y cuánto lleva

Nivel: FCI -1.14 ▼ — percentil 14: mas tenso que lo normal

Persist.: el sesgo negativo lleva 7 barras (reciente)

Frescura: Data as of 2026-11-24 · Fuentes MIXTO · Curva 2026-11-24 · STALE; Credito 2026-11-25 · D-1 normal; Vol 2026-11-25 · STALE; DXY 2026-11-25

Estado tecn.: Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado

Comparab.: Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.

RÉGIMEN: RESTRICTIVO · deteriorando

Riesgo: Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.

Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.

FCI = termometro de contexto, no senial de entrada/salida.

Series ploteadas (último valor): FCI -1.1397283475067301 · componentes -0.3167722521857291 / -0.21606694840721685 / -0.4596493452241833 / -0.447704907187505 / -0.1470358380998242 · (n = 400 barras)

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

Estado de datos: 🟢 LIVE (lectura válida; en semanal el indicador muestra banda STALE permanente, por eso se extrae en diario).

DXY DIARIO CONTEXT — 🟢 LIVE

| Campo | Valor literal |
|---|---|
| USD STRENGTH | FUERTE |
| Distancia / Z | +4.73 pts · +1.3σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.07 |
| Tendencia | CONTRACCION |
| VIX | 21.95 ALERTA · 2026-11-30 |
| Bandas σ | ±1σ +3.63 ±2σ +7.25 |
| Media (252) | 97.35 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-30 |
| DATA AS OF | FX 2026-11-30 · DXY 2026-11-30 · VIX 2026-11-30 — Fuentes alineadas con el último período confirmado |

CONTRIBUCIÓN POR PAR — 🟢 LIVE 2026-11-30

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +56% | ↑ | ✗ | ✗ | ▃██▅▁ |
| CNY | ░░░██░░░░░ | -27% | ↓ | ✗ | ✗ | ██▅▂▁ |
| CAD | ░░░░░█░░░░ | +11% | ↑ | ✓ | ✓ | █▃▁▁▃ |
| JPY | ░░░░░░░░░░ | +3% | ↔ | ✓ | ✓ | ▁▄▃▇█ |
| GBP | ░░░░░░░░░░ | +3% | ↔ | ✗ | ✗ | ▁█▇▆▂ |
| AUD | ░░░░░░░░░░ | -1% | ↔ | ✗ | ✗ | ▄▇▆█▁ |

SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

SETUPS TÁCTICOS (ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK)

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⏸ NEUTRO | 1.0883 | 1.1014 | 1.0686 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| AUD/USD | ↓ SHORT | 0.6614 | 0.6724 | 0.6448 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ⏸ NEUTRO | 1.304 | 1.3189 | 1.2815 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/CNY | ↓ SHORT | 6.6517 | 6.6683 | 6.6267 | 1.5:1 | ✅ ACTIVO | CONFLICTO |
| USD/CAD | ⏸ NEUTRO | 1.4277 | 1.4408 | 1.4081 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 159.6 | 161.22 | 157.19 | 1.5:1 | ⏳ ESPERA | NEUTRO |

SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-11-30 · DXY 2026-11-30 · VIX 2026-11-30

LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-11-30

🟢 SITUACIÓN — Dist +4.73 pts | Z +1.3σ: "El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD."

🔵 POR QUÉ — Líder EUR +56% | MACD +0.07: "El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas."

🟡 EXTENSIÓN — 1σ 3.63 pts | 2σ 7.25 pts: "La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico."

🟢 QUÉ ESPERAR — Z +1.3σ | SIGNIFICATIVO: "El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión."

⏱ HORIZONTE — DIARIO | Tendencia CONTRACCION: "En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE."

🟡 RÉGIMEN — VIX 21.95 | ALERTA | 2026-11-30: "VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza."

🟢 CONCLUSIÓN: "Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+56%) | Impulso MACD: +0.07 | Tendencia: CONTRACCION | DXY oficial: ✓ confirma"

🟢 CONFIRMACIÓN PARCIAL — Confirmación sobre índice custom — RSI14 64 · MACD-hist +0.07 · ADX 18 (rango) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-11-30 · DXY 2026-11-30 · VIX 2026-11-30

Series ploteadas (último valor): índice custom 102.07753469007028 · media 252 97.34748485211226 · 100.97367439760076 · 93.72129530662376 · 104.59986394308926 · 90.09510576113526 · (n = 707 barras)
