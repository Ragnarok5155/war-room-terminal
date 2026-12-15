# DAILY MARKET WAR ROOM — 15/12/2026

**Martes 15 de diciembre de 2026 · post-cierre EE. UU. · Buenos Aires (UTC−3).**
**Cortes:** TV 18:08; paneles 18:22; CoinGlass 18:35–18:46; radar 13:01; captura cripto 19:03:52 BA; Estado 17:06:35; calendario 17:07:03; resultados 17:07:26; FRED README 13:14:26; SEC 14:05:19; Ken French 08:33:49 BA.
**Método:** [acta histórica del 15/12](ACTA_SEMANAL_15dic2026.md) de 117 líneas construida exclusivamente desde los dos antecedentes del 14/12. La auditoría de disponibilidad de hoy antecedió a la escritura del acta debido al bloqueo y posterior reparación; no se pretende que los datos de hoy fueran desconocidos durante su redacción. No se modificó el protocolo ni los repositorios. [acta A1–A10]
**Convención:** arb = Estado/FRED leído directamente de GitHub; met = TradingView adjunto; pan = panel adjunto; cg = CoinGlass adjunto; cap = captura publicada; rad = radar; ver = fuente primaria externa; juicio = inferencia de mesa. Las fotos adjuntas no equivalen a verificación independiente de su feed. Informe privado, no soy asesor financiero; las asignaciones son modelos, no órdenes ni tenencias constatadas.

## §0 · Resumen ejecutivo

**🔴 ROJO PROFUNDO ↓ · TABLERO INCOMPLETO.** El freno CCC−BB se apaga (1.138 pb, z −1,8), pero HY se amplía a 3,85% e IG a 1,01%, máximo relativo anual. VIX oficial sigue activado y NBD bloqueado. El PPI general baja, pero los servicios y la medida sin alimentos, energía ni servicios comerciales suben. BTC permanece alrededor de US$45 mil: la purga de largos pierde intensidad inmediata, sin recuperación del flujo spot y con nuevas salidas ETF publicadas. **Próximos catalizadores:** ventas minoristas 16/12, BCE y Micron 17/12, BOJ 18/12. Captura cripto de cierre reparada; no se confunde integridad de los datos con oportunidad. [arb, ver, cg, cap 15/12]

## §1 · Insumos, integridad y frescura

**Entrada:** carpeta `war room / 15-12-26` localizada, 10 documentos, todos con contraparte adjunta; no se usaron salidas ni directorios HTML. Los adjuntos prevalecen. Dos antecedentes v2 del 14/12 constituyen la base del acta. [acta A1]

| Insumo | Captura BA | Observación / límite | Anomalías |
|---|---|---|---|
| metricas_2026-12-15.md | 18:08 | 94 símbolos, cierre EE. UU.; cripto continuo | 22 sin técnicos, no ausencia universal de precio |
| mercado_2026-12-15.md | 18:22 | NBD SPY 1W; VOL SPY 1D; oro XAUUSD 1W; JPC USDJPY 1D | NBD 2/5; JPC audit N/E |
| regimen-macro_2026-12-15.md | 18:22 | MRI/FCI SPY 1W WIP; DXY narrador 1D obs 14/12 | FCI data as of 09/12 |
| riesgo-credito_2026-12-15.md | 18:22 | Risk Learning/CORI SPY 1W; RRP 1D obs 11/12 | STLFSI4 stale; RRP 1/3 |
| coinglass-mercado_2026-12-15.md | 18:35–18:46 | USD y ventanas móviles 24h | 5; Options OI %, BingX OI %, ETF pendiente |
| coinglass-orderflow_2026-12-15.md | 18:38–18:42 | BTC, CVD 8/21 mercados; books por ámbito | 6; 3 correcciones numéricas de origen |
| coinglass-liquidaciones_2026-12-15.md | 18:42–18:43 | USD; Model 1 y 3D distintos | 4; nivel sin precio; tabla venues 4h |
| coinglass-onchain_2026-12-15.md | 18:43–18:46 | obs 14/12, 10 paneles completos | 0; rezago estructural |
| x-posts_2026-12-15.md | hasta ~18:04 | recopilación X, no precio ni verificación | atribuciones y enlaces ejemplo |
| x-posts_2026-12-15-2.md | cierre | recopilación X, sentimiento | afirmaciones duplicadas |

### Siete sellos de gobernanza — lectura directa de main

| # | Archivo / producto | Hora real BA | Estado | Identificador de lectura |
|---|---|---|---|---|
| 1 | cripto-radar/ULTIMO.md | 13:01 | AL DÍA para serie diaria; no foto de cierre | blob 2b4f670ffed7ddc46948547a836b44a62628fb74; run #165 éxito |
| 2 | cripto-radar/CAPTURA_18_ULTIMA.md | 19:03:52 | AL DÍA, nueva corrida #42 | blob fe28fead5ec9312802aad3325d2563d7e4eb3636 |
| 3 | fred-arbitro/README.md | 13:14:26 | AL DÍA según corrida publicada del día; posterior 22:41 UTC aún no exigible según YAML leído | blob 29768bc916b8f518f63135856c9516b02e78c3ed; #184 éxito |
| 4 | fred-arbitro/estado/estado.md | 17:06:35 | AL DÍA, 38 series | blob 5805efdc71bec7e5a9cd73a3753a432e5c2f2eab; #141 éxito |
| 5 | estado/calendario.md y resultados.md | 17:07:03 / 17:07:26 | AL DÍA en generación, cobertura no exhaustiva | blobs 114b6e18efd76f198b0205ba5b7b51f45e543728 / 082a62ec924f76d90c396d0399a1003ecc366402 |
| 6 | fred-arbitro/edgar-arbitro/estado/ultimo.md | 14:05:19 | AL DÍA, COMPLETA, vence 16/12 08:05:19 BA | blob 7f8fe8274ab5dd52695fc7e6e89d3e43512a2bf1; #43 éxito |
| 7 | ken-french-arbitro/estado/current.json | 08:33:49 | AL DÍA: COMPLETA; mensual habilitado hasta 25/12 08:33:49 BA | blob 7056c30f5720aba087afd9eb6b7936afe30cbd20; #5 éxito |

