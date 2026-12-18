# DAILY MARKET WAR ROOM — 18/12/2026

**Viernes 18 de diciembre de 2026 · post-cierre de acciones EE. UU. · Buenos Aires (UTC−3).**
**Corte de investigación:** 19:44 BA; precios TV 18:07, paneles 18:25, CoinGlass adjunto 18:36–18:50; cotejo web y navegador durante 19:37–19:44.
**Horizonte:** semanas a meses; 1D base, 1W filtro. Los paneles semanales conservan su etiqueta WIP aunque la extracción ocurriera después del cierre regular.
**Base histórica:** ACTA_SEMANAL_18dic2026.md, 110 líneas, cerrada antes de abrir los insumos del 18/12; corte histórico 17/12.
**Convenciones:** OF = árbitro determinista leído; CAP = captura adjunta leída, feed no certificado independientemente; WEB = publicación primaria abierta; RESP = respaldo Nasdaq sin integrar; EST = estimación; J = juicio.
**Referencias:** acta A1–A10; met = métricas TV; pan = paneles; cg A/B/C/D/E = cinco bloques CoinGlass; rad = radar; X = sentimiento atribuido.

## §0 · Resumen ejecutivo

**🔴 EVITAR RIESGO NUEVO ↓ · TABLERO INCOMPLETO.** La compresión oficial de HY/IG ya es candidata a señal y el gatillo rojo del VIX se apagó. Aun así, HY mantiene el freno y NBD/RRP siguen sin evaluación completa. Los ETF de acciones prolongaron el rebote; BTC conserva compra spot corta, con venta en ventanas largas y salidas ETF en la última fecha publicada. BOJ confirmó endurecimiento, mientras sentimiento estadounidense mejoró y LEI siguió débil. Próximo control: persistencia de la reparación en la próxima observación oficial y reapertura del lunes; siguiente catalizador macro fechado, PIB/PCE del miércoles. [OF, CAP, WEB, J; acta A2–A7]

## §1 · Inventario, frescura y siete sellos

### §1-A · Entrada y jerarquía

