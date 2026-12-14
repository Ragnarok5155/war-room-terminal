# Régimen Macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora de extracción:** 2026-12-09, 18:20 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo y temporalidad por indicador:**
  - Macro Regime Indicator (MRI) — SPY · 1W
  - Financial Conditions Index v3.1 (FCI) — SPY · 1W
  - DXY Macro Narrator v4.2.8.1 — SPY · 1D
- **Método de extracción:** lectura directa del modelo del estudio en TradingView (`graphics()._primitivesCollection.dwgtablecells` → texto literal de celda). Sin OCR, sin capturas. Complemento numérico vía `study.data()._items`.
- **Anomalías:** ninguna en estos tres indicadores. `isFailed = 0` en los 10 estudios del layout. Lecturas WIP esperables (miércoles) en MRI y FCI; ver notas por indicador.

---

## 1. Macro Regime Indicator (MRI) — SPY 1W

**Panel:** 128 celdas, 1 tabla. Estado: semanal en curso (miércoles → barra 1W abierta).

### ▌ RÉGIMEN ACTUAL

| Campo | Valor |
|---|---|
| Régimen | **SLOWDOWN** |
| Score | **-42.3 · EMA3** |
| Contexto TF | TF 1W · Desde NEUTRAL → SLOWDOWN hace 2W · Timeframe óptimo · W/M |
| CONF | 77.1% HIGH |
| HEALTH | 49/100 FRAGILE |
| AMPLITUD | 1/5 DÉBIL |
| Frescura | FRESH LIVE · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| BIAS | DEFENSIVE · Deteriorating regime *(info only)* |

### Vector y estructura

- **VECTOR RAW:** ↓↓ RAW DETERIORANDO · EMA DETERIORANDO · ~2W · break SLOWDOWN FLOOR → CONTRACTION · rate RAW -3.68/W · EMA -3.99/W
- **DIV FIN/REAL:** 20.4 LEVE ADELANTO · 2Y–10Y 16.5 bps · obs 9-dic · CPI oct-26 · 3.9% YoY pen -24.7 ⚠
- **PERSIST:** 2/2 W CONFIRMED · **DUR AVG** 2W / avg 5W MID · **PROXY** W SLOWDOWN / SMOOTH SLOWDOWN · **TREND** CONFIRMED
- Nota de fuente: *CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2*

### ▌ ¿POR QUÉ? — COMPONENTES

| Componente | Estado | Score | Percentil · ventana |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 3.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | 1.7 | 1.9% ░░░░░░░░ · 52W · OAS 3.55% |
| Fortaleza DXY | ↘ LEVE − | -26.7 | 36.9% ███░░░░░ · 260W · DXY 104.95 |
| Yield Curve | ▼ PLANA · B0 | -48.5 / A -25 | 3.8% ░░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

1. **Rotación defensiva en curso** — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.
2. **Curva de rendimientos señaliza desaceleración** — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.
3. **Desinflación posible si momentum sigue cayendo** — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

*Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.*

### ▌ CONCLUSIÓN — CONFIRMADO

> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 49/100 FRAGILE · Conf 77.1% HIGH · Amplitud 1/5 DÉBIL.

- **ESCENARIO BASE:** Slowdown continúa mientras RAW/EMA sigan negativos
- **ESCENARIO RIESGO:** Deterioro a Contracción en ~2W

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

- **CONSIDERAR:** ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente
- **EVITAR:** ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum
- **TRIGGER:** Si score cruza bajo -50 → máxima defensiva
- **ETA próximo umbral RAW:** ~2W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -3.68/W · EMA -3.99/W

*Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.*

---

## 2. Financial Conditions Index v3.1 — Producción Final — SPY 1W

**Panel:** 34 celdas, 1 tabla.

### LECTURA FCI · LIVE · COMPLETA

> Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).

### RAZONES — qué está empujando el índice y hacia dónde va

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### CONTEXTO — qué tan inusual es este nivel y cuánto lleva

