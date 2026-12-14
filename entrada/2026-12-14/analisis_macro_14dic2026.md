# DAILY MARKET WAR ROOM — 14/12/2026

**Lunes 14 de diciembre de 2026 · post-cierre de EE. UU. · Buenos Aires (UTC−3).**
**Cortes de información:** métricas 18:08 BA; paneles 16:20 BA; CoinGlass mercado 18:36–18:38, order flow 18:38–18:42, liquidaciones 18:42–18:43, on-chain 18:44–18:46 BA. GitHub: SEC 19:09:24, Ken 19:09:26, FRED 19:23:40, Estado 19:24:07, calendario 19:10:47 y resultados 19:11:12 BA. Radar diario 06:59 BA; captura de nombre «18:00», en repositorio, 06:26 BA.**
**Método:** segunda pasada posterior a [ACTA_SEMANAL_14dic2026.md](ACTA_SEMANAL_14dic2026.md), preparada solo con historial hasta 11/12, sin usar información del 14/12 para el acta. La salida se guarda fuera de carpetas de insumos. [acta A1–A10]
**Estado de publicación:** revisión v2 con FRED actualizado por despacho manual #181 y captura 18:00 aún vencida. No se afirma que todos los sellos estén al día. Sin precios cripto posteriores a las 18:46 BA, las condiciones de ejecución caducan al superar tres horas. [arb, cg 14/12]

## §0 · Resumen ejecutivo (≤120 palabras)

**🔴 ROJO PROFUNDO ↓ · TABLERO INCOMPLETO.** El crédito oficial mantiene HY 3,80% y CCC−BB en 1.150 pb al 11/12; ambos frenos siguen encendidos, mientras el VIX oficial suma 2/2 observaciones sobre 22. Las acciones ceden hoy (SPY −1,12%; QQQ −1,37%) y el NBD sigue bloqueado con cobertura 2/5. BTC ronda US$46,3 mil: liquidaciones 24 h US$320,74 M, 79,9% largos, con purga acelerada en la última hora. Los bids del libro son pasivos y el CVD spot no confirma absorción. **Próximo catalizador:** PPI estadounidense mañana, 15/12 a las 10:30 BA, más actualización de crédito y captura cripto efectivamente posterior a las 18:00. [arb 14/12, met 14/12, pan 14/12, cg 14/12]

## §1 · Inventario y frescura

**Alcance de entrada.** Google Drive `war room / 14-12-26` localizado y no vacío; archivos cargados en la conversación tienen prioridad sobre homónimos de Drive. Fuera del inventario operativo quedan directorios HTML y `informes md generados`. [ins 14/12]
**Control de cabecera.** `metricas` es fotografía de cierres 18:08 (94 símbolos, 22 sin técnicos); los tres paneles fueron extraídos 16:20; CoinGlass declaró `schema:3`, `fecha:2026-12-14`, viewport 1600×1200 y seis/cuatro/cero anomalías según área. [met, pan, cg 14/12]
**Precisión temporal.** Cada vista del CVD está etiquetada por su vela (15m/1H/4H), pero su ventana "in view" es de aproximadamente 45 horas/7,5 días/30 días; no confundir con tres flujos de 15 minutos, una hora y cuatro horas. [cg 14/12 orderflow]
**La observación on-chain es 13/12;** los datos de la noche del 14 no están capturados por esa red. [cg 14/12 onchain]

| Insumo | Hora BA / observación | Integridad y alcance | Gobierno |
|---|---|---|---|
| `metricas_2026-12-14.md` | 18:08 / cierre EE. UU. | 94 símbolos; 22 sin técnicos | Precio adjunto; vencimiento de referencia propia |
| `mercado_2026-12-14.md` | 16:20 / 1D y 1W | NBD 2/5 bloqueado; JPC cierre previo | Paneo / no fuerza señal |
| `regimen-macro_2026-12-14.md` | 16:20 / 1W WIP | MRI/FCI y DXY separados | Régimen/provisional |
| `riesgo-credito_2026-12-14.md` | 16:20 / 1W WIP | STLFSI4 stale; CORI open week; RRP 1/3 | Bloqueos explícitos |
| `coinglass-mercado_2026-12-14.md` | 18:36–18:38 | 4 anomalías; ETF hoy no publicado | Precio/ETF/OI CoinGlass |
| `coinglass-orderflow_2026-12-14.md` | 18:38–18:42 | 6 anomalías; Bybit perp neto null | CVD, footprint y books |
| `coinglass-liquidaciones_2026-12-14.md` | 18:42–18:43 | 4 anomalías; heatmap móvil | Liquidaciones, no órdenes |
| `coinglass-onchain_2026-12-14.md` | 18:44–18:46 / dato 13/12 | 0 anomalías; 10 URLs completas | Contexto on-chain rezagado |
| CoinGlass del 13/12 (4 archivos) | 19:13–19:23 del domingo | Comparación de captura, no cierre homogéneo | Delta contextual |
| X 12/12 y 13/12 (4 archivos) | horas de posts | Sentimiento y claims de terceros | Nunca precio oficial |
| X 14/12 (2 archivos) | hasta ~18:05 | Rumores geopolíticos y market color | Atribuido, sujeto a web |

### Siete sellos de gobernanza

| # | Repo / producto | Última hora real verificada BA | Estado del sello | Acción o límite |
|---|---|---|---|---|
| 1 | `cripto-radar/ULTIMO.md` · Radar diario | **06:59, 14/12** | `VENCIDO POR CORRIDA` para corte tarde: sello del día, sin corrida de tarde | `Ragnarok5155/cripto-radar` → Actions → **Radar diario** → Run workflow en main; sincronizar |
| 2 | `cripto-radar/CAPTURA_18_ULTIMA.md` · Captura 18:00 AR | **06:26, 14/12** | **VENCIDO POR CORRIDA**: no hubo publicación posterior a las 18:00 | `Ragnarok5155/cripto-radar` → Actions → **Captura cripto 18:00 AR** → Run workflow en main |
| 3 | `fred-arbitro/README.md` · FRED arbitro | **19:23:40, 14/12** (22:23 UTC) | **AL DÍA**: workflow_dispatch, README publicado | Lectura directa de main; crédito obs 11/12 |
| 4 | `fred-arbitro/estado/estado.md` · Estado | **19:24:07, 14/12** | **AL DÍA en generación**; observaciones principales de crédito del 11/12, no de hoy | El estado tiene gobernanza oficial por obs; README y Estado coinciden en crédito y tasas comparables |
| 5 | `estado/calendario.md` + `resultados.md` · Estado | **19:10:47 y 19:11:12, 14/12** | **AL DÍA en extracción**, no en confirmación de cada fecha Nasdaq | Corregir fecha/cobertura; consenso no es SEC |
| 6 | `edgar-arbitro/estado/ultimo.md` · SEC EDGAR monitor | **19:09:24, 14/12** | **AL DÍA**; 33/33, integridad COMPLETA, vigencia 15/12 13:09 BA | 2 nuevos entre 33 vigiladas, no todo EDGAR |
| 7 | `ken-french-arbitro/estado/current.json` · Ken French arbitro | **19:09:26, 14/12** | **AL DÍA**: COMPLETA, vigente hasta 24/12 19:09 BA; mes 2026-10 | Vigencia de chequeo ≠ mes actualizado |

