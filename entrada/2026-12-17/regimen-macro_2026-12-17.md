# Régimen Macro — MRI · FCI · DXY Macro Narrator

- **Fecha y hora de extracción:** 2026-12-17, 16:20 (UTC-3)
- **Layout:** "Dashboard regimen" (TradingView, chart G20ibDmu)
- **Símbolo / temporalidad por indicador:**
  - Macro Regime Indicator (MRI) → SPY · 1W
  - Financial Conditions Index (FCI) → SPY · 1W
  - DXY Macro Narrator → SPY · 1D
- **Método de extracción:** lectura literal del modelo del estudio (`graphics()._primitivesCollection.dwgtablecells` → `tableCells._primitivesDataById`). Sin OCR, sin capturas. Transcripción exacta de cada celda.
- **Anomalías:** ninguna. 0 estudios `isFailed`. Los tres paneles materializaron celdas completas (MRI 128 celdas / 1 tabla; FCI 34 / 1; DXY 169 / 4). Restauración final a SPY 1W verificada.

---

## 1. Macro Regime Indicator (MRI) — SPY · 1W

### Régimen actual
| Campo | Valor |
|---|---|
| Régimen | **SLOWDOWN** |
| Score | **-39.7 · EMA3** |
| Contexto TF | TF 1W · Desde NEUTRAL → SLOWDOWN hace 3W · Timeframe óptimo · W/M |
| Confianza | CONF **97.5% HIGH** |
| Health | HEALTH **65.3/100 HEALTHY** |
| Amplitud | AMPLITUD **1/5 DÉBIL** |
| Frescura / cobertura / banda | FRESH LIVE · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| Bias | BIAS **RISK-OFF CAUTIOUS** · Info only |

### Vector y divergencia
| Campo | Valor |
|---|---|
| VECTOR RAW | ↓↑ RAW FRENANDO · EMA FRENANDO |
| Trayectoria | ~6W \| break SLOWDOWN FLOOR → CONTRACTION |
| Rate | rate RAW -1.97/W · EMA -2.68/W |
| DIV FIN/REAL | **16.9 LEVE ADELANTO** |
| Curva | 2Y–10Y 17.6 bps · obs 17-dic |
| CPI | CPI nov-26 · 3.7% YoY · pen -20.6 ⚠ |
| PERSIST | 3/2 W **CONFIRMED** |
| DUR AVG | 3W / avg 5W **MID** |
| PROXY | W SLOWDOWN / SMOOTH SLOWDOWN |
| TREND | **CONFIRMED** |

> CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ¿Por qué? — Componentes
| Componente | Estado | Score | Percentil · Ventana |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -57 | 5.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | → NEUTRO | 4.4 | 5.8% ░░░░░░░░ · 52W · OAS 3.8% |
| Fortaleza DXY | ↘ LEVE − | -29.6 | 31.2% ██░░░░░░ · 260W · DXY 105.49 |
| Yield Curve | ▼ PLANA · B0 | -41 / A -25 | 7.7% █░░░░░░░ · 52W |
| Momentum Eco. | ▲ real / SPX OFF · real | R 41.7 / M 41.7 | 53.8% ████░░░░ · 52W |

> Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ¿Qué produce? — Consecuencias de mercado
1. **Rotación defensiva en curso** — Bonos soberanos y sectores defensivos (utilities, staples) históricamente protegen.
2. **Curva de rendimientos señaliza desaceleración** — La curva aplanada o invertida históricamente anticipa recesión con 6-18 meses de lag.
3. **Desinflación posible si momentum sigue cayendo** — Si momentum cae más, el CPI puede seguir. Atentar posicionamiento en duration larga.

> Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### Conclusión — CONFIRMADO
> SLOWDOWN CONFIRMADO. RAW y EMA sostienen el deterioro y la estructura es coherente con un régimen defensivo. Health 65.3/100 HEALTHY · Conf 97.5% HIGH · Amplitud 1/5 DÉBIL.

| Escenario | Descripción |
|---|---|
| BASE | Slowdown continúa mientras RAW/EMA sigan negativos |
| RIESGO | Deterioro a Contracción en ~6W |

### Plan de acción (Info only · no es asesoramiento financiero)
**CONSIDERAR**
- ✓ Aumentar duration en bonos soberanos
- ✓ Rotar a defensivos (utilities, staples, healthcare)
- ✓ Reducir exposición HY gradualmente

**EVITAR**
- ✗ Aumentar exposición a HY o equity cíclico
- ✗ Apalancamiento en activos de crédito
- ✗ Comprar growth antes de estabilizar momentum

| Campo | Valor |
|---|---|
| TRIGGER | Si score cruza bajo -50 → máxima defensiva |
| ETA próximo umbral RAW | ~6W → CONTRACTION |
| Umbral | break SLOWDOWN FLOOR |
| Rate | rate RAW -1.97/W · EMA -2.68/W |

> Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

**Series ploteadas (últimos valores):** score RAW -39.7455, EMA -39.5773, estados auxiliares [4, 3, 28, 0, 4]. n=400 barras.

---

