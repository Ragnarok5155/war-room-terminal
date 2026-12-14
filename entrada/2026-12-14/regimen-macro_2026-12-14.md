# Régimen macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora de extracción:** 2026-12-14, 16:20 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo/temporalidad por indicador:**
  - Macro Regime Indicator — SPY · 1W
  - Financial Conditions Index v3.1 — SPY · 1W
  - DXY Macro Narrator v4.2.8.1 — SPY · 1D
- **Método de extracción:** lectura literal de celdas desde el modelo del estudio (`graphics()._primitivesCollection.dwgtablecells`). Sin OCR, sin capturas. Transcripción exacta.
- **Anomalías:** ninguna en este archivo. 0 estudios con `isFailed`. Los tres paneles materializaron todas sus celdas.
- **FINAL vs WIP:** hoy es lunes 2026-12-14; los paneles semanales (MRI, FCI) operan sobre la barra semanal en curso. MRI publica Score con EMA3 y marca TREND CONFIRMED; FCI declara `LIVE · COMPLETA` con `Data as of 2026-12-09`.

---

## 1. Macro Regime Indicator — SPY · 1W

**Celdas materializadas:** 128 · 1 tabla · plot activo (`n=1206`, último valor score −41.8673, EMA −43.8209)

### ▌ RÉGIMEN ACTUAL

| Campo | Valor literal |
|---|---|
| Régimen | `SLOWDOWN` |
| Score | `Score  -41.9 · EMA3` |
| Contexto TF | `TF 1W  ·  Desde NEUTRAL  →  SLOWDOWN  hace 3W  ·  Timeframe óptimo · W/M` |
| Confianza | `CONF  81.3%  HIGH` |
| Health | `HEALTH  55.6/100  FRAGILE` |
| Amplitud | `AMPLITUD  1/5  DÉBIL` |
| Frescura / cobertura / banda | `FRESH MIXTO · COB 100% · BANDA -50 / -30` |
| Nota amplitud | `Weak breadth` · `info only` |
| Sesgo | `BIAS  DEFENSIVE  ·  Deteriorating regime` |

### Vector y trayectoria

| Campo | Valor literal |
|---|---|
| VECTOR RAW | `↓↓  RAW DETERIORANDO · EMA FRENANDO` |
| ETA | `~3W \| break SLOWDOWN FLOOR → CONTRACTION` |
| Ritmo | `rate RAW -3.03/W · EMA -3.21/W` |
| DIV FIN/REAL | `13.3  ALINEADO` |
| Referencia curva | `2Y–10Y 13 bps · obs 14-dic` |
| Referencia CPI | `CPI nov-26 · 3.7% YoY  pen -20.6  ⚠` |
| Persistencia | `PERSIST  3/2 W  CONFIRMED` |
| Duración | `DUR AVG  3W / avg 5W  MID` |
| Proxy | `PROXY  W SLOWDOWN / SMOOTH SLOWDOWN` |
| Tendencia | `TREND CONFIRMED` |

Nota de fuente: `CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2`

### ▌ ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | `▼  NEGATIVO` | `-57` | `5.8%  ░░░░░░░░  · 52W · Fed 3.88%` |
| Credit Spreads | `↘  LEVE −` | `-10.4` | `0%  ░░░░░░░░  · 52W · OAS 3.8%` |
| Fortaleza DXY | `↘  LEVE −` | `-29.6` | `31.2%  ██░░░░░░  · 260W · DXY 105.49` |
| Yield Curve | `▼  PLANA · B0` | `-44.6 / A -25` | `7.7%  █░░░░░░░  · 52W` |
| Momentum Eco. | `▲ real / SPX OFF · real` | `R 41.7 / M 41.7` | `53.8%  ████░░░░  · 52W` |

`Cobertura 100% / mín 75%` — `Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W`

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

1. `01  Rotación defensiva en curso` — `Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.`
2. `02  Curva de rendimientos señaliza desaceleración` — `La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.`
3. `03  Desinflación posible si momentum sigue cayendo` — `Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.`

`Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.`

### ▌ CONCLUSIÓN — CONFIRMADO

`SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 55.6/100  FRAGILE · Conf 81.3%  HIGH · Amplitud 1/5 DÉBIL.`

- `ESCENARIO BASE` — `Slowdown continúa mientras RAW/EMA sigan negativos`
- `ESCENARIO RIESGO` — `Deterioro a Contracción en ~3W`

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

- `CONSIDERAR`: `✓  Aumentar duration en bonos soberanos` · `✓  Rotar a defensivos (utilities, staples, healthcare)` · `✓  Reducir exposición HY gradualmente`
- `EVITAR`: `✗  Aumentar exposición a HY o equity cíclico` · `✗  Apalancamiento en activos de crédito` · `✗  Comprar growth antes de estabilizar momentum`
- `TRIGGER  Si score cruza bajo -50 → máxima defensiva`
- `ETA próximo umbral RAW`: `~3W  →  CONTRACTION` · `break  SLOWDOWN FLOOR` · `rate RAW -3.03/W · EMA -3.21/W`

`Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.`

---

## 2. Financial Conditions Index v3.1 — Produccion Final · SPY · 1W

**Celdas materializadas:** 34 · 1 tabla · plot activo (`n=1206`, FCI −1.4528; componentes −0.5203 / −0.3765 / −0.3167 / −0.0989 / −0.2018)

