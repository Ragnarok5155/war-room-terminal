# Régimen macro — 2026-12-18

**Fecha y hora local (UTC-3):** 2026-12-18 18:25
**Layout:** TradingView "Dashboard regimen" (G20ibDmu)

**Símbolo y temporalidad por indicador:**
| Indicador | Símbolo | TF |
|---|---|---|
| Macro Regime Indicator (MRI) | SPY | 1W |
| Financial Conditions Index (FCI) | SPY | 1W |
| DXY Macro Narrator | SPY | 1D |

**Método de extracción:** lectura directa del modelo del estudio en TradingView vía `graphics()._primitivesCollection.dwgtablecells` — transcripción literal del texto de cada celda. Sin OCR, sin capturas.

**Anomalías:** ninguna en estos tres indicadores. MRI y FCI son semanales con barra en curso (viernes 18-dic, semana aún abierta) → scores en curso, no cierre definitivo; el MRI se autoinforma `FRESH LIVE · COB 100%` y el FCI `Data as of 2026-12-16`. DXY leído en 1D según corresponde (`🟢 LIVE`), sin banda STALE. 0 estudios con `isFailed`.

---

## 1. Macro Regime Indicator (MRI)

**Símbolo/TF:** SPY · 1W · 128 celdas · 1 tabla · plot n=400, último score `-39.905265696030106` (EMA3 `-39.896867980404565`)

### ▌ RÉGIMEN ACTUAL
| Campo | Valor |
|---|---|
| Régimen | **SLOWDOWN** |
| Score | `-39.9 · EMA3` |
| Contexto TF | `TF 1W · Desde NEUTRAL → SLOWDOWN hace 3W · Timeframe óptimo · W/M` |
| CONF | `99.1% HIGH` |
| HEALTH | `65.7/100 HEALTHY` |
| AMPLITUD | `1/5 DÉBIL` |
| Frescura | `FRESH LIVE · COB 100% · BANDA -50 / -30` |
| Nota amplitud | `Weak breadth` |
| BIAS | `RISK-OFF CAUTIOUS · Info only` (`info only`) |

**VECTOR RAW:** `↓↑ RAW FRENANDO · EMA FRENANDO` — `~5W | break SLOWDOWN FLOOR → CONTRACTION` — `rate RAW -2.05/W · EMA -2.72/W`

**DIV FIN/REAL:** `16.7 LEVE ADELANTO` — `2Y–10Y 17.2 bps · obs 17-dic` — `CPI nov-26 · 3.7% YoY pen -20.6 ⚠`

**PERSIST:** `3/2 W CONFIRMED` · **DUR AVG** `3W / avg 5W MID` · **PROXY** `W SLOWDOWN / SMOOTH SLOWDOWN` · **TREND CONFIRMED**

Pie: `CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2`

### ▌ ¿POR QUÉ? — COMPONENTES
| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | `▼ NEGATIVO` | `-57` | `5.8% ░░░░░░░░ · 52W · Fed 3.88%` |
| Credit Spreads | `→ NEUTRO` | `3.4` | `5.8% ░░░░░░░░ · 52W · OAS 3.8%` |
| Fortaleza DXY | `↘ LEVE −` | `-29.6` | `31.2% ██░░░░░░ · 260W · DXY 105.49` |
| Yield Curve | `▼ PLANA · B0` | `-41.6 / A -25` | `7.7% █░░░░░░░ · 52W` |
| Momentum Eco. | `▲ real / SPX OFF · real` | `R 41.7 / M 41.7` | `53.8% ████░░░░ · 52W` |

`Cobertura 100% / mín 75%` — `Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W`

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO
- `01 Rotación defensiva en curso` — `Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.`
- `02 Curva de rendimientos señaliza desaceleración` — `La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.`
- `03 Desinflación posible si momentum sigue cayendo` — `Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.`

`Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.`

### ▌ CONCLUSIÓN — CONFIRMADO
`SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 65.7/100 HEALTHY · Conf 99.1% HIGH · Amplitud 1/5 DÉBIL.`

- **ESCENARIO BASE:** `Slowdown continúa mientras RAW/EMA sigan negativos`
- **ESCENARIO RIESGO:** `Deterioro a Contracción en ~5W`

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero
- **CONSIDERAR:** `✓ Aumentar duration en bonos soberanos` · `✓ Rotar a defensivos (utilities, staples, healthcare)` · `✓ Reducir exposición HY gradualmente`
- **EVITAR:** `✗ Aumentar exposición a HY o equity cíclico` · `✗ Apalancamiento en activos de crédito` · `✗ Comprar growth antes de estabilizar momentum`
- **TRIGGER:** `Si score cruza bajo -50 → máxima defensiva`
- **ETA próximo umbral RAW:** `~5W → CONTRACTION` · `break SLOWDOWN FLOOR` · `rate RAW -2.05/W · EMA -2.72/W`

`Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.`

---

## 2. Financial Conditions Index v3.1 — Producción Final (FCI)

**Símbolo/TF:** SPY · 1W · 34 celdas · 1 tabla
**Plot:** n=400, último `[1797258600, 793793519, -1.5156611547749275, 4280032439, -0.30191955683924226, -0.4894454588556627, -0.4457415885597885, -0.1098060132991592, -0.22988713072362893, 0, 0, 0, 0, 0]`

### LECTURA FCI — `LIVE · COMPLETA`
> `Condiciones tensas; domina la Curva. Tendencia: deterioro en el margen, mayoria de frentes cediendo.`

