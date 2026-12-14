# Régimen macro — 2026-11-16

Fecha y hora local (UTC-3): 2026-11-16, extracción automática Layout: "Dashboard regimen" (TradingView, chart G20ibDmu) Indicadores: MRI · FCI · DXY Macro Narrator

| Indicador | Símbolo | Temporalidad |
|---|---|---|
| Macro Regime Indicator (MRI) | SPY | 1W |
| Financial Conditions Index v3.1 | SPY | 1W |
| DXY Macro Narrator v4.2.8.1 | SPY | 1D |

Método de extracción: lectura literal del modelo del estudio en TradingView (graphics()._primitivesCollection.dwgtablecells → tableCells._primitivesDataById), vía javascript_tool en el navegador. Transcripción exacta, sin OCR ni capturas. Complemento numérico desde st.data()._items.

Anomalías: ninguna en este grupo. El layout tenía 1 pane maximizado al abrir la sesión; se restauró a 0 al cerrar (ver nota de restauración al final). Es lunes: los semanales (MRI, FCI) muestran barra en curso — lectura WIP donde el propio panel lo indica.

## 1. Macro Regime Indicator (MRI) — SPY · 1W

128 celdas · 1 tabla · estudio sin fallas

### ▌ RÉGIMEN ACTUAL

NEUTRAL — Score  -25.7 · EMA3

TF 1W  ·  Desde RECOVERY  →  NEUTRAL  hace 7W  ·  Timeframe óptimo · W/M

CONF  24.5%  LOW · edge SLOWDOWN

HEALTH  56/100  FRAGILE

AMPLITUD  3/5  SANA

FRESH MIXTO · COB 100% · BANDA -30 / 5

Borderline regime | BIAS  NEUTRAL DEFENSIVE  ·  Weakening neutral | info only

| Campo | Valor |
|---|---|
| VECTOR RAW | ↓↑ RAW FRENANDO · EMA FRENANDO · ~5W \| break NEUTRAL FLOOR → SLOWDOWN · rate RAW -1.07/W · EMA -2.43/W |
| DIV FIN/REAL | 25.5 LEVE ADELANTO · 2Y–10Y 29.7 bps · obs 16-nov · CPI oct-26 · 3.9% YoY pen -24.7 ⚠ |
| PERSIST | 7/2 W CONFIRMED |
| DUR AVG | 7W / avg 14W MID |
| PROXY | W NEUTRAL / SMOOTH NEUTRAL |
| TREND | CONFIRMED |

Nota de fuente: CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ▌ ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -42.6 | 3.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | ↗ COMPRIMIDO ⚠ | 28.7 | 21.2% ██░░░░░░ · 52W · OAS 3.23% |
| Fortaleza DXY | ↘ LEVE − | -11.2 | 53.8% ████░░░░ · 260W · DXY 103.41 |
| Yield Curve | → POSITIVA BAJA · B+ | 5 / A 15 | 51.9% ████░░░░ · 52W |
| Momentum Eco. | ↗ real / SPX OFF · real | R 30.9 / M 30.9 | 42.3% ███░░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

01  Mercado en modo espera, sin dirección clara — Dispersión de retornos alta. Selección de activos más relevante que dirección macro.

02  Curva y Fed en equilibrio — sin catalizador — Sin momentum claro en ninguna dirección. Alta probabilidad de lateralización prolongada.

03  Divergencia financiero/real baja — sin burbujas — Divergencia Fin/Real en 25.5 — dentro de banda alineada. Sin presión especulativa extrema.

Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### ▌ CONCLUSIÓN — DEGRADADO

NEUTRAL FRÁGIL. El nivel permanece dentro de banda, pero salud, confianza o amplitud no alcanzan confirmación estructural. RAW FRENANDO · EMA FRENANDO. Health 56/100  FRAGILE · Conf 24.5%  LOW · edge SLOWDOWN · Amplitud 3/5 SANA.

ESCENARIO BASE: Lateralización hasta que salud, confianza y vector se alineen

ESCENARIO RIESGO: Aceleración hacia Slowdown en ~5W

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

CONSIDERAR: ✓  Posicionamiento balanceado, sin sesgo fuerte · ✓  Selección sectorial sobre dirección macro · ✓  Revisar vector y amplitud semanalmente

EVITAR: ✗  Apalancamiento direccional sin confirmación · ✗  Ignorar el vector de transición · ✗  Forzar dirección sin catalizador macro

TRIGGER  Si score sale de banda [-30 / 5] → ajustar posición

ETA próximo umbral RAW → ~5W  →  SLOWDOWN · break  NEUTRAL FLOOR · rate RAW -1.07/W · EMA -2.43/W

Info only — no es asesoramiento financiero. Toda decisión es responsabilidad exclusiva del usuario.

### Series ploteadas (crudo)

n = 400 · último valor: [1794839400, null, null, null, null, -25.70486415479465, 3, -25.067027471965066, null, null, 3, 27, 0, 3, null×5, 0×9]

## 2. Financial Conditions Index v3.1 — Produccion Final — SPY · 1W

34 celdas · 1 tabla · estudio sin fallas

| Campo | Transcripción |
|---|---|
| LECTURA FCI / LIVE · COMPLETA | Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden). |

### RAZONES — que esta empujando el indice y hacia donde va