## 2. Financial Conditions Index v3.1 — "Produccion Final" — SPY · 1W

| Campo | Valor |
|---|---|
| LECTURA FCI | **LIVE · COMPLETA** — Condiciones tensas; domina Equity. Tendencia: deterioro generalizado (casi todos los frentes ceden). |

### Razones — qué está empujando el índice y hacia dónde va
| Componente | Lectura |
|---|---|
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▲ Volatil. | Volatilidad en niveles promedio — la volatilidad cede, relajando las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |

### Contexto — qué tan inusual es este nivel y cuánto lleva
| Campo | Valor |
|---|---|
| Nivel | **FCI -1.45 ▼** — percentil 11: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva **9 barras** (reciente) |
| Frescura | Data as of 2026-12-09 · Fuentes LIVE · Curva 2026-12-09; Credito 2026-12-09 · D-1 normal; Vol 2026-12-10; DXY 2026-12-09 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |

| Campo | Valor |
|---|---|
| **REGIMEN** | **RESTRICTIVO · deteriorando** |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |

> Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.
> FCI = termometro de contexto, no senial de entrada/salida.

**Series ploteadas (últimos valores):** FCI -1.4526; subcomponentes -0.5203 / -0.3765 / -0.3167 / -0.0989 / -0.2018. n=400.

---

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

> Nota de dominio: el indicador solo publica lectura válida en temporalidad diaria (por eso se extrajo en SPY 1D). Estado reportado: 🟢 LIVE, sin banda STALE.

### DXY Diario Context
| Campo | Valor |
|---|---|
| Estado feed | 🟢 LIVE |
| USD STRENGTH | **FUERTE** |
| Distancia / Z | +7.25 pts · +1.92σ — **SIGNIFICATIVO** |
| Impulso MACD | ↑ +0.23 |
| Tendencia | **EXPANSION** |
| VIX | 23.76 **ALERTA** · 2026-12-16 |
| Bandas σ | ±1σ +3.78 · ±2σ +7.56 |
| Media (252) | 97.77 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-12-16 |
| DATA AS OF | FX 2026-12-16 · DXY 2026-12-16 · VIX 2026-12-16 — Fuentes alineadas con el último período confirmado |

### Contribución por par (🟢 LIVE · 2026-12-16)
| Par | Barra (contrib) | % | Dir | SMA | RSI | Spark (5 cierres) |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +55% | ↑ | ✗ | ✗ | ▇█▆▇▁ |
| CNY | ░░░░█░░░░░ | -14% | ↓ | ✓ | ✓ | ▁▂▅▆█ |
| CAD | ░░░░░██░░░ | +20% | ↑ | ✓ | ✓ | ▂▁▄▄█ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | ▃▁▅▅█ |
| GBP | ░░░░░░░░░░ | +5% | ↑ | ✗ | ✗ | ██▅▅▁ |
| AUD | ░░░░░░░░░░ | +1% | ↔ | ✗ | ✗ | ▇█▄▄▁ |

> SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### Setups tácticos (ILUSTRATIVO — no es señal del framework)
| Par | Setup | Entry | SL | TP | RR | Timing | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0667 | 1.0809 | 1.0454 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6386 | 0.65 | 0.6216 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.2756 | 1.2913 | 1.252 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ↑ LONG | 6.7105 | 6.6905 | 6.7404 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CAD | ↑ LONG | 1.4482 | 1.4333 | 1.4706 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 162.2 | 163.8 | 159.79 | 1.5:1 | ⏳ ESPERA | NEUTRO |

> ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-12-16 · DXY 2026-12-16 · VIX 2026-12-16

### Lectura del dólar — Diario (🟢 LIVE · FX 2026-12-16)
**🟢 SITUACIÓN — Dist +7.25 pts | Z +1.92σ**
El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

**🔵 POR QUÉ — Líder EUR +55% | MACD +0.23**
El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

**🟡 EXTENSIÓN — 1σ 3.78 pts | 2σ 7.56 pts**
La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

**🟢 QUÉ ESPERAR — Z +1.92σ | SIGNIFICATIVO**
El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.

**⏱ HORIZONTE — DIARIO | Tendencia EXPANSION**
En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

**🟡 RÉGIMEN — VIX 23.76 | ALERTA | 2026-12-16**
VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

**🟢 CONCLUSIÓN:** Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum (RSI/MACD/DMI) CONFIRMA plenamente el sesgo: el agregado, su impulso y la fuerza de tendencia van todos en la misma dirección. Líder: EUR (+55%) | Impulso MACD: +0.23 | Tendencia: EXPANSION | DXY oficial: ✓ confirma

**🟢 CONFIRMACIÓN PLENA** · Confirmación sobre índice custom — RSI14 80 · MACD-hist +0.23 · ADX 34 (tendencia) · Score 3/3 · DATOS 🟢 LIVE · FX 2026-12-16 · DXY 2026-12-16 · VIX 2026-12-16

**Series ploteadas (últimos valores):** índice custom 105.0194; media 97.7729; bandas 101.5527 / 93.9930 / 105.3325 / 90.2132. n=400.
