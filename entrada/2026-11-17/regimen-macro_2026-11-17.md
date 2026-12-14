# Régimen Macro — MRI · FCI · DXY Macro Narrator

Fecha y hora de extracción: 2026-11-17 18:22 (UTC-3)

Layout: "Dashboard regimen" (TradingView, chart G20ibDmu)

Símbolo y temporalidad por indicador:

Macro Regime Indicator (MRI): SPY · 1W

Financial Conditions Index (FCI) v3.1: SPY · 1W

DXY Macro Narrator v4.2.8.1: SPY · 1D

Método de extracción: lectura del modelo del estudio en TradingView (tableCells del _primitivesCollection), transcripción literal de celdas. Sin OCR, sin capturas.

Anomalías: ninguna. Los 3 estudios respondieron con celdas materializadas; 0 estudios en isFailed. Restauración a SPY 1W verificada.

## 1. Macro Regime Indicator (MRI) — SPY · 1W

Nota de estado: semanal con barra en curso (martes). Las lecturas semanales son WIP hasta el cierre.

### Régimen actual

| Campo | Valor |
|---|---|
| Régimen | NEUTRAL |
| Score | -25.9 · EMA3 |
| Timeframe | TF 1W · Desde RECOVERY → NEUTRAL hace 7W · Timeframe óptimo · W/M |
| Confianza | CONF 23.4% LOW · edge SLOWDOWN |
| Salud | HEALTH 55.9/100 FRAGILE |
| Amplitud | AMPLITUD 3/5 SANA |
| Frescura / cobertura / banda | FRESH LIVE · COB 100% · BANDA -30 / 5 |
| Nota de borde | Borderline regime |
| Sesgo | BIAS NEUTRAL DEFENSIVE · Weakening neutral — info only |

### Vector y trayectoria

| Campo | Valor |
|---|---|
| VECTOR RAW | ↓↑ RAW FRENANDO · EMA FRENANDO |
| Proyección | ~4W \| break NEUTRAL FLOOR → SLOWDOWN |
| Tasa | rate RAW -1.17/W · EMA -2.48/W |
| DIV FIN/REAL | 25 LEVE ADELANTO · 2Y–10Y 30.1 bps · obs 17-nov · CPI oct-26 · 3.9% YoY pen -24.7 ⚠ |
| PERSIST | 7/2 W CONFIRMED |
| DUR AVG | 7W / avg 14W MID |
| PROXY | W NEUTRAL / SMOOTH NEUTRAL |
| TREND | CONFIRMED |

CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ¿Por qué? — Componentes

| Componente | Estado | Score | Percentil · Ventana |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -42.6 | 3.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | ↗ COMPRIMIDO ⚠ | 27.2 | 17.3% █░░░░░░░ · 52W · OAS 3.23% |
| Fortaleza DXY | ↘ LEVE − | -11.2 | 53.8% ████░░░░ · 260W · DXY 103.41 |
| Yield Curve | → POSITIVA BAJA · B+ | 5 / A 15 | 51.9% ████░░░░ · 52W |
| Momentum Eco. | ↗ real / SPX OFF · real | R 30.9 / M 30.9 | 42.3% ███░░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ¿Qué produce? — Consecuencias de mercado

Mercado en modo espera, sin dirección clara — Dispersión de retornos alta. Selección de activos más relevante que dirección macro.

Curva y Fed en equilibrio — sin catalizador — Sin momentum claro en ninguna dirección. Alta probabilidad de lateralización prolongada.

Divergencia financiero/real baja — sin burbujas — Divergencia Fin/Real en 25 — dentro de banda alineada. Sin presión especulativa extrema.

Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### Conclusión — DEGRADADO

NEUTRAL FRÁGIL. El nivel permanece dentro de banda, pero salud, confianza o amplitud no alcanzan confirmación estructural. RAW FRENANDO · EMA FRENANDO. Health 55.9/100 FRAGILE · Conf 23.4% LOW · edge SLOWDOWN · Amplitud 3/5 SANA.

| Escenario | Lectura |
|---|---|
| BASE | Lateralización hasta que salud, confianza y vector se alineen |
| RIESGO | Aceleración hacia Slowdown en ~4W |

### Plan de acción — Info only · no es asesoramiento financiero

CONSIDERAR

✓ Posicionamiento balanceado, sin sesgo fuerte

✓ Selección sectorial sobre dirección macro

✓ Revisar vector y amplitud semanalmente

EVITAR

✗ Apalancamiento direccional sin confirmación

✗ Ignorar el vector de transición

✗ Forzar dirección sin catalizador macro

TRIGGER: Si score sale de banda [-30 / 5] → ajustar posición

ETA próximo umbral RAW: ~4W → SLOWDOWN · break NEUTRAL FLOOR · rate RAW -1.17/W · EMA -2.48/W

Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