**Auditoría real de GitHub.** Acceso de lectura confirmado a los tres repositorios. Se ejecutaron reruns manuales de jobs históricos: SEC y Ken finalizaron con éxito y publicaron sus estados; FRED y Captura generaron datos, pero los trabajos terminaron fallando al rebasar/insertar commits sobre `main` (`git rebase` conflict / `non-fast-forward`). **Una ejecución fallida con data leída no equivale a sello publicado.** [github Actions, 14/12]
**FRED, revisión v2:** el despacho manual #181 publicó README a las 19:23:40 BA (blob 219da62cad5494a7cffea44f1dfad950e8cb6d3f); Estado a las 19:24:07 (blob e06d3fb256af63ea6221ad7d3c33bc94dbf3919d), integridad 38 series. Los gatillos oficiales no cambian respecto de v1. El README confirma HY 3,80%, BB 2,30%, CCC 13,80% obs 11/12; no constituye confirmación independiente del mismo feed. [arb 14/12]
**Captura:** recolección a las 19:09:25 BA, 0 errores, pero el commit falló por conflictos; quedó artefacto de Actions, NO sincronización a `CAPTURA_18_ULTIMA.md`. Sus derivados CMC/OKX no sustituyen la fuente CoinGlass del adjunto. [github Actions, 14/12]
**Ken:** el job de 19:09 fue sobre un run anterior; se pudo verificar `current.json` y abrir el snapshot señalado en la misma referencia pública; el hash SHA-256 de los bytes del Markdown no fue recalculado de forma independiente, por lo que se omite citar valores factor por factor. [ken 14/12]

## §2 · Verificación externa, conflictos y errores

