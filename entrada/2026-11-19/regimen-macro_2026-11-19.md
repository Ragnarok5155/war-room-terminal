# Régimen macro — MRI · FCI · DXY Macro Narrator

Fecha y hora de extracción: 2026-11-19 18:22 (UTC-3) Layout: "Dashboard regimen" (TradingView, chart G20ibDmu)

| Indicador | Símbolo | Temporalidad |
|---|---|---|
| Macro Regime Indicator (MRI) | SPY | 1W |
| Financial Conditions Index v3.1 (FCI) | SPY | 1W |
| DXY Macro Narrator v4.2.8.1 | SPY | 1D |

Método de extracción: lectura literal del modelo del estudio en TradingView (graphics()._primitivesCollection.dwgtablecells → _primitivesDataById) vía JavaScript en el navegador. Transcripción exacta de celdas, sin OCR ni captura de pantalla. Complemento numérico desde study.data()._items.

Anomalías: ninguna. Los 10 estudios del layout con isFailed = false; todos los paneles de esta sección materializaron celdas. MRI y FCI son semanales con barra en curso (jueves) — scores provisionales/WIP. Restauración a SPY 1W verificada: {"sym":"SPY","tf":"1W","panes":10,"maximizadas":0,"failed":0}.

## 1. Macro Regime Indicator (MRI) — SPY 1W

Semanal con barra en curso (jueves). Score EMA3 publicado; ver banda y vector.

### ▌ RÉGIMEN ACTUAL

NEUTRAL — Score -27.1 · EMA3

TF 1W · Desde RECOVERY → NEUTRAL hace 7W · Timeframe óptimo · W/M

CONF 16.3% LOW · edge SLOWDOWN

HEALTH 55/100 FRAGILE

AMPLITUD 3/5 SANA

FRESH LIVE · COB 100% · BANDA -30 / 5

Borderline regime — BIAS NEUTRAL DEFENSIVE · Weakening neutral — info only

VECTOR RAW: ↓↑ RAW FRENANDO · EMA FRENANDO — ~2W | break NEUTRAL FLOOR → SLOWDOWN — rate RAW -1.79/W · EMA -2.79/W

DIV FIN/REAL: 22.3 LEVE ADELANTO — 2Y–10Y 28.6 bps · obs 19-nov — CPI oct-26 · 3.9% YoY pen -24.7 ⚠

PERSIST 7/2 W CONFIRMED · DUR AVG 7W / avg 14W MID · PROXY W NEUTRAL / SMOOTH NEUTRAL · TREND CONFIRMED

Nota de versión: CPI v2 · FRED:CPIAUCNS YoY reconstruido · corte 2026-08-02 · NO COMPARABLE PRE-v2

### ▌ ¿POR QUÉ? — COMPONENTES

| COMPONENTE | ESTADO | SCORE | PERCENTIL · VENTANA |
|---|---|---|---|
| Fed Cycle | ▼ NEGATIVO | -42.6 | 3.8% ░░░░░░░░ · 52W · Fed 3.88% |
| Credit Spreads | ↗ COMPRIMIDO ⚠ | 17.2 | 1.9% ░░░░░░░░ · 52W · OAS 3.23% |
| Fortaleza DXY | ↘ LEVE − | -11.2 | 53.8% ████░░░░ · 260W · DXY 103.41 |
| Yield Curve | → POSITIVA BAJA · B+ | 5 / A 15 | 51.9% ████░░░░ · 52W |
| Momentum Eco. | ↗ real / SPX OFF · real | R 30.9 / M 30.9 | 42.3% ███░░░░░ · 52W |

Cobertura 100% / mín 75% — Datos completos · Pesos OK · Percentiles relativos: Fed/Credit/Curve/Mom 52W · DXY 260W

### ▌ ¿QUÉ PRODUCE? — CONSECUENCIAS DE MERCADO

Mercado en modo espera, sin dirección clara — Dispersión de retornos alta. Selección de activos más relevante que dirección macro.

Curva y Fed en equilibrio — sin catalizador — Sin momentum claro en ninguna dirección. Alta probabilidad de lateralización prolongada.

Divergencia financiero/real baja — sin burbujas — Divergencia Fin/Real en 22.3 — dentro de banda alineada. Sin presión especulativa extrema.

Las consecuencias son referencias históricas de comportamiento de mercado. No son predicciones ni asesoramiento financiero.

### ▌ CONCLUSIÓN — DEGRADADO

