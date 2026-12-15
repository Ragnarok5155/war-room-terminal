# Régimen Macro — MRI · FCI · DXY Macro Narrator

**Fecha de extracción:** 2026-12-15, 18:22 (UTC-3)
**Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
**Método de extracción:** lectura directa del modelo del estudio — texto literal de las celdas de tabla vía `graphics()._primitivesCollection.dwgtablecells` (sin OCR, sin capturas).

| Indicador | Símbolo | Temporalidad |
|---|---|---|
| Macro Regime Indicator (MRI) | SPY | 1W |
| Financial Conditions Index v3.1 | SPY | 1W |
| DXY Macro Narrator v4.2.8.1 | SPY | 1D |

**Anomalías:** ninguna en estos tres indicadores. 0 estudios en `isFailed`. Todas las tablas materializaron celdas. MRI y FCI en 1W con barra semanal en curso (lunes 15-dic → WIP); DXY leído en 1D con estado LIVE, como corresponde.

---

## 1. Macro Regime Indicator (MRI) — SPY · 1W

### ▌ RÉGIMEN ACTUAL

- **SLOWDOWN** — Score **-42 · EMA3**
- TF 1W · Desde NEUTRAL → SLOWDOWN hace 3W · Timeframe óptimo · W/M
- **CONF 80.3% HIGH** | **HEALTH 55.3/100 FRAGILE** | **AMPLITUD 1/5 DÉBIL** | **FRESH LIVE · COB 100% · BANDA -50 / -30**
- Weak breadth · **BIAS DEFENSIVE · Deteriorating regime** · info only
- **VECTOR RAW:** ↓↓ RAW DETERIORANDO · EMA FRENANDO · ~2W | break SLOWDOWN FLOOR → CONTRACTION · rate RAW -3.08/W · EMA -3.23/W
- **DIV FIN/REAL:** 12.4 ALINEADO · 2Y–10Y 15.4 bps · obs 15-dic · CPI nov-26 · 3.7% YoY pen -20.6 ⚠
- **PERSIST** 3/2 W CONFIRMED | **DUR AVG** 3W / avg 5W MID | **PROXY** W SLOWDOWN / SMOOTH SLOWDOWN | **TREND CONFIRMED**
- Nota de fuente: CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ▌ ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 5.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | ↘ LEVE − | -12.6 | 0% ░░░░░░░░ · 52W · OAS 3.8% |
| Fortaleza DXY | ↘ LEVE − | -29.6 | 31.2% ██░░░░░░ · 260W · DXY 105.49 |
| Yield Curve | ▼ PLANA · B0 | -42.4 / A -25 | 7.7% █░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

- **01 Rotación defensiva en curso** — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.
- **02 Curva de rendimientos señaliza desaceleración** — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.
- **03 Desinflación posible si momentum sigue cayendo** — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.
- *Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.*

### ▌ CONCLUSIÓN — CONFIRMADO

> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 55.3/100 FRAGILE · Conf 80.3% HIGH · Amplitud 1/5 DÉBIL.

- **ESCENARIO BASE:** Slowdown continúa mientras RAW/EMA sigan negativos
- **ESCENARIO RIESGO:** Deterioro a Contracción en ~2W

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

- **CONSIDERAR:** ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente
- **EVITAR:** ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum
- **TRIGGER:** Si score cruza bajo -50 → máxima defensiva
- **ETA próximo umbral RAW:** ~2W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -3.08/W · EMA -3.23/W
- *Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.*

**Serie ploteada (último valor):** score RAW -41.97 · EMA -44.02 · n=400 barras

---

## 2. Financial Conditions Index v3.1 — Producción Final — SPY · 1W

**LECTURA FCI — LIVE · COMPLETA:** Condiciones tensas; domina Equity. Tendencia: deterioro generalizado (casi todos los frentes ceden).

### RAZONES — qué está empujando el índice y hacia dónde va

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▲ Volatil. | Volatilidad en niveles promedio — la volatilidad cede, relajando las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### CONTEXTO — qué tan inusual es este nivel y cuánto lleva

