# Régimen macro — MRI · FCI · DXY Macro Narrator

**Fecha y hora local (UTC-3):** 2026-12-03 18:22
**Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)

| Indicador | Símbolo | Temporalidad |
|---|---|---|
| Macro Regime Indicator (MRI) | SPY | 1W |
| Financial Conditions Index v3.1 | SPY | 1W |
| DXY Macro Narrator v4.2.8.1 | SPY | 1D |

**Método de extracción:** transcripción literal del modelo del estudio (`graphics()._primitivesCollection.dwgtablecells` → `tableCells._primitivesDataById`). Sin OCR, sin capturas. Complemento numérico vía `study.data()._items` (última barra).

**Anomalías:** ninguna en los tres indicadores de este archivo. Los 10 estudios del layout reportaron `isFailed: false`. Nota de contexto: MRI y FCI son semanales y hoy es jueves → barra semanal en curso (WIP); los valores de MRI están marcados FRESH LIVE y los de FCI con `Data as of 2026-11-24`.

---

## 1. Macro Regime Indicator (MRI) — SPY 1W

**Estado de barra:** FRESH LIVE · COB 100%. Semana en curso (jueves).

### ▌ RÉGIMEN ACTUAL

- **Régimen:** `SLOWDOWN`
- **Score:** `-39 · EMA3`
- **Contexto TF:** `TF 1W · Desde NEUTRAL → SLOWDOWN hace 1W · Timeframe óptimo · W/M`
- **CONF:** `90.4% HIGH`
- **HEALTH:** `57.3/100 FRAGILE`
- **AMPLITUD:** `2/5 ANGOSTA`
- **Frescura / cobertura / banda:** `FRESH LIVE · COB 100% · BANDA -50 / -30`
- **Nota amplitud:** `Weak breadth`
- **BIAS:** `DEFENSIVE · Deteriorating regime` — `info only`

### Vector y trayectoria

| Campo | Valor literal |
|---|---|
| VECTOR RAW | `↓↑ RAW FRENANDO · EMA FRENANDO` |
| ETA / umbral | `~3W \| break SLOWDOWN FLOOR → CONTRACTION` |
| Tasa | `rate RAW -3.37/W · EMA -4.14/W` |
| DIV FIN/REAL | `25.2 LEVE ADELANTO` |
| Curva | `2Y–10Y 21.4 bps · obs 3-dic` |
| CPI | `CPI oct-26 · 3.9% YoY pen -24.7 ⚠` |
| PERSIST | `1/2 W UNCONFIRMED` |
| DUR AVG | `1W / avg 5W EARLY` |
| PROXY | `W SLOWDOWN / SMOOTH SLOWDOWN` |
| TREND | `TREND CONFIRMED` |

**Aviso de versión de datos:** `CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2`

### ▌ ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | `▼ NEGATIVO` | `-57` | `1.9% ░░░░░░░░ · 52W · Fed 3.88%` |
| Credit Spreads | `↗ LEVE +` | `14.2` | `5.8% ░░░░░░░░ · 52W · OAS 3.68%` |
| Fortaleza DXY | `↘ LEVE −` | `-18.3` | `46.5% ████░░░░ · 260W · DXY 104.04` |
| Yield Curve | `▼ PLANA · B0` | `-50.6 / A -25` | `1.9% ░░░░░░░░ · 52W` |
| Momentum Eco. | `▲ real / SPX OFF · real` | `R 41.7 / M 41.7` | `53.8% ████░░░░ · 52W` |

**Cobertura:** `Cobertura 100% / mín 75%` — `Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W`

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

1. `01 Rotación defensiva en curso` — `Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.`
2. `02 Curva de rendimientos señaliza desaceleración` — `La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.`
3. `03 Desinflación posible si momentum sigue cayendo` — `Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.`

> `Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.`

### ▌ CONCLUSIÓN — CONFIRMADO

`SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 57.3/100 FRAGILE · Conf 90.4% HIGH · Amplitud 2/5 ANGOSTA.`

- **ESCENARIO BASE:** `Slowdown continúa mientras RAW/EMA sigan negativos`
- **ESCENARIO RIESGO:** `Deterioro a Contracción en ~3W`

### ▌ PLAN DE ACCIÓN — `Info only · no es asesoramiento financiero`

**CONSIDERAR:**
- `✓ Aumentar duration en bonos soberanos`
- `✓ Rotar a defensivos (utilities, staples, healthcare)`
- `✓ Reducir exposición HY gradualmente`

**EVITAR:**
- `✗ Aumentar exposición a HY o equity cíclico`
- `✗ Apalancamiento en activos de crédito`
- `✗ Comprar growth antes de estabilizar momentum`

**TRIGGER:** `Si score cruza bajo -50 → máxima defensiva`
**ETA próximo umbral RAW:** `~3W → CONTRACTION` · `break SLOWDOWN FLOOR` · `rate RAW -3.37/W · EMA -4.14/W`

> `Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.`

### Valores ploteados (última barra)

- Serie con 1206 barras. Score RAW `-39.03557619473566` · EMA `-40.41996505988392`.

---

## 2. Financial Conditions Index v3.1 — Produccion Final — SPY 1W

**Estado de barra:** semanal en curso (jueves). `Data as of 2026-11-24`.

### LECTURA FCI

`MIXTO · COMPLETA` — `Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).`

### RAZONES — `que esta empujando el indice y hacia donde va`

| Frente | Lectura literal |
|---|---|
| `▼ Equity` | `Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones.` |
| `▼ Curva` | `Curva plana o invertida: senial restrictiva de tasas — y cediendo.` |
| `▼ Credito` | `HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones.` |
| `▼ Volatil.` | `Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones.` |
| `▼ Dolar` | `Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones.` |