Serie ploteada: 400 barras. Último valor: score -25.900087515467 · EMA -25.45747419330976 · amplitud 3 · credit 27 · div 3.

## 2. Financial Conditions Index v3.1 — Producción Final — SPY · 1W

Nota de estado: semanal con barra en curso. Frescura de fuentes al 2026-11-11/12.

### Lectura FCI — LIVE · COMPLETA

Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).

### Razones — qué está empujando el índice y hacia dónde va

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity con drawdown dentro de su rango habitual — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| → Dolar | Dolar en zona neutral — el dolar permanece estable. |

### Contexto — qué tan inusual es este nivel y cuánto lleva

| Campo | Valor |
|---|---|
| Nivel | FCI -0.71 ▼ — percentil 21: mas tenso que lo normal |
| Persistencia | el sesgo negativo lleva 5 barras (reciente) |
| Frescura | Data as of 2026-11-11 · Fuentes LIVE · Curva 2026-11-11; Credito 2026-11-11 · D-1 normal; Vol 2026-11-12; DXY 2026-11-11 |
| Estado técnico | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparabilidad | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |

### Régimen

| Campo | Valor |
|---|---|
| RÉGIMEN | RESTRICTIVO · deteriorando |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |

Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos. FCI = termometro de contexto, no senial de entrada/salida.

Serie ploteada: 400 barras. FCI -0.7117288406346595 · componentes: -0.07492544983037314 / -0.13566173661074524 / -0.27317824606903546 / -0.207361181591334 / -0.0695777751128319.

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

Nota de estado: diario (temporalidad válida para este indicador). 🟢 LIVE · FX 2026-11-16.

### DXY diario context

| Campo | Valor |
|---|---|
| Estado de datos | 🟢 LIVE |
| USD STRENGTH | FUERTE |
| Distancia / Z | +4.65 pts · +1.31σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.19 |
| Tendencia | CONTRACCION |
| VIX | 22.9 ALERTA · 2026-11-16 |
| Bandas σ | ±1σ +3.55 · ±2σ +7.1 |
| Media (252) | 97.13 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-16 |
| DATA AS OF | FX 2026-11-16 · DXY 2026-11-16 · VIX 2026-11-16 — Fuentes alineadas con el último período confirmado |

### Canasta — contribución por par (🟢 LIVE · 2026-11-16)

| Par | Barra (contrib) | % | Dir | SMA | RSI | Spark (5 cierres) |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +53% | ↑ | ✗ | ✗ | █▅▃▂▁ |
| CNY | ░░███░░░░░ | -29% | ↓ | ✗ | ✗ | ▇▇▇█▁ |
| CAD | ░░░░░█░░░░ | +12% | ↑ | ✓ | ✓ | ▁▅▅▆█ |
| JPY | ░░░░░░░░░░ | +5% | ↑ | ✓ | ✓ | ▁██▇▅ |
| GBP | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | █▅▃▂▁ |
| AUD | ░░░░░░░░░░ | -2% | ↔ | ✗ | ✗ | █▇▅▃▁ |

SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### Setups tácticos — ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK

| Par | Setup | Entry | SL | TP | RR | Timing | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0997 | 1.1132 | 1.0793 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6736 | 0.6844 | 0.6574 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.3184 | 1.3334 | 1.2960 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↓ SHORT | 6.6637 | 6.6787 | 6.6412 | 1.5:1 | ✅ ACTIVO | CONFLICTO |
| USD/CAD | ↑ LONG | 1.4298 | 1.4167 | 1.4493 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 159.43 | 161.26 | 156.69 | 1.5:1 | ⏳ ESPERA | NEUTRO |

SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-11-16 · DXY 2026-11-16 · VIX 2026-11-16

### Lectura del dólar — diario (narrativa literal)

🟢 SITUACIÓN — Dist +4.65 pts | Z +1.31σ

El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

🔵 POR QUÉ — Líder EUR +53% | MACD +0.19

El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

🟡 EXTENSIÓN — 1σ 3.55 pts | 2σ 7.1 pts

La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR — Z +1.31σ | SIGNIFICATIVO

El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.

⏱ HORIZONTE — DIARIO | Tendencia CONTRACCION

En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

🟡 RÉGIMEN — VIX 22.9 | ALERTA | 2026-11-16

VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

🟢 CONCLUSIÓN

Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+53%) | Impulso MACD: +0.19 | Tendencia: CONTRACCION | DXY oficial: ✓ confirma

🟢 CONFIRMACIÓN PARCIAL · Confirmación sobre índice custom — RSI14 66 · MACD-hist +0.19 · ADX 17 (rango) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-11-16 · DXY 2026-11-16 · VIX 2026-11-16

Serie ploteada: 400 barras. Índice custom 101.77602578724239 · media 97.12902425730063 · bandas 100.67807753738758 / 93.57997097721368 / 104.22713081747453 / 90.03091769712672.