### RAZONES — `que esta empujando el indice y hacia donde va`
| Componente | Lectura |
|---|---|
| `▲ Equity` | `Equity en correccion, drawdown relevante — el drawdown se reduce, relajando las condiciones.` |
| `▼ Curva` | `Curva plana o invertida: senial restrictiva de tasas — y cediendo.` |
| `▼ Credito` | `HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones.` |
| `→ Volatil.` | `Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad permanece estable.` |
| `▼ Dolar` | `Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones.` |

### CONTEXTO — `que tan inusual es este nivel y cuanto lleva`
| Campo | Valor |
|---|---|
| Nivel | `FCI -1.52 ▼ — percentil 10: entre los mas TENSOS de 5 anios (inusual)` |
| Persist. | `el sesgo negativo lleva 10 barras (reciente)` |
| Frescura | `Data as of 2026-12-16 · Fuentes LIVE · Curva 2026-12-16; Credito 2026-12-16 · D-1 normal; Vol 2026-12-17; DXY 2026-12-16` |
| Estado tecn. | `Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c0 evaluado` |
| Comparab. | `Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.` |

### REGIMEN
> `ESTRES AGUDO · deteriorando`

**Riesgo:** `Ambiente de riesgo MUY elevado. Historicamente coincide con caidas; el contexto NO acompana posiciones largas agresivas.`

Notas al pie:
> `Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.`
> `FCI = termometro de contexto, no senial de entrada/salida.`

---

## 3. DXY Macro Narrator v4.2.8.1

**Símbolo/TF:** SPY · 1D (requisito diario cumplido, `🟢 LIVE`) · 169 celdas · 4 tablas
**Plot:** n=400, último `[1797604200, 104.71717080072182, 97.81914604276146, 101.61228360672706, 94.02600847879586, 105.40542117069266, 90.23287091483026, 0, 0, 0, 0]`

### Tabla 1 — DXY DIARIO CONTEXT · `🟢 LIVE`
| Campo | Valor |
|---|---|
| USD STRENGTH | `FUERTE` |
| Distancia / Z | `+6.9 pts · +1.82σ` / `SIGNIFICATIVO` |
| Impulso MACD | `↑ +0.21` |
| Tendencia | `EXPANSION` |
| VIX | `20.37  ALERTA · 2026-12-17` |
| Bandas σ | `±1σ +3.79  ±2σ +7.59` |
| Media (252) | `97.82` |
| DXY OFICIAL | `✓ CONFIRMA · 2026-12-17` |
| DATA AS OF | `FX 2026-12-17 · DXY 2026-12-17 · VIX 2026-12-17` / `Fuentes alineadas con el último período confirmado` |

### Tabla 2 — Pares (`🟢 LIVE 2026-12-17`)
| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | `░░░░░█████` | `+54%` | `↑` | `✗` | `✗` | `█▆▇▁▄` |
| CNY | `░░░░█░░░░░` | `-15%` | `↓` | `✓` | `✓` | `▁▄▆█▇` |
| CAD | `░░░░░██░░░` | `+20%` | `↑` | `✓` | `✓` | `▁▄▄█▅` |
| JPY | `░░░░░░░░░░` | `+4%` | `↑` | `✓` | `✓` | `▁▅▅█▂` |
| GBP | `░░░░░█░░░░` | `+6%` | `↑` | `✗` | `✗` | `█▅▅▁▂` |
| AUD | `░░░░░░░░░░` | `+1%` | `↔` | `✗` | `✗` | `█▄▄▁▄` |

Pie: `SMA/RSI: ✓=OK ✗=NO  SPARK=5 cierres  BARRA=contrib`

### Tabla 3 — Setups tácticos
| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | `↓ SHORT` | `1.0724` | `1.0865` | `1.0512` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| AUD/USD | `↓ SHORT` | `0.6445` | `0.6561` | `0.6272` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| GBP/USD | `↓ SHORT` | `1.2788` | `1.2946` | `1.2551` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| USD/CNY | `↑ LONG` | `6.7047` | `6.6845` | `6.735` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| USD/CAD | `↑ LONG` | `1.444` | `1.4295` | `1.4658` | `1.5:1` | `✅ ACTIVO` | `ALINEADO` |
| USD/JPY | `⏸ NEUTRO` | `161.51` | `163.18` | `159.02` | `1.5:1` | `⏳ ESPERA` | `NEUTRO` |

Pie: `ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-17 · DXY 2026-12-17 · VIX 2026-12-17`

### Tabla 4 — 📊 LECTURA DEL DÓLAR — DIARIO · `🟢 LIVE` · `FX 2026-12-17`

**🟢 SITUACIÓN** — `Dist +6.9 pts | Z +1.82σ`
> El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

**🔵 POR QUÉ** — `Líder EUR +54% | MACD +0.21`
> El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

**🟡 EXTENSIÓN** — `1σ 3.79 pts | 2σ 7.59 pts`
> La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

**🟢 QUÉ ESPERAR** — `Z +1.82σ | SIGNIFICATIVO`
> El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule.

**⏱ HORIZONTE** — `DIARIO | Tendencia EXPANSION`
> En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

**🟡 RÉGIMEN** — `VIX 20.37 | ALERTA | 2026-12-17`
> VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

**🟢 CONCLUSIÓN**
> Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum (RSI/MACD/DMI) CONFIRMA plenamente el sesgo: el agregado, su impulso y la fuerza de tendencia van todos en la misma dirección.
> Líder: EUR (+54%)  |  Impulso MACD: +0.21  |  Tendencia: EXPANSION  |  DXY oficial: ✓ confirma

Pie: `🟢 CONFIRMACIÓN PLENA · Confirmación sobre índice custom — RSI14 74 · MACD-hist +0.21 · ADX 35 (tendencia) · Score 3/3 · DATOS 🟢 LIVE · FX 2026-12-17 · DXY 2026-12-17 · VIX 2026-12-17`
