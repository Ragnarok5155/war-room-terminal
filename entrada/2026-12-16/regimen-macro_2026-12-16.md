# Régimen macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora de extracción:** 2026-12-16, 18:22 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo / temporalidad por indicador:**
  - Macro Regime Indicator (MRI): **SPY · 1W** (estado nativo)
  - Financial Conditions Index (FCI): **SPY · 1W**
  - DXY Macro Narrator: **SPY · 1D**
- **Método de extracción:** lectura directa del texto literal de las celdas en el modelo del estudio (`graphics()._primitivesCollection.dwgtablecells`). Sin OCR, sin capturas de pantalla.
- **Anomalías:** ninguna en estos tres indicadores. 0 estudios en `isFailed`. MRI y FCI son semanales con barra en curso (miércoles) → lecturas semanales WIP salvo donde el panel indica cierre confirmado.

---

## 1. Macro Regime Indicator (MRI) — SPY 1W

**Panel único · 128 celdas · 32 filas**

### ▌ RÉGIMEN ACTUAL

| Campo | Valor |
|---|---|
| Régimen | **SLOWDOWN** |
| Score | **-40.7 · EMA3** |
| Contexto TF | TF 1W · Desde NEUTRAL → SLOWDOWN hace 3W · Timeframe óptimo · W/M |
| CONF | 93.3% **HIGH** |
| HEALTH | 64.8/100 **HEALTHY** |
| AMPLITUD | 1/5 **DÉBIL** |
| Frescura / cobertura / banda | FRESH LIVE · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| BIAS | RISK-OFF CAUTIOUS · Info only |
| VECTOR RAW | ↓↑ RAW FRENANDO · EMA FRENANDO — ~4W \| break SLOWDOWN FLOOR → CONTRACTION — rate RAW -2.43/W · EMA -2.91/W |
| DIV FIN/REAL | 14.3 **ALINEADO** — 2Y–10Y 18.6 bps · obs 16-dic — CPI nov-26 · 3.7% YoY pen -20.6 ⚠ |
| PERSIST | 3/2 W **CONFIRMED** |
| DUR AVG | 3W / avg 5W **MID** |
| PROXY | W SLOWDOWN / SMOOTH SLOWDOWN |
| TREND | CONFIRMED |

Nota al pie de bloque: *CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2*

### ▌ ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 5.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | -4.2 | 0% ░░░░░░░░ · 52W · OAS 3.8% |
| Fortaleza DXY | ↘ LEVE − | -29.6 | 31.2% ██░░░░░░ · 260W · DXY 105.49 |
| Yield Curve | ↘ PLANA · B0 | -39 / A -25 | 7.7% █░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

*Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W*

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

1. **Rotación defensiva en curso** — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.
2. **Curva de rendimientos señaliza desaceleración** — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.
3. **Desinflación posible si momentum sigue cayendo** — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

*Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.*

### ▌ CONCLUSIÓN — CONFIRMADO

> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 64.8/100 HEALTHY · Conf 93.3% HIGH · Amplitud 1/5 DÉBIL.

- **ESCENARIO BASE:** Slowdown continúa mientras RAW/EMA sigan negativos
- **ESCENARIO RIESGO:** Deterioro a Contracción en ~4W

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

- **CONSIDERAR:** ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente
- **EVITAR:** ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum
- **TRIGGER:** Si score cruza bajo -50 → máxima defensiva
- **ETA próximo umbral RAW:** ~4W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -2.43/W · EMA -2.91/W

*Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.*

### Serie ploteada (última barra)

`n = 400` · timestamp 1797258600 · score RAW -40.672665722344306 · EMA3 -41.431668033032956 · otros campos: 4, 3, 28, 0, 4

---

## 2. Financial Conditions Index v3.1 — Producción Final — SPY 1W

**Panel único · 34 celdas · 17 filas**

| Campo | Contenido |
|---|---|
| **LECTURA FCI** (LIVE · COMPLETA) | Condiciones tensas; domina Equity. Tendencia: deterioro generalizado (casi todos los frentes ceden). |

### RAZONES — qué está empujando el índice y hacia dónde va

| Componente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▲ Volatil. | Volatilidad en niveles promedio — la volatilidad cede, relajando las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### CONTEXTO — qué tan inusual es este nivel y cuánto lleva