- **Nivel:** FCI **-1.45 ▼** — percentil **11**: mas tenso que lo normal
- **Persist.:** el sesgo negativo lleva **9 barras** (reciente)
- **Frescura:** Data as of 2026-12-09 · Fuentes LIVE · Curva 2026-12-09; Credito 2026-12-09 · D-1 normal; Vol 2026-12-10; DXY 2026-12-09
- **Estado tecn.:** Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado
- **Comparab.:** Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.

### RÉGIMEN

- **RESTRICTIVO · deteriorando**
- **Riesgo:** Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.
- *Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.*
- *FCI = termometro de contexto, no senial de entrada/salida.*

**Serie ploteada (último valor):** FCI -1.4526 · componentes -0.5203 / -0.3765 / -0.3167 / -0.0989 / -0.2018 · n=400

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

### DXY DIARIO CONTEXT — 🟢 LIVE

| Campo | Valor |
|---|---|
| USD STRENGTH | **FUERTE** |
| Distancia / Z | +6.76 pts · +1.8σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.2 |
| Tendencia | EXPANSION |
| VIX | 24.6 ALERTA · 2026-12-14 |
| Bandas σ | ±1σ +3.75 ±2σ +7.49 |
| Media (252) | 97.68 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-12-14 |
| DATA AS OF | FX 2026-12-14 · DXY 2026-12-14 · VIX 2026-12-14 — Fuentes alineadas con el último período confirmado |

### Composición por par (🟢 LIVE · 2026-12-14)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +54% | ↑ | ✗ | ✗ | ▇█▂▃▁ |
| CNY | ░░░░█░░░░░ | -16% | ↓ | ✓ | ✓ | ▁▁▂▃█ |
| CAD | ░░░░░██░░░ | +20% | ↑ | ✓ | ✓ | ▁▃▇▆█ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | ▁▃▇▅█ |
| GBP | ░░░░░░░░░░ | +5% | ↑ | ✗ | ✗ | ▇█▃▃▁ |
| AUD | ░░░░░░░░░░ | +1% | ↔ | ✗ | ✗ | ▇█▃▄▁ |

*SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib*

### Setups tácticos (ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK)

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0743 | 1.0882 | 1.0535 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6454 | 0.6570 | 0.6279 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.2846 | 1.3001 | 1.2614 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↑ LONG | 6.6945 | 6.6765 | 6.7215 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CAD | ↑ LONG | 1.4426 | 1.4274 | 1.4653 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 161.80 | 163.50 | 159.26 | 1.5:1 | ⏳ ESPERA | NEUTRO |

*SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-14 · DXY 2026-12-14 · VIX 2026-12-14*

### 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-12-14

- **🟢 SITUACIÓN — Dist +6.76 pts | Z +1.8σ:** El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.
- **🔵 POR QUÉ — Líder EUR +54% | MACD +0.2:** El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.
- **🟡 EXTENSIÓN — 1σ 3.75 pts | 2σ 7.49 pts:** La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.
- **🟢 QUÉ ESPERAR — Z +1.8σ | SIGNIFICATIVO:** El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.
- **⏱ HORIZONTE — DIARIO | Tendencia EXPANSION:** En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.
- **🟡 RÉGIMEN — VIX 24.6 | ALERTA | 2026-12-14:** VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

**🟢 CONCLUSIÓN:** Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum (RSI/MACD/DMI) CONFIRMA plenamente el sesgo: el agregado, su impulso y la fuerza de tendencia van todos en la misma dirección. Líder: EUR (+54%) | Impulso MACD: +0.2 | Tendencia: EXPANSION | DXY oficial: ✓ confirma

**🟢 CONFIRMACIÓN PLENA** · Confirmación sobre índice custom — RSI14 77 · MACD-hist +0.2 · ADX 30 (tendencia) · Score 3/3 · DATOS 🟢 LIVE · FX 2026-12-14 · DXY 2026-12-14 · VIX 2026-12-14

**Serie ploteada (último valor):** índice custom 104.44 · media 97.68 · bandas 101.43 / 93.94 / 105.18 / 90.19 · n=400