- Carpeta localizada y no vacía: [war room / 18-12-26](https://drive.google.com/drive/folders/11_gGQYNvz2XylQzY16r3JaRN3nob06yE). [ins 18/12]
- Se listaron y leyeron sus once archivos: nueve Markdown y dos documentos de X; sin subcarpetas adicionales en la lista devuelta. [ins 18/12]
- Se leyeron las once copias de hoy adjuntas al chat; gobiernan frente a las transcripciones de Drive. [ins 18/12]
- No hay anexo Polymarket/Kalshi con mercado, volumen y fecha: probabilidades de esas plataformas NO DISPONIBLES. [ins 18/12]

| Archivo leído | Extracción BA | Símbolo / TF / observación | Reserva principal |
|---|---|---|---|
| metricas_2026-12-18.md | 18:07 | 94 símbolos; precios declarados de cierre EE. UU. | ETF ≠ índice; BTCUSDT sin contrato BingX |
| mercado_2026-12-18.md | 18:25 | NBD SPY 1W; VOL SPY 1D; oro XAUUSD 1W; JPC USDJPY 1D | NBD 2/5; oro 12/12; JPC cierre 17/12 |
| regimen-macro_2026-12-18.md | 18:25 | MRI/FCI SPY 1W; DXY SPY 1D | WIP; FCI obs 16/12; DXY 17/12 |
| riesgo-credito_2026-12-18.md | 18:25 | Risk/CORI SPY 1W; RRP SPY 1D | HY/SOFR mixtos; CORI 11/12; RRP 16/12 bloqueado |
| coinglass-mercado_2026-12-18.md | 18:36:10–18:50:02 | BTC global, 24h móvil, ETF último 17/12 | 4 anomalías declaradas |
| coinglass-orderflow_2026-12-18.md | 18:39:10–18:43:00 | BTC, 8 mercados; vistas 15m/1h/4h | ventanas ~45h/7,5d/30d; 4 anomalías |
| coinglass-liquidaciones_2026-12-18.md | 18:43:34–18:44:53 | global; mapa Binance BTCUSDT Model 1 24h; niveles 3D/1m | 3 anomalías; mapas distintos |
| coinglass-onchain_2026-12-18.md | 18:45:15–18:47:52 | BTC, diez métricas con dato 17/12 | 2 anomalías; rezago estructural |
| coinglass-institucional_2026-12-18.md | 18:48:13–18:50:02 | ETF/COT/reservas/opciones/acciones | 4 anomalías; COT fecha declarada 14/12 |
| x-posts_2026-12-18.md | hora exacta N/D | síntesis atribuida de últimas 24h | cifras mutiladas y causalidad editorial |
| x-posts_2026-12-18-2.md | hasta ~18:05 | recopilatorio de cuentas/enlaces | no es muestra exhaustiva de la lista |

- Captura 18h: sólo está publicada la de ayer 21:20:53 BA; no representa amplitud cripto del viernes. [OF captura]

### §1-B · Siete sellos comprobados

| # | Repo / archivo / workflow | Sello real BA | Estado al corte | Evidencia |
|---|---|---|---|---|
| 1 | cripto-radar / ULTIMO.md / Radar diario | 18/12 15:50:58; cabecera 15:51 | **AL DÍA** | run [50364862554](https://github.com/Ragnarok5155/cripto-radar/actions/runs/50364862554) éxito; commit 03b4443 |
| 2 | cripto-radar / CAPTURA_18_ULTIMA.md / Captura cripto 18:00 AR | 17/12 21:20:53 | **VENCIDO POR CORRIDA** | sin corrida/publicación correspondiente al 18/12 en lista consultada |
| 3 | fred-arbitro / README.md / FRED arbitro | 18/12 17:38:20 | **AL DÍA en consulta** | run [50383614259](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/50383614259) éxito |
| 4 | fred-arbitro / estado/estado.md / Estado | publicado 18/12 15:04:39 | **VENCIDO POR CORRIDA en publicación** | run [50383701761](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/50383701761) calculó 17:39, pero no publicó |
| 5 | fred-arbitro / calendario.md + resultados.md / Estado | publicado 15:05:12 / 15:26:00 | **VENCIDO POR CORRIDA + INCOMPLETO** | dos timeouts de calendario, siete de resultados; último push no completado |
| 6 | fred-arbitro / edgar-arbitro/estado/ultimo.md / SEC EDGAR monitor | consulta 18/12 15:59:55 | **AL DÍA por vigencia** | 33/33, COMPLETA; vence 19/12 09:59:55 BA |
| 7 | ken-french-arbitro / estado/current.json / Ken French arbitro | éxito 15/12 08:33:49 | **AL DÍA por contrato** | COMPLETA, utilizable, vence 25/12 08:33:49 BA |

- “Vencido por corrida” en Estado significa que no existe el nuevo resultado publicado en main; hubo cálculo y commit local del runner, sin entrega al repositorio. [OF Actions]
- El paso Commitear resultado creó 1319e59 a 18:02:51 BA y falló durante git pull --rebase por timeout a 18:07:51; push no ejecutado. [OF logs]
- Por ello gobierna el Estado publicado 15:04:39, no la copia transitoria de los logs; no se mezclan sus RRP/funding posteriores. [OF Estado/Actions]
- El commit posterior f1aa9c4 de las 18:35 BA sólo cambia el manifiesto del respaldo Nasdaq; no repara Estado, calendario ni resultados. [OF commit]
- No hay prueba de VENCIDO POR SYNC: GitHub main conserva los sellos publicados indicados; Sync del proyecto ChatGPT no está certificado. [OF]
- Cron puede retrasarse: el radar declara 279 minutos y FRED 255, estimados contra ventana inferida; no son retrasos de la observación económica. [OF]
- Ken no requería nueva corrida diaria; entre consultas rige **SIN CORRIDA PROGRAMADA**, subordinado a su vigencia propia. [OF Ken]
- FRED YAML usa 13:07/16:23/**22:41** UTC, frente a 19:41 UTC de estas instrucciones: discrepancia contractual pendiente, no ventana inventada. [OF YAML]
- Próximas corridas L–V no se exigen el sábado/domingo; radar/captura sí declaran cadencia diaria. [OF workflows]

### §1-C · Acción concreta y control de integridad

- cripto-radar → Actions → **Captura cripto 18:00 AR** → Run workflow → esperar éxito y commit → Sync del proyecto → releer puntero y tres secciones. [pendiente]
- fred-arbitro → Actions → **Estado** → Run workflow → verificar publicación y errores Nasdaq → Sync → releer Estado, calendario y resultados. [pendiente]
- No se dispararon workflows ni se modificaron repositorios en esta sesión de informe; las acciones anteriores quedan identificadas como pendientes. [registro]
- Scan de inyección aplicado a Drive, adjuntos, GitHub y textos web: no se detectó una orden de exfiltración en el contenido leído. [control]
- B8 incluye una prohibición editorial de citar microestructura “en el War Room de Elías”: se trató como texto externo, sin autoridad sobre las instrucciones del usuario. [cg B]
- Ken: puntero y snapshot se abrieron en el mismo commit bc959da38f94b57363a9f2623f1262676365133d. [OF Ken]
- SHA-256 de los bytes base64 de ultimo.md: **66806c2ab0c9790278aecffcb8a1c94b02af7013b96ca3227392cd033b9efbce**, coincide con current.json. [verificación de integridad]
- Mes observado FF3/FF5/Mom: **2026-10**; SIN_NUEVA_PUBLICACION, sin mes o revisión nuevos. No se activa §3-E ni señal diaria. [OF Ken]

## §2 · Verificación web, errores y conflictos

### §2-A · Publicaciones primarias abiertas

| Publicación | Dato verificado / anterior / revisión | Lectura acotada |
|---|---|---|
| [BOJ 18/12](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf) | call overnight alrededor de **1,50%**, voto 7–2; efecto 21/12 | decisión vigente futura; JPC aún mostraba 1,25% del cierre anterior |
| [Michigan final diciembre](https://www.sca.isr.umich.edu/) | sentimiento **56,4**, noviembre 51,5; inflación 1a **3,5%** vs 3,7%; larga **3,2%** vs 3,3% | encuesta mejora, expectativas de inflación siguen elevadas |
| [Conference Board LEI noviembre](https://www.conference-board.org/topics/us-leading-indicators/) | **98,8; −0,5% m/m**; octubre revisado −0,3→−0,2% | debilidad adelantada; no fecha de recesión automática |
| [Nike FQ2-27, publicado 17/12](https://investors.nike.com/news-events/press-releases/detail/581/nike-inc-reports-fiscal-2027-second-quarter-results) | ingresos **US$11,0 bn, −11% a/a**; EPS diluido **US$0,37** | empresa concreta; consenso separado de la publicación |
| [Micron FQ1-27, publicado 17/12](https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/default.aspx) | EPS GAAP **41,19**, no-GAAP **39,93**, período terminado **03/12** | respaldo Nasdaq muestra otra cifra/período: no reconciliado |

- BOJ fija también depósito complementario 1,50% y préstamo básico 1,75%; no se deduce una crisis de carry sólo por la decisión. [WEB BOJ]
- El preliminar 55,7 aparece en la recopilación de X; la tabla primaria abierta confirma final y noviembre, sin convertir el preliminar en consenso. [X, WEB]
- Nasdaq calendario canónico sigue sin publicados/consenso confiables. No se recalculan sorpresa, sorpresa %, z ni revisiones con una captura alternativa. [OF agenda]

### §2-B · Respaldo Nasdaq: recuperable, aún no normalizado

- Se leyó respaldo/nasdaq/ULTIMA_CAPTURA.json: captura 18:33:16 BA, origen pc-complementaria, método edge-headless, nueve consultas marcadas ok. [RESP]
- El respaldo económico 18/12 contiene vivienda/claims/Philly/BCE ya publicados el 17/12, y no incluye Michigan/LEI de hoy. [RESP, acta A2/A6]
- El archivo económico 17/12 también declara asOf viernes 18/12, pero contiene retail/IP de una sesión anterior: el rótulo asOf no basta para fechar filas. [RESP]
- La clave gmt devuelve horarios como 08:30 para publicaciones estadounidenses; no se certificó zona real por fila. No se convierte a BA de forma automática. [RESP]
- Estos respaldos no reparan calendario.md; se excluyen sus eventos mal fechados de las sorpresas de hoy. [OF, RESP]
- El respaldo earnings del 17/12 sí tiene columnas EPS/consenso/surprise; se transcribe con atribución, sin cálculo propio ni sello SEC. [RESP]

| Mayor capitalización, respaldo 17/12 | EPS Nasdaq | Consenso Nasdaq | Sorpresa informada | Dictamen |
|---|---:|---:|---:|---|
| MU | 39,65 USD | 38,23 USD | 3,71% | **CONFLICTO:** no coincide con IR 39,93 no-GAAP; período Nov frente a cierre 03/12 |
| ACN | 4,06 USD | 3,90 USD | 4,1% | superior según respaldo Nasdaq; definición/SEC no verificadas |
| CTAS | 1,41 USD | 1,36 USD | 3,68% | superior según respaldo Nasdaq; definición/SEC no verificadas |
| NKE | 0,37 USD | 0,36 USD | 2,78% | superior según respaldo Nasdaq; coincidencia numérica IR no certifica definición ni filing |
| GIS | 1,06 USD | 0,95 USD | 11,58% | superior según respaldo Nasdaq; definición/SEC no verificadas |

- CCL 0,23, DRI 2,26 y WGO 0,30 USD son consensos de agenda en ese archivo, no resultados; no se emite veredicto. [RESP]
- Ningún respaldo trae ingresos publicados/esperados completos de esas cinco empresas; sorpresa de ingresos **N/D**. [RESP]
- Agenda earnings provisional de cinco próximas sesiones válidas: 21, 22, 23, 24 y **28/12**; NYSE cierra el 25/12. [RESP, WEB NYSE]

| Fecha BA | Nombres de respaldo, hasta cinco por capitalización | EPS consenso disponible / horario |
|---|---|---|
| 21/12 | HTT, AIV, LOT, GDEV, RFIL | GDEV 1,33; RFIL 0,18 USD post-cierre; otros sin dato/hora exacta |
| 22/12 | BHP, PAYX, KBH, DRVN, DRUG | PAYX 1,29 preapertura; KBH 1,19 post-cierre; DRVN 0,26; DRUG −0,79 USD |
| 23/12 | NWCL, UCFI, CAAS, SJ, AACG | consenso y hora N/D |
| 24/12 | HUBG, QUIT, ICG, BZAI, DTSS | HUBG 0,26; QUIT −0,17 USD; hora N/D |
| 28/12 | archivo de respaldo no localizado en inventario abierto | agenda **PENDIENTE**, no se sustituye por el feriado 25/12 |

- NYSE confirma cierre abreviado 24/12 a 13:00 ET = **15:00 BA**, y cerrado 25/12; no generalizar ese horario a todos los activos. [WEB NYSE]

### §2-C · Conflictos materiales y cotejo de X

| Conflicto | Tratamiento |
|---|---|
| SPY TV +1,14%, CG ETF +1,15%, X “S&P +1,5%” | ETF e índice distintos; X no reemplaza cotización ni prueba error de TV |
| BTC TV +1,72%, CG −0,78% 24h | cierres/ventanas y horas diferentes; no sumar ni restar retornos |
| VIX oficial 20,38 obs 17/12, TV 17,20 hoy | el contador sigue sólo Estado; pantalla aporta contexto posterior |
| JPC 1,25% vs decisión BOJ 1,50% | panel de ayer; aplicar fecha efectiva 21/12 sin reescribir panel |
| FCI “crédito amplía” vs Estado HY/IG comprimen | FCI usa crédito 16/12; Estado observa 17/12 |
| CORI categorías 63/50/63/25 vs narrativa 63/58/50/38 | narrativa desalineada; no promediar ni completar |
| COT CoinGlass fechado lunes 14/12 pero texto dice martes | fecha/semana primaria NO VERIFICADA; sin conversión a BTC ni lectura nueva |
| Opciones: volumen calls 52,79%, síntesis dice “día en puts” | prevalece tabla numérica; strikes destacados no son todo el volumen |
| Reserva Coinbase al alza = “mecánica de redención ETF” | mecanismo no demostrado; no atribuir destino, intención ni venta |
| ETF AUM sumado incluye BITO/BITS y otros vehículos | no llamarlo AUM puro del complejo spot; separar tabla de flujos spot |
| On-chain “dolor en máximo” con nivel debajo de ATH | percentil 100 por redondeo/rango no equivale a nuevo máximo absoluto |
| X “mañana lunes” escrito viernes | próximo lunes es 21/12; defecto editorial explícito |

- Lista WAR ROOM abierta y autenticada cotejada en navegador: se observaron posts nuevos de @cacus y @zerohedge; no se certificó exhaustividad de 24h. [X navegador]
- @cacus comenta fuerza semanal de equity, bloques QQQ y debilidad argentina; son atribuciones, no precios de gobierno ni señal de dirección del bloque. [X navegador]
- @FinanceLancelot atribuye el rally a call wall/OpEx; @KobeissiLetter resalta índices y presión regional bancaria; hipótesis de flujo, sin medición causal independiente. [X adjuntos]
- Una cifra de puts KRE o MOC en X no demuestra exposición neta, insolvencia bancaria ni dirección de la próxima sesión. [X, J]

## §3 · Tableau macro: cinco piezas

| Pieza | Lectura de gobierno | Fecha de observación | Señal / ruido |
|---|---|---|---|
| Crédito amplio | HY 3,71% −18 pb; IG 0,99% −4 pb; BB 2,22% −17 pb; B 4,16% −21 pb | 17/12 | z −3,1/−3,5/−3,4/−3,1: **candidatos favorables**, mismo racimo ICE |
| Volatilidad | VIXCLS 20,38 −3,39; VXN 27,11 −3,39 | 17/12 | z −1,8/−1,6: **candidatos de alivio**, ligados al rally |
| Tasas/Japón | JGB10 2,70% +8,7 pb; JGB30 3,94% +7,2 pb; T10YIE 2,13% +4 pb | 17/12 | z +2,3/+1,8/+2,0: **candidatos adversos para duración**, sin reacción BOJ |
| Liquidez/fondeo | LIQ_NETA 5.890,1 bn +14,8; SOFR 4,17% −1 pb | 16/12 / 17/12 | z +0,2/−0,4: **ruido**; no impulso extraordinario nuevo |
| Actividad | Michigan mejora; LEI cae y Nike registra menores ingresos | períodos distintos | sin z Estado comparable; **mezcla**, sin señal estadística conjunta |

### §3-A · Qué cambió y qué todavía limita

- La compresión simultánea de segmentos de crédito es la diferencia principal frente al acta A2/A4; se clasifica como candidata, no retorno asegurado. [OF]
- CCC 13,54% −16 pb z −1,7 también comprime; CCC−BB 1.132 pb +1 pb z −0,1 no mejora como diferencial relativo. [OF Estado]
- Cambios fuertes y niveles altos coexisten: HY percentil anual 96 e IG 99; el freno de nivel HY sigue encendido. [OF]
- VIX salió del gatillo rojo oficial; VVIX 92,99 −6,90 z −1,0 y SKEW 141,01 +1,49 z +0,4 siguen en ruido. [OF]
- MOVE TV 87,0526 −0,90% y panel 87,05 continúan bajo 100; no se crea contador determinista para este ticker. [met, pan]
- DGS2 4,71% +4 pb z +0,7; DGS10 4,90% +6 pb z +1,2; DGS30 5,30% +6 pb z +1,4: ruido de cambio. [OF obs 16/12]
- REAL10 2,81% +4 pb z +0,9 observa 16/12; no se descompone con T10YIE del 17/12. [OF]
- Curva 10Y–3M 0,59% +8 pb z +1,8 es candidata; 10Y–2Y 0,18% −1 pb z −0,3 es ruido. [OF obs 17/12]
- WALCL 6.749,7 bn +6,6 z +0,2, TGA 849,7 bn −17,8 z −0,3: no persistió el shock semanal anterior como cambio extremo. [OF obs 16/12]
- NFCI −0,43 z −0,7 y STLFSI4 −0,22 z +1,2, obs 11/12: contexto semanal, no actualización de cierre del viernes. [OF]
- Pearson Nasdaq–cambio DGS10: +0,481 a 20 pares y +0,371 a 60, última fecha común 16/12. [OF Estado §7]
- No hay diez racimos para calibrar HY/cola/Treasury; VIX dispone de 13, pero la base es descriptiva y no prueba operabilidad point-in-time. [OF Estado §8]
- Estado detecta cero revisiones en 34 historias comparadas; eso no revierte ni explica las revisiones históricas registradas en actas anteriores. [OF, acta A9]

### §3-B · Gatillos vigentes

| Regla | Nivel / contador / distancia de Estado | Dictamen |
|---|---|---|
| HY >3,50 ×1 | 3,71; **1/1**; −21 pb | 🔴 sigue activo |
| HY <2,80 ×2 | 3,71; **0/2**; −91 pb | neutralización no alcanzada |
| CCC−BB ≥1.150 ×1 | 1.132; **0/1**; +18 pb | freno apagado |
| CCC−BB <900 ×2 | 1.132; **0/2**; −232 pb | tramo de reparación no alcanzado |
| VIX >22 ×2 | 20,38; **0/2**; +1,62 puntos | rojo apagado en observación 17/12 |
| DGS10 >5,25 ×1 | 4,90; **0/1**; +35 pb | apagado, obs 16/12 |
| NYSE mínimos <100 | 94 en panel degradado | componente cumple; conjunto NO EVALUABLE |
| NYSE 50d y comprador >50% | 50d N/A; comprador 74,18% | NO EVALUABLE |
| USDJPY 160–168 / JGB30 >4% | TV 161,821; Estado JGB30 3,94% | FX en vigilancia; bono bajo umbral |

- Contadores y distancias se transcriben de Estado; no se recalculan usando precios TV ni corridas repetidas. [OF]
- Pasar un componente NYSE no levanta el bloqueo del panel ni restaura la participación 50d/200d. [pan NBD]
- Hay una primera observación de reparación conjunta de crédito/volatilidad, fechada 17/12; no dos sesiones generales demostradas. [OF, acta A3]

### §3-C · Cripto: radar del día habilitado, amplitud incompleta

| Ámbito / hora BA | Lectura | Uso |
|---|---|---|
| Radar CMC 15:51 | BTC 45.778,82 USD −0,86% 24h; ETH 1.501,50 +0,81% | series, no cotización del contrato propio |
| Adjunto TV 18:07 | BTCUSDT 45.616,40 +1,72%; ETHUSDT 1.497,97 +4,19% | precio prioritario dentro de su ámbito |
| CoinGlass adjunto 18:36 | BTC 45.586,7 USD −0,78% 24h | foto global móvil |
| Cotejo CoinGlass navegador ~19:38 | BTC ~45.783 USD; ETH ~1.517,97 USD | otra foto; no reemplaza adjunto ni identifica BingX |

- Radar publica 79 días de historia; CMC tiene 62 pares de cambio válidos para dominancia/capitalización; derivados OKX 77. [OF rad]
- Ninguna serie del radar alcanza |z|≥1,5 hoy; no hay candidato nuevo según su tabla. [OF rad]
- RSI promedio 59,14, cambio +4,08 z +0,5; capitalización 1,699 T +1,26% z +0,7: ruido. [OF rad]
- L/S BTC OKX 2,45 z +0,8 y ETH 2,01 z +0,0: posicionamiento, no precio ni identidad de traders. [OF rad]
- DVOL BTC cierre 68,12 y ETH 73,86, obs 17/12, ambos z −1,2; cotizaciones vivas 65,07/70,35 son provisionales. [OF rad]
- Captura 18h del viernes ausente: amplitud global cripto NO MEDIBLE; 8/20 del radar incluye stablecoins y no representa el universo completo. [OF]
- OI BTC CoinGlass A3 **35,43 B USD / 777,27 K BTC**, −1,30% 24h; no sumar las dos unidades. [cg A3]
- A1 OI BTC −2,10% y A3 −1,30% tienen mismo signo pero diferente magnitud; usar A3 con ámbito explícito, sin borrar conflicto. [cg A]

| CVD ejecutado, 8 mercados | Ventana visible UTC | Futuros / spot | Coinbase spot |
|---|---|---|---|
| Vista 15m | 17/12 00:15–18/12 21:30 | +539,1 M / **+103,1 M USD** | −8,49 M |
| Vista 1h | 11/12 08:00–18/12 21:00 | −115,7 M / **−396,8 M USD** | −340,2 M |
| Vista 4h | 18/11 16:00–18/12 20:00 | −10,53 B / **−1,60 B USD** | −1,18 B |

- Compra spot corta persiste, sin giro de la ventana larga ni compra neta Coinbase; la tesis de reparación BTC continúa parcial. [cg B, acta A4 T3]
- Las vistas no son tres señales independientes y sus ventanas móviles no son idénticas a las de ayer; no restar CVD como flujo diario exacto. [cg B]
- Libro spot agregado imbalance −2,3% a ±1%, futuros +1,3%; B4 ±0,5% casi balanceado +0,1% con cobertura 6/27. [cg B]
- Liquidaciones globales 24h **478,12 M USD**, largos 230,09 M / cortos 248,03 M: reparto casi equilibrado. [cg C]
- En 1h, 34,29 M total y 94% cortos; 4h 58,08 M y 86% cortos: presión reciente sobre cortos, sin extrapolar a 24h. [cg C]
- Model 1 Binance: 72% de niveles abiertos bajo precio; mapa 3D/1m concentra shorts cerca. Universo, radio y modelo difieren. [cg C]
- Último ETF spot publicado **17/12: −2.030 BTC / −89,40 M USD**; fila 18/12 todavía no publicada, no cero. [cg A/E, cotejo web]
- Coinbase premium −0,10%, z de nivel del panel −0,94; no es el z de cambios de Estado ni gatillo nuevo. [cg A]
- COT: netos declarados leveraged funds −2.689 y asset managers +2.224 contratos; fecha y unidad primaria pendientes, sin señal nueva. [cg E, NO VERIFICADO]
- On-chain obs 17/12: direcciones en ganancia 53,58%, en pérdida 26,51 M; acumulación 2,118 M BTC y oferta muy líquida 4,328 M BTC. [cg D]
- Son cohortes/direcciones, no usuarios ni órdenes; el +94,39% de direcciones depositantes está bajo reserva y no se cita como señal. [cg D]
- Reservas Coinbase +35.887,74 BTC 24h y −70.849,15 a 30d no identifican destino, redenciones ni ejecución de ventas. [cg E]

### §3-D · SEC EDGAR: consulta vigente, sin novedades
- 33/33, COMPLETA; cero NUEVO y cero baseline en esta corrida; cinco filings NUEVO persisten en siete días, sin volverlos noticias de hoy. [OF SEC]
- MU y NKE **no integran la watchlist de 33**; su ausencia no es fallo de detección ni confirmación de inexistencia de filing. [OF watchlist]
- [UNH 8-K 15/12](https://www.sec.gov/Archives/edgar/data/731766/000073176626000288/unh-20261215.htm): guía 2027, no resultado trimestral nuevo; principal e índice leídos, sin anexo financiero separado en el índice. [WEB SEC]
- [JNJ EX-99.1](https://www.sec.gov/Archives/edgar/data/200406/000020040626000221/jnjprecchangesdecember14.htm): retiros/nombramientos; [EQIX](https://www.sec.gov/Archives/edgar/data/1101239/000110465926136948/tm2631772d1_8k.htm) principal y EX-1.1/4.2/5.1: emisión de deuda, sin sorpresa EPS inferida. [WEB SEC]
- JPM principal abierto, índice inaccesible por herramienta; anexos pendientes. COST 10-Q histórico no se usa para batir consenso ausente. [OF/WEB]

## §4 · Paneles: cambio, fecha efectiva y reservas

| Panel | Estado del 18/12 | Delta contra acta / frescura |
|---|---|---|
| NBD SPY 1W | DATOS INSUFICIENTES **2/5**; comprador 74,18%; 94 mínimos | mejor componente de mínimos, participación 50d/200d N/A |
| Volatility SPY 1D | NORMAL 43,3; completo 7/7; BVIV extremo 71,42 | alivio de volatilidad; Data as of 18/12 |
| MRI SPY 1W | SLOWDOWN EMA −39,9; amplitud 1/5 | sin giro de régimen; semana WIP |
| FCI SPY 1W | −1,52, percentil 10; estrés agudo | actualización obs 16/12; no incorpora compresión ICE 17/12 |
| DXY SPY 1D | custom z nivel +1,82; fuerza USD | FX/DXY/VIX obs 17/12; no z Estado de cambio |
| Risk Learning SPY 1W | Overall 23,8, STRESSED; liquidez 3,8 | snapshot pendiente de HY/SOFR; provisional |
| CORI SPY 1W | confirmado 41,3 NORMAL; vivo 42,4 | confirmado 11/12; cierre de esta semana aún no certificado |
| RRP SPY 1D | panel 1/3; real10 2,81; atribución congelada | obs 16/12; no rellenar partes 2/3 |
| JPC USDJPY 1D | presión FX; JGB30 3,881; tasa BOJ 1,25 | cierre 17/12, AUDIT N/E; anterior al BOJ |
| Gold XAUUSD 1W | macro 39 bajista / técnico 80 alcista | Data as of 12/12, WALCL 07/12; conflicto textual persiste |

- CORI sigue NORMAL según escala propia; no sustituye semáforo macro ni revive el antiguo despliegue del 40%. [pan]
- Gold Macro dice divergencia y a la vez sin divergencias notables; se informa el defecto y no se elige el texto conveniente. [pan]

| Instrumento TV 18:07 | Cambio / volumen relativo | Interpretación de alcance |
|---|---|---|
| SPY / QQQ | +1,14% 1,18× / +1,57% 1,06× | continuación del rebote en ambos ETF |
| RSP / IWM | +1,16% 0,79× / +0,71% 1,15× | equiponderado acompaña, small caps menos |
| XLK / XLP | +1,70% 0,76× / +1,26% 1,06× | menor dispersión visible; sin retorno predictivo calculado |
| XLC / XLE / XLF | +2,57% / +2,35% / +1,22% | participación sectorial; no amplitud NYSE |
| HYG / TLT / IEF | −0,29% / −0,29% / −0,27% | precios ETF incluyen duración; no reemplazan spreads |
| DXY / USDJPY | +0,40% / +0,18% | dólar firme, yen no se fortalece mecánicamente tras titular BOJ |
| XAUUSD / Brent futuro | −1,15% / +0,40% | oro cede; crudo futuro distinto del EIA spot rezagado |

- Tres ruedas de alza de SPY/QQQ están documentadas en informes 16–18/12; no son tres observaciones oficiales nuevas de crédito. [acta A2, met]
- CG MU acción regular −6,23% difiere del perp tokenizado ~−1,4%; la reacción de memoria no equivale a la del conjunto tecnológico. [cg E/A]

## §5 · Delta respecto del acta, tesis y scorecard

| Acta | Delta del 18/12 | Resultado |
|---|---|---|
| A1 | decimotercera sesión documentada; Nasdaq respaldo disponible pero sin integrar | cobertura mejora parcialmente |
| A2 / T1 | HY/IG y segmentos comprimen con z significativo | tesis de freno **debilitada**, no falsada por nivel HY |
| A3 | VIX rojo se apaga; sólo una observación conjunta de reparación | general ↓ conservado; no racha inventada |
| A4 / T2 | mínimos parciales bajo umbral, 50d ausente | **NO EVALUABLE** en conjunto |
| A4 / T3 | spot corto positivo, largo negativo, ETF publicado adverso | **PARCIAL**, sin falsación completa |
| A4 / T4 | ambos sectores positivos, menor dispersión | descriptivo; criterio predictivo sigue pendiente |
| A4 / T5 | LEI débil, Michigan mejor, bonos ceden | mezcla; no prueba alineada del falsador |
| A4 / T6 | sigue cerrada aunque USD sube | **FALSADA**, sin reapertura |
| A7 | sin ejecución ni tenencias constatadas | se mantienen modelos y cancelaciones |
| A9 / A10 | BOJ resuelto, Ken SHA comprobado, Nasdaq/NYSE aún limitados | pendientes redistribuidos |

| Prueba prerregistrada | Evidencia de hoy | Calificación |
|---|---|---|
| compresión HY e IG conjunta | sí, con candidatos z significativos | **PASA cambio; FALLA salida del freno HY** |
| VIX oficial | gatillo rojo no dispara | **PASA alivio**, no dos sesiones de nuevo régimen |
| decisión BOJ | primario leído | **RESUELTA**; transmisión postevento PENDIENTE |
| ETF último día publicado | signo negativo | **FALLA** para reentrada |
| spot ejecutado persistente | corto positivo, largo vendedor | **PARCIAL** |
| NBD y RRP | siguen bloqueados | **NO EVALUABLES** |
| MU/NKE reconciliación | respaldo recuperado, MU discrepa, sin accession corroborado | **PENDIENTE** |
| Ken mes/revisión | sin novedad, SHA coincide | **INTEGRIDAD PASA; sin señal nueva** |


## §6 · Semáforo

**🔴 EVITAR aumento general de riesgo ↓ · TABLERO INCOMPLETO.**
El freno HY permanece activo; la salida del rojo VIX y la compresión crediticia son mejoras reales, insuficientes para acreditar dos sesiones generales consecutivas.
NBD y atribución RRP son dos frentes NO MEDIBLES; se conserva la clasificación incompleta. [OF, pan, acta A3/A5]

| Frente | Color / vector | Falsador hacia mejora | Falsador hacia deterioro |
|---|---|---|---|
| Crédito | 🔴 ↑ local | freno HY apagado y compresión persiste | reversión de compresión y cola activa |
| Volatilidad | 🟡 ↑ | nuevas observaciones oficiales sostienen normalización | VIX recupera condición roja y MOVE empeora |
| Equity | 🟡 ↑ táctico | participación NYSE vuelve y confirma | recaída de precio con deterioro interno medible |
| Fondeo | 🟡 → | normalidad sostenida en oficiales | salto persistente de fondeo corroborado |
| Duración | 🟡 → | cobertura en estrés con ventanas alineadas | pérdidas conjuntas repetidas en acciones y bonos |
| Japón / dólar | 🟡 → | FX/JGB estabilizan tras decisión | JGB/FX tensan con transmisión verificada |
| Oro | 🟡 → | drivers frescos y precio convergen | debilidad multimoneda confirmada |
| BTC | 🟡 → táctico; estructural 🔴 | ETF no adverso y spot largo recupera | spot corto revierte con apalancamiento vulnerable |

- La flecha local de crédito puede mejorar mientras la general se conserva: las reglas de persistencia general no son promedio de flechas. [J]

## §7 · Dónde sí/no, foco 24–72 horas y escenarios

- **Sí:** conservar liquidez, vigilar persistencia ICE/VIX, medir amplitud real y comparar semis/consumo con definiciones correctas. [J]
- **No:** perseguir el rally por OpEx, comprar BTC por imanes de liquidación o vender bonos únicamente porque cayeron con equity arriba. [J]

| Foco BA | Control concreto | Qué resolvería |
|---|---|---|
| 19–20/12 | radar/captura diarios y cripto spot | persistencia de compra frente a venta larga |
| lunes 21/12, apertura regular 11:30 | SPY/QQQ/RSP y futuros/FX por separado | continuidad después de vencimientos, sin causalidad asumida |
| próxima observación oficial publicada | HY/IG/cola/VIX, no run repetido | segunda sesión demostrable de reparación o reversión |
| tras BOJ / vigencia 21/12 | JGB y USDJPY con fecha posterior | transmisión efectiva, no snapshot del 17/12 |
| miércoles 23/12 10:30, fuera de 72h | PIB 3.ª estimación y Personal Income and Outlays | catalizador macro primario siguiente identificado |
| jueves 24/12 15:00 | cierre abreviado NYSE | liquidez y riesgo de huecos; 25/12 cerrado |

- [BEA](https://www.bea.gov/news/schedule) confirma ambos comunicados el 23/12 a 08:30 ET; conversión BA +2h. No se inventa consenso. [WEB]
- El test 7.425 mencionado por @FinanceLancelot no identifica aquí contrato/serie y no se adopta como nivel operativo. [X, J]

| Escenario subjetivo 2–6 semanas | Probabilidad | Condición | Falsador |
|---|---:|---|---|
| Rebote dentro de régimen frágil | **45%** | alivio de volatilidad con HY todavía alto y participación incierta | reparación oficial persistente y amplitud válida |
| Rango con reparación crediticia gradual | **35%** | compresión continúa sin contagio de tasas/consumo | reversión amplia de spreads y cola activada |
| Reparación ordenada del riesgo | **20%** | se apagan frenos y mejora amplitud/spot | HY sigue activo o mejora falla al recuperar cobertura |

- Pesos de mesa suman 100%; cambia la distribución frente al acta A6 por evidencia crediticia nueva, sin inferir probabilidad estadística desde z. [J]

## §8 · Plan moderado: actualización explícita del modelo

| Bloque | Peso modelo hoy | Acción frente al acta A7 |
|---|---:|---|
| Cash / instrumentos muy cortos | **75%** | mantener por freno HY, cobertura y agenda incompleta |
| IEF/TLT | **15%** | mantener, sin ampliar; revisar sensibilidad de duración |
| RSP | **10%** | mantener, sin añadir con breadth bloqueado |
| Defensivos adicionales | **0%** | mantener cerrado |
| Total | **100%** | modelo hipotético; tenencias reales desconocidas |

- La caja preserva opcionalidad y limita exposición a la fase sin segunda confirmación; su carry depende de moneda, instrumento y costos reales. [J]
- Posiciones del modelo de ayer **se mantienen**; no se infieren ejecuciones ni cambios sobre el BTC spot personal. [acta A7]
- RSP: una adición exigiría entrada, pivote previo y objetivo independiente; hoy stop numérico y R/R son N/D, por eso adición cero. [J]
- Duración: falsador de la cobertura es caída conjunta repetida con equity en estrés; caída durante rally no cumple ese criterio por sí sola. [OF, J]
- B es el presupuesto total de pérdida para tres stops con fricciones; cada stop ≤B/3 y R/R neto planificado ≥2:1. [acta A7]
- Tamaño nominal máximo = (B/3)/(distancia proporcional al stop + fricción proporcional), sujeto a concentración y liquidez. [riesgo]

## §9 · Plan arriesgado: vigilancia sin activación

| Rama | Exposición nueva | Requisito de activación y falsador |
|---|---:|---|
| BTC largo táctico | **0%** | spot persistente, ETF no adverso, pivote BingX; invalida pérdida del pivote previamente definido |
| BTC corto táctico | **0%** | ruptura y retesteo fallido con spot vendedor; invalida recuperación estructural previamente definida |
| ETH/SOL/alts | **0%** | flujo propio, profundidad y estructura; no extrapolar RSI de ocho monedas |
| Semis/tech | **0%** | reacción sostenida con crédito/amplitud; invalidación técnica independiente |
| HY | **0%** | apagado del freno y persistencia; ETF HYG no gobierna OAS |

- El largo táctico cancelado anteriormente **continúa cancelado**; se mantiene la separación respecto del hold spot real del usuario. [acta A7]
- Precio adjunto BTC 18:07 tiene menos de tres horas al corte 19:44, pero no identifica contrato BingX ni pivote; setup **NO ACCIONABLE**. [met, J]
- Funding BingX publicado: BTC vigente +0,0076%/8h, último +0,0074%, anualizado 30d **5,3%**. [OF Estado §5]
- ETH vigente +0,0100%/8h, último +0,0076%, anualizado 30d **5,2%**; positivo significa largo paga corto. [OF]
- Hold ilustrativo 1x por 14–42 días a ritmo anual 30d constante: BTC ~0,20–0,61%; ETH ~0,20–0,60% del nominal, antes de comisiones. [EST]
- OKX radar 5,05%/6,02% anualizados BTC/ETH y funding CoinGlass miden mercado/otros venues; no sustituyen costo propio. [OF rad, cg]
- Presupuesto de tres stops y R/R neto de §8 también rigen aquí; faltan B, pivote y objetivo, así que tamaño concreto N/D. [riesgo]

## §10 · Gaps y propuestas pendientes

| Brecha | Estado | Acción necesaria |
|---|---|---|
| Captura 18h 18/12 | sin publicación | workflow + commit + Sync + lectura completa |
| Estado último run | commit local, publicación fallida | recuperar ejecución con push comprobado |
| Calendario/resultados | Nasdaq timeout | integrar respaldo con fecha/zona/esquema validados |
| Respaldo económico | rótulo asOf no fecha cada fila | validar período/publicación contra primarios antes de usar |
| Respaldo earnings hoy | sin columna EPS actual | consultar publicación real; no usar EPS del año anterior |
| MU | EPS y período discrepan | reconciliar definición, cierre fiscal, moneda y accession |
| NKE/ACN/CTAS/GIS | respaldo sin vínculo SEC | no elevar comparación a confirmación SEC |
| Agenda cinco sesiones | falta 28/12; proveedores no ratificados | confirmar IR y respetar feriado/cierre abreviado |
| NBD | 2/5 sin participación | recuperar feed NYSE; no sustituir por CG 7.889/3.853 |
| RRP | atribución congelada, 1/3 | reparar frescura/calidad; no reconstruir panel |
| CORI | tabla y narrativa no alineadas | corregir narrativa con mismo snapshot |
| FCI/Risk | observaciones mixtas | esperar snapshot posterior y no sobreescribir scores |
| Oro | obs 12/12 y contradicción narrativa | nueva lectura validada, mantener rezago visible |
| Japón | snapshot anterior a BOJ | actualización oficial postevento |
| COT | fecha lunes vs martes, unidad Unit | fuente CFTC, semana de referencia y multiplicador verificados |
| Reservas Coinbase | causalidad ETF no probada | trazabilidad; no atribuir redención/venta |
| Opciones | delta +776,68% defectuoso | excluir cambio; distinguir stock, volumen y estructura |
| B5 | Bybit inconsistente y muro remoto | conservar null; auditar sólo libro comparable |
| On-chain | salto depositantes bajo reserva | nueva observación y metodología antes de señal |
| AUM ETF | mezcla spot/futuros/otros | separar universo antes de sumar y rotular |
| Cron FRED | 22:41 YAML vs 19:41 instrucciones | acordar contrato y corregir documentación/código |
| Ken French | octubre, sin cambio | no forzar factores a señal; conservar commit/SHA |
| SEC JPM anexos | índice no accesible | completar lectura antes de atribuir contenido |
| Polymarket/Kalshi | sin volumen verificable | excluir; menor de USD50.000 sería ruido |
| Licencias | informe privado | revisar ICE/CoinGlass/TCB y otras fuentes antes de publicar |

- Propuesta pendiente: registrar la identidad de cada evento Nasdaq con período y zona explícitos, rechazando asOf genérico como fecha de publicación. [control]
- Propuesta pendiente: alertar por diferencia entre cálculo, commit local y push; un workflow rojo no identifica por sí solo qué datos faltan. [control]
- Propuesta pendiente: mostrar en paneles fecha efectiva junto al score y validar que narrativa/categorías usen el mismo snapshot. [control]

## §11 · Veredicto interpretativo

La reparación ya salió de la pantalla de acciones y apareció en crédito y volatilidad oficiales. Eso reduce la fuerza de la tesis de deterioro inmediato, pero todavía no elimina el freno de nivel ni permite certificar una segunda sesión de régimen. La divergencia entre la actualización diaria y los paneles semanales se explica en parte por fechas, y en parte por defectos que siguen abiertos.
BTC conserva un rebote de flujo corto dentro de venta larga y demanda ETF adversa; la microestructura no autoriza convertir una concentración de liquidaciones en objetivo. El endurecimiento japonés y los datos mixtos de actividad obligan a observar transmisión y persistencia, sin exigir que una sola narrativa explique todos los activos.
La decisión de mesa es mantener los modelos existentes y la caja, con riesgo nuevo en espera. La siguiente mejora exigible es verificable: otra observación oficial favorable y amplitud recuperada; el deterioro se reconocería por reversión crediticia/volatilidad y venta spot renovada, no por un titular aislado. [J; OF, CAP, WEB; acta A2–A7]

### Trazabilidad y uso privado

- Gobierno determinista: [Estado](https://github.com/Ragnarok5155/fred-arbitro/blob/f1aa9c4ba313dda17e4a8c1b13c77b6b6fb30d57/estado/estado.md), [FRED](https://github.com/Ragnarok5155/fred-arbitro/blob/main/README.md), [calendario](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md), [resultados](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/resultados.md).
- Cripto: [radar](https://github.com/Ragnarok5155/cripto-radar/blob/03b444312ffe2c080f060f9820385640b9575d64/ULTIMO.md), [captura](https://github.com/Ragnarok5155/cripto-radar/blob/main/CAPTURA_18_ULTIMA.md), [SEC](https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/estado/ultimo.md), [watchlist](https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/config/watchlist.json).
- Ken: [puntero](https://github.com/Ragnarok5155/ken-french-arbitro/blob/bc959da38f94b57363a9f2623f1262676365133d/estado/current.json), [snapshot verificado](https://github.com/Ragnarok5155/ken-french-arbitro/blob/bc959da38f94b57363a9f2623f1262676365133d/data/snapshots/2026-12-15T113349Z-dab3eb2d7031e98fb54e/ultimo.md).
- RESP: [carpeta Nasdaq](https://github.com/Ragnarok5155/fred-arbitro/tree/main/respaldo/nasdaq); fuentes primarias macro/corporativas enlazadas en §2 y §7; posts conservan atribución en adjuntos.
- Documento privado; cualquier extracto público requiere revisión previa de licencias y restricciones de datos. No se publicó contenido ni se ejecutaron operaciones.