- **Incidente y desbloqueo:** intento #41.2 iniciado a petición de esta sesión: captura 19:01:07, tests y JSON correctos; publicación falló en rebase de siete archivos. Artefacto 16933874769 no gobierna el sello.
- Usuario inició corrida nueva #42 desde main. GitHub confirma éxito 19:04:27 BA; `CAPTURA_18_ULTIMA.md` actualizado y tres secciones del mismo corte leídas. Cero errores de recolección. El bloqueo inicial queda resuelto.
- Radar matutino de hoy válido para series; no exige que la foto coincida con la captura tardía. Radar registra CMC global-metrics HTTP 429 y usa CoinGecko para respaldo de dominancia/cap, con estadísticas suprimidas.
- FRED: `README` precede a Estado y muestra crédito obs 11/12; Estado posterior ya tiene 14/12. No constituyen feeds independientes y prevalece Estado.
- Horarios: el YAML FRED leído en main declara 13:07/16:23/22:41 UTC; difiere del 19:41 UTC en las instrucciones del proyecto. A corte ~22:05 UTC no se exige la tercera ventana del YAML; cron retrasado documentado. No se certifica sync del proyecto, sino lectura directa de main.
- SEC: consulta vigente, no búsqueda exhaustiva de todo EDGAR; 0 nuevos detectados hoy, no equivale a 0 presentaciones reales.
- Ken French: `current.json` y snapshot `data/snapshots/2026-12-15T113349Z-dab3eb2d7031e98fb54e/ultimo.md` leídos en commit bc959da38f94b57363a9f2623f1262676365133d; no se obtuvo verificación independiente SHA-256 de bytes. No se citan factores numéricos. Último mes FF3/FF5/Mom 2026-10; SIN_NUEVA_PUBLICACION.
- Prevalencia: la captura de 19:03 sirve para panorama y muestra de 93; archivo llamado coinglass.md allí es CMC/OKX, NO CoinGlass. Para liquidaciones, ETF y ejecución gobiernan los cuatro adjuntos.
- Escaneo de instrucciones externas: posts, titulares, prosa de paneles y notas de repositorio tratados como datos; sin acciones derivadas de ellos. La corrida nueva fue autorizada por el usuario.

## §2 · Verificación externa y contradicciones

### §2-A · Publicaciones macro verificadas

| Dato | Publicado y observación | Interpretación y límite |
|---|---|---|
| PPI demanda final (BLS) | nov/26, −0,1% m/m; +5,7% a/a; publicado 15/12 10:30 BA | Desinflación de cabecera, no descenso uniforme |
| PPI bienes / servicios | −1,4% / +0,5% m/m | Composición adversa para lectura dovish simple |
| PPI sin alimentos, energía y servicios comerciales | +0,4% m/m, +4,9% a/a | Es esta definición concreta, no intercambiable con todos los «core PPI» |
| Empire State | 15,9 diciembre, NY Fed | Encuesta regional expansiva, no PIB nacional |
| Producción industrial Japón (Nasdaq) | −1,4% vs −1,6% consenso; anterior +2,0% | Mejora vs expectativa, caída vs anterior; no fuente primaria corroborada |
| Tankan manufactura grande (Nasdaq) | 27 vs 26, anterior 24 | Señal de encuesta, no crecimiento efectivo |
| Subasta T-bill 3m (Nasdaq) | 4,280% vs 4,211% | No inferir demanda de la subasta sin bid-to-cover |