| Campo | Valor |
|---|---|
| Nivel | **FCI -1.45 ▼** — percentil 11: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva 9 barras (reciente) |
| Frescura | Data as of 2026-12-09 · Fuentes LIVE · Curva 2026-12-09; Credito 2026-12-09 · D-1 normal; Vol 2026-12-10; DXY 2026-12-09 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |
| **REGIMEN** | **RESTRICTIVO · deteriorando** |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |

*Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.*
*FCI = termometro de contexto, no senial de entrada/salida.*

### Serie ploteada (última barra)

`n = 400` · timestamp 1797258600 · FCI -1.4526050413308735 · componentes: -0.5203002205763323 · -0.37651323483505283 · -0.31672415145157723 · -0.09888016410289012 · -0.20178454273231042

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

**4 tablas · 169 celdas**

### Tabla 1 — DXY DIARIO CONTEXT 🟢 LIVE

| Campo | Valor |
|---|---|
| USD STRENGTH | **FUERTE** |
| Distancia / Z | +6.66 pts · +1.77σ — **SIGNIFICATIVO** |
| Impulso MACD | ↑ +0.2 |
| Tendencia | **EXPANSION** |
| VIX | 25.39 **ALERTA** · 2026-12-15 |
| Bandas σ | ±1σ +3.76  ±2σ +7.52 |
| Media (252) | 97.73 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-12-15 |
| DATA AS OF | FX 2026-12-15 · DXY 2026-12-15 · VIX 2026-12-15 — Fuentes alineadas con el último período confirmado |

### Tabla 2 — Contribución por par (🟢 LIVE · 2026-12-15)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +54% | ↑ | ✗ | ✗ | █▂▃▁▂ |
| CNY | ░░░░█░░░░░ | -16% | ↓ | ✓ | ✓ | ▁▂▃▇█ |
| CAD | ░░░░░██░░░ | +20% | ↑ | ✓ | ✓ | ▁▇▆██ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | ▁▆▄██ |
| GBP | ░░░░░░░░░░ | +5% | ↑ | ✗ | ✗ | █▃▃▁▁ |
| AUD | ░░░░░░░░░░ | +1% | ↔ | ✗ | ✗ | █▄▅▂▁ |

*SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib*

### Tabla 3 — Setups tácticos (ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK)

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0762 | 1.0899 | 1.0556 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6435 | 0.6548 | 0.6266 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.2843 | 1.2993 | 1.2617 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↑ LONG | 6.6999 | 6.6811 | 6.7281 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CAD | ↑ LONG | 1.4423 | 1.4276 | 1.4645 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 161.82 | 163.46 | 159.36 | 1.5:1 | ⏳ ESPERA | NEUTRO |

*ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-15 · DXY 2026-12-15 · VIX 2026-12-15*

### Tabla 4 — 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-12-15

**🟢 SITUACIÓN** (Dist +6.66 pts | Z +1.77σ)
> El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

**🔵 POR QUÉ** (Líder EUR +54% | MACD +0.2)
> El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

**🟡 EXTENSIÓN** (1σ 3.76 pts | 2σ 7.52 pts)
> La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

**🟢 QUÉ ESPERAR** (Z +1.77σ | SIGNIFICATIVO)
> El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule.

**⏱ HORIZONTE** (DIARIO | Tendencia EXPANSION)
> En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

**🟡 RÉGIMEN** (VIX 25.39 | ALERTA | 2026-12-15)
> VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

**🟢 CONCLUSIÓN:**
> Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum (RSI/MACD/DMI) CONFIRMA plenamente el sesgo: el agregado, su impulso y la fuerza de tendencia van todos en la misma dirección.
> Líder: EUR (+54%) | Impulso MACD: +0.2 | Tendencia: EXPANSION | DXY oficial: ✓ confirma

**🟢 CONFIRMACIÓN PLENA** · Confirmación sobre índice custom — RSI14 76 · MACD-hist +0.2 · ADX 32 (tendencia) · Score 3/3 · DATOS 🟢 LIVE · FX 2026-12-15 · DXY 2026-12-15 · VIX 2026-12-15

### Serie ploteada (última barra)

`n = 400` · timestamp 1797431400 · índice custom 104.38297590228177 · media 97.72691428882676 · bandas: 101.48870054678892 / 93.9651280308646 / 105.25048680475109 / 90.20334177290243
