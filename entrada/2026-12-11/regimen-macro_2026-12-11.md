# Régimen macro — MRI · FCI · DXY Macro Narrator

**Fecha y hora de extracción:** 2026-12-11, 18:22 (UTC-3)
**Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)

| Indicador | Símbolo | Temporalidad |
|---|---|---|
| Macro Regime Indicator (MRI) | SPY | 1W |
| Financial Conditions Index v3.1 | SPY | 1W |
| DXY Macro Narrator v4.2.8.1 | SPY | 1D |

**Método de extracción:** lectura directa del modelo del estudio en TradingView (`graphics()._primitivesCollection.dwgtablecells` → `tableCells._primitivesDataById`), transcripción literal de celdas. Sin OCR, sin capturas de pantalla.

**Anomalías:** ninguna en estos tres indicadores. 0 estudios en `isFailed`. MRI y FCI leídos en semana en curso (miércoles/viernes → barra semanal WIP). Restauración final a SPY 1W verificada.

---

## 1. Macro Regime Indicator (MRI) — SPY · 1W

> Barra semanal en curso (WIP). El propio panel reporta `FRESH LIVE`.

### Régimen actual
- **RÉGIMEN ACTUAL: SLOWDOWN** — Score **-39.9 · EMA3**
- TF 1W · Desde NEUTRAL → SLOWDOWN hace 2W · Timeframe óptimo · W/M
- **CONF 99.1% HIGH** | **HEALTH 61.3/100 HEALTHY** | **AMPLITUD 1/5 DÉBIL** | **FRESH LIVE · COB 100% · BANDA -50 / -30**
- Weak breadth | **BIAS RISK-OFF CAUTIOUS · Info only** | info only
- **VECTOR RAW:** ↓↑ RAW FRENANDO · EMA FRENANDO — ~3W | break SLOWDOWN FLOOR → CONTRACTION — rate RAW -3.01/W · EMA -3.39/W
- **DIV FIN/REAL:** 18.8 LEVE ADELANTO — 2Y–10Y 15.4 bps · obs 10-dic — CPI nov-26 · 3.7% YoY pen -20.6 ⚠
- **PERSIST 2/2 W CONFIRMED** | DUR AVG 2W / avg 5W MID | PROXY W SLOWDOWN / SMOOTH SLOWDOWN | TREND CONFIRMED
- Nota de versión: CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ¿Por qué? — Componentes

| Componente | Estado | Score | Percentil · ventana |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 3.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | -3.9 | 0% ░░░░░░░░ · 52W · OAS 3.55% |
| Fortaleza DXY | ↘ LEVE − | -26.7 | 36.9% ███░░░░░ · 260W · DXY 104.95 |
| Yield Curve | ▼ PLANA · B0 | -48.8 / A -25 | 3.8% ░░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ¿Qué produce? — Consecuencias de mercado
1. **Rotación defensiva en curso** — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.
2. **Curva de rendimientos señaliza desaceleración** — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.
3. **Desinflación posible si momentum sigue cayendo** — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

> Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### Conclusión — CONFIRMADO
> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 61.3/100 HEALTHY · Conf 99.1% HIGH · Amplitud 1/5 DÉBIL.

- **ESCENARIO BASE:** Slowdown continúa mientras RAW/EMA sigan negativos
- **ESCENARIO RIESGO:** Deterioro a Contracción en ~3W

### Plan de acción (Info only · no es asesoramiento financiero)
- **CONSIDERAR:** ✓ Aumentar duration en bonos soberanos · ✓ Rotar a defensivos (utilities, staples, healthcare) · ✓ Reducir exposición HY gradualmente
- **EVITAR:** ✗ Aumentar exposición a HY o equity cíclico · ✗ Apalancamiento en activos de crédito · ✗ Comprar growth antes de estabilizar momentum
- **TRIGGER:** Si score cruza bajo -50 → máxima defensiva
- **ETA próximo umbral RAW:** ~3W → CONTRACTION · break SLOWDOWN FLOOR · rate RAW -3.01/W · EMA -3.39/W

**Serie ploteada:** n = 1206 barras · último valor score RAW **-39.9137** · EMA **-42.2303**

---

## 2. Financial Conditions Index v3.1 — Producción Final · SPY · 1W

> Barra semanal en curso (WIP). Panel declara `LIVE · COMPLETA`.

- **LECTURA FCI — LIVE · COMPLETA:** Condiciones tensas; domina Equity. Tendencia: deterioro generalizado (casi todos los frentes ceden).