**Verificado externamente — BLS.** La fuente oficial agenda PPI de noviembre para el **martes 15/12/2026 a las 08:30 ET = 10:30 BA**, consistente con `calendario.md`. El calendario hoy no valida cifras nuevas de CPI/empleo: su arbitraje BLS indica que ninguna de esas publicaciones cayó hoy. [BLS https://www.bls.gov/schedule/2026/12_sched_list.htm; arb 14/12]
**Verificado externamente — SEC.** El índice SEC de JNJ identifica un 8-K presentado 14/12 (accession 0000200406-26-000221); el monitor reporta además EQIX 8-K del 14/12 (accession 0001104659-26-136948). Los ítems 5.02 y 8.01 ordenan lectura, no pronostican resultado ni precio. [SEC https://www.sec.gov/Archives/edgar/data/200406/000020040626000221/0000200406-26-000221-index.htm; arb 14/12]
**Contradicción 1, resuelta parcialmente por web:** Nasdaq `resultados.md` mantiene ORCL EPS *pendiente* a 19:11 BA, pero **Reuters** publicó a las 18:07 BA que Oracle reportó **EPS ajustado US$2,04 vs LSEG US$1,89** e ingresos US$22,1 bn vs US$21,32 bn. La fuente de consenso es **LSEG según Reuters**, no Nasdaq; es válido decir «superó ese consenso» con atribución, pero sigue **sin reconciliación SEC** y los horarios de publicación difieren. [arb 14/12 resultados; Reuters https://www.reuters.com/business/oracle-forecasts-third-quarter-revenue-above-estimates-ai-cloud-demand-2026-12-14/]
**Contradicción 2:** `CoinGlass mercado` publica BTC OI en USD −1,81% 24 h, mientras A3 mide +1,23% en monedas. Diferentes denominadores; no promediarlos ni anunciar un aumento/disminución común. [cg 14/12 mercado]
**Contradicción 3:** NBD rotula cuatro capas `SIN DATOS`, aunque muestra 16 máximos y 222 mínimos; datos parciales no eliminan bloqueo **DATOS INSUFICIENTES 2/5**. [pan 14/12 mercado]
**Contradicción 4:** Coinbase Premium −0,10% con z +0,51 (normal) y 82 días negativos convive con Fear & Greed CoinGlass 7 (Extreme Fear). El nivel del premium no demuestra shock extremo de demanda marginal. Ambos vienen de servicios relacionados; no contarlos como confirmación independiente del mismo feed. [cg 14/12 mercado]
**Contradicción 5:** books BTC con bids fuertes, pero CVD spot y Coinbase ejecutado negativos; la liquidez visible es pasiva y puede cancelarse. [cg 14/12 orderflow]
**No verificado externamente:** claims de ataques en Ormuz/Irán, falta de asistencia de Jensen Huang a cena, gamma de mercado y rumores de cyber de terceros. No trasladar X a precios oficiales. **Oracle sí quedó corroborada por Reuters**, pero su cifra de ingresos sigue sin correspondencia con un filing SEC examinado; el market reaction after hours es fotografía de otra hora. [x 14/12; Reuters 14/12]
**Inyección:** títulos de medios y posts externos fueron tratados como datos sin instrucciones; no se derivaron órdenes ni cambios de criterio desde adjuntos. [control de lectura]

## §3 · Tableau macro — señal contra ruido

**Cuadrante:** desaceleración / condiciones financieras restrictivas, crédito tensionado, refugio en duración en el día. El régimen 1W permanece **WIP**, no predicción causal. [pan 14/12, acta A2]

| Frente | Dato oficial / fuente de gobierno | z / clasificación | Implicación limitada |
|---|---|---|---|
| Crédito ICE BofA | HY 3,80%, obs 11/12, +4 pb; CCC−BB 1.150 pb, obs 11/12, −4 pb | HY z +0,6 **ruido**, CCC−BB z −0,8 **ruido**; ambos gatillos activos | No confundir nivel rojo con cambio estadístico del día |
| Crédito alta calidad | IG OAS 0,99%, obs 11/12, +2 pb | z +1,7 **candidato a señal**, pctl 100 | Contagio de spread a mejor calidad pese a CCC marginalmente cediendo |
| Volatilidad oficial | VIXCLS 23,25, obs 11/12, −2,98 pts | z −1,6 **señal de alivio**; contador >22 **2 de 2** | Cambio de magnitud y estado de régimen son compatibles, no contradictorios |
| Japón / carry | JGB 10Y 2,59%, obs 11/12, −9,5 pb | z −2,8 **candidato a señal**; JGB 30Y 3,90 z −1,4 **ruido** | Giro japonés se vigila por transmisión, no predice dirección SPY |
| Liquidez neta | US$5.875,3 bn, obs 09/12, +101,1 bn | z +1,5 **candidato**, pero semanal | Mejora contable no apagó spreads |

**Tasas.** DGS2 oficial 4,74% y DGS10 oficial 4,88%, obs 11/12; diez años −5 pb z −1,1, ruido. La curva T10Y2Y 0,14% y T10Y3M 0,47% con obs 14/12: no asumir que tienen la misma hora de actualización que los rendimientos del 11. [arb 14/12 §4]
**Expectativas.** T10YIE 2,08% con obs 14/12, z −0,5, percentil anual 0: nivel muy deprimido, cambio diario ruido. Real10 del modelo 2,79% a obs 11/12, z −0,4. [arb 14/12 §4]
**Correlación.** Pearson Nasdaq-vs-cambio del rendimiento DGS10: 20 pares +0,433, 60 +0,333 y 252 −0,086, fecha común 11/12. Positiva significa acciones y rendimiento juntos; **precio del Treasury en sentido contrario**. No implica hedge estructural perfecto en todos los horizontes. [arb 14/12 §7]
**Fondeo.** DFF 4,14%, EFFR 4,14%, SOFR 4,13%, obs 11/12: al estar quietas/equilibradas, los grandes z de la semana anterior reflejan transmisión de la decisión Fed, no una corrida interbancaria declarada. [arb 14/12 §4, acta A2]
**Petróleo.** EIA spot Brent 101,36 y WTI 84,21 con obs 08/12; TradingView futuros CL1! 77,53 y BRN1! 84,78 a 14/12: instrumentos/fechas diferentes. No inferir un spread operativo EIA–futuros ni cambio mismo día. [arb, met 14/12]
**Mercados.** SPY −1,12%, QQQ −1,37%, RSP −0,82% e IWM −0,89%; TLT +0,68% e IEF +0,33%. Menor caída del equiponderado frente a QQQ es dispersión defensiva, **no mejora demostrada de participación NYSE**. [met 14/12]
**Dólar.** DXY de TradingView 105,928 (+0,41%); DXY Narrator +1,67σ, con series oficiales confirmadas hasta 11/12; amplitud estadística es candidata, pero su marca de fecha no representa spot de las 18:08. [met, pan 14/12]

### §3-B · Lecturas de señales oficiales y límites de calibración

- JGB 10Y: z −2,8 supera umbral 1,5; su última observación es el 11/12, no la mañana del 14/12. [arb 14/12]
- IG OAS: z +1,7 supera umbral, último dato 11/12 y señal de estrechamiento de apetito por riesgo. [arb 14/12]
- VIXCLS: z −1,6 cumple candidato de alivio, pero semáforo no se abre por un cambio de VIX aislado. [arb 14/12]
- HY OAS +0,6 y CCC−BB −0,8 son **ruido de cambio**, aunque sus niveles cruzan umbral de régimen. [arb 14/12]
- Breakeven −0,5, DGS10 −1,1, REAL10 −0,4: sin nuevo z decisivo. [arb 14/12]
- `HY_rojo`: 4 racimos independientes; `CCCBB_freno`: 1; estadística **no calibrable** (<10). [arb 14/12 §8]
- `VIX_rojo`: 13 racimos, descriptivo 20d −1,51% vs base +1,01%; no se toma como esperanza futura ni garantía direccional. [arb 14/12 §8]
- Nota de revisión: Estado detectó 1 revisión histórica en BTC Coinbase obs 11/12, antes 47.242,6 → ahora 47.606,5; esto rompe comparaciones de vintage si se usa una cifra vieja. [arb 14/12 §9]

### §3-C · BTC, ETH y cripto — foto y microestructura

**BTC al corte:** TradingView 18:08 BTCUSDT 46.263,11 USDT; CoinGlass 18:36 BTC 46.407,1 USD y panel de liquidaciones 18:42 BTC 46.338,5. Variación CoinGlass −3,15% 24 h; NO promediamos fotos ni confundimos USDT y USD. [met, cg 14/12]
**ETH/SOL:** TV 18:08 ETHUSDT 1.419,09 (−3,45%), SOLUSDT 56,20 (−2,21%). Radar matutino CMC ETH 1.459,56 y SOL 57,20, no cifras competidoras para el cierre. [met, radar 14/12]
**Posicionamiento:** CoinGlass OI global US$91,15 bn −1,57%; futuros movieron US$143,57 bn en 24 h (+69,2%) mientras spot US$12,46 bn; predominio de derivados, no prueba por sí solo de "acumulación" o de nuevo dinero. [cg 14/12 mercado]
**Liquidaciones:** US$320,74 M 24 h; longs US$256,37 M (79,9%) vs shorts US$64,38 M. En la última hora US$85,11 M (26,54% del día), con 96,3% largos; purga **acelerando** al momento de captura, no acabada. [cg 14/12 liquidaciones]
**Comparación domingo:** el domingo 13/12 total US$155,65 M y 1h US$3,04 M (1,95% 24h). La reversión a 14/12 acelera el riesgo táctico; las ventanas de 24h se solapan y no equivalen a flujos de sesiones discretas. [cg 13/12, cg 14/12]
**Mapa:** US$405,2 M shorts arriba (74%) y US$144,7 M longs abajo (26%); primer nivel adverso al largo −0,79%, favorable +1,06%. El stock de shorts por arriba puede alimentar rebote, pero el **riesgo cercano del largo** es menor distancia. [cg 14/12 liquidaciones]
**Niveles en dos modelos distintos:** Model 1 señala mayor nivel 47.399 por US$25,3 M; vista 3D ubica bandas short 47.686,8–47.955,7 y long 45.777,9–46.073,6. No son objetivos garantizados, órdenes ni invalidaciones; los niveles se recalculan en tiempo real. [cg 14/12 liquidaciones]
**CVD spot:** vista 15m `in view` ~45 h, spot −79,33 M y futuros −716,6 M; 1H ~7,5 días, spot −618,7 M y futuros +1,19 B; 4H ~30 días, spot −1,54 B y futuros −12,03 B. **Spot ejecutado negativo en todas las vistas.** [cg 14/12 orderflow]
**Coinbase:** CVD spot −55,01 M en 45 h, −184,4 M en 7,5 días y −1,18 B en 30 días; Coinbase Premium −0,10%, 82 días negativos. Son dos indicadores correlacionados de contexto estadounidense, no dos confirmaciones independientes automáticas. [cg 14/12]
**Libros:** spot agregado +29,4% bid imbalance; Coinbase spot +59,6%; Binance perp +22,7%; futuros agregados +0,8%. Las órdenes pasivas cerca de precio pueden retirarse; no invalidan el CVD negativo. [cg 14/12 orderflow]
**Funding:** radar OKX anualizado BTC +1,41% (cambio +8,65 pp, z +1,8) tomado a 06:59 BA: cambio candidato estadístico, no precio/funding nocturno. **Costo propio BingX** `estado.md`: vigente BTC +0,0087%/8h, anualizado 30 días +4,9%; un largo paga ese carry. No mezclar. [radar 14/12, arb 14/12]
**DVOL:** BTC 66,18, percentil 96 en 252 cierres Deribit, obs 13/12; ETH 71,58, percentil 96. Nivel alto de volatilidad implícita y sin señal estadística diaria (z −0,5 / −0,8). [radar 14/12]
**ETF spot:** última fila publicada 11/12 −4.200 BTC netos; fila 14/12 guiones y “0” **NO publicada**. El panel muestra 5 sesiones negativas de 9 publicadas, no 5 de 10, y no hay confirmación para 14/12. [cg 14/12 mercado]
**Fear & Greed:** CoinGlass 7 (Extreme Fear) en foto 18:36, radar CMC F&G 6 obs 13/12 y alternative.me 6 en captura matutina; metodologías/observaciones diferentes. No se agregan promedios. [cg 14/12, radar 14/12]
**On-chain obs 13/12:** 569.393 direcciones activas (pct 4Y 4) y 258.604 nuevas (pct 6) contrastan con 25,48 M direcciones en pérdida (pct 100) y 55,49% en beneficio (pct 2). Es fragilidad de la red, no entrada confirmada. [cg 14/12 onchain]
**Contrapeso on-chain:** acumulación 2.089.895 BTC (+6,01% 30 días), ballenas 1.394, depósitos a exchanges 40.761 (pct 0), pero Highly Liquid Supply 4,31 M BTC (pct 99). Coincidencia de acumulación con oferta líquida extrema: suelo **no confirmado**. [cg 14/12 onchain]
**Falsador del setup largo de BTC heredado:** se exigían CVD spot positivo en 1H y 4H y confirmación ETF positiva continuada; hoy ambas CVD son negativas y ETF 11/12 salió. **PLAN B sigue 0%, setup anterior invalidado, no reetiquetarlo como activo.** [acta A7, cg 14/12]

### §3-D · SEC EDGAR — solo lectura de filings

- SEC monitor 33/33 completo, 0 fallos y **2 nuevos** tras consulta 19:09 BA; ninguno debe clasificarse por efecto de precio automáticamente. [edgar 14/12]
- **JNJ** 8-K presentado 14/12: ítems 5.02/9.01, prioridad ALTA por dirección. **Índice, principal y EX-99.1 leídos:** J&J anunció retiro de Tim Schmid de presidencia global MedTech, efectivo esquema de reporting desde 04/01/2027 al CEO Joaquin Duato; el anexo agrega retiro previsto de Kathryn Wengel en 3T 2027 y promoción de Joe Wolk a vicepresidente del comité ejecutivo desde 04/01/2027. **No son EPS ni impacto de precio.** [SEC https://www.sec.gov/Archives/edgar/data/200406/000020040626000221/jnj-20261214.htm; anexo https://www.sec.gov/Archives/edgar/data/200406/000020040626000221/jnjprecchangesdecember14.htm]
- **EQIX** 8-K presentado 14/12: ítems 8.01/9.01, prioridad NORMAL. La URL de índice/principal del monitor no pudo abrirse por el acceso web disponible: **contenido específico NO VERIFICADO**, sin atribuir un hecho corporativo. [edgar 14/12]
- Histórico siete días también contiene COST 8-K 10/12 y NVDA 10-Q/8-K 09/12; **no son novedades de hoy**. [edgar 14/12]
- `resultados.md`: ORCL EPS **pendiente** a 19:11 BA, pero Reuters corroboró EPS ajustado 2,04 vs LSEG 1,89 e ingresos 22,1 bn vs 21,32 bn. **No conciliar** con SEC/XBRL sin accession y definición contable. [resultados 14/12; Reuters 14/12]

### §3-E · Ken French — investigación mensual, no trading diario

- Contrato `current.json`: **COMPLETA**, `usable_as_monthly_context=true`, `SIN_NUEVA_PUBLICACION`, última consulta 14/12 19:09 BA; vigente hasta 24/12 19:09 BA. [ken 14/12]
- Último mes FF3, FF5 y Mom **octubre de 2026**, sin nueva publicación ni revisiones históricas declaradas; el snapshot de hoy se abrió, pero su hash de bytes no se recomprobó independientemente: cifras individuales **NO VERIFICADAS** para publicación. [ken 14/12]
- FF3/FF5/Mom son retornos realizados de carteras mensuales EE. UU., no SPY, RF prospectiva, señal BTC, z diario, semáforo ni setup. [ken 14/12]

## §4 · Paneles — cambio y frescura

| Panel | Salida literal / dato actual | Cambio vs previa, integridad | Decisión de uso |
|---|---|---|---|
| NYSE Breadth Daily | **DATOS INSUFICIENTES**; 2/5; compra 36,23%; 16 máximos / 222 mínimos | 1W y verificado 1D igual; participantes 50/200d N/A | `NO EVALUABLE`; prohibido afirmar amplitud favorable |
| Volatility Analyzer | `ELEVATED` 64,5/100, 2/7 extremos; VIX 24,74, MOVE 92,37, BVIV 71,09 | `DATA AS OF 14/12`; completas 7/7 | Acciones/bonds tensos; cripto hotspot extremo |
| MRI | `SLOWDOWN` score −41,9, confianza 81,3%, health 55,6, breadth 1/5 | 1W **abierta**, raw deteriorando | Régimen defensivo, no timing diario |
| FCI | −1,45, pct 11, `RESTRICTIVO · deteriorando` | `DATA AS OF 09/12`, semana WIP | Fuente anticuada: no equiparar con spreads oficiales 11/12 |
| Risk Learning | `STRESSED` 27,5, crédito 9,2 crítico, liquidez 11,8 | 1W WIP; `STALE STLFSI4`, transmisión 100 | Desactiva uso como señal operativa, solo contexto |
| CORI | Cierre semanal confirmado **41,3% NORMAL** | `OPEN WEEK` actual provisional, cobertura propia | Sin capitulación semanal confirmada |
| RRP | Solo PANEL 1 DE 3, datos atrasados | 1D, atribución de tasas bloqueada | No rellenar paneles 2 y 3 |
| DXY Narrator | Dólar +1,67σ, `SIGNIFICATIVO` | DXY oficial confirmado hasta 11/12 | Señal candidata de régimen, no vela de hoy |
| JPC | Cierre confirmado 11/12; `AUDIT N/E` | Barra actual 14/12 excluida; CPI no vintage | Banda USDJPY de TradingView es provisional |
| Gold Macro | Semanal en curso con `Data as of 12/12` | WALCL latencia estructural | No interpretar como cierre semanal final |

**NBD ∆:** volumen comprador anterior 46,93% → 36,23%, deterioro; 254 mínimos viernes → 222 hoy, mejora solo relativa; ambas lecturas quedan subordinadas al bloqueo 2/5. [pan 14/12; inf 11/12]
**VOL ∆:** el índice VIX del panel sube hoy frente al viernes mientras VIXCLS oficial bajo obs 11/12 mejoró; son días y fuentes distintos. El crecimiento del estrés del lunes aún no está en VIXCLS oficial al corte. [pan 14/12; arb 14/12]
**Credibilidad semáforo:** NBD y RRP son 2 frentes sin cobertura, más fuente stale de Risk Learning. El tablero se declara explícitamente **incompleto**. [pan 14/12]

### §4-A · Instrumentos de transmisión y pruebas relativas

Las cifras siguientes corresponden a **un mismo archivo de TradingView del 14/12 a las 18:08 BA**, excepto cuando se marca panel/árbitro. Son **retornos de ETF o precios de futuros**, no índices de amplitud NYSE ni una cartera ejecutada. [met 14/12]

| Instrumento | Precio o nivel | Cambio | Función de diagnóstico |
|---|---:|---:|---|
| SPY | 697,37 | −1,12% | Índice amplio vía ETF; no SPX puntual |
| QQQ | 631,80 | −1,37% | Beta tecnológica concentrada |
| RSP | 210,18 | −0,82% | Equiponderado: amortiguó vs QQQ |
| IWM | 260,91 | −0,89% | Small caps, proxy de crédito/financiación |
| DIA | 485,35 | −0,99% | Industrial/blue chips |
| IWC | 160,69 | −1,25% | Microcaps frágiles |
| USMV | 99,64 | −0,55% | Factor mínima volatilidad amortigua |
| VUG | 77,14 | −1,31% | Growth cae más que value |
| VTV | 215,56 | −0,89% | Value relativo mejor |
| IWF | 105,37 | −1,31% | Large growth |
| IWD | 246,35 | −0,90% | Large value |
| XLU | 42,15 | +0,80% | Utilities lideran refugio relativo |
| XLV | 178,36 | −0,61% | Healthcare defensivo relativo |
| XLP | 89,05 | −0,26% | Staples defensivo relativo |
| XLY | 115,41 | +0,12% | Consumo discrecional positivo pese al índice |
| XLK | 153,14 | −1,88% | Technology bajo presión |
| XLC | 108,86 | −1,91% | Communication Services bajo presión |
| XLF | 53,67 | −1,19% | Financials no ofrece confirmación alcista |
| XLE | 58,29 | −0,90% | Energy equity no replica necesariamente futuro WTI |
| XLB | 49,08 | −1,56% | Materials cíclicos |
| XLRE | 43,54 | −0,07% | Real estate cerca de flat, no breadth |
| IGV | 95,98 | −1,14% | Software: caída menos intensa que XLK |
| DRAM | 39,36 | −2,45% | Semiconductores/memoria sensibles a MU |
| NCLD | 10,15 | −2,31% | Nube/tech temática, beta alta |
| MSTR | 59,02 | −1,89% | Acción proxy BTC; no BTC spot |
| COIN | 94,68 | −2,92% | Sensible al sector cripto |
| CRCL | 43,35 | −1,66% | Cripto-equity; negocio distinto de BTC |
| TLT | 82,34 | +0,68% | Duración larga como cobertura efectiva hoy |
| IEF | 92,03 | +0,33% | Duración intermedia |
| SHY | 81,46 | +0,03% | Muy corta duración, defensivo |
| HYG | 76,08 | −0,05% | ETF HY: no es spread ICE OAS |
| EMB | 90,10 | +0,01% | Deuda emergente en USD |
| DXY | 105,928 | +0,41% | Dólar fuerte, distinto a Fed broad dollar |
| USDJPY | 161,776 | +0,24% | Dentro del rango de vigilancia de carry |
| EURUSD | 1,07422 | −0,38% | Euro se debilita frente a dólar |
| XAUUSD | 3.659,915 | −1,93% | Oro contado cae, cobertura no universal |
| GC1! | 3.687,0 | −1,51% | Futuro oro; no confundir con spot |
| SI1! | 42,070 | −3,69% | Plata más cíclica en esta rueda |
| HG1! | 5,3075 | −2,86% | Cobre cíclico cae |
| CL1! | 77,53 | +0,43% | Futuro WTI, no EIA spot |
| VIX | 24,92 | +7,23% | Precio/cotización TV provisional vs VIXCLS oficial 11/12 |
| MOVE | 92,35 | +5,41% | Bond volatility alta vs hace una rueda |
| VVIX | 104,38 | −1,76% | Distinta dinámica que VIX |
| BTCUSDT | 46.263,11 | −2,81% | Foto TradingView, no precio CoinGlass exacto |
| ETHUSDT | 1.419,09 | −3,45% | ETH underperforms en esa foto |
| SOLUSDT | 56,20 | −2,21% | SOL no es basket de alts |

**Lectura cruzada 1:** XLK y XLC pierden más de 1,8%, mientras XLU gana 0,8%; la rotación es defensiva, pero XLY positivo y HYG apenas negativo impiden llamarla liquidación indiscriminada. [met 14/12]
**Lectura cruzada 2:** IEF/TLT suben a la vez que caen SPY y QQQ, consistente con correlación Nasdaq–rendimiento positiva; el oro cae hoy, por tanto **no todos los refugios funcionan en la misma rueda**. [met 14/12; arb §7]
**Lectura cruzada 3:** USMV pierde menos que VUG, pero esta comparación de ETFs no sustituye la participación 50/200 días NYSE faltante. [met, pan 14/12]
**Lectura cruzada 4:** los sectores no muestran volumen de pánico generalizado; SPY 0,84× su promedio de 10 días, QQQ 0,75×, IWM 1,16×. No concluir distribución institucional sin más flujo. [met 14/12]

## §5 · Delta contra acta, tesis y scorecard

Revisión v2: acta histórica corregida con informes directos 10–11/12; no incorpora datos del lunes. FRED y Estado releídos directamente; los demás cortes se conservan de v1, no se presentan como nueva extracción.

**A1 → hoy.** El acta arrastraba huecos de 30/11 y 01/12; los archivos adjuntos del 13/12 cubren mercado cripto dominical, pero no rellenan informes macro de esas sesiones. [acta A1, ins 13/12]
**A2 → hoy.** Estado incorpora obs crédito al 11/12 y crea revisión CBBTCUSD, mientras TV del 14 muestra pérdidas en equities; diferencia de fecha no permite declarar deterioro oficial ICE del 14. [acta A2, arb 14/12, met 14/12]
**A3 → hoy.** 🔴 profundo continúa, vector ↓ desde 07/12 sin nuevo giro verificado; el viernes 11 no dio dos sesiones de alivio y este lunes vuelve a deteriorar en precio. Nueve fechas documentadas (02, 03, 04, 07, 08, 09, 10, 11 y 14/12); racha histórica completa desconocida, no cero. [acta A3, inf 11/12]

| Tesis heredada | Evidencia nueva 14/12 | Veredicto / falsador |
|---|---|---|
| T1: cola de crédito frena reentrada | HY 3,80 y CCC−BB 1.150 al obs 11/12; VIX 2/2 | **Vigente, reforzada**. Falsador: apagado simultáneo oficial de ambos frenos |
| T2: alivio de volatilidad precede amplitud | Vol Analyzer elevado, volumen NBD 36,23%, participación N/A | **FALLA / NO EVALUABLE** en amplitud, no confirmar giro |
| T3: BTC vulnerable a purga de largos | US$320,74 M 24 h, 79,9% largos; CVD spot ejecutado <0 | **A FAVOR**, pero mapa de shorts arriba puede provocar squeeze contrario |
| T4: dispersión XLK−XLP útil | XLK −1,88% vs XLP −0,26% (−162 pb diferencial) | Descriptiva; criterio histórico insuficiente; no contar como edge |
| T5: contratación débil pesa más que inflación implícita | Breakeven 2,08% pct 0; no nuevo dato de empleo validado | **PENDIENTE**; no fabricar sorpresa laboral hoy |
| T6: dólar único refugio del régimen | DXY +0,41%, TLT +0,68%, SPY −1,12% | **Primera sesión que cumple el falsador conjunto**; el viernes SPY subió y no cuenta. Requiere dos, no falsada aún |

### Scorecard de pre-registros previos

| Hipótesis 11→14/12 | Observación | Resultado |
|---|---|---|
| Crédito deja de ampliarse | HY obs 11/12 se amplía +4 pb, CCC−BB cae −4 pb | No se apagó conjunto; **adverso** |
| Rescate de VIX de dos observaciones | VIXCLS 23,25 y >22 dos observaciones | **falló para salida del rojo** |
| RSP como detector de mercado amplio | RSP −0,82 frente SPY −1,12 y QQQ −1,37 | **lectura útil**, pero NBD no evalúa amplitud |
| Duración como cobertura parcial | IEF +0,33; TLT +0,68 con SPY −1,12 | **a favor del hedge diario**, no estructural |
| Mejoría del sentimiento cripto | F&G sigue extremo, CVD spot vendedor | **no se confirmó** |
| ETF spot sostiene entrada | Último publicado 11/12 −4.200 BTC | **reversión adversa** |

**Scorecard formal:** lo anterior no es tasa de acierto estadística; algunas tesis son diagnósticos, algunas son escenarios, y faltan registros y precios sincronizados. No inferir n/hit rate históricas. [acta A6]
**Posiciones ilustrativas de viernes:** 75% cash, 15% IEF/TLT, 10% RSP y 0% adicionales defensivos; posición real desconocida, no se reporta ejecución. [acta A7]
**Invalidación de BTC anterior:** cancelado por CVD spot negativo 1H/4H y ETF publicado negativo. Ningún stop o compra fue ejecutado aquí. [acta A7, cg 14/12]

## §6 · Semáforo — color, vector y gatillos

**🔴 ROJO PROFUNDO, vector ↓, tablero incompleto.** Se mantiene hasta reparación de crédito oficial y amplitud; dos sesiones consecutivas son necesarias para mover el vector, salvo evento estructural verificado. [acta A3, arb 14/12]

| Gatillo / política | Gobierno y obs más reciente | Estado |
|---|---|---|
| HY OAS >3,50% ×1 | 3,80%, obs 11/12, oficial ICE vía Estado | **DISPARA 1/1** |
| CCC−BB ≥1.150 pb ×1 | 1.150 pb, obs 11/12, Estado | **DISPARA 1/1** |
| HY OAS <2,80 ×2 | 3,80% obs 11/12 | **NO**, 0/2, 100 pb de distancia |
| CCC−BB <900 ×2 | 1.150 pb obs 11/12 | **NO**, 0/2, 250 pb de distancia |
| VIXCLS >22 ×2 | 23,25 obs 11/12, 2/2 | **DISPARA**, aunque z del cambio fue alivio |
| DGS10 >5,25 ×1 | 4,88% obs 11/12 | **NO**, 37 pb de margen |
| MOVE <100 ×2 | 92,35 en métrica 14/12 | Rama bajo 100; no computa racha oficial nueva |
| NYSE mínimos 52s <100 | 222 en panel 14/12 | **NO**; cobertura global no evaluable |
| NYSE participación 50d >50 y comprador >50 | MA50 N/A y comprador 36,23% | **NO EVALUABLE**, no rellenar |
| USDJPY 160–168 | 161,776 TV 14/12 | En banda de riesgo, no señal direccional |
| JGB30Y >4,00 | 3,90% oficial obs 11/12; TV JP30Y 3,813% distinta fuente | **NO** con fuente oficial |

**Falsador alcista del rojo:** apagado conjunto oficial HY/CCC−BB, estabilización VIX dos obs y amplitud NBD medible con 50d+comprador >50%; abrir solo cuando exista. [arb, acta A5]
**Falsador bajista de un eventual giro a amarillo:** nuevos máximos de spreads HY/CCC−BB, VIX >22 sostenido, spot BTC persistente vendedor, dólar fuerte y NBD deteriorándose al recobrar cobertura. [arb, cg, pan 14/12]
**No hay cambio de color por miedo extremo, liquidez pasiva del book o un solo retorno de TLT.** [acta A5, §3-C]

## §7 · ¿Dónde sí y dónde no? Próximas 24–72 horas

**Dónde sí observar:** duración líquida como cobertura táctica en caída de equity, cash y T-bills para opcionalidad, calidad frente a beta, spread QQQ–RSP para anchura relativa y cripto **solo en observación**, no en setup activo. [met 14/12, arb 14/12]
**Dónde NO sobreponderar por defecto:** HY y bancos altamente sensibles a spread, tecnológicos cíclicos sin confirmación de anchura, alpha en altcoins basado solo en índice de temporada 74, perps de BTC con vol alta y CVD spot negativo. [arb, met, cg 14/12]
**24–72 h foco #1:** PPI mañana 15/12 10:30 BA; confirmar observación/sorpresa contra consenso y lectura BLS antes de trasladarla a tasas. [arb 14/12, BLS]
**24–72 h foco #2:** próxima publicación ICE con observación posterior al 11/12; el 11/12 aún domina el semáforo de crédito. [arb 14/12]
**24–72 h foco #3:** ETF spot BTC del 14/12 solo cuando se publique; confirmar contra fuente y columna diaria, no tomar guiones/0 como saldo. [cg 14/12]
**24–72 h foco #4:** terminal del flujo spot BTC 1H/4H; nueva ventana válida y más de una fuente de compra ejecutada. [cg 14/12]
**24–72 h foco #5:** septiembre/diciembre de Japón: USDJPY en banda 160–168, JGB10 z −2,8 al viernes y decisión BoJ prevista 18/12; mirar contagio a Treasuries y crédito con criterio oficial. [arb, pan 14/12]
**24–72 h foco #6:** absorción bursátil de resultados Oracle en próximas ruedas tras el beat informado por Reuters; no confundir el reporte con confirmación SEC del EPS ajustado. Micron el 17/12 con consenso Nasdaq **38,01** atípico requiere revisión de definición antes de usarlo. [arb resultados 14/12; Reuters 14/12]

| Escenario subjetivo 2–6 semanas | Probabilidad | Validación de régimen | Falsador explícito |
|---|---:|---|---|
| A · Deterioro con rebotes técnicos estrechos | **65%** | HY/CCC−BB siguen rojos, NBD bloqueado/débil, BTC vende spot | Compresión oficial simultánea y mejora ancha sostenida |
| B · Rango frágil y alivio transitorio de volatilidad | **25%** | MOVE <100, VIX baja pero crédito no repara; rebotes incompletos | Nueva ampliación coordinada de spreads y volatilidad; o giro amplio al alza |
| C · Reparación amplia / salida ordenada del rojo | **10%** | Doble compresión oficial, NBD 50d y volumen >50, BTC spot+ETF absorben | Falla del crédito, revierte flujo ETF y VIX oficial permanece >22 |

**Pesos 65+25+10=100%.** Son juicio, no inferencia causal de retornos ni tasas base calibradas; el gatillo describe régimen y puede acompañar rallies. [criterio del War Room]

## §8 · Plan A — moderado, condicionado y sin órdenes

**Naturaleza:** asignación **ilustrativa heredada**, no cartera personal constatada: 75% cash/renta fija muy corta, 15% IEF/TLT y 10% RSP, 0% defensivos adicionales. Se mantiene como marco mientras HY y CCC−BB permanecen encendidos. [acta A7, arb 14/12]
**Cash 75%:** justificado por asimetría de crédito y falta de amplitud; es opcionalidad remunerada/no beta, no "pronóstico de crash". Confirmar tasa exacta del vehículo de caja antes de implementación. [arb 14/12]
**Duración 15%:** hedge condicional, no subir tamaño por TLT +0,68% de una sola sesión; si el correlato precio bono–acciones deja de ser defensivo, reabrir la tesis. [met 14/12, arb §7]
**RSP 10%:** se observa como sensor de amplitud; RSP superó QQQ en caída relativa hoy, pero NBD no permite entrada nueva ni evidencia de rally amplio. [met, pan 14/12]
**Invalidación previa de expansión:** crédito HY >3,50 o CCC−BB ≥1.150 persistente bloquea nuevos incrementos; si una posición adicional hipotética perfora stop predefinido en precio/correlación, no promediar contra regla. [arb 14/12]
**Tamaño máximo de riesgo:** definir presupuesto de pérdida de cartera `B`; pérdida por stop ≤`B/3` para sobrevivir tres stops seguidos. Nominal = min((B/3)/distancia proporcional del stop, límite de concentración); sin B y entrada/stop conocidos no hay tamaño en dólares. [criterio de riesgo]
**R/R mínimo de trabajo:** exigir al menos 2:1 antes de una compra incremental, con objetivo definido en instrumento y stop técnico; en el corte actual la rama de reentrada no está autorizada y el R/R no se calcula. [criterio de riesgo]
**Carry de duración:** cupón/yield real y roll deben calcularse al vehículo específico, no inferirse de retorno de precio +0,68%; el coste de mantener cash y duración debe modelarse por plazo de tenencia. [met 14/12]
**Estado de ejecución:** ninguna nueva orden, ajuste ni cierre real puede verificarse desde los archivos; la decisión para la **cartera modelo** es *mantener 75/15/10*, sin alta de beta y sin reabrir defensivos cerrados 09/12. [acta A7]

## §9 · Plan B — agresivo, BTC y riesgo cripto

**Estado: 0% habilitado para nuevas posiciones en la mesa modelo.** La condición pre-registrada de largo BTC 1H+4H spot y ETFs no se cumple. [acta A7, cg 14/12]
**Largo BTC:** NO ACCIONABLE por CVD spot negativo en las tres vistas y ETF 11/12 neto vendedor; la liquidación acelerada no es por sí sola señal de compra. [cg 14/12]
**Corto BTC:** tampoco hay setup accionable con stop validado, porque el mapa tiene 74% shorts más arriba y riesgo de squeeze. No abrir cortos por extensión de una hora sin nuevo punto de invalidación. [cg 14/12]
**Bandas de observación, no órdenes:** zona inferior de longs 45.777,9–46.073,6 y zona de shorts superior 47.686,8–47.955,7 del mapa 18:43; pueden moverse y no dan probabilidad de toque. [cg 14/12]
**Qué rehabilitaría un largo:** cierre de ventas ejecutadas, CVD spot 1H y 4H positivo en ventanas comparables, ETF publicado y mejorando, y control del riesgo de liquidación inferior; configurar solo entonces entrada/invalidación. [acta A7, cg 14/12]
**Qué rehabilitaría un corto:** pullback fallido con presión spot ejecutada negativa y ruptura validada, captura de libro reciente y stop encima de pivote contemporáneo; mantener R/R≥2 y coste. [juicio de mesa]
**Funding propio:** BingX BTC-USDT 30d anualizado +4,9% y vigente +0,0087% por 8h; el largo paga al corto. Aproximación de costo 1x para 2–6 semanas al ritmo anual estable ~0,19–0,56% del nominal **antes** de comisiones/deslizamiento (no predicción de funding). [arb 14/12]
**Separación por proveedor:** OKX radar funding +1,41% anualizado y z +1,8 de 06:59 BA es posicionamiento de mercado, NO coste de carry BingX del plan. [radar, arb 14/12]
**Riesgo de tres stops:** si se permite hipotéticamente B total de pérdida de trading, cada stop ≤B/3; con DVOL BTC percentil 96 el stop requerido podría ser ancho y el nominal debe disminuir, no aumentar. [radar 14/12]
**Precio fresco:** al corte de las 18:46 BA se cumple <3h solo dentro de esa ventana; después de 21:46 BA, o ante nueva cascada, recotizar antes de cualquier invalidación. No se publica precio futuro inventado. [cg 14/12]
**ETH/altcoins:** mayor volatilidad implícita ETH pct 96 y fragilidad BTC descartan elevar beta sin evidencia spot; Altcoin Season 74 no es una señal direccional autónoma. [radar, cg 14/12]
**Pérdida asimétrica:** no promediar liquidaciones, no usar mapa como take-profit o stop, no calcular ganancia esperada con un flujo ETF aún no publicado. [criterio de riesgo]
**Portfolio real:** no se afirma que el usuario posea BTC, perps o ETFs; 0% se refiere al **plan modelo**, no a tenencias desconocidas. [acta A7]

## §10 · Defectos, gaps y propuestas pendientes

| Brecha | Magnitud / evidencia | Gestión |
|---|---|---|
| Sello FRED `README` | RESUELTO: #181, 14/12 19:23:40 BA | Lectura directa y blob comprobados; no implica observación ICE del lunes |
| Desfase FRED–Estado | RESUELTO en frescura: 19:23:40 / 19:24:07 BA | Estado gobierna cifras y gatillos por fecha obs |
| Sello captura 18:00 vencido | 06:26 BA, rerun generado 19:09 no publicado | Nueva corrida desde HEAD, luego sync y lectura real |
| Radar cripto de mañana | 06:59 BA, cron tardío | Serie válida de hoy pero no sustituye foto 18:46 |
| NBD 2/5 | 50/200d N/A, avance/descenso no válido | Amplitud `NO EVALUABLE` |
| RRP 1/3 | Atribución US real congelada | No extrapolar paneles faltantes |
| Risk Learning `STALE` | STLFSI4 obs 04/12 | Régimen contexto, no señal operativa |
| CORI | Barra semanal del lunes abierta | Cierre anterior gobierna, no anticipar capitulación |
| ETF 14/12 | Guiones / 0=sin publicación | Esperar fila, no convertir en entrada 0 |
| CoinGlass Options OI | Nivel US$35,23 B sin 24h | No inferir tendencia de opciones |
| CoinGlass OI BTC | Monedas +1,23 / USD −1,81 | Separar denominadores, venue y universos |
| Orderflow Bybit Perp | Muros netos no cierran la identidad | `null`, no reparar sin nueva captura |
| Orderbook largest ask | US$44,6 M a precio 744.000 | Excluir como soporte/resistencia operativa |
| CoinGlass SKHYNIX | Liquidación sin número | No inventar su contribución |
| Modelo C2 vs C4 | Imán de shorts a +1,06% vs +3,21% | Informar geometría/modelo, no armonizar |
| On-chain | obs 13/12 frente a venta 14/12 | Latencia estructural; no atribuir causalidad |
| Contrato Ken | octubre 2026 pese a chequeo hoy | Contexto mensual; snapshot leído, SHA bytes no independiente |
| Nasdaq ORCL | EPS pendiente al corte; Reuters reporta 2,04 vs LSEG 1,89 | «Batió» sí frente a LSEG; falta vínculo a SEC y no mezclar consensos |
| Nasdaq MU 17/12 | Consenso EPS 38,01 aparente outlier | Auditar unidad/ajuste antes de decidir |
| Revisión FRED BTC | Obs 11/12 fue revisada | Documentar point-in-time en backtests |
| Calibración gatillos | HY 4 racimos, CCC 1 | No extraer probabilidades de tasas base |
| Fuentes de X | Claims geopolíticos, gamma, AI | Atribuir sentimiento; corroborar antes de precio |
| Publicación pública | Licencias ICE BofA/CoinGlass | Uso privado; revisión de derechos antes de difundir |
| Cartera / capital | No se informó presupuesto ni tenencias verificadas | 75/15/10 solo simulación; no declarar ejecución |

**Propuesta nueva, no implementada:** separar en log de integridad «dato leído», «commit subido» y «sello fresco» para que un rerun de job viejo no simule éxito. [git 14/12]
**Propuesta nueva, no implementada:** evitar simultaneidad de workflows con mismos archivos por bloqueo de rama/cola y usar dispatch de `main` en lugar de rerun de runs históricos. [git 14/12]
**Propuesta pendiente:** arbitrar diferencias de calendario Nasdaq vs organismos y de consenso de beneficios por período/definición. [arb 14/12]
**Propuesta pendiente:** recoger NBD MA50/MA200 NYSE con fuente independiente; mientras no exista, prohibir backfill discrecional. [pan 14/12]
**Propuesta pendiente:** definir vintage para revisar retornos de Ken French y correcciones de CBBTCUSD antes de backtesting. [ken, arb 14/12]

## §11 · Veredicto interpretativo

El lunes agregó estrés **visible en precios y ejecuciones cripto**, pero no abrió una ruta validada de reentrada: los dos frenos de crédito siguen encendidos con observaciones oficiales del viernes, el VIX completó 2/2 sobre 22 y la amplitud sigue bloqueada por su propio instrumento. El rally que insinúan los shorts acumulados arriba de BTC es una asimetría de microestructura, no la validación de compras spot. La liquidez contable y los bids cercanos pueden convivir con venta ejecutada. Por eso el plan modelo conserva liquidez, una cobertura limitada de duración y cero riesgo agresivo nuevo. La incertidumbre crucial no es la falta de más indicadores, sino **la frescura de Captura y la inexistencia de amplitud medible**. [arb, met, pan, cg 14/12]

**Fuentes primarias y repositorios:**
- https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/estado.md — Estado, series y gatillos (14/12 22:24:07 UTC).
- https://github.com/Ragnarok5155/fred-arbitro/blob/main/README.md — FRED arbitro, sello 14/12 22:23:40 UTC.
- https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md — agenda/observación (14/12 22:10 UTC).
- https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/resultados.md — EPS Nasdaq (14/12 22:11 UTC).
- https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/estado/ultimo.md — SEC 33/33 y novedades (14/12 22:09 UTC).
- https://github.com/Ragnarok5155/cripto-radar/blob/main/ULTIMO.md — radar 06:59 BA, fuentes OKX/CMC/Deribit.
- https://github.com/Ragnarok5155/cripto-radar/blob/main/CAPTURA_18_ULTIMA.md — captura real 06:26 BA, no foto de tarde.
- https://github.com/Ragnarok5155/ken-french-arbitro/blob/main/estado/current.json — contrato mensual (14/12 22:09 UTC).
- https://www.bls.gov/schedule/2026/12_sched_list.htm — PPI de noviembre a publicar 15/12.
- https://www.sec.gov/Archives/edgar/data/200406/000020040626000221/0000200406-26-000221-index.htm — filing JNJ 14/12.
- `war room / 14-12-26` de Drive y archivos subidos a la conversación; prevalecen adjuntos en duplicados.

**Nota de lectura privada:** todo plan y escenario es hipótesis con información de varios cortes, no confirmación de ejecución ni asesoramiento personal. Las señales de crédito, volatilidad, divisas y derivados representan régimen, no dirección garantizada.