| Campo | Valor literal |
|---|---|
| LECTURA FCI | `LIVE · COMPLETA` — `Condiciones tensas; domina Equity. Tendencia: deterioro generalizado (casi todos los frentes ceden).` |
| RAZONES | `que esta empujando el indice y hacia donde va` |
| `▼ Equity` | `Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones.` |
| `▼ Curva` | `Curva plana o invertida: senial restrictiva de tasas — y cediendo.` |
| `▼ Credito` | `HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones.` |
| `▲ Volatil.` | `Volatilidad en niveles promedio — la volatilidad cede, relajando las condiciones.` |
| `▼ Dolar` | `Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones.` |
| CONTEXTO | `que tan inusual es este nivel y cuanto lleva` |
| Nivel | `FCI -1.45 ▼ — percentil 11: mas tenso que lo normal` |
| Persist. | `el sesgo negativo lleva 9 barras (reciente)` |
| Frescura | `Data as of 2026-12-09 · Fuentes LIVE · Curva 2026-12-09; Credito 2026-12-09 · D-1 normal; Vol 2026-12-10; DXY 2026-12-09` |
| Estado tecn. | `Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado` |
| Comparab. | `Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.` |
| REGIMEN | `RESTRICTIVO · deteriorando` |
| Riesgo | `Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.` |

Notas al pie: `Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.` · `FCI = termometro de contexto, no senial de entrada/salida.`

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

**Celdas materializadas:** 169 · 4 tablas · plot activo (`n=703`; índice custom 103.8705, media 97.6423, bandas 101.3725 / 93.9122 / 105.1027 / 90.1820)

### Tabla 1 — DXY DIARIO CONTEXT (`🟢 LIVE`)

| Campo | Valor literal |
|---|---|
| USD STRENGTH | `FUERTE` |
| Distancia / Z | `+6.23 pts · +1.67σ` — `SIGNIFICATIVO` |
| Impulso MACD | `↑ +0.16` |
| Tendencia | `EXPANSION` |
| VIX | `23.24  ALERTA · 2026-12-11` |
| Bandas σ | `±1σ +3.73  ±2σ +7.46` |
| Media (252) | `97.64` |
| DXY OFICIAL | `✓ CONFIRMA · 2026-12-11` |
| DATA AS OF | `FX 2026-12-11 · DXY 2026-12-11 · VIX 2026-12-11` — `Fuentes alineadas con el último período confirmado` |

### Tabla 2 — Contribución por par (`🟢 LIVE · 2026-12-11`)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | `░░░░░█████` | `+54%` | `↑` | `✗` | `✗` | `▇▇█▁▂` |
| CNY | `░░░██░░░░░` | `-18%` | `↓` | `✓` | `✓` | `▁▅▅▇█` |
| CAD | `░░░░░██░░░` | `+19%` | `↑` | `✓` | `✓` | `▁▁▃█▇` |
| JPY | `░░░░░░░░░░` | `+4%` | `↑` | `✓` | `✓` | `▁▃▅█▇` |
| GBP | `░░░░░░░░░░` | `+5%` | `↑` | `✗` | `✗` | `▅▆█▁▁` |
| AUD | `░░░░░░░░░░` | `+1%` | `↔` | `✗` | `✗` | `▇▆█▁▂` |

`SMA/RSI: ✓=OK ✗=NO  SPARK=5 cierres  BARRA=contrib`

### Tabla 3 — Setups tácticos (ilustrativos)

| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | `↓ SHORT` | `1.0783` | `1.0924` | `1.0571` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| AUD/USD | `↓ SHORT` | `0.6522` | `0.6635` | `0.6353` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| GBP/USD | `↓ SHORT` | `1.2915` | `1.3069` | `1.2685` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| USD/CNY | `↑ LONG` | `6.6803` | `6.6636` | `6.7053` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| USD/CAD | `↑ LONG` | `1.4379` | `1.4228` | `1.4606` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| USD/JPY | `⏸ NEUTRO` | `161.35` | `163.07` | `158.78` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |

`ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS  ·  DATOS 🟢 LIVE · FX 2026-12-11 · DXY 2026-12-11 · VIX 2026-12-11`

### Tabla 4 — 📊 LECTURA DEL DÓLAR — DIARIO (`🟢 LIVE · FX 2026-12-11`)

- `🟢 SITUACIÓN` — `Dist +6.23 pts | Z +1.67σ`: `El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.`
- `🔵 POR QUÉ` — `Líder EUR +54% | MACD +0.16`: `El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.`
- `🟡 EXTENSIÓN` — `1σ 3.73 pts | 2σ 7.46 pts`: `La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.`
- `🟢 QUÉ ESPERAR` — `Z +1.67σ | SIGNIFICATIVO`: `El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.`
- `⏱ HORIZONTE` — `DIARIO | Tendencia EXPANSION`: `En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.`
- `🟡 RÉGIMEN` — `VIX 23.24 | ALERTA | 2026-12-11`: `VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.`

`🟢 CONCLUSIÓN: Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum (RSI/MACD/DMI) CONFIRMA plenamente el sesgo: el agregado, su impulso y la fuerza de tendencia van todos en la misma dirección.`
`Líder: EUR (+54%)  |  Impulso MACD: +0.16  |  Tendencia: EXPANSION  |  DXY oficial: ✓ confirma`

`🟢 CONFIRMACIÓN PLENA  ·  Confirmación sobre índice custom — RSI14 74 · MACD-hist +0.16 · ADX 28 (tendencia) · Score 3/3  ·  DATOS 🟢 LIVE · FX 2026-12-11 · DXY 2026-12-11 · VIX 2026-12-11`