| Campo | Valor |
|---|---|
| Nivel | FCI **-1.26 ▼** — percentil **12**: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva **8 barras** (reciente) |
| Frescura | Data as of 2026-12-02 · Fuentes LIVE · Curva 2026-12-02; Credito 2026-12-02 · D-1 normal; Vol 2026-12-03; DXY 2026-12-02 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |
| **REGIMEN** | **RESTRICTIVO · deteriorando** |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |

*Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.*
*FCI = termometro de contexto, no senial de entrada/salida.*

**Series ploteadas (último valor):** FCI -1.26436 · componentes -0.31274 / -0.34004 / -0.39992 / -0.17378 / -0.15793

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

**Panel:** 169 celdas, 4 tablas. Estado diario (temporalidad válida; en 1W este indicador muestra STALE permanente por diseño).

### Tabla 1 — DXY DIARIO CONTEXT · 🟢 LIVE

| Campo | Valor |
|---|---|
| USD STRENGTH | **FUERTE** |
| Distancia / Z | **+5.42 pts · +1.47σ** — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.13 |
| Tendencia | EXPANSION |
| VIX | 21.84 ALERTA · 2026-12-08 |
| Bandas σ | ±1σ +3.69 ±2σ +7.38 |
| Media (252) | 97.54 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-12-08 |
| DATA AS OF | FX 2026-12-08 · DXY 2026-12-08 · VIX 2026-12-08 — Fuentes alineadas con el último período confirmado |

### Tabla 2 — Contribución por par (🟢 LIVE · 2026-12-08)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +53% | ↑ | ✗ | ✗ | ▄▁▂█▇ |
| CNY | ░░░██░░░░░ | -22% | ↓ | ✓ | ✓ | ▁▁▆▄█ |
| CAD | ░░░░░██░░░ | +16% | ↑ | ✗ | ✓ | ▂█▁▅▅ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | ▇█▅▁▆ |
| GBP | ░░░░░░░░░░ | +4% | ↑ | ✗ | ✗ | █▁▃▅█ |
| AUD | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | █▆▂▂▁ |

*SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib*

### Tabla 3 — Setups tácticos (ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK)

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⏸ NEUTRO | 1.0864 | 1.0987 | 1.0679 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| AUD/USD | ⏸ NEUTRO | 0.6577 | 0.6682 | 0.6421 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| GBP/USD | ⏸ NEUTRO | 1.3015 | 1.3154 | 1.2806 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/CNY | ↑ LONG | 6.6738 | 6.6564 | 6.6999 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CAD | ⏸ NEUTRO | 1.425 | 1.438 | 1.4054 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 160.72 | 162.4 | 158.2 | 1.5:1 | ⏳ ESPERA | NEUTRO |

*ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-08 · DXY 2026-12-08 · VIX 2026-12-08*

### Tabla 4 — 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-12-08

**🟢 SITUACIÓN** (Dist +5.42 pts | Z +1.47σ): El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

**🔵 POR QUÉ** (Líder EUR +53% | MACD +0.13): El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

**🟡 EXTENSIÓN** (1σ 3.69 pts | 2σ 7.38 pts): La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

**🟢 QUÉ ESPERAR** (Z +1.47σ | SIGNIFICATIVO): El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.

**⏱ HORIZONTE** (DIARIO | Tendencia EXPANSION): En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

**🟡 RÉGIMEN** (VIX 21.84 | ALERTA | 2026-12-08): VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

**🟢 CONCLUSIÓN:** Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+53%) | Impulso MACD: +0.13 | Tendencia: EXPANSION | DXY oficial: ✓ confirma

**🟢 CONFIRMACIÓN PARCIAL** · Confirmación sobre índice custom — RSI14 69 · MACD-hist +0.13 · ADX 25 (transición) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-12-08 · DXY 2026-12-08 · VIX 2026-12-08

**Series ploteadas (último valor):** índice custom 102.9606 · media 97.5366 · +1σ 101.2273 · -1σ 93.8458 · +2σ 104.9181 · -2σ 90.1550
