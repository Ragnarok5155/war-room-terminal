# Régimen macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora de extracción:** 2026-12-10, 18:22 (hora local UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo y temporalidad por indicador:**
  - Macro Regime Indicator (MRI) — SPY · 1W
  - Financial Conditions Index (FCI) — SPY · 1W
  - DXY Macro Narrator — SPY · 1D
- **Método de extracción:** lectura literal del modelo del estudio (`graphics()._primitivesCollection.dwgtablecells` → `_primitivesDataById`). Transcripción exacta de celdas, sin OCR ni capturas.
- **Anomalías:** ninguna en estos tres indicadores. Los tres semanales están en barra en curso (jueves): MRI y FCI son lecturas WIP de la semana abierta.

---

## 1. Macro Regime Indicator (MRI) — SPY · 1W

### Régimen actual

| Campo | Valor literal |
|---|---|
| Régimen | **SLOWDOWN** |
| Score | `Score  -40.2 · EMA3` |
| Contexto | `TF 1W  ·  Desde NEUTRAL  →  SLOWDOWN  hace 2W  ·  Timeframe óptimo · W/M` |
| Confianza | `CONF  97.6%  HIGH` |
| Health | `HEALTH  54.9/100  FRAGILE` |
| Amplitud | `AMPLITUD  1/5  DÉBIL` |
| Frescura / cobertura / banda | `FRESH LIVE · COB 100% · BANDA -50 / -30` |
| Nota amplitud | `Weak breadth` |
| Bias | `BIAS  DEFENSIVE  ·  Deteriorating regime` · `info only` |

### Vector y divergencia

| Fila | Celdas |
|---|---|
| VECTOR RAW | `↓↓  RAW DETERIORANDO · EMA FRENANDO` / `~3W \| break SLOWDOWN FLOOR → CONTRACTION` / `rate RAW -3.17/W · EMA -3.47/W` |
| DIV FIN/REAL | `18.2  LEVE ADELANTO` / `2Y–10Y 15.4 bps · obs 10-dic` / `CPI nov-26 · 3.7% YoY  pen -20.6  ⚠` |
| PERSIST | `PERSIST  2/2 W  CONFIRMED` / `DUR AVG  2W / avg 5W  MID` / `PROXY  W SLOWDOWN / SMOOTH SLOWDOWN` / `TREND CONFIRMED` |

Nota al pie de bloque: `CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2`

### ¿Por qué? — Componentes

| Componente | Estado | Score | Percentil · ventana |
|---|---|---|---|
| Fed Cycle | `▼  NEGATIVO` | `-57` | `3.8%  ░░░░░░░░  · 52W · Fed 3.88%` |
| Credit Spreads | `→  NEUTRO` | `-6.4` | `0%  ░░░░░░░░  · 52W · OAS 3.55%` |
| Fortaleza DXY | `↘  LEVE −` | `-26.7` | `36.9%  ███░░░░░  · 260W · DXY 104.95` |
| Yield Curve | `▼  PLANA · B0` | `-49 / A -25` | `3.8%  ░░░░░░░░  · 52W` |
| Momentum Eco. | `▲ real / SPX OFF · real` | `R 41.7 / M 41.7` | `53.8%  ████░░░░  · 52W` |

Cobertura: `Cobertura 100% / mín 75%` — `Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W`

### ¿Qué produce? — Consecuencias de mercado

1. `01  Rotación defensiva en curso` — `Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.`
2. `02  Curva de rendimientos señaliza desaceleración` — `La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.`
3. `03  Desinflación posible si momentum sigue cayendo` — `Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.`

Pie: `Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.`

### Conclusión — CONFIRMADO

`SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 54.9/100  FRAGILE · Conf 97.6%  HIGH · Amplitud 1/5 DÉBIL.`

- `ESCENARIO BASE` — `Slowdown continúa mientras RAW/EMA sigan negativos`
- `ESCENARIO RIESGO` — `Deterioro a Contracción en ~3W`

### Plan de acción (`Info only · no es asesoramiento financiero`)

- `CONSIDERAR`: `✓  Aumentar duration en bonos soberanos` · `✓  Rotar a defensivos (utilities, staples, healthcare)` · `✓  Reducir exposición HY gradualmente`
- `EVITAR`: `✗  Aumentar exposición a HY o equity cíclico` · `✗  Apalancamiento en activos de crédito` · `✗  Comprar growth antes de estabilizar momentum`
- `TRIGGER  Si score cruza bajo -50 → máxima defensiva`
- `ETA próximo umbral RAW`: `~3W  →  CONTRACTION` / `break  SLOWDOWN FLOOR` / `rate RAW -3.17/W · EMA -3.47/W`

Pie: `Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.`

### Serie ploteada (última barra)

`n = 1206` · valores: `[1796653800, null, null, null, null, -40.24151130220594, 4, -42.88599990504311, null, null, 5, 28, 0, 4, null, null, null, null, null, 0, 0, 0, 0, 0, 0, 0, 0]`

---

## 2. Financial Conditions Index v3.1 — Producción Final — SPY · 1W

### Lectura

| Campo | Valor literal |
|---|---|
| LECTURA FCI | `LIVE · COMPLETA` — `Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).` |

### Razones (`que esta empujando el indice y hacia donde va`)

| Frente | Texto |
|---|---|
| `▼ Equity` | `Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones.` |
| `▼ Curva` | `Curva plana o invertida: senial restrictiva de tasas — y cediendo.` |
| `▼ Credito` | `HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones.` |
| `▼ Volatil.` | `Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones.` |
| `▼ Dolar` | `Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones.` |

