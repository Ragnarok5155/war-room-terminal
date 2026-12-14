# Régimen Macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora de extracción:** 2026-12-07 18:22 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo y temporalidad por indicador:**
  - Macro Regime Indicator (MRI) — SPY · 1W
  - Financial Conditions Index (FCI) v3.1 — SPY · 1W
  - DXY Macro Narrator v4.2.8.1 — SPY · 1D
- **Método de extracción:** lectura directa del modelo del estudio en TradingView (`graphics()._primitivesCollection.dwgtablecells` → `tableCells`). Transcripción literal de celdas, sin OCR ni capturas.
- **Anomalías:** ninguna en estos tres indicadores. 0 estudios con `isFailed`. Los dos semanales (MRI, FCI) se leen con barra en curso (lunes).

---

## 1. Macro Regime Indicator (MRI) — SPY · 1W

**Celdas materializadas:** 128 · 1 tabla

### ▌ RÉGIMEN ACTUAL

| Campo | Valor |
|---|---|
| Régimen | **SLOWDOWN** |
| Score | **-41.9 · EMA3** |
| Contexto TF | TF 1W · Desde NEUTRAL → SLOWDOWN hace 2W · Timeframe óptimo · W/M |
| CONF | 81.2% HIGH |
| HEALTH | 49.9/100 FRAGILE |
| AMPLITUD | 1/5 DÉBIL |
| Frescura / cobertura / banda | FRESH MIXTO · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| BIAS | DEFENSIVE · Deteriorating regime — *info only* |

| Bloque | Col 1 | Col 2 | Col 3 |
|---|---|---|---|
| VECTOR RAW | ↓↓ RAW DETERIORANDO · EMA DETERIORANDO | ~2W \| break SLOWDOWN FLOOR → CONTRACTION | rate RAW -3.47/W · EMA -3.88/W |
| DIV FIN/REAL | 21 LEVE ADELANTO | 2Y–10Y 20.2 bps · obs 7-dic | CPI oct-26 · 3.9% YoY pen -24.7 ⚠ |
| PERSIST 2/2 W CONFIRMED | DUR AVG 2W / avg 5W MID | PROXY W SLOWDOWN / SMOOTH SLOWDOWN | TREND CONFIRMED |

> CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ▌ ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 3.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | 4.4 | 3.8% ░░░░░░░░ · 52W · OAS 3.55% |
| Fortaleza DXY | ↘ LEVE − | -26.7 | 36.9% ███░░░░░ · 260W · DXY 104.95 |
| Yield Curve | ▼ PLANA · B0 | -47.5 / A -25 | 5.8% ░░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

> Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

1. **Rotación defensiva en curso** — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.
2. **Curva de rendimientos señaliza desaceleración** — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.
3. **Desinflación posible si momentum sigue cayendo** — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

> Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### ▌ CONCLUSIÓN — CONFIRMADO

> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 49.9/100 FRAGILE · Conf 81.2% HIGH · Amplitud 1/5 DÉBIL.

| Escenario | Descripción |
|---|---|
| ESCENARIO BASE | Slowdown continúa mientras RAW/EMA sigan negativos |
| ESCENARIO RIESGO | Deterioro a Contracción en ~2W |

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

| | | | |
|---|---|---|---|
| CONSIDERAR | ✓ Aumentar duration en bonos soberanos | ✓ Rotar a defensivos (utilities, staples, healthcare) | ✓ Reducir exposición HY gradualmente |
| EVITAR | ✗ Aumentar exposición a HY o equity cíclico | ✗ Apalancamiento en activos de crédito | ✗ Comprar growth antes de estabilizar momentum |

- **TRIGGER:** Si score cruza bajo -50 → máxima defensiva
- **ETA próximo umbral RAW:** ~2W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -3.47/W · EMA -3.88/W

> Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

**Serie ploteada:** n = 1206 barras · último valor score = **-41.877** · EMA = **-44.088** (campos auxiliares: 4, 5, 28, 0, 4)

---

## 2. Financial Conditions Index v3.1 — Producción Final — SPY · 1W

**Celdas materializadas:** 34 · 1 tabla

### LECTURA FCI — LIVE · COMPLETA

> Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).

### RAZONES — *qué está empujando el índice y hacia dónde va*

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### CONTEXTO — *qué tan inusual es este nivel y cuánto lleva*

