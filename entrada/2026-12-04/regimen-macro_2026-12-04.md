# Régimen macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora de extracción:** 2026-12-04 18:22 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo / temporalidad por indicador:**
  - Macro Regime Indicator (MRI): **SPY · 1W** (estado nativo del layout)
  - Financial Conditions Index v3.1 (FCI): **SPY · 1W**
  - DXY Macro Narrator v4.2.8.1: **SPY · 1D**
- **Método de extracción:** lectura directa del texto literal de las celdas en el modelo del estudio (`st.graphics()._primitivesCollection.dwgtablecells`), vía `javascript_tool` en el navegador integrado. Sin OCR, sin capturas de pantalla. Complemento numérico con los valores de las series ploteadas.
- **Anomalías:** ninguna de la tarea. Todos los paneles materializaron celdas; 0 estudios en estado `isFailed`. Lecturas propias de los indicadores que NO son errores: MRI y FCI en barra semanal en curso (viernes, semana abierta → scores provisionales por diseño); restauración final a SPY 1W verificada OK.

---

## 1. Macro Regime Indicator (MRI) — SPY 1W

**Estado de barra:** semanal en curso. El panel se declara `FRESH LIVE · COB 100%`.

### Régimen actual
| Campo | Valor literal |
|---|---|
| ▌ RÉGIMEN ACTUAL | **SLOWDOWN** |
| Score | `Score  -39.7 · EMA3` |
| Contexto TF | `TF 1W  ·  Desde NEUTRAL  →  SLOWDOWN  hace 1W  ·  Timeframe óptimo · W/M` |
| Confianza | `CONF  96.7%  HIGH` |
| Salud | `HEALTH  59.3/100  FRAGILE` |
| Amplitud | `AMPLITUD  2/5  ANGOSTA` |
| Frescura / cobertura / banda | `FRESH LIVE · COB 100% · BANDA -50 / -30` |
| Nota amplitud | `Weak breadth` |
| Sesgo | `BIAS  DEFENSIVE  ·  Deteriorating regime` — `info only` |
| VECTOR RAW | `↓↑  RAW FRENANDO · EMA FRENANDO` · `~3W \| break SLOWDOWN FLOOR → CONTRACTION` · `rate RAW -3.68/W · EMA -4.3/W` |
| DIV FIN/REAL | `23.9  LEVE ADELANTO` · `2Y–10Y 21.2 bps · obs 3-dic` · `CPI oct-26 · 3.9% YoY  pen -24.7  ⚠` |
| Persistencia | `PERSIST  1/2 W  UNCONFIRMED` |
| Duración | `DUR AVG  1W / avg 5W  EARLY` |
| Proxy | `PROXY  W SLOWDOWN / SMOOTH SLOWDOWN` |
| Tendencia | `TREND CONFIRMED` |
| Nota CPI | `CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2` |

### ¿Por qué? — Componentes
| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | `1.9%  ░░░░░░░░  · 52W · Fed 3.88%` |
| Credit Spreads | → NEUTRO | 9.3 | `3.8%  ░░░░░░░░  · 52W · OAS 3.68%` |
| Fortaleza DXY | ↘ LEVE − | -18.3 | `46.5%  ████░░░░  · 260W · DXY 104.04` |
| Yield Curve | ▼ PLANA · B0 | -50.8 / A -25 | `1.9%  ░░░░░░░░  · 52W` |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | `53.8%  ████░░░░  · 52W` |

`Cobertura 100% / mín 75%` — `Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W`

### ¿Qué produce? — Consecuencias de mercado
- `01  Rotación defensiva en curso` — *Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.*
- `02  Curva de rendimientos señaliza desaceleración` — *La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.*
- `03  Desinflación posible si momentum sigue cayendo` — *Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.*
- `Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.`

### Conclusión — CONFIRMADO
> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 59.3/100  FRAGILE · Conf 96.7%  HIGH · Amplitud 2/5 ANGOSTA.

- `ESCENARIO BASE`: Slowdown continúa mientras RAW/EMA sigan negativos
- `ESCENARIO RIESGO`: Deterioro a Contracción en ~3W

### Plan de acción (info only · no es asesoramiento financiero)
- **CONSIDERAR:** `✓ Aumentar duration en bonos soberanos` · `✓ Rotar a defensivos (utilities, staples, healthcare)` · `✓ Reducir exposición HY gradualmente`
- **EVITAR:** `✗ Aumentar exposición a HY o equity cíclico` · `✗ Apalancamiento en activos de crédito` · `✗ Comprar growth antes de estabilizar momentum`
- `TRIGGER  Si score cruza bajo -50 → máxima defensiva`
- `ETA próximo umbral RAW`: `~3W  →  CONTRACTION` · `break  SLOWDOWN FLOOR` · `rate RAW -3.68/W · EMA -4.3/W`
- `Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.`

**Serie ploteada (último valor, n=1206 barras):** score RAW `-39.666…`, EMA `-41.681…`, estados auxiliares `4 / 3 / 28 / 0 / 4`.

---

## 2. Financial Conditions Index v3.1 — Producción Final — SPY 1W

**Cabecera:** `LECTURA FCI / LIVE · COMPLETA` → *Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).*