|  |  |
|---|---|
| ▼ Equity | Equity con drawdown dentro de su rango habitual — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| → Dolar | Dolar en zona neutral — el dolar permanece estable. |

### CONTEXTO — que tan inusual es este nivel y cuanto lleva

|  |  |
|---|---|
| Nivel | FCI -0.71 ▼ — percentil 21: mas tenso que lo normal |
| Persist. | el sesgo negativo lleva 5 barras (reciente) |
| Frescura | Data as of 2026-11-11 · Fuentes LIVE · Curva 2026-11-11; Credito 2026-11-11 · D-1 normal; Vol 2026-11-12; DXY 2026-11-11 |
| Estado tecn. | Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado |
| Comparab. | Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta. |

### REGIMEN

RESTRICTIVO · deteriorando

Riesgo: Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.

Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.

FCI = termometro de contexto, no senial de entrada/salida.

### Series ploteadas (crudo)

n = 400 · último valor: [1794839400, 542135022, -0.7115247760144534, 4283454447, -0.07492544983037314, -0.135444113554519, -0.27317824606903546, -0.207361181591334, -0.0695777751128319, 0×5]

## 3. DXY Macro Narrator v4.2.8.1 — SPY · 1D

169 celdas · 4 tablas · estudio sin fallas (Extraído en 1D por diseño: en semanal el indicador muestra banda roja STALE permanente.)

### Tabla 1 — DXY DIARIO CONTEXT · 🟢 LIVE

| Campo | Valor |
|---|---|
| USD STRENGTH | FUERTE |
| Distancia / Z | +4.36 pts · +1.23σ / SIGNIFICATIVO |
| Impulso MACD | ↑ +0.15 |
| Tendencia | CONTRACCION |
| VIX | 19.29 CALMO · 2026-11-13 |
| Bandas σ | ±1σ +3.54 ±2σ +7.08 |
| Media (252) | 97.11 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-13 |
| DATA AS OF | FX 2026-11-13 · DXY 2026-11-13 · VIX 2026-11-13 / Fuentes alineadas con el último período confirmado |

### Tabla 2 — Contribución por par · 🟢 LIVE 2026-11-13

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +49% | ↑ | ✗ | ✗ | █▆▃▂▁ |
| CNY | ░░███░░░░░ | -31% | ↓ | ✓ | ✗ | █▁▁▁▃ |
| CAD | ░░░░░█░░░░ | +12% | ↑ | ✓ | ✓ | ▁▄▇██ |
| JPY | ░░░░░░░░░░ | +5% | ↑ | ✓ | ✓ | ▁▄██▇ |
| GBP | ░░░░░░░░░░ | -1% | ↔ | ✗ | ✗ | █▅▃▂▁ |
| AUD | ░░░░░░░░░░ | -2% | ↔ | ✗ | ✗ | █▅▄▃▁ |

SMA/RSI: ✓=OK ✗=NO  SPARK=5 cierres  BARRA=contrib

### Tabla 3 — Setups tácticos

| PAR | SETUP TÁCTICO | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.1021 | 1.1161 | 1.0812 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6769 | 0.6878 | 0.6607 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.3203 | 1.3357 | 1.2972 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ⏸ NEUTRO | 6.6705 | 6.6854 | 6.6481 | 1.5:1 | ✅ ACTIVO | NEUTRO |
| USD/CAD | ↑ LONG | 1.4265 | 1.4132 | 1.4465 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/JPY | ⏸ NEUTRO | 159.66 | 161.55 | 156.83 | 1.5:1 | ⏳ ESPERA | NEUTRO |

ILUSTRATIVO — NO ES SEÑAL DEL FRAMEWORK. SETUPS HABILITADOS  ·  DATOS 🟢 LIVE · FX 2026-11-13 · DXY 2026-11-13 · VIX 2026-11-13

### Tabla 4 — 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-11-13

🟢 SITUACIÓN — Dist +4.36 pts | Z +1.23σ

El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

🔵 POR QUÉ — Líder EUR +49% | MACD +0.15

El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

🟡 EXTENSIÓN — 1σ 3.54 pts | 2σ 7.08 pts

La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR — Z +1.23σ | SIGNIFICATIVO

El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión.

⏱ HORIZONTE — DIARIO | Tendencia CONTRACCION

En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

🟢 RÉGIMEN — VIX 19.29 | CALMO | 2026-11-13

VIX por debajo de 20 (CALMO). Entorno risk-on; las correlaciones macro normales del dólar tienden a sostenerse.

🟢 CONCLUSIÓN:

Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+49%)  |  Impulso MACD: +0.15  |  Tendencia: CONTRACCION  |  DXY oficial: ✓ confirma

🟢 CONFIRMACIÓN PARCIAL  ·  Confirmación sobre índice custom — RSI14 63 · MACD-hist +0.15 · ADX 16 (rango) · Score 2/3  ·  DATOS 🟢 LIVE · FX 2026-11-13 · DXY 2026-11-13 · VIX 2026-11-13

### Series ploteadas (crudo)

n = 400 · último valor: [1794839400, 101.46250674243821, 97.10538874393451, 100.64323111773535, 93.56754637013367, 104.18107349153621, 90.02970399633281, 0, 0, 0, 0]

Restauración final verificada: {"sym":"SPY","tf":"1W","panes":10,"maximizadas":0,"failed":0}