### Contexto (`que tan inusual es este nivel y cuanto lleva`)

| Campo | Valor literal |
|---|---|
| Nivel | `FCI -1.26 ▼ — percentil 12: mas tenso que lo normal` |
| Persist. | `el sesgo negativo lleva 8 barras (reciente)` |
| Frescura | `Data as of 2026-12-02 · Fuentes LIVE · Curva 2026-12-02; Credito 2026-12-02 · D-1 normal; Vol 2026-12-03; DXY 2026-12-02` |
| Estado tecn. | `Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado` |
| Comparab. | `Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.` |
| REGIMEN | `RESTRICTIVO · deteriorando` |
| Riesgo | `Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.` |

Pies: `Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.` · `FCI = termometro de contexto, no senial de entrada/salida.`

### Serie ploteada (última barra)

`n = 1206` · valores: `[1796653800, 709907183, -1.264360929667203, 4283454447, -0.31273988891039806, -0.3400352332892169, -0.3999242578799011, -0.17378226479450914, -0.15793162114558149, 0, 0, 0, 0, 0]`

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

### Contexto diario

| Campo | Valor literal |
|---|---|
| DXY DIARIO CONTEXT | `🟢 LIVE` |
| USD STRENGTH | `FUERTE` |
| Distancia / Z | `+5.22 pts · +1.41σ` — `SIGNIFICATIVO` |
| Impulso MACD | `↑ +0.11` |
| Tendencia | `EXPANSION` |
| VIX | `20.72  ALERTA · 2026-12-09` |
| Bandas σ | `±1σ +3.7  ±2σ +7.4` |
| Media (252) | `97.57` |
| DXY OFICIAL | `✓ CONFIRMA · 2026-12-09` |
| DATA AS OF | `FX 2026-12-09 · DXY 2026-12-09 · VIX 2026-12-09` / `Fuentes alineadas con el último período confirmado` |

### Contribución por par (`🟢 LIVE 2026-12-09`)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | `░░░░░█████` | `+53%` | `↑` | `✗` | `✗` | `▁▂▆▅█` |
| CNY | `░░░██░░░░░` | `-23%` | `↓` | `✓` | `✓` | `▁▆▄██` |
| CAD | `░░░░░██░░░` | `+17%` | `↑` | `✓` | `✓` | `▅▁▃▃█` |
| JPY | `░░░░░░░░░░` | `+4%` | `↑` | `✓` | `✓` | `▇▄▁▅█` |
| GBP | `░░░░░░░░░░` | `+3%` | `↑` | `✗` | `✗` | `▁▂▃▅█` |
| AUD | `░░░░░░░░░░` | `0%` | `↔` | `✗` | `✗` | `█▂▂▁▄` |

Pie: `SMA/RSI: ✓=OK ✗=NO  SPARK=5 cierres  BARRA=contrib`

### Setups tácticos (tabla propia del indicador)

| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | `⏸ NEUTRO` | `1.089` | `1.1016` | `1.0701` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |
| AUD/USD | `⏸ NEUTRO` | `0.66` | `0.6706` | `0.6442` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |
| GBP/USD | `⏸ NEUTRO` | `1.3052` | `1.3194` | `1.2838` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |
| USD/CNY | `↑ LONG` | `6.6734` | `6.6568` | `6.6983` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| USD/CAD | `↑ LONG` | `1.4293` | `1.4152` | `1.4504` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| USD/JPY | `⏸ NEUTRO` | `161.01` | `162.72` | `158.45` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |

Pie: `ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS  ·  DATOS 🟢 LIVE · FX 2026-12-09 · DXY 2026-12-09 · VIX 2026-12-09`

### Lectura del dólar — Diario (`🟢 LIVE · FX 2026-12-09`)

| Bloque | Encabezado | Texto |
|---|---|---|
| Situación | `🟢 SITUACIÓN / Dist +5.22 pts \| Z +1.41σ` | `El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.` |
| Por qué | `🔵 POR QUÉ / Líder EUR +53% \| MACD +0.11` | `El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.` |
| Extensión | `🟡 EXTENSIÓN / 1σ 3.7 pts \| 2σ 7.4 pts` | `La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.` |
| Qué esperar | `🟢 QUÉ ESPERAR / Z +1.41σ \| SIGNIFICATIVO` | `El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule.` |
| Horizonte | `⏱ HORIZONTE / DIARIO \| Tendencia EXPANSION` | `En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.` |
| Régimen | `🟡 RÉGIMEN / VIX 20.72 \| ALERTA \| 2026-12-09` | `VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.` |

Conclusión literal:

`🟢 CONCLUSIÓN: Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum (RSI/MACD/DMI) CONFIRMA plenamente el sesgo: el agregado, su impulso y la fuerza de tendencia van todos en la misma dirección.`
`Líder: EUR (+53%)  |  Impulso MACD: +0.11  |  Tendencia: EXPANSION  |  DXY oficial: ✓ confirma`

`🟢 CONFIRMACIÓN PLENA  ·  Confirmación sobre índice custom — RSI14 66 · MACD-hist +0.11 · ADX 25 (tendencia) · Score 3/3  ·  DATOS 🟢 LIVE · FX 2026-12-09 · DXY 2026-12-09 · VIX 2026-12-09`

### Serie ploteada (última barra)

`n = 703` · valores: `[1796913000, 102.78547369380087, 97.56960177211523, 101.26994348973359, 93.86926005449688, 104.97028520735196, 90.1689183368785, 0, 0, 0, 0]`