| Campo | Valor |
|---|---|
| Nivel | **FCI -1.26 ▼ — percentil 12: mas tenso que lo normal** |
| Persist. | el sesgo negativo lleva 8 barras (reciente) |
| Frescura | Data as of 2026-12-02 · Fuentes LIVE · Curva 2026-12-02; Credito 2026-12-02 · D-1 normal; Vol 2026-12-03; DXY 2026-12-02 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |
| **REGIMEN** | **RESTRICTIVO · deteriorando** |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |

> Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.
> FCI = termometro de contexto, no senial de entrada/salida.

**Serie ploteada:** n = 1206 barras · FCI = **-1.2642** · componentes: -0.31274 / -0.33951 / -0.39992 / -0.17378 / -0.15793

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

**Celdas materializadas:** 169 · 4 tablas

### Tabla A — DXY DIARIO CONTEXT · 🟢 LIVE

| Campo | Valor |
|---|---|
| USD STRENGTH | **FUERTE** |
| Distancia / Z | +5.45 pts · +1.49σ — **SIGNIFICATIVO** |
| Impulso MACD | ↑ +0.15 |
| Tendencia | EXPANSION |
| VIX | 21.66 ALERTA · 2026-12-04 |
| Bandas σ | ±1σ +3.67 · ±2σ +7.34 |
| Media (252) | 97.47 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-12-04 |
| DATA AS OF | FX 2026-12-04 · DXY 2026-12-04 · VIX 2026-12-04 — Fuentes alineadas con el último período confirmado |

### Tabla B — Pares · 🟢 LIVE 2026-12-04

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +59% | ↑ | ✗ | ✗ | █▅▃▁▂ |
| CNY | ░░░██░░░░░ | -22% | ↓ | ✓ | ✓ | ▁▅▄▄█ |
| CAD | ░░░░░█░░░░ | +11% | ↑ | ✗ | ✓ | █▇▂▇▁ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | ▁███▇ |
| GBP | ░░░░░░░░░░ | +4% | ↑ | ✗ | ✗ | █▆▅▁▂ |
| AUD | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | ▅▆█▆▁ |

> SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### Tabla C — Setups tácticos (ILUSTRATIVO)

| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⏸ NEUTRO | 1.0827 | 1.0953 | 1.0638 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| AUD/USD | ↓ SHORT | 0.6583 | 0.6693 | 0.6419 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ⏸ NEUTRO | 1.2982 | 1.3129 | 1.2761 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/CNY | ↑ LONG | 6.6696 | 6.6518 | 6.6963 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CAD | ⏸ NEUTRO | 1.423 | 1.4363 | 1.4029 | 1.5:1 | ✅ ACTIVO | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 160.66 | 162.37 | 158.09 | 1.5:1 | ⏳ ESPERA | NEUTRO |

> ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-04 · DXY 2026-12-04 · VIX 2026-12-04

### Tabla D — 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-12-04

| 🟢 SITUACIÓN — Dist +5.45 pts \| Z +1.49σ | 🔵 POR QUÉ — Líder EUR +59% \| MACD +0.15 | 🟡 EXTENSIÓN — 1σ 3.67 pts \| 2σ 7.34 pts |
|---|---|---|
| El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD. | El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas. | La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico. |

| 🟢 QUÉ ESPERAR — Z +1.49σ \| SIGNIFICATIVO | ⏱ HORIZONTE — DIARIO \| Tendencia EXPANSION | 🟡 RÉGIMEN — VIX 21.66 \| ALERTA \| 2026-12-04 |
|---|---|---|
| El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. | En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE. | VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza. |

> 🟢 **CONCLUSIÓN:** Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime.
> Líder: EUR (+59%) | Impulso MACD: +0.15 | Tendencia: EXPANSION | DXY oficial: ✓ confirma

> 🟢 CONFIRMACIÓN PARCIAL · Confirmación sobre índice custom — RSI14 71 · MACD-hist +0.15 · ADX 23 (transición) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-12-04 · DXY 2026-12-04 · VIX 2026-12-04

**Serie ploteada:** n = 703 barras · índice custom = **102.924** · media 252 = **97.470** · bandas: 101.141 / 93.799 / 104.812 / 90.128