### CONTEXTO — `que tan inusual es este nivel y cuanto lleva`

| Campo | Valor literal |
|---|---|
| Nivel | `FCI -1.14 ▼ — percentil 14: mas tenso que lo normal` |
| Persist. | `el sesgo negativo lleva 7 barras (reciente)` |
| Frescura | `Data as of 2026-11-24 · Fuentes MIXTO · Curva 2026-11-24 · STALE; Credito 2026-11-25 · D-1 normal; Vol 2026-11-25 · STALE; DXY 2026-11-25` |
| Estado tecn. | `Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado` |
| Comparab. | `Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.` |

### RÉGIMEN

`RESTRICTIVO · deteriorando`

**Riesgo:** `Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.`

> `Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.`
> `FCI = termometro de contexto, no senial de entrada/salida.`

### Valores ploteados (última barra)

- FCI `-1.1397283475067301`. Componentes: `-0.3167722521857291`, `-0.21606694840721685`, `-0.4596493452241833`, `-0.447704907187505`, `-0.1470358380998242`.

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

**Estado:** `🟢 LIVE`. Cuatro tablas materializadas (contexto, matriz de pares, setups tácticos, lectura narrativa).

### Tabla 1 — DXY DIARIO CONTEXT · `🟢 LIVE`

| Campo | Valor literal |
|---|---|
| USD STRENGTH | `FUERTE` |
| Distancia / Z | `+4.99 pts · +1.37σ` / `SIGNIFICATIVO` |
| Impulso MACD | `↑ +0.11` |
| Tendencia | `EXPANSION` |
| VIX | `18.37 CALMO · 2026-12-02` |
| Bandas σ | `±1σ +3.65 ±2σ +7.29` |
| Media (252) | `97.41` |
| DXY OFICIAL | `✓ CONFIRMA · 2026-12-02` |
| DATA AS OF | `FX 2026-12-02 · DXY 2026-12-02 · VIX 2026-12-02` / `Fuentes alineadas con el último período confirmado` |

### Tabla 2 — Matriz de pares · `🟢 LIVE 2026-12-02`

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | `░░░░░█████` | `+58%` | `↑` | `✗` | `✗` | `█▆▃▂▁` |
| CNY | `░░░██░░░░░` | `-25%` | `↓` | `✗` | `✗` | `▆▂▁█▆` |
| CAD | `░░░░░█░░░░` | `+10%` | `↑` | `✗` | `✓` | `▃▂█▇▁` |
| JPY | `░░░░░░░░░░` | `+5%` | `↑` | `✓` | `✓` | `▁▂▃██` |
| GBP | `░░░░░░░░░░` | `+2%` | `↔` | `✗` | `✗` | `█▇▃▁▁` |
| AUD | `░░░░░░░░░░` | `-1%` | `↔` | `✗` | `✗` | `▆█▁▃▇` |

> `SMA/RSI: ✓=OK ✗=NO  SPARK=5 cierres  BARRA=contrib`

### Tabla 3 — Setups tácticos

| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | `⏸ NEUTRO` | `1.0838` | `1.0966` | `1.0644` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |
| AUD/USD | `↓ SHORT` | `0.6641` | `0.675` | `0.6479` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| GBP/USD | `⏸ NEUTRO` | `1.3012` | `1.3157` | `1.2795` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |
| USD/CNY | `↓ SHORT` | `6.6601` | `6.6775` | `6.634` | `1.5:1` | `✅ ACTIVO` | `CONFLICTO` |
| USD/CAD | `⏸ NEUTRO` | `1.4233` | `1.4362` | `1.4041` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |
| USD/JPY | `⏸ NEUTRO` | `160.82` | `162.54` | `158.23` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |

> `ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-02 · DXY 2026-12-02 · VIX 2026-12-02`

### Tabla 4 — `📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-12-02`

| Bloque | Encabezado | Texto literal |
|---|---|---|
| `🟢 SITUACIÓN` | `Dist +4.99 pts \| Z +1.37σ` | `El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.` |
| `🔵 POR QUÉ` | `Líder EUR +58% \| MACD +0.11` | `El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.` |
| `🟡 EXTENSIÓN` | `1σ 3.65 pts \| 2σ 7.29 pts` | `La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.` |
| `🟢 QUÉ ESPERAR` | `Z +1.37σ \| SIGNIFICATIVO` | `El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.` |
| `⏱ HORIZONTE` | `DIARIO \| Tendencia EXPANSION` | `En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.` |
| `🟢 RÉGIMEN` | `VIX 18.37 \| CALMO \| 2026-12-02` | `VIX por debajo de 20 (CALMO). Entorno risk-on; las correlaciones macro normales del dólar tienden a sostenerse.` |

**CONCLUSIÓN:** `🟢 CONCLUSIÓN: Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+58%) | Impulso MACD: +0.11 | Tendencia: EXPANSION | DXY oficial: ✓ confirma`

**Confirmación:** `🟢 CONFIRMACIÓN PARCIAL · Confirmación sobre índice custom — RSI14 67 · MACD-hist +0.11 · ADX 20 (transición) · Score 2/3 · DATOS 🟢 LIVE · FX 2026-12-02 · DXY 2026-12-02 · VIX 2026-12-02`

### Valores ploteados (última barra)

- Serie con 703 barras. Índice custom `102.39749042111208` · media 252 `97.40814935849325` · bandas `101.05426349420951` / `93.76203522277699` / `104.70037762992577` / `90.11592108706073`.