### Razones (qué está empujando el índice y hacia dónde va)
| Componente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▲ Volatil. | Volatilidad en niveles promedio — la volatilidad cede, relajando las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### Contexto (qué tan inusual es este nivel y cuánto lleva)
- **Nivel:** FCI **-1.45 ▼** — percentil **11**: mas tenso que lo normal
- **Persist.:** el sesgo negativo lleva **9 barras** (reciente)
- **Frescura:** Data as of 2026-12-09 · Fuentes LIVE · Curva 2026-12-09; Credito 2026-12-09 · D-1 normal; Vol 2026-12-10; DXY 2026-12-09
- **Estado tecn.:** Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c0 evaluado
- **Comparab.:** Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.

### Régimen
- **RÉGIMEN: RESTRICTIVO · deteriorando**
- **Riesgo:** Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.
- Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.
- FCI = termometro de contexto, no senial de entrada/salida.

**Serie ploteada:** n = 1206 · FCI **-1.45279** · componentes: -0.52030 / -0.37651 / -0.31672 / -0.09888 / -0.20178

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

> Leído en diario, su temporalidad válida. Estado `🟢 LIVE` (sin banda STALE).

### DXY diario context
| Campo | Valor |
|---|---|
| Estado | 🟢 LIVE |
| USD STRENGTH | **FUERTE** |
| Distancia / Z | **+5.97 pts · +1.61σ — SIGNIFICATIVO** |
| Impulso MACD | ↑ +0.13 |
| Tendencia | **EXPANSION** |
| VIX | 26.22 **ALERTA** · 2026-12-10 |
| Bandas σ | ±1σ +3.72 ±2σ +7.43 |
| Media (252) | 97.6 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-12-10 |
| DATA AS OF | FX 2026-12-10 · DXY 2026-12-10 · VIX 2026-12-10 — Fuentes alineadas con el último período confirmado |

### Canasta de pares (🟢 LIVE · 2026-12-10)
| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +54% | ↑ | ✗ | ✗ | ▅▇▇█▁ |
| CNY | ░░░██░░░░░ | -19% | ↓ | ✓ | ✓ | ▃▁▆▆█ |
| CAD | ░░░░░██░░░ | +19% | ↑ | ✓ | ✓ | ▁▂▂▄█ |
| JPY | ░░░░░░░░░░ | +3% | ↑ | ✓ | ✓ | ▃▁▃▅█ |
| GBP | ░░░░░░░░░░ | +4% | ↑ | ✗ | ✗ | ▅▅▆█▁ |
| AUD | ░░░░░░░░░░ | +1% | ↔ | ✗ | ✗ | ▇▇▆█▁ |

> SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### Setups tácticos (ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK)
| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0762 | 1.09 | 1.0556 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6504 | 0.6617 | 0.6335 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.2908 | 1.3062 | 1.2678 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↑ LONG | 6.6776 | 6.661 | 6.7025 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CAD | ↑ LONG | 1.4399 | 1.4249 | 1.4624 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 161.57 | 163.3 | 158.98 | 1.5:1 | ⏳ ESPERA | NEUTRO |

> ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-10 · DXY 2026-12-10 · VIX 2026-12-10

### Lectura del dólar — Diario · 🟢 LIVE · FX 2026-12-10
- **🟢 SITUACIÓN** (Dist +5.97 pts | Z +1.61σ): El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.
- **🔵 POR QUÉ** (Líder EUR +54% | MACD +0.13): El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.
- **🟡 EXTENSIÓN** (1σ 3.72 pts | 2σ 7.43 pts): La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.
- **🟢 QUÉ ESPERAR** (Z +1.61σ | SIGNIFICATIVO): El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.
- **⏱ HORIZONTE** (DIARIO | Tendencia EXPANSION): En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.
- **🟡 RÉGIMEN** (VIX 26.22 | ALERTA | 2026-12-10): VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

**🟢 CONCLUSIÓN:** Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum (RSI/MACD/DMI) CONFIRMA plenamente el sesgo: el agregado, su impulso y la fuerza de tendencia van todos en la misma dirección. Líder: EUR (+54%) | Impulso MACD: +0.13 | Tendencia: EXPANSION | DXY oficial: ✓ confirma

**🟢 CONFIRMACIÓN PLENA** · Confirmación sobre índice custom — RSI14 72 · MACD-hist +0.13 · ADX 27 (tendencia) · Score 3/3 · DATOS 🟢 LIVE · FX 2026-12-10 · DXY 2026-12-10 · VIX 2026-12-10

**Serie ploteada:** n = 703 · índice custom **103.5690** · media 252 **97.6038** · bandas 101.3196 / 93.8879 / 105.0354 / 90.1721
