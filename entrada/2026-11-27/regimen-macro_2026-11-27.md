# Régimen macro — MRI · FCI · DXY Macro Narrator

Fecha y hora local (UTC-3): 2026-11-27 18:22

Layout: "Dashboard regimen" (TradingView, chart G20ibDmu)

Símbolo / temporalidad por indicador:

Macro Regime Indicator (MRI): SPY · 1W

Financial Conditions Index v3.1 (FCI): SPY · 1W

DXY Macro Narrator v4.2.8.1: SPY · 1D

Método de extracción: lectura del modelo del estudio en el motor de TradingView (graphics()._primitivesCollection.dwgtablecells → texto literal de celdas). Sin OCR, sin capturas, sin maximizar paneles. isFailed = 0 en los 3 estudios.

Anomalías: ninguna en estos tres paneles. Los semanales (MRI, FCI) se leen con barra semanal en curso (viernes); MRI marca explícitamente live/no confirmado.

## 1. Macro Regime Indicator (MRI) — SPY 1W

Transcripción literal (1 tabla, 36 celdas):

| Campo | Contenido literal |
|---|---|
| Encabezado | ▌ RÉGIMEN ACTUAL |
| Régimen | SLOWDOWN |
| Score | Score -37.8 · EMA3 |
| Contexto TF | TF 1W · Desde NEUTRAL → SLOWDOWN hace 1W · live/no confirmado · Timeframe óptimo · W/M |
| Confianza | CONF 77.9% HIGH |
| Salud | HEALTH 60.2/100 HEALTHY |
| Amplitud | AMPLITUD 2/5 ANGOSTA |
| Frescura / cobertura / banda | FRESH LIVE · COB 100% · BANDA -50 / -30 |
| Nota amplitud | Weak breadth |
| Sesgo | BIAS RISK-OFF CAUTIOUS · Info only → info only |
| Vector raw | VECTOR RAW · ↓↓ RAW DETERIORANDO · EMA DETERIORANDO · <1W \| break SLOWDOWN FLOOR → CONTRACTION · rate RAW -6.62/W · EMA -4.94/W |
| Divergencia fin/real | DIV FIN/REAL · 22.1 LEVE ADELANTO · 2Y–10Y 21.4 bps · obs 25-nov · CPI oct-26 · 3.9% YoY pen -24.7 ⚠ |
| Persistencia | PERSIST 8/2 W CONFIRMED |
| Duración | DUR AVG 8W / avg 14W MID |
| Proxy | PROXY W SLOWDOWN / SMOOTH SLOWDOWN |
| Tendencia | TREND CONFIRMED |
| Pie | CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2 |

Series ploteadas (__plots): n = 400 barras. Última barra (ts 1795444200): score -37.785754515704, valor auxiliar 4, segundo score -46.54466905028892, y constantes 5, 28, 0, 4 seguidas de ceros.

## 2. Financial Conditions Index v3.1 — Produccion Final — SPY 1W

Transcripción literal (1 tabla, 34 celdas):

| Campo | Contenido literal |
|---|---|
| LECTURA FCI | MIXTO · COMPLETA — Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden). |
| RAZONES | que esta empujando el indice y hacia donde va |
| ▼ Equity | Equity en correccion, drawdown relevante — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| ▼ Dolar | Dolar fuerte: drena liquidez global — el dolar se fortalece, endureciendo las condiciones. |
| CONTEXTO | que tan inusual es este nivel y cuanto lleva |
| Nivel | FCI -1.14 ▼ — percentil 14: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva 7 barras (reciente) |
| Frescura | Data as of 2026-11-24 · Fuentes MIXTO · Curva 2026-11-24 · STALE; Credito 2026-11-25 · D-1 normal; Vol 2026-11-25 · STALE; DXY 2026-11-25 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c0 evaluado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |
| REGIMEN | RESTRICTIVO · deteriorando |
| Riesgo | Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing. |
| Pie 1 | Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos. |
| Pie 2 | FCI = termometro de contexto, no senial de entrada/salida. |

Series ploteadas: n = 400. Última barra (ts 1795444200): FCI -1.1397283475067301; componentes -0.3167722521857291, -0.21606694840721685, -0.4596493452241833, -0.447704907187505, -0.1470358380998242.

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

Panel se reparte en 4 tablas (169 celdas).

### 3.1 Tabla principal — DXY DIARIO CONTEXT

