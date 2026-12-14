# Régimen macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora local:** 2026-12-08 18:22 (UTC-3)
- **Símbolo y temporalidad por indicador:**
  - Macro Regime Indicator (MRI): SPY · 1W
  - Financial Conditions Index v3.1: SPY · 1W
  - DXY Macro Narrator v4.2.8.1: SPY · 1D
- **Método de extracción:** lectura literal de las celdas del modelo del estudio en TradingView (`tableCells` / `_primitivesDataById`). Sin OCR, sin capturas. Complemento numérico vía series ploteadas.
- **Anomalías:** ninguna en estos tres indicadores. Los 10 estudios cargaron sin `isFailed`. Restauración a SPY 1W verificada (`{"sym":"SPY","tf":"1W","panes":10,"maximizadas":0,"failed":0}`).

---

## 1. Macro Regime Indicator (MRI) — SPY 1W

> Semanal en curso: lunes 8-dic, barra 1W abierta. El panel no declara WIP explícito; marca `FRESH LIVE · COB 100%`.

### Régimen actual

| Campo | Valor |
|---|---|
| Régimen | **SLOWDOWN** |
| Score | **-41.8 · EMA3** |
| Contexto TF | TF 1W · Desde NEUTRAL → SLOWDOWN hace 2W · Timeframe óptimo · W/M |
| Confianza | CONF 82.2% HIGH |
| Health | HEALTH 50/100 FRAGILE |
| Amplitud | AMPLITUD 1/5 DÉBIL |
| Frescura / cobertura / banda | FRESH LIVE · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| Sesgo | BIAS DEFENSIVE · Deteriorating regime (info only) |

### Vector y divergencias

| Campo | Valor |
|---|---|
| VECTOR RAW | ↓↓ RAW DETERIORANDO · EMA DETERIORANDO |
| Proyección | ~2W \| break SLOWDOWN FLOOR → CONTRACTION |
| Tasa | rate RAW -3.42/W · EMA -3.86/W |
| DIV FIN/REAL | 21.3 LEVE ADELANTO |
| Referencia curva | 2Y–10Y 19.4 bps · obs 8-dic |
| CPI | CPI oct-26 · 3.9% YoY · pen -24.7 ⚠ |
| PERSIST | 2/2 W CONFIRMED |
| DUR AVG | 2W / avg 5W MID |
| PROXY | W SLOWDOWN / SMOOTH SLOWDOWN |
| TREND | CONFIRMED |

Nota de fuente: `CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2`

### ¿Por qué? — Componentes

| Componente | Estado | Score | Percentil · Ventana |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 3.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | 5.3 | 3.8% ░░░░░░░░ · 52W · OAS 3.55% |
| Fortaleza DXY | ↘ LEVE − | -26.7 | 36.9% ███░░░░░ · 260W · DXY 104.95 |
| Yield Curve | ▼ PLANA · B0 | -47.7 / A -25 | 5.8% ░░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ¿Qué produce? — Consecuencias de mercado

1. **Rotación defensiva en curso** — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.
2. **Curva de rendimientos señaliza desaceleración** — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.
3. **Desinflación posible si momentum sigue cayendo** — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

> Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### Conclusión — CONFIRMADO

> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 50/100 FRAGILE · Conf 82.2% HIGH · Amplitud 1/5 DÉBIL.

- **ESCENARIO BASE:** Slowdown continúa mientras RAW/EMA sigan negativos
- **ESCENARIO RIESGO:** Deterioro a Contracción en ~2W

### Plan de acción (info only · no es asesoramiento financiero)

**CONSIDERAR:** ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente

**EVITAR:** ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum

**TRIGGER:** Si score cruza bajo -50 → máxima defensiva

**ETA próximo umbral RAW:** ~2W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -3.42/W · EMA -3.86/W

> Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

### Valores ploteados

`n = 1206` barras. Última: score -41.78031967229187 · EMA -43.89446290396201 · estado 4 · aux 5 / 28 / 0 / 4

---

## 2. Financial Conditions Index v3.1 — Producción Final — SPY 1W

### Lectura FCI — LIVE · COMPLETA

> Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).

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
| Nivel | FCI **-1.26 ▼** — percentil 12: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva 8 barras (reciente) |
| Frescura | Data as of 2026-12-02 · Fuentes LIVE · Curva 2026-12-02; Credito 2026-12-02 · D-1 normal; Vol 2026-12-03; DXY 2026-12-02 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |
| **REGIMEN** | **RESTRICTIVO · deteriorando** |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |

> Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.
> FCI = termometro de contexto, no senial de entrada/salida.

### Valores ploteados

`n = 1206`. FCI -1.264360929667203 · componentes: -0.31273988891039806 / -0.3400352332892169 / -0.3999242578799011 / -0.17378226479450914 / -0.15793162114558149

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

> Indicador válido solo en diario. Leído en estado SPY 1D, sin banda STALE.

### DXY Diario Context — 🟢 LIVE

| Campo | Valor |
|---|---|
| USD STRENGTH | **FUERTE** |
| Distancia / Z | +5.14 pts · +1.4σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.13 |
| Tendencia | EXPANSION |
| VIX | 23.25 ALERTA · 2026-12-07 |
| Bandas σ | ±1σ +3.68 ±2σ +7.36 |
| Media (252) | 97.5 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-12-07 |
| DATA AS OF | FX 2026-12-07 · DXY 2026-12-07 · VIX 2026-12-07 — Fuentes alineadas con el último período confirmado |

### Contribución por par (🟢 LIVE · 2026-12-07)

| Par | Barra | % | Dir | SMA | RSI | Spark |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +56% | ↑ | ✗ | ✗ | ▆▄▁▂█ |
| CNY | ░░░██░░░░░ | -24% | ↓ | ✓ | ✗ | ▃▁▁█▅ |
| CAD | ░░░░░█░░░░ | +12% | ↑ | ✗ | ✓ | █▂▇▁▄ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | ▇▇█▅▁ |
| GBP | ░░░░░░░░░░ | +4% | ↑ | ✗ | ✗ | █▇▁▃▅ |
| AUD | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | ▆█▆▁▁ |

> SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### Setups tácticos (ilustrativo — no es señal del framework)

| Par | Setup | Entry | SL | TP | RR | Timing | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⏸ NEUTRO | 1.0871 | 1.0997 | 1.0681 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| AUD/USD | ⏸ NEUTRO | 0.6582 | 0.6689 | 0.6422 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| GBP/USD | ⏸ NEUTRO | 1.2996 | 1.314 | 1.2781 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/CNY | ⏸ NEUTRO | 6.6656 | 6.6829 | 6.6397 | 1.5:1 | ✅ ACTIVO | NEUTRO |
| USD/CAD | ⏸ NEUTRO | 1.4249 | 1.4382 | 1.4049 | 1.5:1 | ✅ ACTIVO | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 160.34 | 162.04 | 157.79 | 1.5:1 | ⏳ ESPERA | NEUTRO |

> ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-07 · DXY 2026-12-07 · VIX 2026-12-07

### Lectura del dólar — Diario · 🟢 LIVE · FX 2026-12-07

**🟢 SITUACIÓN** (Dist +5.14 pts \| Z +1.4σ)
El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

**🔵 POR QUÉ** (Líder EUR +56% \| MACD +0.13)
El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

**🟡 EXTENSIÓN** (1σ 3.68 pts \| 2σ 7.36 pts)
La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

**🟢 QUÉ ESPERAR** (Z +1.4σ \| SIGNIFICATIVO)
El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule.

**⏱ HORIZONTE** (DIARIO \| Tendencia EXPANSION)
En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

**🟡 RÉGIMEN** (VIX 23.25 \| ALERTA \| 2026-12-07)
VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

**🟢 CONCLUSIÓN:** Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime.
Líder: EUR (+56%) \| Impulso MACD: +0.13 \| Tendencia: EXPANSION \| DXY oficial: ✓ confirma

**🟢 CONFIRMACIÓN PARCIAL** · Confirmación sobre índice custom — RSI14 66 · MACD-hist +0.13 · ADX 24 (transición) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-12-07 · DXY 2026-12-07 · VIX 2026-12-07

### Valores ploteados

`n = 703`. Índice custom 102.63810769116131 · media 97.50212712352177 · +1σ 101.1826090982092 · -1σ 93.82164514883435 · +2σ 104.86309107289664 · -2σ 90.14116317414691
