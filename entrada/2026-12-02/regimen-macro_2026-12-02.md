# Régimen Macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora de extracción:** 2026-12-02 18:22 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo y temporalidad por indicador:**
  - Macro Regime Indicator — SPY · 1W
  - Financial Conditions Index v3.1 — SPY · 1W
  - DXY Macro Narrator v4.2.8.1 — SPY · 1D
- **Método de extracción:** lectura directa del modelo del estudio en TradingView (celdas literales de las tablas vía `graphics()._primitivesCollection.dwgtablecells`). Sin OCR, sin capturas de pantalla. Transcripción literal.
- **Anomalías:** ninguna en este grupo. 0 estudios `isFailed`. MRI y FCI muestran barra semanal en curso (WIP, martes); DXY Narrator se leyó en 1D como corresponde (en 1W daría STALE permanente).

---

## 1. Macro Regime Indicator — SPY · 1W

*128 celdas · 1 tabla. Valor ploteado del score: -38.84922059704046 (EMA -40.047253864493506).*

### Régimen actual

| | |
|---|---|
| **RÉGIMEN ACTUAL** | **SLOWDOWN** |
| Score | **-38.8 · EMA3** |
| Contexto | TF 1W · Desde NEUTRAL → SLOWDOWN hace 1W · Timeframe óptimo · W/M |

| CONF | HEALTH | AMPLITUD | Frescura |
|---|---|---|---|
| **88.5% HIGH** | **56.8/100 FRAGILE** | **2/5 ANGOSTA** | FRESH LIVE · COB 100% · BANDA -50 / -30 |

- **Weak breadth** — BIAS **DEFENSIVE** · Deteriorating regime — *info only*
- **VECTOR RAW:** ↓↑ RAW FRENANDO · EMA FRENANDO — ~4W — break SLOWDOWN FLOOR → CONTRACTION — rate RAW -3.28/W · EMA -4.09/W
- **DIV FIN/REAL:** 25.5 LEVE ADELANTO — 2Y–10Y 21.4 bps · obs 2-dic — CPI oct-26 · 3.9% YoY pen -24.7 ⚠
- **PERSIST** 1/2 W UNCONFIRMED | **DUR AVG** 1W / avg 5W EARLY | **PROXY** W SLOWDOWN / SMOOTH SLOWDOWN | TREND CONFIRMED
- Nota: *CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2*

### ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 1.9% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | ↗ LEVE + | 15.4 | 5.8% ░░░░░░░░ · 52W · OAS 3.68% |
| Fortaleza DXY | ↘ LEVE − | -18.3 | 46.5% ████░░░░ · 260W · DXY 104.04 |
| Yield Curve | ▼ PLANA · B0 | -50.2 / A -25 | 1.9% ░░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

1. **Rotación defensiva en curso** — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.
2. **Curva de rendimientos señaliza desaceleración** — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.
3. **Desinflación posible si momentum sigue cayendo** — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

*Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.*

### CONCLUSIÓN — CONFIRMADO

> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 56.8/100 FRAGILE · Conf 88.5% HIGH · Amplitud 2/5 ANGOSTA.

- **ESCENARIO BASE:** Slowdown continúa mientras RAW/EMA sigan negativos
- **ESCENARIO RIESGO:** Deterioro a Contracción en ~4W

### PLAN DE ACCIÓN — *Info only · no es asesoramiento financiero*

- **CONSIDERAR:** ✓ Aumentar duration en bonos soberanos | ✓ Rotar a defensivos (utilities, staples, healthcare) | ✓ Reducir exposición HY gradualmente
- **EVITAR:** ✗ Aumentar exposición a HY o equity cíclico | ✗ Apalancamiento en activos de crédito | ✗ Comprar growth antes de estabilizar momentum
- **TRIGGER:** Si score cruza bajo -50 → máxima defensiva
- **ETA próximo umbral RAW:** ~4W → CONTRACTION | break SLOWDOWN FLOOR | rate RAW -3.28/W · EMA -4.09/W

*Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.*

---

## 2. Financial Conditions Index v3.1 — Producción Final — SPY · 1W

*34 celdas · 1 tabla. Valor ploteado FCI: -1.1397283475067301. Componentes: -0.3167722521857291 / -0.21606694840721685 / -0.4596493452241833 / -0.447704907187505 / -0.1470358380998242.*