### Razones — qué está empujando el índice y hacia dónde va
| Frente | Lectura literal |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### Contexto — qué tan inusual es este nivel y cuánto lleva
| Campo | Valor literal |
|---|---|
| Nivel | `FCI -1.26 ▼ — percentil 12: mas tenso que lo normal` |
| Persist. | `el sesgo negativo lleva 8 barras (reciente)` |
| Frescura | `Data as of 2026-12-02 · Fuentes LIVE · Curva 2026-12-02; Credito 2026-12-02 · D-1 normal; Vol 2026-12-03; DXY 2026-12-02` |
| Estado tecn. | `Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c0 evaluado` |
| Comparab. | `Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.` |

### Régimen
- `REGIMEN`: **RESTRICTIVO · deteriorando**
- `Riesgo`: *Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.*
- *Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.*
- *FCI = termometro de contexto, no senial de entrada/salida.*

**Serie ploteada (n=1206):** FCI `-1.264360929667203`; subcomponentes `-0.31273988891039806 / -0.3400352332892169 / -0.3999242578799011 / -0.17378226479450914 / -0.15793162114558149`.

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

*(Indicador válido solo en diario; extraído en el estado SPY 1D por diseño. Bandera `🟢 LIVE`, sin STALE.)*

### Panel de contexto diario
| Campo | Valor literal |
|---|---|
| DXY DIARIO CONTEXT | `🟢 LIVE` |
| USD STRENGTH | **FUERTE** |
| Distancia / Z | `+5.23 pts · +1.43σ` / `SIGNIFICATIVO` |
| Impulso MACD | `↑ +0.13` |
| Tendencia | `EXPANSION` |
| VIX | `18.45  CALMO · 2026-12-03` |
| Bandas σ | `±1σ +3.66  ±2σ +7.32` |
| Media (252) | `97.44` |
| DXY OFICIAL | `✓ CONFIRMA · 2026-12-03` |
| DATA AS OF | `FX 2026-12-03 · DXY 2026-12-03 · VIX 2026-12-03` / `Fuentes alineadas con el último período confirmado` |

### Contribución por par (`🟢 LIVE · 2026-12-03`)
| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | `░░░░░█████` | +57% | ↑ | ✗ | ✗ | `█▅▃▂▁` |
| CNY | `░░░██░░░░░` | -24% | ↓ | ✗ | ✗ | `▂▁█▆▆` |
| CAD | `░░░░░█░░░░` | +12% | ↑ | ✓ | ✓ | `▂█▇▁▇` |
| JPY | `░░░░░░░░░░` | +4% | ↑ | ✓ | ✓ | `▁▁███` |
| GBP | `░░░░░░░░░░` | +3% | ↔ | ✗ | ✗ | `█▅▄▃▁` |
| AUD | `░░░░░░░░░░` | 0% | ↔ | ✗ | ✗ | `█▁▃▇▄` |

`SMA/RSI: ✓=OK ✗=NO  SPARK=5 cierres  BARRA=contrib`

### Setups tácticos (el propio panel los marca ILUSTRATIVOS)
| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⏸ NEUTRO | 1.0817 | 1.0942 | 1.063 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| AUD/USD | ⏸ NEUTRO | 0.6625 | 0.6731 | 0.6465 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| GBP/USD | ⏸ NEUTRO | 1.297 | 1.3114 | 1.2754 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/CNY | ↓ SHORT | 6.6595 | 6.6766 | 6.6339 | 1.5:1 | ✅ ACTIVO | CONFLICTO |
| USD/CAD | ⏸ NEUTRO | 1.4268 | 1.4395 | 1.4078 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 160.88 | 162.6 | 158.29 | 1.5:1 | ⏳ ESPERA | NEUTRO |

`ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS  ·  DATOS 🟢 LIVE · FX 2026-12-03 · DXY 2026-12-03 · VIX 2026-12-03`

### Lectura del dólar — diario (`🟢 LIVE · FX 2026-12-03`)
- `🟢 SITUACIÓN — Dist +5.23 pts | Z +1.43σ`: *El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.*
- `🔵 POR QUÉ — Líder EUR +57% | MACD +0.13`: *El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.*
- `🟡 EXTENSIÓN — 1σ 3.66 pts | 2σ 7.32 pts`: *La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.*
- `🟢 QUÉ ESPERAR — Z +1.43σ | SIGNIFICATIVO`: *El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.*
- `⏱ HORIZONTE — DIARIO | Tendencia EXPANSION`: *En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.*
- `🟢 RÉGIMEN — VIX 18.45 | CALMO | 2026-12-03`: *VIX por debajo de 20 (CALMO). Entorno risk-on; las correlaciones macro normales del dólar tienden a sostenerse.*

> `🟢 CONCLUSIÓN:` Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime.
> `Líder: EUR (+57%)  |  Impulso MACD: +0.13  |  Tendencia: EXPANSION  |  DXY oficial: ✓ confirma`

`🟢 CONFIRMACIÓN PARCIAL  ·  Confirmación sobre índice custom — RSI14 69 · MACD-hist +0.13 · ADX 22 (transición) · Score 2/3  ·  DATOS 🟢 LIVE · FX 2026-12-03 · DXY 2026-12-03 · VIX 2026-12-03`

**Serie ploteada (n=703):** índice custom `102.66929077206498`; media 252 `97.43833365246876`; bandas `101.09637271640842 / 93.78029458852909 / 104.7544117803481 / 90.12225552458942`.