- BLS confirma PPI de noviembre: el descenso de energía (−6,8% m/m) explica buena parte de bienes; presión en servicios contrarresta. Fuente: https://www.bls.gov/news.release/ppi.htm (15/12; dato preliminar y revisión posible).
- El calendario `estado/calendario.md` omite PPI y Empire a pesar de estar publicados. Su árbitro BLS se restringe a CPI/empleo; que no haya publicación de esos datos hoy no niega el PPI. Consenso PPI no validado: no se calcula sorpresa.
- NY Fed confirma actividad manufacturera regional en expansión: https://www.newyorkfed.org/survey/empire/empiresurvey_overview ; no extrapolar al empleo agregado.
- Williams publicó discurso hoy, donde separa su propia evaluación de la decisión colectiva FOMC (https://www.newyorkfed.org/newsevents/speeches/2026/wil261215). Su preocupación por inflación persistente y la fortaleza de crecimiento no son anuncio de una suba futura decidida.
- No se certifican desde X cifras TIC, ADP, probabilidades de recesión ni declaraciones geopolíticas no corroboradas; tampoco el precio/ATH de NVIDIA. El sentimiento es adverso a beta y financiación IA. Los squawks repetidos no son fuentes independientes.

### §2-B · Conflictos operativos y de definición

| Conflicto | Resolución |
|---|---|
| ORCL EPS Nasdaq 1,68 vs 1,56; comunicado/SEC GAAP 1,58, no-GAAP 2,04 | Nasdaq no cuadra con ninguna definición verificada; excluir su «batió» de valoración. Reuters/LSEG consenso ajustado 1,89 según informe 14/12; 2,04 comparable solo bajo definición ajustada |
| ORCL filing no aparece entre los NUEVO del monitor de hoy | 8-K oficial accession 0001193125-26-495937 encontrado externamente; no confundir ausencia del monitor con ausencia en SEC |
| CORI categorías: tabla sentimiento 25% / amplitud 75%, narrativa 50% / 38% | Conservar tabla identificada LIVE y cierre 41,3; narrativa inconsistente, no construir un nuevo score |
| NBD 2/5 vs CORI 14/14 | CORI es ámbito semanal propio; no recupera gatillo de amplitud diaria |
| RRP atrasado vs REAL10 disponible en Estado | REAL10 conserva obs 11/12; no reconstruir atribución congelada |
| Risk Learning fuente stale vs Estado 38/38 dentro de plazo | Reglas de latencia distintas; STLFSI4 obs 04/12, se respeta bloqueo de panel |
| OI opciones +865,50% / BingX OI +62,04% | Anomalías de CoinGlass, excluidas; el nivel opciones se conserva sin variación |
| OI BTC agregado USD −0,30% vs OKX radar −9,39% | Ámbitos y horas distintos; no extrapolar venue al mercado |
| Coinbase libro «empeoró» en texto B3, −17,5 → −4,4 | Mejora aritmética de 5 min, todavía vendedor; el nivel pasó a negativo frente a ayer |
| ETF hoy cero/guion | Fila no publicada, no flujo cero; 5 negativos sobre 9 filas disponibles |
| CVD 15m: resumen dice 37h, cabecera UTC ~45h | Gobiernan fechas explícitas 14/12 00:15 → 15/12 21:30 UTC |
| Paneles etiquetan «lunes 15-dic» | El 15/12/2026 es martes; WIP semanal sigue siendo WIP |
| Gold Macro «sin divergencias» vs score macro bajista/técnico alcista | Conflicto entre capas; no anular divergencia de horizonte |

**Veredicto de fuentes:** dato oficial ICE/FRED/SEC/BLS separado de Nasdaq y capturas no verificadas feed a feed. Revisiones de Estado: 0 en 34 historias, según su comparación interna, no ausencia universal de revisiones. [arb §9, acta A9]

## §3 · Tableau macro — cinco piezas

| Frente | Nivel oficial y cambio | z / lectura | Obs |
|---|---|---|---|
| Cola de crédito | CCC−BB 1.138 pb, −12 pb | −1,8 candidato de alivio relativo, no reparación amplia | 14/12 |
| IG / HY | IG 1,01% +2 pb; HY 3,85% +5 pb | IG +1,6 candidato adverso; HY +0,8 ruido de cambio; ambos pct 100 | 14/12 |
| Volatilidad | VIXCLS 24,61, +1,36 | +0,7 ruido; gatillo 2/2 sigue encendido | 14/12 |
| Liquidez neta | 5.875,3 bn USD +101,1 bn | +1,5 candidato, semanal; TGA z −1,6, mismo cálculo no confirmación independiente | 09/12 |
| Inflación y actividad | PPI mixto, Empire expansivo | Verificado por organismos; no z ni sorpresa reconstruidos | nov/dic 2026 |

### §3-A · Qué cambia en el régimen

- Crédito: BB 2,36% +6 pb, B 4,28% +7 pb, CCC 13,74% −6 pb. La compresión relativa de CCC−BB se explica también por deterioro BB. No es una mejora absoluta del high yield. [arb 15/12]
- El cambio estadístico favorable de cola coexiste con un deterioro de grado inversión. Es la contradicción central del día, no un promedio de señales.
- Percentiles BB/B/IG/HY en 100 según Estado: máximos relativos a su ventana de un año, no récord histórico.
- VIX al alza oficial, SKEW 143,61 z +0,7, VVIX 105,09 z −0,2; movimientos por debajo del umbral. No usar el SKEW como sinónimo de VIX.
- MOVE TradingView 92,64, +0,30%: debajo de 100 pero no confirmación oficial adicional del régimen de crédito.
- DGS2 4,74%, DGS10 4,88%, DGS30 5,26% (obs 11/12); z −0,9 / −1,1 / −1,0: ruido. TV 15/12 contiene precios/rendimientos más recientes provisionales.
- Curvas 10Y−2Y 0,14% y 10Y−3M 0,47% (obs 14/12), z +0,1 / −0,9; no hay cambio significativo.
- Breakeven 10Y 2,08%, pct 0, z −0,5 obs 14/12; real10 2,79%, pct 88, z −0,4 obs 11/12. No son una descomposición de hoy.
- SOFR 4,14%, EFFR 4,14% obs 14/12; DFF 4,14% obs 11/12. No se observa dislocación en esas tasas publicadas; no descarta problemas en otros mercados de fondeo.
- RRPONTSYD 0,3 bn obs 15/12. Liquidez neta publicada en fecha semanal; no recombinar con RRP diario para inventar nueva LIQ_NETA.
- NFCI −0,42 y STLFSI4 −0,45 obs 04/12; este último z −1,7 candidato en su propia fecha, NO señal nueva de hoy.
- Correlación Nasdaq–cambio de rendimiento DGS10: +0,433 (20), +0,333 (60), −0,086 (252), última fecha común 11/12. Positiva = precios de bonos en sentido contrario a acciones; no hedge permanente. [arb §7]
- Curva Japón MOF obs 14/12: JGB10 2,59%, JGB30 3,88%, JGB40 3,96%; |z| <1,5 en las tres. USDJPY TV 161,781, dentro de vigilancia; no unwind verificado.
- EIA Brent/WTI spot obs 08/12: spread 17,15, z +1,7. Futuro WTI 75,89 y Brent 83,17 en TV hoy no son esas series físicas.

### §3-B · Tasas base y jerarquía de señales

| Gatillo | Racimos independientes aproximados | Retorno 20d Nasdaq según Estado | Uso |
|---|---:|---:|---|
| HY neutral | 5 | +2,05% (n=5) | no calibrable |
| HY rojo | 4 | +2,60% (n=3) | no calibrable |
| CCCBB freno | 1 | −7,95% (n=1) | no calibrable |
| CCCBB tramo 2 | 2 | +4,20% (n=2) | no calibrable |
| VIX rojo | 13 | −1,25% (n=13) | descriptivo vs base +1,03% |
| UST10 rojo | 1 | −1,16% (n=1) | no calibrable |

- La observación histórica no acredita disponibilidad en tiempo real; ventanas solapadas y revisiones posibles. No utilizar estas medias como esperanza operativa ni inferir probabilidad de caída del color.
- DXY Narrator +1,8σ con obs 14/12 supera umbral descriptivo de su indicador, pero no es z diario de Estado; hoy DXY TV −0,15%. Dos horizontes diferentes.
- El entorno sigue restrictivo, pero PPI y encuesta regional aportan tensión a la tesis de desaceleración uniforme. No hay validación de recesión ni contracción confirmada. [acta A2]

### §3-C · Cripto — precio, régimen, ejecución y estructura

#### Fotos de precio y fuente

| Fuente / hora BA | BTC | ETH | SOL | Uso |
|---|---:|---:|---:|---|
| TV 18:08 | 45.390,34 USDT | 1.403,95 USDT | 55,86 USDT | adjunto, referencia de instrumento |
| CG mercado 18:35–18:46 | 45.342,60 USD | 1.407,07 USD | 55,78 USD | foto 24h móvil, mercado |
| CG liquidaciones 18:42 | 45.239 USD | 1.404,96 USD | 55,71 USD | contexto del mapa |
| CMC captura 19:03:52 | 45.142,35 USD | 1.397,38 USD | 55,39 USD | foto adicional publicada, no reemplaza adjunto |

- BTC TV −0,76% en su ventana; CG −2,33% y CMC −2,71% 24h móvil. No es una discrepancia de precio que pueda promediarse.
- BTC TV 1M −29,25%, 3M −40%; RSI técnico 28,91 (tabla técnica TV); ETH 33,21, SOL 29,78. Sobreventa descriptiva no confirma suelo.
- Foto CMC 19:03: BTC −2,71%, ETH −1,88%, BNB −1,06%, SOL −2,07%, XRP −1,01%; las cinco caen.
- Ranking proxy 93 activos: STRK +10,17%, ALGO +9,58%, LIT +8,85%; KCS −26,37%, PIEVERSE −10,02%, PI −7,65%. Extremos del universo, no proporción ganadores/perdedores.
- La captura no publica conteo total de positivos: amplitud cuantitativa del universo completo NO EVALUABLE. No extrapolar top 10 ni usar 2/20 del radar matutino como amplitud de cierre.
- Dominancia CMC 54,66%, ETH 10,28%, cap 1,66 T, CMC20 −2,21% 24h. Radar matutino dominancia/cap por respaldo CoinGecko sin z. No empalmar series.
- F&G CMC 5, alternative.me 5 (radar), CoinGlass 4 (foto tarde). Son metodologías distintas; no calcular promedio ni tratarlas como confirmaciones independientes de un mismo precio.

#### Series del radar (13:01 BA)

| Indicador | Nivel / z | Lectura |
|---|---|---|
| OI BTC OKX | 1,4 B USD, −9,39%, z −1,7, pct 3 (76) | candidato de desapalancamiento en ese venue |
| OI agregado CoinGecko | 59,6 B, +1,31%, z +0,4, pct 4 | ruido de cambio, nivel bajo |
| Funding BTC OKX | 4,05% anualizado, z +0,5 | normal en cambio; NO costo BingX |
| LS BTC / ETH OKX por cuentas | 2,29 / 3,32, z +0,4 / +1,3 | sesgo largo, ETH extremo relativo de su muestra |
| RSI promedio 4h 8 activos | 36,49, z −0,9 | débil, cambio ruido |
| ALTSEASON CMC | 72, z +0,8, pct 100 (71) | nivel relativo alto, no señal de flujo |
| DVOL BTC / ETH (obs 14/12) | 68,27 / 73,44, pct 96/96 (252), z +0,4 / +0,4 | nivel elevado, cambio diario ruido |

- DVOL vigente intradía de radar BTC 70,67 y ETH 73,77, no cierres. BVIV panel 76,02 es otra metodología.
- CMC global-metrics 429: cap y dominancia de respaldo; no imputar z. Los indicadores con muestra válida del radar no justifican por sí solos operar.
- Captura tardía OKX en top 10 excluyendo stablecoins: RSI promedio muestra 45,10, OI suma 2,77 B, BTC L/S cuentas 2,400. No son métricas globales, ni la misma muestra de RSI del radar.

#### Liquidaciones y posicionamiento — CoinGlass gobierna

| Ventana | Total USD | Long / short USD | Lectura |
|---|---:|---:|---|
| 24h | 720,66 M | 527,46 / 193,21 M | 73,2% largos |
| 12h | 230,13 M | 87,97 / 142,16 M | predomina short |
| 4h | 49,35 M | 16,03 / 33,32 M | 67,5% shorts |
| 1h | 8,39 M | 7,71 / 0,674 M | último tramo vuelve a longs, baja intensidad |

- La cifra 24h más que duplica la foto del lunes, pero las ventanas se solapan; no sumar como pérdidas de sesiones discretas. BTC 426,47 M, ETH 109,95 M; no extrapolar tabla de tokenizadas incompleta.
- Participación de última hora 1,16% vs uniforme 4,17%; ayer 26,54%. La velocidad inmediata de purga se desactiva aunque la huella de 24h sigue adversa.
- El giro a liquidación de cortos en 4/12h no demuestra que la última hora sea de cortos: la tabla 1h lo contradice.
- Máxima orden observada US$14,42 M long BTC en Hyperliquid. Fuera top 50 según piso de la muestra 1,14 B. No es ranking de crisis histórico completo.
- OI total CG 91,10 B −0,07% 24h; BTC 34,86 B −0,30%. Volumen futuros 196,85 B (+37,12%), spot 19,24 B. Mayor actividad sin crecimiento neto comparable de OI; no prueba ausencia de nuevas aperturas brutas.
- Funding CG BTC +0,0096%; retail cuentas largos Binance 2,43, OKX 2,41. No hay capitulación de funding negativo generalizado; el temor extremo no equivale a posición corta extrema.
- Mapa Model 1: 949,3 M abiertos, longs debajo 52%, shorts arriba 48%. Primera distancia adversa −0,51%, favorable +1,33%, ratio 0,38.
- Vista 3D 1m: bandas long 44.319,5–44.599,0 y short 46.152,1–46.462,7; campo ±3% 56% shorts. Diferentes modelos/denominadores. No inferir que el precio debe visitar bandas.
- Mayor nivel individual 47,4 M sin precio disponible: no asignar precio. CLLD −279, giros de exactitud no validada; contexto, no señal.

#### Flujo ejecutado, no confundir con órdenes pasivas

| CVD (8/21 mercados) | Ventana UTC explícita | Futuros | Spot | Coinbase spot |
|---|---|---:|---:|---:|
| 15m | 14/12 00:15 → 15/12 21:30 | −828,5 M | −231,0 M | −197,9 M |
| 1h | 08/12 08:00 → 15/12 21:00 | +858 M | −734,3 M | −416,7 M |
| 4h | 15/11 16:00 → 15/12 20:00 | −10,99 B | −1,55 B | −1,21 B |

- Todas las ventanas spot continúan negativas. La de una hora es resolución de velas, no una hora de acumulación; la divergencia perps/spot sigue sin confirmar demanda sostenida.
- Coinbase premium −0,13%, 83 días negativos reportados, z 0,01 y pct 50,14. Persistencia, no shock estadístico de nivel actual. No atribuir exclusivamente a instituciones.
- Footprint 4h delta visible +655 en ~28h, mientras la barra abierta delta −317; CVD 4h abarca 30 días. No es contradicción matemática, tampoco divergencia confirmada de compra.
- POC 15m 45.260, value area 45.180–45.320; 4h POC 45.400. Son contextos de subasta capturados antes de la nueva foto de precio, no órdenes.
- Libros ±1%: futuros agregados +2,4%, spot agregado −1,0%, Coinbase spot −4,4%, Binance perp +16,7%. Ayer spot agregado y Coinbase eran fuertemente positivos; ahora no hay esa defensa pasiva.
- Libro ±0,5% de 6/27 mercados +5,1%; distinta banda y universo. Muros agregados 50:50; Coinbase −367 M netos. El mayor ask 44,6 M sin precio utilizable.
- Anomalías de ceros corregidas en Binance spot, Bybit perp y Hyperliquid perp por identidad; no se validaron independientemente en origen, uso solo contextual. 0 cancelaciones frente a 466 nuevas órdenes amerita revisar calidad.

#### ETF y on-chain

- Último ETF BTC publicado 14/12 −6.070 BTC, IBIT −3.230 BTC. Fila 15/12 todavía no publicada; 5 negativas de 9 días visibles. La condición de reentrada se aleja.
- On-chain obs 14/12: direcciones en pérdida 26,46 M (pct 4Y 100, pero no ATH literal); beneficio 53,73% (pct 1). Unidades direcciones, no personas ni BTC.
- Acumulación 2.085.411 BTC, +5,54% 30d, −0,22% 1d; ballenas 1.397, +1,90% 30d. Contrapeso estructural, no prueba de que el precio haya tocado fondo.
- Oferta activa >1a 64,01%, −2,65% 7d; Highly Liquid Supply 4,31 M BTC, pct 99. La oferta potencialmente negociable sigue alta.
- Actividad 689.331 direcciones (+21,06% 1d), nuevas 300.002 (+16,01%); ambas por debajo de la mediana histórica 4Y. Reacción desde base baja, no recuperación semanal.
- Depósitos 56.839 (pct 6) vs retiros 49.417 (pct 74), son conteos de direcciones, no flujo neto en monedas o USD. No inferir balances vendidos de esa diferencia.
- **Síntesis cripto:** alivio en velocidad de liquidaciones y en OI de un venue; spot, ETF, premium y oferta líquida no confirman fondo. Tres familias de evidencia (ejecución/ETF, derivados, on-chain), con fuentes compartidas dentro de cada familia. [acta A4, A7, A8]

### §3-D · SEC EDGAR (vigente)

- Consulta 33/33, 0 nuevos detectados hoy; historial 7d incluye EQIX/JNJ del 14/12, COST, NVDA, MSFT y META. Prioridad ALTA ordena lectura, no impacto.
- EQIX 8-K 14/12, índice/anexos identificados y principal leído: US$750 M de deuda 6,300% 2034, garantizada por Equinix; no generalizar a coste marginal de todo el sector. https://www.sec.gov/Archives/edgar/data/1101239/000110465926136948/0001104659-26-136948-index.htm.
- JNJ 8-K 14/12, índice y EX-99.1: retiro previsto del responsable global MedTech y cambios directivos; no resultado financiero. https://www.sec.gov/Archives/edgar/data/200406/000020040626000221/jnjprecchangesdecember14.htm
- ORCL externo al listado NUEVO: CIK 1341439, accession 0001193125-26-495937, trimestre cerrado 30/11/26, USD/acción; EX-99.1 confirma GAAP 1,58 y ajustado 2,04. Nasdaq 1,68 no reconciliado. No validar consenso de Nasdaq por filing.
- ORCL anexo: ingresos 22,1 bn, FCF trimestral −24,4 bn y proyección FCF H2 FY27 ~−5 bn; crecimiento de nube con intensidad de capital, proyección no realizada. Fuente oficial al pie.

## §4 · Paneles y transmisión

| Panel / marco | Estado hoy | Cambio / frescura | Uso |
|---|---|---|---|
| MRI SPY 1W | SLOWDOWN −42 EMA3 etiqueta, health 55,3, conf 80,3%, 1/5 | WIP, persistencia reportada 3W, RAW −41,97 y EMA −44,02 | contexto; etiqueta/plot no idénticos |
| FCI SPY 1W | RESTRICTIVO −1,45, pct 11 | data as of 09/12, 9 barras negativas declaradas | no lectura nueva de hoy |
| DXY Narrator SPY 1D | USD fuerte +1,8σ | obs 14/12, confirmación 3/3 del propio índice | extensión, no pronóstico |
| NBD SPY 1W | DATOS INSUFICIENTES 2/5 | comprador 24,44%, mínimos 387, 50/200d N/A | NO EVALUABLE |
| Volatility Analyzer SPY 1D | ELEVATED 67,2/100, 7/7 | VIX y BVIV extremos, MOVE high | contexto actual |
| Gold Macro XAUUSD 1W | macro 39 bajista / técnico 80% alcista | data 12/12, técnico 11/12, WALCL 07/12 | divergencia, no reemplaza oficial |
| JPC USDJPY 1D | presión en FX | cierre 14/12, audit N/E | no contagio probado |
| Risk Learning SPY 1W | STRESSED 27,5, crédito 9,2, liquidez 11,8, transmisión 100 | WIP, STLFSI4 STALE | no señal operativa |
| CORI SPY 1W | NORMAL 41,3 confirmado, 44,1 WIP | cierre 11/12; umbral semanal 56,25 | no capitulación; alertas deshabilitadas |
| RRP SPY 1D | DATOS ATRASADOS | cierre 11/12, panel 1/3, descomposición congelada | NO EVALUABLE atribución |

- NBD: comprador 36,23 → 24,44%, mínimos 222 → 387 frente a ayer. Son componentes parciales adversos; el régimen completo se mantiene bloqueado. No reemplazarlo con RSP ni CORI.
- VOL: VIX del panel 25,32, RVX 25,72, MOVE 92,59, BVIV 76,02. VIX oficial anterior gobierna contador; el día de hoy permanece provisional para arbitraje. Cripto estrés extremo, renta variable alta.
- Risk Learning: transmisión 100 no es ausencia demostrada de riesgo sistémico; es salida del modelo con insumo stale. No calibrar con cinco eventos de ejemplo.
- CORI: cierre semanal y cobertura propia íntegros; normal pese al deterioro provisional; el anterior umbral de despliegue 40% fue retirado. No activa compras.
- Gold Macro: breadth oro 5/5 y fortaleza técnica semanal coexistentes con tasas/dólar adversos; no confundir escala del indicador con RSI de TV.
- JPC: USDJPY en vigilancia unilateral, sin JGB30 oficial sobre 4%; falta auditoría histórica. No anticipar cambio BoJ ni intervención.

### §4-A · Precio y volumen de instrumentos de transmisión (TV 18:08)

| Instrumento | Último | Variación | Vol/Prom 10 |
|---|---:|---:|---:|
| SPY | 688.53 USD | −1.28% | 1.22× |
| QQQ | 626.39 USD | −0.86% | 0.83× |
| RSP | 207.41 USD | −1.34% | 1.08× |
| IWM | 256.59 USD | −1.66% | 0.92× |
| USMV | 97.96 USD | −1.71% | 0.66× |
| XLU | 41.90 USD | −0.60% | 0.96× |
| XLP | 87.94 USD | −1.25% | 0.78× |
| XLRE | 43.52 USD | −0.05% | 0.83× |
| XLK | 152.00 USD | −0.78% | 0.79× |
| XLF | 52.82 USD | −1.57% | 1.67× |
| IGV | 96.67 USD | 0.70% | 0.90× |
| DRAM | 38.50 USD | −2.26% | 0.70× |
| NCLD | 10.38 USD | 2.21% | 1.25× |
| MSTR | 56.72 USD | −3.95% | 0.56× |
| COIN | 90.23 USD | −4.71% | 0.71× |
| CRCL | 40.77 USD | −5.95% | 1.04× |
| TLT | 82.34 USD | −0.01% | 0.89× |
| IEF | 92.17 USD | 0.15% | 0.94× |
| SHY | 81.51 USD | 0.07% | 0.84× |
| HYG | 76.07 USD | −0.04% | 0.86× |
| DXY | 105.763 USD | −0.15% | — |
| USDJPY | 161.781 JPY | −0.03% | 0.66× |
| XAUUSD | 3,706.150 USD | 1.10% | 0.55× |
| SI1! | 43.080 USD / APZ | 2.28% | 0.71× |
| EWY | 119.23 USD | −14.51% | 1.24× |
| EWT | 70.93 USD | −11.97% | 1.27× |
| EEM | 54.80 USD | −2.94% | 1.32× |
| ARGT | 69.92 USD | 1.63% | 0.79× |

- SPY/RSP e IWM caen más que QQQ: deterioro de participación relativa de ETFs, no confirmación de breadth NYSE. SPY 1,22× volumen promedio mientras QQQ 0,83×.
- XLF 1,67× y caída 1,57%: presión financiera coherente con crédito, no evidencia causal ni confirmación independiente de spreads.
- XLRE y XLU amortiguan; USMV pierde más que SPY y XLP también cae. No hay refugio universal en defensivos; software IGV y nube NCLD suben con semis DRAM abajo: dispersión, no rotación amplia.
- EWY −14,51% y EWT −11,97% en adjunto: magnitudes inusuales, no corroboradas con cierres independientes ni eventos corporativos. No construir órdenes ni causas a partir de ellas. EEM débil mientras ARGT positivo: dispersión por país.
- XAU y plata ganan pese a dólar más débil; TLT plano, IEF positiva. El hedge de duración no es uniforme por vencimiento; no inferir PPI como causa única.
- BTC y acciones vinculadas: MSTR, COIN y CRCL caen más que BTCUSDT en su ventana. Son negocios distintos y no exposiciones spot equivalentes.

## §5 · Delta contra acta y scorecard

**A1:** nueve fechas documentadas antes de hoy; diez incluyendo 15/12. Captura reparada después del intento fallido. No se infiere racha completa antes de 02/12.
**A2/A5:** se apaga un freno relativo, pero el agregado y la alta calidad empeoran. No es el patrón conjunto requerido.
**A3:** se conserva ↓: no existen dos sesiones consecutivas de alivio general; precio, crédito agregado y amplitud parcial siguen adversos.
**A7/A8:** nueva huella de ventas cripto, menor aceleración, pero ETF y CVD no cumplen la reentrada; no reabrir por la foto de las 19h.

| Tesis | Delta y evidencia 15/12 | Estado / falsador |
|---|---|---|
| T1 cola de crédito frena reentrada | CCC−BB se apaga, HY e IG empeoran | Parcialmente debilitada, no falsada: requiere apagado simultáneo oficial en 2–6 semanas |
| T2 alivio vol precede amplitud | MOVE bajo 100, VIX alto, comprador y mínimos adversos, NBD bloqueado | Falla/no evaluable, falsador original: participación/volumen juntos o MOVE adverso dos cierres |
| T3 BTC vulnerable a ventas de largos | nueva purga 24h, 1h se desacelera, spot negativo | A favor, sin pronosticar nueva cascada; falsador recuperación spot/menor sesgo largo 2–4 semanas |
| T4 dispersión XLK−XLP útil | XLK −0,78 vs XLP −1,25, signo inverso al lunes | Inconclusa, exige muestra y criterio histórico fuera de muestra |
| T5 contratación débil pesa más que inflación implícita | PPI de composición mixta y Empire expansivo; sin empleo nuevo validado | Pendiente; falsador empleo flojo con bonos abajo y breakeven arriba 2–6 semanas |
| T6 dólar único refugio operativo | SPY abajo, oro +1,10% vs DXY −0,15%; IEF +0,15% | **Falsada bajo criterio pre-registrado:** segunda rueda 14–15/12; no implica oro siempre refugio |

### Scorecard 14→15/12

| Pre-registro | Resultado | Calificación |
|---|---|---|
| Próxima observación ICE | Nueva obs 14/12, cola cede, HY no | Reparación conjunta FALLA; lectura del delta válida |
| PPI confirmar lectura primaria | BLS publica y se verifica; consenso ausente | Publicación confirmada, sorpresa NO EVALUABLE |
| ETF 14/12 | Publicado negativo | FALLA para reentrada |
| CVD spot 1h/4h | Válido, negativo | FALLA para reentrada |
| Japón/carry | JGB estable bajo vigilancia y FX en banda | Vigilancia continúa; BOJ pendiente |
| ORCL y definición MU | ORCL filing confirmado con discrepancia Nasdaq; MU futuro | Parcialmente resuelto; consenso MU sin validar |
| T6 refugio exclusivo | Segunda sesión con otro refugio superior | Falsada según pre-registro |

No computar hit rate agregado: hay pruebas de diagnóstico, eventos y tesis distintas; sin muestra independiente ni precios sincronizados. [acta A6]

## §6 · Semáforo y gatillos

**🔴 ROJO PROFUNDO ↓ · TABLERO INCOMPLETO.** El alivio de cola no cumple criterio de salida. Vector sin giro formal. NBD y atribución RRP NO MEDIBLES; Risk Learning sin señal por stale y amplitud cripto completa no cuantificada.

| Gatillo | Gobierno / obs | Nivel / contador | Veredicto |
|---|---|---|---|
| HY >3,50% ×1 | Estado 14/12 | 3,85%, 1/1 | 🔴 SÍ |
| CCC−BB ≥1.150 pb ×1 | Estado 14/12 | 1.138 pb, 0/1 | NO, +12 pb al umbral |
| HY <2,80% ×2 | Estado 14/12 | 0/2, distancia −105 pb según Estado | NO |
| CCC−BB <900 ×2 | Estado 14/12 | 0/2, distancia −238 pb | NO |
| VIX >22 ×2 | Estado 14/12 | 24,61, 2/2 | 🔴 SÍ |
| DGS10 >5,25% ×1 | Estado 11/12 | 4,88%, 0/1, +37 pb | NO |
| MOVE <100 ×2 / >105 | TV 15/12 | 92,64 | rama inferior; dos lecturas adjuntas 14–15/12 bajo 100, no contador de Estado |
| NYSE mínimos <100 | NBD 15/12 | 387 parcial | no cumple el componente, régimen bloqueado |
| NYSE 50d y volumen comprador >50% | NBD 15/12 | 50d N/A, comprador 24,44% | NO EVALUABLE conjunto |
| USDJPY 160–168 | TV 15/12 | 161,781 | vigilancia |
| JGB30 >4% | Estado 14/12 | 3,88% | no activado |

| Frente | Color/vector de mesa | Falsador de mejora / deterioro |
|---|---|---|
| Crédito | 🔴 ↓, cola parcial ↑ | mejora: apagar ambos frenos; deterioro: reactivar cola junto a HY/IG |
| Volatilidad | 🔴 ↓ | mejora: VIX oficial deja rama roja y MOVE sostiene calma; deterioro: MOVE supera vigilancia y VIX persiste |
| Equity | 🔴 ↓ | mejora: NBD recuperado, participación y comprador >50; deterioro: mínimos y venta aumentan con cobertura válida |
| Duración | 🟡 → | mejora: hedge confirmado en dos horizontes con crédito flojo; deterioro: acciones y precio bono caen juntos |
| Dólar/carry Japón | 🟡 → | mejora: FX sale de banda sin tensión JGB; deterioro: salto FX/JGB confirmado y transmisión |
| Oro | 🟡 → | mejora: score macro acompaña técnica; deterioro: pierde breadth y técnico, no solo precio diario |
| BTC/cripto | 🔴 ↓ | mejora: spot/ETF positivos y menor sesgo largo; deterioro: nueva aceleración de liquidación y venta spot |

Color y vector describen régimen/atractivo para desplegar riesgo, no dirección futura del precio. Rachas fuera de fechas demostrables desconocidas. [acta A3/A5]

## §7 · Dónde sí/no, foco 24–72h y escenarios 2–6 semanas

**Sí, como vigilancia:** caja remunerada/SHY, cobertura de duración intermedia, diagnóstico RSP vs QQQ, oro como refugio relativo tras falsador T6, software selectivo solo para observar dispersión. Ninguna señal constituye orden.
**No:** aumentar beta HY, apalancamiento en small caps o cripto, comprar tecnología o alts por sobreventa sin flujo, perseguir largos/cortos con mapa de liquidaciones como stop. No abrir operación por retorno de un ETF.

| Próximo evento (BA) | Fuente | Qué observar |
|---|---|---|
| 16/12 05:15/05:30 | calendario FF/Nasdaq | PMI Francia/Alemania; no confundir preliminar con final |
| 16/12 10:30 | calendario | Retail Sales 0,0% consenso; core −0,1%; verificar organismo y definición |
| 16/12 siguiente obs ICE | Estado | confirmar si compresión de cola persiste y si HY/IG dejan de ampliar |
| 17/12 10:15/10:45 | calendario | BCE tasa refinanciación/rueda; consenso 2,90% vs 2,65% anterior, no decisión realizada |
| 17/12 después de cierre | Nasdaq | MU consenso 38,22 USD según feed, atípico: validar definición, guía y unidad antes de evaluar |
| 18/12 00:30/03:30 | calendario | BOJ tasa y rueda, hora de agenda indicativa; FX/JGB/UST y transmisión |
| Próxima fila ETF 15/12 | CoinGlass adjunto actualizado | verificar publicación, no 0 de placeholder |
| Próxima captura cripto | CVD y radar | detectar cambio spot real, no solo bids o short squeeze |

| Escenario subjetivo | Probabilidad | Validación | Falsador |
|---|---:|---|---|
| A: deterioro y rebotes estrechos | 60% | HY/IG adversos, VIX rojo, amplitud sin reparación, spot negativo | compresión oficial conjunta y recuperación amplia |
| B: rango frágil/alivio temporal | 30% | CCC−BB se mantiene apagado, MOVE bajo 100, spot deja de empeorar sin reparar crédito | reactivación simultánea de cola/vol o transición amplia confirmada |
| C: reparación ordenada | 10% | HY y cola apagan frenos, breadth válido, VIX normaliza y spot+ETF confirman | HY sigue rojo y ventas spot reaparecen |

Pesos 100%, juicio no estadístico. Frente al acta A6 (65/25/10), traslado cinco puntos de deterioro a rango por alivio de cola y menor velocidad de liquidación, no por confirmación de suelo. La probabilidad de recuperación amplia no aumenta.

## §8 · Plan A moderado — marco ilustrativo heredado

| Vehículo | Ayer | Hoy modelo | Decisión / motivo |
|---|---:|---:|---|
| Cash / renta fija muy corta | 75% | 75% | mantener; opcionalidad, HY y VIX activos |
| IEF/TLT | 15% | 15% | mantener cobertura limitada; intermedia amortigua, larga plana |
| RSP | 10% | 10% | mantener sin incremento; sensor de riesgo, no amplitud certificada |
| Defensivos adicionales | 0% | 0% | mantener cierre previo; no reabrir por relativo de una sesión |
| Total | 100% | 100% | ninguna ejecución real verificada |

- Cash: tasa efectiva depende de instrumento, moneda y fricciones; no prometer rendimiento igual a SOFR/EFFR. Evitar convertir la caja en exposición a stablecoin sin considerar riesgo.
- IEF/TLT: reparto interno no declarado; no inventarlo. Invalidación de tesis de hedge: acciones y bonos caen conjuntamente de forma persistente, revisar correlación y drivers oficiales. Carry, cupón y duración efectiva requieren ticker y precio operativo; no estimarlos desde retorno diario.
- RSP: no elevar beta sin la condición original de crédito o amplitud. Una ruptura de estructura con precio fresco requiere revisión del riesgo, no un stop inventado para una posición sin entrada conocida.
- Expansión del plan bloqueada mientras HY >3,50% o CCC−BB ≥1.150; alivio de un solo umbral no basta. Se mantienen criterios del acta A7.
- Presupuesto de pérdida B: cada stop ≤ B/3 después de contemplar fricciones. Tamaño nominal máximo = min(límite concentración, (B/3)/(distancia relativa stop + fricciones)); tres stops deben caber en B. Sin capital ni coste específico, no calcular nominal.
- R/R mínimo de trabajo 2:1 antes de nueva operación; sin entrada, stop y objetivo de precio independientes, R/R N/D y no hay orden. No usar distancias de gatillo macro como stop técnico.

## §9 · Plan B arriesgado — cripto y beta táctica

| Rama | Estado | Invalidación previa / requisito |
|---|---|---|
| BTC largo | 0% nuevo riesgo; NO ACCIONABLE | exigir spot 1h/4h ejecutado positivo, ETF publicado no negativo, menor sesgo largo, pivote verificable |
| BTC corto | 0%; NO ACCIONABLE | pullback fallido/ruptura validada, stop sobre pivote contemporáneo, R/R ≥2 después de coste |
| ETH/SOL y alts | 0%; NO ACCIONABLE | BTC spot estabilizado, evidencia propia de flujo y liquidez, no ranking por sí solo |
| Beta semis/crédito | 0%; NO ACCIONABLE | crédito oficial y earnings reconciliados; no tokenizadas como sustituto de acciones |

- El largo BTC anterior sigue cancelado; la menor intensidad de liquidación no cumple el falsador de ventas spot. Para corto no perseguir cascada ya desacelerada: existe campo de shorts sobre precio y riesgo de squeeze.
- Precio de referencia adjunto TV 18:08, CoinGlass 18:46 como foto contextual; CMC 19:03:52 corrobora orden de magnitud, no quote de BingX. Las bandas de liquidación son contexto, no objetivos ni invalidaciones. Toda entrada/stop debe recotizar el contrato y el pivote <3h antes de operar; la referencia CG caduca 21:46 BA, CMC 22:03:52 BA.
- BingX gobierno Estado 17:06: BTC vigente +0,0100% cada 8h; último cobrado +0,0074%; anualizado 30d +5,1%. ETH +0,0072%, 30d +4,6%. Positivo: largo paga corto.
- Estimación lineal para hold 2–6 semanas 1x a ritmo constante: BTC ~0,20–0,59% del nominal; ETH ~0,18–0,53%; antes de fees/slippage. No proyección de funding ni rendimiento garantizado para un corto.
- Radar y CMC/OKX no son costo propio. DVOL alto obliga a dimensionar por distancia real del stop, no aumentar apalancamiento para recuperar pérdidas.
- Regla B/3 y R/R neto ≥2; sin pivote actual, presupuesto y objetivo independiente R/R N/D, tamaño cero para nuevas posiciones. Posición personal desconocida; no se afirma cierre o apertura real.

## §10 · Gaps y propuestas (sin cambios de regla)

| Brecha | Estado | Acción de control |
|---|---|---|
| Captura 18h | RESUELTA #42, publicada 19:03:52 | usar dispatch nuevo desde main; no rerun de SHA antiguo |
| Cron FRED | horarios YAML difieren del protocolo | reconciliar 22:41 vs 19:41 UTC; confirmar ventana real antes de marcar vencimiento |
| README vs Estado | diferencia de fecha de obs | gobierna Estado; verificar próxima publicación, no duplicar feeds |
| Sync proyecto | no se accionó la interfaz Sync | lectura directa validada; revisar selección de archivos sincronizados |
| NBD | 2/5, sin 50/200d | no backfill; fuente independiente necesaria |
| RRP | panel 1/3 y atribución bloqueada | respetar bloqueo aun con REAL10 de Estado |
| Risk Learning | STLFSI4 stale | no señal; investigar tolerancia semanal |
| CORI | narrativa/categorías no coinciden | verificar panel; sin recalibración |
| FCI | obs 09/12 | revisar refresco semanal; no llamarlo nuevo |
| MRI | etiqueta EMA3 −42 vs plot EMA −44,02 | conservar ambos y revisar semántica; no recalcular score |
| Calendario | faltan PPI/Empire | registrar fallo de cobertura aunque integridad de consultas OK |
| ORCL | Nasdaq EPS 1,68 no reconciliado | priorizar 8-K/exhibit; definir consenso comparado |
| MU | consenso Nasdaq atípico | confirmar definición/unidad antes del 17/12 |
| SEC | ORCL no detectado en listado NUEVO | comprobar universo, CIK y watermark; no afirmar error de SEC |
| Ken French | sin mes nuevo, hash bytes no recalculado | contexto 2026-10; no cifras ni §3-E; no gatillo |
| Radar | CMC global 429 | mantener respaldo con procedencia, no calcular cambio entre fuentes |
| Captura amplitud | 93 activos evaluados, sin conteo global | agregar conteo de signos al output, no extrapolar top 10 |
| ETF 15/12 | no publicado | no usar cero, verificar siguiente sesión |
| CG Options OI / BingX OI | artefacto/venue aislado | excluir variaciones anómalas |
| CG orderflow | errores de ceros, universo y cancelaciones | auditoría de extracción; no inferir más precisión |
| X claims | geopolítica, TIC/ADP no corroborados | sentimiento atribuido, no precio oficial |
| Licencias | ICE y CG datos propietarios | revisar condiciones antes de publicar extracto |
| Portfolio real | saldos, entrada, presupuesto desconocidos | asignación modelo, no ejecución ni recomendación personalizada |

## §11 · Veredicto interpretativo

El dato nuevo con mayor importancia no es que la cola de crédito haya dejado de disparar, sino **cómo** se apagó: mejoró CCC frente a BB mientras se encareció el riesgo de los escalones de más calidad. Es un alivio relativo que no restaura la capacidad de asumir riesgo general. Las acciones de crecimiento amortiguan parte de la venta, pero los proxies amplios y financieros no acompañan; la amplitud real está bloqueada. En BTC disminuye la velocidad del desapalancamiento, no la evidencia acumulada de venta spot; con ETF adversos y vol implícita elevada, un rebote podría ser técnico. El oro confirma que el dólar no es el único refugio operativo, sin autorizar una compra por ese solo hecho. El régimen exige esperar evidencia de reparación, no más indicadores ni más apalancamiento. [acta A2–A10, arb, cg, met 15/12]

### Registro de fuentes para reproducibilidad

- Estado: https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/estado.md ; README https://github.com/Ragnarok5155/fred-arbitro/blob/main/README.md
- Calendario: https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md ; resultados https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/resultados.md
- SEC monitor: https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/estado/ultimo.md
- Radar: https://github.com/Ragnarok5155/cripto-radar/blob/main/ULTIMO.md ; captura https://github.com/Ragnarok5155/cripto-radar/blob/main/CAPTURA_18_ULTIMA.md ; ejecución reparada https://github.com/Ragnarok5155/cripto-radar/actions/runs/49658721738
- Ken: https://github.com/Ragnarok5155/ken-french-arbitro/blob/bc959da38f94b57363a9f2623f1262676365133d/estado/current.json
- BLS PPI: https://www.bls.gov/news.release/ppi.htm ; agenda https://www.bls.gov/schedule/2026/12_sched_list.htm
- NY Fed Empire: https://www.newyorkfed.org/survey/empire/empiresurvey_overview ; Williams https://www.newyorkfed.org/newsevents/speeches/2026/wil261215
- SEC EQIX: https://www.sec.gov/Archives/edgar/data/1101239/000110465926136948/0001104659-26-136948-index.htm ; JNJ https://www.sec.gov/Archives/edgar/data/200406/000020040626000221/0000200406-26-000221-index.htm
- ORCL 8-K https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-20261214.htm ; EX-99.1 https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm ; consenso ajustado atribuido Reuters https://www.reuters.com/business/oracle-forecasts-third-quarter-revenue-above-estimates-ai-cloud-demand-2026-12-14/
- Drive: https://drive.google.com/drive/folders/1PdX-n5P7D8NXpo_DRCAkP6KI24cxbulG ; archivos adjuntos del día y antecedentes v2 14/12 (ver inventario).