### LECTURA FCI

> **MIXTO · COMPLETA** — Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).

### RAZONES — qué está empujando el índice y hacia dónde va

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### CONTEXTO — qué tan inusual es este nivel y cuánto lleva

- **Nivel:** FCI **-1.14 ▼** — percentil **14**: más tenso que lo normal
- **Persist.:** el sesgo negativo lleva **7 barras** (reciente)
- **Frescura:** Data as of 2026-11-24 · Fuentes MIXTO · Curva 2026-11-24 · STALE; Credito 2026-11-25 · D-1 normal; Vol 2026-11-25 · STALE; DXY 2026-11-25
- **Estado tecn.:** Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado
- **Comparab.:** Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.

### RÉGIMEN

> **RESTRICTIVO · deteriorando**

- **Riesgo:** Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.
- *Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.*
- *FCI = termometro de contexto, no senial de entrada/salida.*

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

*169 celdas · 4 tablas. Ploteos: custom 102.39129020751336 · media(252) 97.37747354136356 · 101.01398787620423 · 93.74095920652289 · 104.65050221104491 · 90.1044448716822.*

### DXY DIARIO CONTEXT — 🟢 LIVE

| | |
|---|---|
| **USD STRENGTH** | **FUERTE** |
| Distancia / Z | **+5.01 pts · +1.38σ** — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.1 |
| Tendencia | CONTRACCION |
| VIX | 19.25 CALMO · 2026-12-01 |
| Bandas σ | ±1σ +3.64 ±2σ +7.27 |
| Media (252) | 97.38 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-12-01 |
| DATA AS OF | FX 2026-12-01 · DXY 2026-12-01 · VIX 2026-12-01 — Fuentes alineadas con el último período confirmado |

### Contribución por par — 🟢 LIVE 2026-12-01

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +56% | ↑ | ✗ | ✗ | ██▆▃▁ |
| CNY | ░░░██░░░░░ | -25% | ↓ | ✗ | ✗ | █▅▂▁█ |
| CAD | ░░░░░█░░░░ | +12% | ↑ | ✓ | ✓ | ▇▂▁█▇ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | ▁▁▂▃█ |
| GBP | ░░░░░░░░░░ | +3% | ↔ | ✗ | ✗ | █▇▆▃▁ |
| AUD | ░░░░░░░░░░ | -1% | ↔ | ✗ | ✗ | ▇▆█▁▃ |

*SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib*

### Setups tácticos (ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK)

| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⏸ NEUTRO | 1.0857 | 1.099 | 1.0659 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| AUD/USD | ↓ SHORT | 0.6623 | 0.6733 | 0.6458 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ⏸ NEUTRO | 1.3016 | 1.3167 | 1.279 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/CNY | ↓ SHORT | 6.6628 | 6.68 | 6.6369 | 1.5:1 | ✅ ACTIVO | CONFLICTO |
| USD/CAD | ⏸ NEUTRO | 1.4273 | 1.4401 | 1.4079 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 160.81 | 162.5 | 158.27 | 1.5:1 | ⏳ ESPERA | NEUTRO |

*SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-01 · DXY 2026-12-01 · VIX 2026-12-01*

### 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-12-01

**🟢 SITUACIÓN** — Dist +5.01 pts
> El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

**🔵 POR QUÉ** — Líder EUR +56% | MACD +0.1
> El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

**🟡 EXTENSIÓN** — 1σ 3.64 pts | 2σ 7.27 pts
> La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

**🟢 QUÉ ESPERAR** — Z +1.38σ | SIGNIFICATIVO
> El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.

**⏱ HORIZONTE** — DIARIO | Tendencia CONTRACCION
> En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

**🟢 RÉGIMEN** — VIX 19.25 | CALMO | 2026-12-01
> VIX por debajo de 20 (CALMO). Entorno risk-on; las correlaciones macro normales del dólar tienden a sostenerse.

**🟢 CONCLUSIÓN:** Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+56%) | Impulso MACD: +0.1 | Tendencia: CONTRACCION | DXY oficial: ✓ confirma

**🟢 CONFIRMACIÓN PARCIAL** · Confirmación sobre índice custom — RSI14 67 · MACD-hist +0.1 · ADX 19 (rango) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-12-01 · DXY 2026-12-01 · VIX 2026-12-01