NEUTRAL FRÁGIL. El nivel permanece dentro de banda, pero salud, confianza o amplitud no alcanzan confirmación estructural. RAW FRENANDO · EMA FRENANDO. Health 55/100 FRAGILE · Conf 16.3% LOW · edge SLOWDOWN · Amplitud 3/5 SANA.

ESCENARIO BASE: Lateralización hasta que salud, confianza y vector se alineen

ESCENARIO RIESGO: Aceleración hacia Slowdown en ~2W

### ▌ PLAN DE ACCIÓN — Info only · no es asesoramiento financiero

CONSIDERAR: ✓ Posicionamiento balanceado, sin sesgo fuerte · ✓ Selección sectorial sobre dirección macro · ✓ Revisar vector y amplitud semanalmente

EVITAR: ✗ Apalancamiento direccional sin confirmación · ✗ Ignorar el vector de transición · ✗ Forzar dirección sin catalizador macro

TRIGGER: Si score sale de banda [-30 / 5] → ajustar posición

ETA próximo umbral RAW: ~2W → SLOWDOWN · break NEUTRAL FLOOR · rate RAW -1.79/W · EMA -2.79/W

Serie ploteada (última barra, 400 obs): score RAW -27.146 · EMA -27.950 · amplitud 3 · 27 · div 3

## 2. Financial Conditions Index v3.1 — SPY 1W

Semanal con barra en curso. Snapshot c1 confirmado.

### LECTURA FCI — LIVE · COMPLETA

Condiciones tensas; domina el Credito. Tendencia: deterioro generalizado (casi todos los frentes ceden).

### RAZONES — qué está empujando el índice y hacia dónde va

| Frente | Lectura |
|---|---|
| ▼ Equity | Equity con drawdown dentro de su rango habitual — el drawdown se profundiza, endureciendo las condiciones. |
| ▼ Curva | Curva plana o invertida: senial restrictiva de tasas — y cediendo. |
| ▼ Credito | HY OAS elevado: spreads abiertos y mayor riesgo de credito — los spreads se amplian, endureciendo las condiciones. |
| ▼ Volatil. | Volatilidad elevada (VIX/MOVE): cobertura cara — la volatilidad sube, endureciendo las condiciones. |
| → Dolar | Dolar en zona neutral — el dolar permanece estable. |

### CONTEXTO — qué tan inusual es este nivel y cuánto lleva

Nivel: FCI -0.71 ▼ — percentil 21: mas tenso que lo normal

Persist.: el sesgo negativo lleva 5 barras (reciente)

Frescura: Data as of 2026-11-11 · Fuentes LIVE · Curva 2026-11-11; Credito 2026-11-11 · D-1 normal; Vol 2026-11-12; DXY 2026-11-11

Estado tecn.: Calibracion 1W valida · Cobertura COMPLETA · 5/5 componentes listos · Credito: HY OAS · Snapshot c1 confirmado

Comparab.: Magnitud no comparable entre eras: z-scores rodantes 2Y miden sorpresa relativa, no severidad absoluta.

### RÉGIMEN

RESTRICTIVO · deteriorando

Riesgo: Ambiente de riesgo elevado. Condiciones adversas de fondo, aunque el precio puede subir igual; conviene cautela en el sizing.

Recorda: esto describe el REGIMEN macro, no tu posicion. La traduccion a SPY/QQQ la haces vos.

FCI = termometro de contexto, no senial de entrada/salida.

Serie ploteada (última barra): FCI -0.7117 · componentes: -0.0749 / -0.1357 / -0.2732 / -0.2074 / -0.0696

## 3. DXY Macro Narrator v4.2.8.1 — SPY 1D

Diario, su temporalidad válida (en semanal muestra STALE permanente).

### DXY DIARIO CONTEXT — 🟢 LIVE

| Campo | Valor |
|---|---|
| USD STRENGTH | FUERTE |
| Distancia / Z | +4.51 pts · +1.26σ — SIGNIFICATIVO |
| Impulso MACD | ↑ +0.2 |
| Tendencia | CONTRACCION |
| VIX | 24.55 ALERTA · 2026-11-18 |
| Bandas σ | ±1σ +3.57 ±2σ +7.14 |
| Media (252) | 97.18 |
| DXY OFICIAL | ✓ CONFIRMA · 2026-11-18 |
| DATA AS OF | FX 2026-11-18 · DXY 2026-11-18 · VIX 2026-11-18 — Fuentes alineadas con el último período confirmado |

### CANASTA POR PAR — 🟢 LIVE 2026-11-18