| Campo | Contenido literal |
|---|---|
| DXY DIARIO CONTEXT | 🟡 MIXTO |
| USD STRENGTH | FUERTE |
| Distancia / Z | +3.81 pts · +1.06σ / SIGNIFICATIVO |
| Impulso MACD | ↑ +0.04 |
| Tendencia | CONTRACCION |
| VIX | 28.28 ALERTA · 2026-11-25 |
| Bandas σ | ±1σ +3.61 ±2σ +7.22 |
| Media (252) | 97.29 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-26 |
| DATA AS OF | FX 2026-11-26 · DXY 2026-11-26 · VIX 2026-11-25 / Períodos desalineados: VIX |

### 3.2 Tabla de pares (cabecera 🟡 MIXTO · 2026-11-26)

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +54% | ↑ | ✗ | ✗ | ██▁██ |
| CNY | ░░███░░░░░ | -34% | ↓ | ✗ | ✗ | ▄█▃▃▁ |
| CAD | ░░░░░█░░░░ | +7% | ↑ | ✓ | ✓ | ▇▇█▂▁ |
| JPY | ░░░░░░░░░░ | +3% | ↔ | ✓ | ✓ | █▁▄▅▅ |
| GBP | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | ▆▅▁█▇ |
| AUD | ░░░░░░░░░░ | -2% | ↔ | ✗ | ✗ | █▁▃▅▄ |

Pie: SMA/RSI: ✓=OK ✗=NO  SPARK=5 cierres  BARRA=contrib

### 3.3 Tabla de setups tácticos (ilustrativa)

| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ⚠ DATOS MIXTOS | 1.0969 | 1.11 | 1.0772 | 1.5:1 | ⚠ MIXTO | NO VÁLIDO |
| AUD/USD | ⚠ DATOS MIXTOS | 0.6634 | 0.6743 | 0.647 | 1.5:1 | ⚠ MIXTO | NO VÁLIDO |
| GBP/USD | ⚠ DATOS MIXTOS | 1.3105 | 1.3257 | 1.2877 | 1.5:1 | ⚠ MIXTO | NO VÁLIDO |
| USD/CNY | ⚠ DATOS MIXTOS | 6.6592 | 6.6762 | 6.6337 | 1.5:1 | ⚠ MIXTO | NO VÁLIDO |
| USD/CAD | ⚠ DATOS MIXTOS | 1.4248 | 1.4112 | 1.445 | 1.5:1 | ⚠ MIXTO | NO VÁLIDO |
| USD/JPY | ⚠ DATOS MIXTOS | 159.21 | 160.94 | 156.62 | 1.5:1 | ⚠ MIXTO | NO VÁLIDO |

Pie: ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS BLOQUEADOS — DATOS MIXTOS  ·  DATOS 🟡 MIXTO · FX 2026-11-26 · DXY 2026-11-26 · VIX 2026-11-25

### 3.4 Tabla narrativa — 📊 LECTURA DEL DÓLAR — DIARIO · 🟡 MIXTO · FX 2026-11-26

🟢 SITUACIÓN — Dist +3.81 pts | Z +1.06σ: El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

🔵 POR QUÉ — Líder EUR +54% | MACD +0.04: El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

🟡 EXTENSIÓN — 1σ 3.61 pts | 2σ 7.22 pts: La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR — Z +1.06σ | SIGNIFICATIVO: El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule.

⏱ HORIZONTE — DIARIO | Tendencia CONTRACCION: En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

🟡 RÉGIMEN — VIX 28.28 | ALERTA | 2026-11-25: VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

Bloqueo: 🟡 SALIDA BLOQUEADA: DATOS MIXTOS — una o más fuentes no corresponden al mismo período. Los valores descriptivos permanecen visibles para diagnóstico, pero no existe una conclusión operativa. Períodos desalineados: VIX / Diagnóstico conservado: Líder: EUR (+54%)  |  Impulso MACD: +0.04  |  Tendencia: CONTRACCION  |  DXY oficial: ✓ confirma  |  Estado de datos: MIXTO

Pie: 🟡 DATOS MIXTO — confirmación y setups no operativos  ·  Confirmación sobre índice custom — RSI14 52 · MACD-hist +0.04 · ADX 18 (rango) · Score 2/3  ·  DATOS 🟡 MIXTO · FX 2026-11-26 · DXY 2026-11-26 · VIX 2026-11-25

Series ploteadas: n = 400. Última barra (ts 1795789800): 101.10484485985619, media 97.29264598429165, 100.90339817708903, 93.68189379149428, 104.51415036988641, 90.0711415986969.