| PAR | BARRA | % | DIR | SMA | RSI | SPARK |
|---|---|---|---|---|---|---|
| EUR | ░░░░░█████ | +52% | ↑ | ✗ | ✗ | █▅▃▃▁ |
| CNY | ░░███░░░░░ | -30% | ↓ | ✓ | ✗ | ▇█▁▃▄ |
| CAD | ░░░░░█░░░░ | +12% | ↑ | ✓ | ✓ | ▁▂▅▄█ |
| JPY | ░░░░░░░░░░ | +4% | ↑ | ✓ | ✓ | █▆▂▁▁ |
| GBP | ░░░░░░░░░░ | 0% | ↔ | ✗ | ✗ | █▅▄▆▁ |
| AUD | ░░░░░░░░░░ | -2% | ↔ | ✗ | ✗ | █▅▃▃▁ |

SMA/RSI: ✓=OK ✗=NO · SPARK=5 cierres · BARRA=contrib

### SETUPS TÁCTICOS — ILUSTRATIVO, NO ES SEÑAL DEL FRAMEWORK

| PAR | SETUP | ENTRY | SL | TP | RR | TIMING | DXY CTX |
|---|---|---|---|---|---|---|---|
| EUR/USD | ↓ SHORT | 1.0974 | 1.1104 | 1.0778 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| AUD/USD | ↓ SHORT | 0.6712 | 0.6814 | 0.6559 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| GBP/USD | ↓ SHORT | 1.3147 | 1.3295 | 1.2926 | 1.5:1 | ✅ ACTIVO | ALINEADO |
| USD/CNY | ⏸ NEUTRO | 6.6671 | 6.681 | 6.6463 | 1.5:1 | ✅ ACTIVO | NEUTRO |
| USD/CAD | ⏸ NEUTRO | 1.4327 | 1.4453 | 1.4138 | 1.5:1 | ⏳ ESPERA | NEUTRO |
| USD/JPY | ⏸ NEUTRO | 159.33 | 161.08 | 156.71 | 1.5:1 | ⏳ ESPERA | NEUTRO |

SETUPS HABILITADOS · DATOS 🟢 LIVE · FX 2026-11-18 · DXY 2026-11-18 · VIX 2026-11-18

### 📊 LECTURA DEL DÓLAR — DIARIO · 🟢 LIVE · FX 2026-11-18

🟢 SITUACIÓN (Dist +4.51 pts | Z +1.26σ)

El dólar está FUERTE: el índice custom cotiza por encima de su media histórica con magnitud relevante, lo que indica demanda sostenida de USD.

🔵 POR QUÉ (Líder EUR +52% | MACD +0.2)

El par que más pesa ahora es EUR, y está empujando al dólar al alza. Esto importa porque es el mayor aporte individual del índice, aunque no implica un movimiento generalizado de todas las monedas.

🟡 EXTENSIÓN (1σ 3.57 pts | 2σ 7.14 pts)

La extensión es SIGNIFICATIVA (entre 1σ y 2σ): el movimiento tiene fuerza real pero todavía no llegó a zona de agotamiento estadístico.

🟢 QUÉ ESPERAR (Z +1.26σ | SIGNIFICATIVO)

El sesgo alcista tiene ESPACIO para continuar, pero conviene ajustar gestión porque se acerca a zona de extensión. La última barra retrocede contra el sesgo: es ruido de corto plazo salvo que se acumule.

⏱ HORIZONTE (DIARIO | Tendencia CONTRACCION)

En los próximos días, la dirección actual tiene más probabilidad de SOSTENERSE.

🟡 RÉGIMEN (VIX 24.55 | ALERTA | 2026-11-18)

VIX entre 20 y 30 (NERVIOSISMO). Hay tensión; el USD puede recibir flujos de refugio que amplifiquen su fuerza.

🟢 CONCLUSIÓN:

Sesgo alcista con respaldo: extensión, DXY oficial y momentum acompañan. Operable a favor con gestión ajustada. Momentum confirma parcialmente (2 de 3 indicadores acompañan); el sesgo tiene respaldo suficiente, aunque no unánime. Líder: EUR (+52%) | Impulso MACD: +0.2 | Tendencia: CONTRACCION | DXY oficial: ✓ confirma

🟢 CONFIRMACIÓN PARCIAL · Confirmación sobre índice custom — RSI14 64 · MACD-hist +0.2 · ADX 19 (rango) · Score 2/3 · DATOS 🟢 LIVE

Serie ploteada (última barra): índice custom 101.687 · media252 97.178 · 100.747 · 93.609 · 104.316 · 90.040
