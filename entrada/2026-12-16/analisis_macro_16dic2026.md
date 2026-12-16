# DAILY MARKET WAR ROOM — 16/12/2026

**Miércoles 16 de diciembre de 2026 · post-cierre de EE. UU. · Buenos Aires (UTC−3).**
**Corte operativo:** 19:25 BA aproximadamente; métricas TV 18:05, paneles de Drive ~18:00–18:05, CoinGlass 18:35–18:46, radar 19:10, captura 19:14:44, Estado 18:40:49, calendario 18:41:24, resultados 18:41:47, SEC 19:14:17 y FRED README 18:40:17 BA.
**Método:** [acta histórica hasta el 15/12](ACTA_SEMANAL_16dic2026.md), 105 líneas, escrita antes de leer insumos del 16/12. `inf` = informe; `acta` = acta; `met` = métricas TV; `pan` = panel; `cg` = cuatro capturas CoinGlass; `rad` = radar; `cap` = captura 18h; `arb` = repositorio determinista; `ver` = organismo primario; `juicio` = interpretación.
**Clasificación:** verificado significa archivo oficial o presentación primaria consultada; los anexos TV/CoinGlass y resultados de Nasdaq son capturas o feeds con límites propios. Este informe es privado; las asignaciones son escenarios modelo, no operaciones constatadas.

## §0 · Resumen ejecutivo

**🔴 ROJO PROFUNDO ↓ · TABLERO INCOMPLETO.** SPY y QQQ rebotan, pero la observación oficial de HY sube a 3,91% y la de IG a 1,03%; VIX mantiene el gatillo rojo. Ventas minoristas de noviembre quedaron prácticamente planas y producción industrial cayó 0,1%, verificadas en Census y Fed. BTC ronda US$44 mil: se frenan las liquidaciones inmediatas de largos, pero el CVD spot ejecutado sigue negativo y el ETF del 15/12 registra salida; la fila del 16/12 no está publicada. NBD y RRP permanecen bloqueados. El siguiente catalizador es el BCE del 17/12, seguido por Micron y la decisión del BOJ. [arb, ver, met, cg, acta A2–A5 16/12]

## §1 · Archivos, integridad, frescura y siete sellos

### §1-A · Inventario de entrada

- Carpeta comprobada: [war room / 16-12-26](https://drive.google.com/drive/folders/1g9_bQqptMHug9PwWbIqbZ0TIXkFeenBG), diez documentos no vacíos; no se usaron carpetas HTML ni `informes md generados`. [Drive 16/12]
- Nueve archivos `.md` del chat están disponibles como adjuntos; su contenido prevalece sobre copias de Drive. [adjuntos 16/12]
- Drive contiene además dos documentos de X; las versiones `.md` adjuntas se leyeron y los dos documentos se cotejaron para cobertura. [Drive, adjuntos X 16/12]
- No hay archivo Polymarket/Kalshi ni probabilidades con volumen verificado; el bloque queda sin evidencia y no se imputan precios. [inventario 16/12]
- El scan de inyección separó texto de X, titulares, narrativas de paneles, mensajes dentro de README y comentarios de tablas de las instrucciones de este informe; ninguna orden externa se ejecutó. [inventario 16/12]

| Insumo | Hora de extracción BA | Símbolo, marco, observación | Anomalía que gobierna |
|---|---|---|---|
| `metricas_2026-12-16.md` | 18:05 | 94 símbolos TV; acciones cierre, cripto continuo | 22 sin técnicos; precios por instrumento, no series oficiales |
| `mercado_2026-12-16.md` | ~18:00 | NBD SPY 1W, VOL SPY 1D, Gold XAUUSD 1W, JPC USDJPY 1D | NBD 2/5 bloqueado; JPC sin plot por diseño |
| `regimen-macro_2026-12-16.md` | ~18:00 | MRI/FCI SPY 1W WIP, DXY SPY 1D | FCI data as of 09/12; DXY 15/12 |
| `riesgo-credito_2026-12-16.md` | ~18:00 | Risk Learning/CORI SPY 1W WIP; RRP SPY 1D | RRP 1/3; snapshot de tres feeds WIP |
| `coinglass-mercado_2026-12-16.md` | 18:35–18:38 | BTC global/OI USD, ETF BTC y otros paneles | 7 anomalías; sesión cerrada, opciones OI N/D, ETF 16 sin publicar |
| `coinglass-orderflow_2026-12-16.md` | 18:38–18:42 | BTCUSDT Perp Binance y CVD 8 mercados, vistas 15m/1h/4h | 10 anomalías; ventanas visibles distintas; tres ceros corregidos |
| `coinglass-liquidaciones_2026-12-16.md` | 18:42–18:44 | BTCUSDT Binance Model 1, 24h; niveles 3D/1m | 6 anomalías; `Liquidated in 24h` del mapa sin sesión |
| `coinglass-onchain_2026-12-16.md` | 18:44–18:46 | BTC, diez paneles, observación 15/12 | rezago estructural; tres notas de anomalía, sin página fallida |
| `x-posts_2026-12-16.md` | hasta ~18:00 | lista X, distintas ventanas | atribución, rumores; no precio ni consenso validado |
| `x-posts_2026-12-16-2.md` | hasta ~18:00 | posts por cuenta, GMT convertido a BA | cronología aproximada y claims sin corroborar |

### §1-B · Sellos — lectura directa de `main`

| # | Archivo, repo y workflow | Hora real BA / observación | Dictamen al corte | Evidencia de publicación |
|---|---|---|---|---|
| 1 | `cripto-radar/ULTIMO.md` · Radar diario | datos 19:10 16/12 | **AL DÍA** para serie del día | blob `d1ea29a`; run [49917544338](https://github.com/Ragnarok5155/cripto-radar/actions/runs/49917544338) éxito |
| 2 | `cripto-radar/CAPTURA_18_ULTIMA.md` · Captura cripto 18:00 AR | 19:14:44 16/12, dispatch | **AL DÍA**; no confundir con cron | blob `b21a82d`; run [49918357894](https://github.com/Ragnarok5155/cripto-radar/actions/runs/49918357894) éxito |
| 3 | `fred-arbitro/README.md` · FRED arbitro | verificación 18:40:17 16/12, obs crédito 15/12 | **AL DÍA**; tercera ventana YAML 22:41 UTC | blob `7343895`; run [49911602499](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/49911602499) éxito |
| 4 | `fred-arbitro/estado/estado.md` · Estado | generado 18:40:49 16/12, 38 series | **AL DÍA**; gobierna cálculos | blob `5bc4216`; run [49911706037](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/49911706037) éxito |
| 5 | `estado/calendario.md` + `resultados.md` · Estado | 18:41:24 / 18:41:47 16/12 | **AL DÍA** en generación; errores de cobertura/fecha | blobs `ecbc0df` / `ab7b46e`; mismo run Estado |
| 6 | `fred-arbitro/edgar-arbitro/estado/ultimo.md` · SEC EDGAR monitor | consulta 19:14:17 16/12; vence 17/12 13:14:17 BA | **AL DÍA, COMPLETA**; 33/33, una novedad | blob `2ff503e`; run [49918281990](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/49918281990) éxito |
| 7 | `ken-french-arbitro/estado/current.json` · Ken French arbitro | éxito 15/12 08:33:49 BA, mes octubre; vence 25/12 08:33:49 | **AL DÍA por vigencia propia**; SIN_NUEVA_PUBLICACION | blob `7056c30`; snapshot presente en `main` |

- README de FRED y Estado se originan en un mismo pipeline; no cuentan como confirmaciones independientes. [arb 16/12]
- `fred-check.yml` leído en `main`: 13:07, 16:23 y **22:41** UTC L–V; el protocolo dice 19:41 UTC para la tercera ventana. A este corte el desajuste de horario no permite declarar vencimiento por esa ventana sin reconciliar la configuración. [arb workflow 16/12]
- Radar cron llegó ~479 minutos después de su última ventana posible según archivo; SEC ~477 minutos y FRED ~513 minutos. Se usó hora real, no hora programada. [arb 16/12]
- La captura fue `workflow_dispatch`, se completó y publicó: no corresponde «vencido por corrida». No se verificó el mecanismo `Sync` del proyecto ChatGPT; esta lectura fue directa de GitHub. [arb 16/12]
- Ken French `contract.integrity=COMPLETA`, `usable_as_monthly_context=true`, `valid_until_utc=2026-12-25T11:33:49Z`; FF3/FF5/Mom observan 2026-10. Se abrió el snapshot `data/snapshots/2026-12-15T113349Z-dab3eb2d7031e98fb54e/ultimo.md`; sin comprobación SHA-256 de bytes no se publican valores de factores como verificados. [arb Ken 16/12]
- Ken French no aporta mes nuevo ni revisión para §3-E; la consulta exitosa del 15/12 no convierte octubre en diciembre. [arb Ken 16/12]

## §2 · Verificación web, errores y conflictos

### §2-A · Datos primarios del día

| Hecho | Publicado y anterior | Lectura y límite |
|---|---|---|
| [Census, ventas minoristas](https://www.census.gov/retail/sales.html?release=CB26-203) | noviembre 2026, US$748,7 bn, prácticamente 0,0% m/m; octubre revisado +0,2→+0,3% | cifra nominal ajustada estacionalmente; intervalo de confianza del cambio incluye cero |
| [Fed G.17, producción industrial](https://www.federalreserve.gov/releases/g17/20261216/default.htm) | noviembre −0,1% m/m tras octubre −0,4%; manufactura −0,2%, capacidad 76,7% | flojedad productiva, sin atribuirla al precio de un activo |
| [NAHB, vivienda](https://www.nahb.org/news-and-economics/press-releases/2026/12/housing-market-in-deep-freeze-as-2027-approaches) | índice constructor diciembre 24, −1 punto, mínimo desde abril de 2012 | encuesta sectorial; no PIB ni ventas de vivienda cerradas |
| [SEC, COST 10-Q](https://www.sec.gov/Archives/edgar/data/909832/000090983226000185/cost-20261122.htm) | período terminado 22/11, aceptado 16/12 18:38 BA | cifras del monitor son hechos XBRL de filing; consenso no consta |

- El [calendario del repo](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md) dice que todas las fuentes respondieron, pero no muestra retail sales, IP ni NAHB publicados hoy; es fallo de cobertura, no ausencia de publicaciones. [arb, ver 16/12]
- PPI de noviembre y Empire 15,9 están en la tabla del **16/12 10:30 BA** del calendario, mientras las fuentes y el informe previo los trataron como divulgados el 15/12. No se aceptan como sorpresa nueva del 16/12; hay error de fecha a auditar. [arb calendario 16/12, inf 15/12 §2]
- La fila Core PPI con +0,4% y 4,9% aparece como «variante sin etiqueta»; no intercambiar definiciones ni comparar con un consenso no reconciliado. [arb calendario 16/12, inf 15/12 §2]
- Census valida la variación 0,0% y revisión de octubre; el +0,7% del grupo de control citado en X no queda validado con una definición y tabla primaria en esta auditoría. [ver Census, X 16/12]
- IP y NAHB confirman dos hechos de actividad más floja; PMI compuesto 51,3 difundido en X es atribuido a S&P Global y no se usó como publicación primaria corroborada. [ver Fed/NAHB, X 16/12]
- Los 20 «publicados con consenso» del calendario mezclan 15/12 y 16/12; TIC de las 18:00 figura en la misma salida aunque la hora de generación fue 18:41 BA. La fila exige verificar fecha real del comunicado antes de usar la sorpresa −177,90 bn. [arb calendario 16/12]

### §2-B · Conflictos de calidad y de fuente

| Contradicción | Resolución para el informe |
|---|---|
| SPY/QQQ suben, HY/IG siguen abriéndose | precio ETF no invalida spread oficial; régimen de riesgo sigue rojo |
| VIX TV 23,82 hoy vs VIXCLS 25,40 obs 15/12 | horizonte distinto; contador oficial conserva 2/2 |
| MOVE TV 86,57 vs FCI «vol promedio» | serie de pantalla hoy y panel semanal obs 09/12 no se promedian |
| NBD comprador 51,59% pero 455 mínimos | componente de flujo mejora, expansión de mínimos empeora; régimen 2/5 bloqueado |
| CORI 14/14 y NBD 2/5 | CORI SPY 1W no desbloquea amplitud NYSE del protocolo |
| RRP bloqueado con REAL10 de Estado disponible | 1/3 impide atribución RRP, sin censurar REAL10 obs 15/12 |
| Gold Macro score 39 vs técnico 80 | fuentes y horizontes divergentes; 1W abierto y factores rezagados |
| BTC CMC 44.051 a 19:14 vs TV 43.838 a 18:05 | símbolo y hora distintos; precio de orden exige recotizar contrato |
| Radar OI CoinGecko 60,2 B vs CG 91,64 B | universos distintos, no sumar ni restar |
| OI BTC CG +2,27% USD vs +5,36% monedas | denominador distinto; citar solo la primera al hablar de USD |
| Coinbase Premium −0,15% y CVD spot −226 M | demanda estadounidense y ejecución no son feeds independientes de precio; apuntan en la misma dirección sin contar doble |
| Libros spot neutros/positivos vs CVD spot vendedor | profundidad pasiva no prueba compras ejecutadas |
| Radar dice The Defiant bloqueado desde octubre, pero lista titular «The Defiant» | procedencia del titular sin resolver; no extraer noticia ni señal |
| X afirma BTC ~42K, CG/CMC ~44K | X no gobierna precio, fecha o contrato |
| X atribuye Fed «subió» y posibles dos alzas 2027 | no sustituye acta FOMC; no elevar a hecho del día |
| SEC COST presenta cifras XBRL, Nasdaq `resultados.md` no vincula filings | período, definición, moneda, CIK y accession deben conciliarse antes de comparar EPS |
| Estado detecta **279 revisiones** en 34 historias vs cero el día previo | cambios existentes de NFCI/STLFSI4 principalmente; recalibración histórica sensible, no 279 datos nuevos |

- Las 279 revisiones son un hallazgo de auditoría: `estado.md` muestra 30 ejemplos y remite a `estado.json` para 279. No se recalcularon z, percentiles, gatillos o retornos históricos. [arb Estado §9 16/12]
- CoinGlass no tenía sesión activa: el campo «Liquidated in 24h» del **mapa** es null; C1 sí expuso agregado 24h. Options OI no estaba en DOM. [cg mercado/liquidaciones 16/12]
- B5 de orderflow corrigió ×10 tres valores de bid walls mediante identidad bids−asks y suma del panel; el recuento de venues 5/14, 8 y 10 no concuerda, y un muro a 744.000 es inservible como nivel operativo. [cg orderflow 16/12]
- El 8-K JPM del 15/12 se refiere a emisión cerrada de US$3 bn de notas subordinadas a 2037 y anexo legal 5.1; no es resultado trimestral ni señal de solvencia por sí mismo. [SEC filing JPM 16/12]
- El 8-K UNH de 15/12, ítem 7.01, anuncia Enterprise Summit del 16/12; el índice no muestra EX-99 de resultados. [SEC filing UNH 16/12]
- Posts de X sobre Ormuz, ataques, SPR, deuda de chips, ciberataques y probabilidades de recesión se registran como **sentimiento atribuido**; no se atribuye causalidad a precios sin corroboración. [X 16/12]

## §3 · Tableau macro — cinco piezas con gobierno

| Frente | Nivel/cambio del árbitro | z y clasificación | Observación |
|---|---|---|---|
| Crédito agregado | HY 3,91% +6 pb; IG 1,03% +2 pb | HY +0,9 ruido; IG **+1,6 candidato adverso** | 15/12 |
| Cola de crédito | CCC−BB 1.129 pb, −9 pb | −1,4 ruido de cambio; freno 0/1 | 15/12 |
| Volatilidad/cola | VIXCLS 25,40 +0,79; SKEW 135,63 −7,98 | VIX +0,4 ruido; SKEW **−2,1 candidato**, significado de cola distinto | 15/12 |
| Fondeo | SOFR 4,20% +6 pb vs EFFR 4,14% plano | SOFR **+1,6 candidato**, investigar mecanismo; no crisis demostrada | 15/12 |
| Liquidez semanal | LIQ_NETA 5.875,3 bn +101,1; TGA 867,5 bn −95,2 | +1,5 / −1,6 candidatos, misma aritmética, no fuentes independientes | 09/12 |

### §3-A · Lectura del régimen

- La señal nueva más limpia es IG +2 pb con z +1,6; acompaña aumento absoluto de BB +5, B +9 e HY +6, aunque sus z respectivos no cruzan 1,5. [arb Estado 16/12]
- CCC 13,70% −4 pb y CCC−BB 1.129 pb −9 pb no constituyen compresión de todo crédito. [arb Estado 16/12]
- HY e IG están en percentil anual 100; esos extremos de nivel no implican z de cambio grande ni máximo de ciclo. [arb Estado 16/12]
- SKEW cae 7,98 puntos con z −2,1, candidato de cambio de estructura de opciones, sin equipararlo a caída de VIX ni a dirección del Nasdaq. [arb Estado 16/12]
- SOFR +6 pb en un solo dato y EFFR estable motiva seguimiento de fondeo; el panel RRP no atribuye causas y no se inventa una. [arb Estado, pan RRP 16/12]
- DGS2 4,67% −5 pb, DGS10 4,84% −2 pb y DGS30 5,24% plano obs 15/12; todos |z|<1,5. [arb Estado 16/12]
- Curva 10Y−2Y 0,17% (+3 pb, z +1,1) y 10Y−3M 0,45% (−2 pb, z −0,4): movimientos ruido. [arb Estado 16/12]
- Breakeven 10Y 2,07% y REAL10 2,77% obs 15/12, ambos z −0,4/−0,5; no lectura inflacionaria fuerte del día. [arb Estado 16/12]
- NFCI −0,43 y STLFSI4 −0,22 obs 11/12; el histórico tuvo revisiones, por lo que la comparación con reportes anteriores requiere versión. [arb Estado §4, §9 16/12]
- RRPONTSYD 9,9 bn obs 16/12, z +1,0; LIQ_NETA espera componentes semanales consistentes. [arb Estado 16/12]
- Nasdaq Composite oficial del Estado 23.106,43 obs 15/12; no tratarlo como cierre del 16/12. [arb Estado 16/12]
- Correlación NASDAQCOM contra cambio DGS10: +0,460 (20), +0,362 (60), −0,082 (252), última fecha común 15/12. Positiva implica precio del bono en sentido inverso al índice; no hedge permanente. [arb Estado §7 16/12]
- VIX rojo 13 racimos frente a base descriptiva: media 20d −1,25% (n=13) vs base +1,02%; HY rojo 4 y CCC−BB 1 racimo no calibran. [arb Estado §8 16/12]
- IPC/empleo no publicados bajo arbitraje BLS del día; retail e IP sí se verificaron por sus organismos, sin z ni sorpresa construida. [arb calendario, ver Census/Fed 16/12]
- El 1W de MRI y CORI permanece abierto; precios y entradas del panel pueden cambiar al cierre semanal. [pan 16/12]

### §3-B · Gatillos oficiales y niveles de vigilancia

| Gatillo | Nivel/contador de Estado | Dictamen |
|---|---|---|
| HY >3,50% ×1 | 3,91%, 1/1 obs 15/12 | 🔴 encendido; distancia Estado −41 pb |
| CCC−BB ≥1.150 pb ×1 | 1.129, 0/1 obs 15/12 | apagado; distancia +21 pb |
| HY <2,80% ×2 | 3,91%, 0/2 | no; distancia −111 pb |
| CCC−BB <900 ×2 | 1.129, 0/2 | no; distancia −229 pb |
| VIX >22 ×2 | 25,40, 2/2 | 🔴 encendido |
| DGS10 >5,25% ×1 | 4,84%, 0/1 | no; distancia +41 pb |
| MOVE <100 | TV 86,57 18:05 | vigilancia favorable; no contador FRED |
| Mínimos NYSE <100 | NBD 455 parcial | no cumple; régimen 2/5 no evaluable |
| Participación 50d + comprador >50% | 50d N/A, comprador 51,59% | gatillo conjunto NO EVALUABLE |
| USDJPY 160–168 | TV 162,204, JPC 161,814 | vigilancia en ambas fotos, horas/fuentes distintas |
| JGB30 >4,00% | Estado 3,88 obs 15/12; JPC 3,784 | no; fechas y cálculo distintos |

- El freno CCC−BB apagado por segunda observación no autoriza transición mientras HY sigue rojo y VIX 2/2. [arb Estado, acta A5 16/12]
- En los seis gatillos oficiales no se predice retorno; «dispara» clasifica estado de la regla. [arb Estado 16/12]

### §3-C · Cripto condicional — radar fresco, ejecución y estructura

#### Precio, ámbito y horizonte

| Fuente/hora BA | BTC | ETH | Uso |
|---|---:|---:|---|
| TV adjunto 18:05 | 43.838,16 USDT | 1.354,11 USDT | instrumento de métricas, lectura de cierre |
| CG mercado 18:35 | 43.966,1 USD | 1.351,25 USD | foto móvil 24h, mercado |
| CG liquidaciones 18:42 | 44.005,7 USD | 1.351,62 USD | contexto mapa, no ejecución |
| Radar CMC 19:10 | 43.943,70 USD | 1.349,73 USD | series diarias, misma fuente CMC |
| Captura CMC 19:14:44 | 44.051,32 USD | 1.352,33 USD | foto más nueva, 24h móvil |

- Captura CMC: BTC −2,36%, ETH −3,32%, BNB −1,74%, SOL −2,33%, XRP −2,76% en 24h móvil; no es caída desde apertura local. [cap 16/12]
- TV RSI BTC 26,90, ETH 29,21, SOL 27,67 para su símbolo y cálculo; la sobreventa no certifica piso. [met 16/12]
- Radar top 20 por capitalización: 3 positivos, 17 negativos, con stablecoins en la muestra; no extrapolar al universo de 93 activos de la captura. [rad 16/12]
- Captura proxy 93 activos muestra extremos STRK −12,22% y PIEVERSE +7,02%, pero no conteo global de signos. Amplitud de 93 NO EVALUABLE. [cap 16/12]
- Fear & Greed CMC 4, alternative.me 6 y CG 7: definiciones separadas, todos describen miedo extremo sin promediar. [rad, cap, cg mercado 16/12]
- CoinGlass BTC dominance 54,39% 18:35; radar CMC 54,41% 19:10; no dos confirmaciones independientes. [cg mercado, rad 16/12]

#### Series del radar 19:10 BA

| Serie y muestra | Nivel y cambio | z/percentil | Uso |
|---|---|---|---|
| Altseason CMC, n72 | 65, −7 puntos | **−1,6**, pct 94 | candidato descriptivo; derivado de precio |
| L/S BTC OKX por cuentas, n77 | 2,97, +0,68 | **+1,6**, pct 83 | sesgo largo crece |
| L/S ETH OKX por cuentas, n77 | 4,11, +0,79 | **+1,5**, pct 99 | sesgo largo extremo relativo |
| OI BTC OKX, n77 | 1,4 B USD, +2,39% | +0,6 ruido, pct 4 | solo venue OKX |
| OI CoinGecko 100 mercados, n77 | 60,2 B, +1,00% | +0,4 ruido, pct 6 | ámbito distinto de CoinGlass |
| Funding BTC OKX anualizado | +10,12%, +6,07 pp | +1,2 ruido, pct 77 | mercado, no BingX propio |
| DVOL BTC cierre 15/12, n252 | 73,65, +5,38 puntos | +1,1 ruido, pct 98 | nivel de IV alto, no señal diaria |
| DOM_BTC/CAP_TOTAL CMC | 54,41% / 1,626 T | z suprimido, pct 3 (69) | falta par diario CMC comparable |

- El L/S BTC y ETH cruza |z|≥1,5, pero no prueba número de contratos largos; son ratios de **cuentas** del venue. [rad 16/12]
- DVOL vigente BTC 74,27 y ETH 79,17 son velas UTC abiertas; sus cierres del 15/12 no se reemplazan. [rad 16/12]
- Fear/altseason/RSI comparten precio subyacente; posicionamiento y opciones añaden ámbitos distintos, sin convertirlos en votos iguales. [rad 16/12]
- La captura llamada `coinglass.md` del radar es **CMC + OKX**, top 10 sin stablecoins: OI suma 2,86 B y RSI medio 42,34, no CoinGlass All ni total global. [cap 16/12]

#### ETF, liquidaciones, OI y carry

| Métrica CoinGlass | Ventana/fecha | Resultado | Restricción |
|---|---|---|---|
| ETF BTC spot | último publicado 15/12 | **−5.490 BTC**, IBIT −3.080 | 16/12 no publicado; seis de nueve filas diarias válidas negativas |
| Coinbase Premium | 18:38 | −0,15%, pct 19,73, z −0,94, 84 días negativos reportados | racha del proveedor, no comprobación independiente día por día |
| OI agregado | 24h móvil | 91,64 B USD, +0,60% | incluye universo más amplio que radar |
| OI BTC | 24h móvil | 35,63 B USD, +2,27% | cambio USD, no +5,36% en monedas |
| Volumen futuros/spot | 24h móvil | 188,16 B −4,38% / 17,49 B −11,10% | actividad, no dirección neta |
| Liquidaciones 24h | 18:42 | 513,82 M, 377,66 M largos (73,5%) | ventana móvil, no pérdida diaria discreta |
| Liquidaciones 12h/4h/1h | solapadas | 339,37 / 72,55 / 7,31 M | 4h 85,3% shorts; 1h 79,8% shorts |
| Funding CG BTC | 18:35 | +0,0083% | no costo BingX de usuario |

- La última hora equivale a 1,42% de 24h frente a 4,17% uniforme; evidencia de **desaceleración** de liquidaciones, no «ola terminada» demostrada. [cg liquidaciones 16/12]
- Frente al acta A8, 24h baja de 720,66 a 513,82 M y 1h de 8,39 a 7,31 M; ventanas móviles solapadas y mediciones con otro corte. [acta A8, cg liquidaciones 16/12]
- En 24h siguen dominando liquidaciones de largos; en 4h y 1h dominan cortos, coherente con squeeze/rebote local pero no prueba de suelo. [cg liquidaciones 16/12]
- La mayor orden registrada: 32,62 M USD long BTC en Bitget a 43.079; el agregado no entra al top 50 cuyo piso es 1,14 B. [cg liquidaciones 16/12]
- El mapa Model 1 Binance muestra 661,4 M abiertos: 55% shorts sobre precio, 45% longs debajo; nivel short a +0,96% y long a −3,32% desde su propia captura. [cg liquidaciones 16/12]
- Vista 3D/1m tiene zona short 44.426–44.979 y long 42.244,6–42.490,4; modelos y supuestos no se fusionan. [cg liquidaciones 16/12]
- CLLD giró a «bullish» 18:17 UTC, pero el propio sitio lo describe como contemporáneo al precio y sin ventaja fiable; no es objetivo ni invalidación. [cg liquidaciones 16/12]
- Mapa «Liquidated in 24h» bloqueado por sesión cerrada no se rellena usando C1 como si fuera el mismo panel. [cg liquidaciones 16/12]

#### Ejecución spot contra derivados

| Vista CVD BTC | Ventana UTC explícita | Perp | Spot | Lectura |
|---|---|---:|---:|---|
| 15m | 15/12 00:15 → 16/12 21:30 (~45h) | −48,19 M | **−226,0 M** | ambos vendedores |
| 1h | 09/12 08:00 → 16/12 21:00 (~7,5d) | +22,41 M | **−683,9 M** | perp comprador, spot vendedor |
| 4h | 16/11 16:00 → 16/12 20:00 (~30d) | −11,16 B | **−1,51 B** | ambos vendedores |

- Los rótulos 15m/1h/4h son granularidad de barra, **no** duración total del CVD; no comparar magnitudes sin normalizar ventanas y ámbitos. [cg orderflow 16/12]
- Coinbase Spot contribuye −189,2 M a 45h, −423,7 M a 7,5d y −1,28 B a 30d; son ventanas solapadas, no tres flujos sumables. [cg orderflow 16/12]
- Footprint Binance Perp 15m 18:30 BA aún en formación: delta +141 y POC 44.000; su señal «trapped shorts» tenía tres horas, contexto local. [cg orderflow 16/12]
- Footprint 4H abierto: delta actual +42,2 y `in view` +3,2K, con OI de la barra −959; no equivale a OI agregado 24h de CG. [cg orderflow 16/12]
- Libros ±1%: futuros agregados +2,5% bid, spot agregado +0,1%, Coinbase Spot +9,4%, Binance Perp −10,3%; son órdenes pasivas movibles. [cg orderflow 16/12]
- Binance Perp cambió de +13,8% a −10,3% en cinco minutos y spot agregado de −14,5% a +0,1%; no sostener tesis de absorción estable. [cg orderflow 16/12]
- El libro agregado B4 usa ±0,5% y 6/27 mercados, imbalance +6,0%; no es promedio de las cuatro vistas ±1%. [cg orderflow 16/12]
- B5 muestra 888 muros abiertos y 614 colocados en última hora, cero cancelados según panel, pero selección de venues incompatible; no elevar el cero a ausencia universal de cancelación. [cg orderflow 16/12]
- El spot ejecutado sigue negativo en las ventanas disponibles y ETF publicado negativo: la condición de reentrada del acta A7 continúa sin cumplirse. [acta A7, cg 16/12]

#### On-chain, observación 15/12

- Addresses in Loss 26,83 M, pct 100 de la historia mostrada, +1,40% 1d; Addresses in Profit 53,09%, pct 1 de cuatro años. Miden conjuntos relacionados, no dos confirmaciones independientes. [cg onchain 16/12]
- Active Addresses 697.457 (+22,10% 30d) y New Addresses 335.311 (+24,91% 30d): actividad de direcciones, no usuarios únicos. [cg onchain 16/12]
- Accumulation Balance 2,094 M BTC (+5,92% 30d) se define por cohortes de direcciones; su aumento no prueba compras netas ejecutadas hoy ni identifica compradores. [cg onchain 16/12]
- Highly Liquid Supply 4,302 M BTC, pct 99 cuatro años, coexistiendo con balance de acumulación alto: poblaciones diferentes, sin suma ni causalidad inmediata. [cg onchain 16/12]
- Depósitos de direcciones 50.797, pct 2 cuatro años; retiros 50.296, pct 76. Conteo de direcciones no equivale a volumen ni a intención de venta. [cg onchain 16/12]
- Supply Last Active 1y+ 63,85%, −2,83% en 7d; no concluir que tenedores de largo plazo «no distribuyen» sin valores de transferencia. [cg onchain 16/12]

### §3-D · SEC EDGAR condicional

- Monitor COMPLETO, 33/33, una novedad: COST 10-Q accession `0000909832-26-000185`, período 22/11/2026, aceptado 16/12 18:38 BA. [arb SEC 16/12]
- El monitor extrae ingresos 75.767 M USD vs 67.307 M comparativo del **mismo filing**, +12,57%; beneficio neto 2.514 M vs 2.001 M, +25,64%; no son sorpresas frente a consenso. [arb SEC 16/12]
- JPM 8-K reciente: US$3.000 M de notas subordinadas y opinión legal anexa; UNH 8-K: Enterprise Summit. Ninguno acredita EPS del calendario Nasdaq. [SEC JPM/UNH 16/12]
- Prioridad ALTA ordena lectura de COST, no estima reacción de mercado; XBRL comparativo puede estar reexpresado. [arb SEC 16/12]

## §4 · Paneles, cambios y frescura

### §4-A · Amplitud, volatilidad, Japón y oro

| Panel | Lectura nueva | Delta respecto de acta | Calidad |
|---|---|---|---|
| NBD SPY 1W | DATOS INSUFICIENTES 2/5 | comprador 24,44→51,59%; mínimos 387→455 | no evaluable, 50d/200d N/A |
| VOL SPY 1D | ELEVATED 59/100, 7/7; VIX 23,77, MOVE 86,57 | VIX/MOVE bajan en pantalla | foto TV, no contador oficial |
| VOL cripto | BVIV 81,97 pct 98, EXTREME | mayor tensión IV pese a calma MOVE | distinto de DVOL Deribit |
| Gold Macro XAU 1W | score 39 bajista, técnico 80 alcista, breadth 5/5 | oro TV −1,30% hoy | Data as of 12/12; WALCL 07/12 |
| JPC USDJPY 1D | PRESIÓN EN FX, coherencia alta | JGB30 3,784; USDJPY 161,814 en panel | sin gatillo JGB30 >4 |

- NBD rotula un «deterioro amplio» previo y reclasifica a datos insuficientes; esa etiqueta histórica no supera el bloqueo actual. [pan mercado 16/12]
- Volumen comprador 51,59% es neutral según panel, no «90% day»; 14 máximos contra 455 mínimos sigue adverso. [pan mercado 16/12]
- McClellan −105,81 es parcial; faltan A/D y participación comparable. No usar RSP o CORI para cubrirlo. [pan mercado 16/12]
- VIX pantalla cae 1,63 puntos hasta 23,77; índice de Estado 25,40 observa el 15/12. La fecha manda el contador. [pan mercado, arb Estado 16/12]
- JPC JGB30 3,784 vs Estado 3,88 obs 15/12: fuentes y fechas distintas; ambos debajo de 4%. [pan mercado, arb Estado 16/12]
- Gold Macro contiene aviso «divergencia» y línea «sin divergencias notables» a la vez; conservar contradicción, no promediar. [pan mercado 16/12]

### §4-B · MRI, FCI, DXY, Risk Learning, CORI, RRP

| Panel | Corte/estado | Señal utilizable y límite |
|---|---|---|
| MRI SPY 1W | SLOWDOWN, EMA3 −40,7, conf 93,3%, amplitud 1/5 | semana abierta; datos propios en capas con rezagos |
| FCI SPY 1W | −1,45, pct 11, restrictivo | Data as of **09/12**; no cambio nuevo del 16 |
| DXY Narrator SPY 1D | +1,77σ significativo, dato 15/12 | contraste con DXY TV +0,73% hoy, no z de Estado |
| Risk Learning SPY 1W | STRESSED 23,8, WIP; crédito 9,2, liquidez 3,8 | snapshot semanal aún no integra HY/IG/SOFR recientes |
| CORI SPY 1W | cierre 11/12 41,3 NORMAL; vivo 47,2 provisional | 14/14 propios; no gatillo NBD ni señal de compra |
| RRP SPY 1D | solo panel 1/3, datos atrasados | atribución 10Y congelada; no rellenar |

- MRI raw y EMA marcan desaceleración, pero un score de semana abierta puede cambiar hasta el cierre; «HEALTHY» describe salud del modelo, no la economía. [pan régimen 16/12]
- FCI declara fuentes LIVE con `Data as of 09/12`; el adjetivo LIVE no actualiza el período. [pan régimen 16/12]
- DXY Narrator sitúa índice 1,77σ sobre media 252, con VIX 25,39 del 15/12; los setups FX de R/R 1,5:1 del propio panel no cumplen el mínimo 2:1 de este plan. [pan régimen 16/12]
- Risk Learning marca 3 fuentes mixtas HY, IG y SOFR que siguen en snapshot 1W anterior; su transmisión 100 no prueba ausencia de riesgo sistémico. [pan riesgo 16/12]
- CORI sentimiento 38 y breadth 100 en tabla; narrativa 50/38 incompatible; usar cierre 41,3 y vivo 47,2 solo con ese conflicto declarado. [pan riesgo 16/12]
- RRP tiene real 10Y 2,78 y breakeven 10Y 2,08 en su propio corte; ninguna diferencia mecánica 0,00 pb autoriza atribución congelada. [pan riesgo 16/12]

### §4-C · Transmisión por precio y volumen TV 18:05

| Instrumento | Último | Variación | Vol/Prom10 | Lectura limitada |
|---|---:|---:|---:|---|
| SPY | 696,10 | +1,09% | 1,05× | rebote índice ETF |
| QQQ | 638,85 | +1,97% | 0,95× | liderazgo tecnología |
| RSP | 208,94 | +0,72% | 0,99× | equiponderado rezaga QQQ |
| IWM | 258,53 | +0,76% | 1,08× | small cap positiva, menor que QQQ |
| XLK | 156,50 | +2,96% | 1,02× | concentración sector tech |
| XLP | 87,69 | −0,24% | 1,04× | defensivo rezaga |
| XLF | 53,16 | +0,66% | 1,07× | positivo pese a spread oficial adverso |
| DRAM | 41,40 | +7,53% | 0,93× | semis, no definición de amplitud |
| NCLD | 11,27 | +8,57% | 2,00× | nube, ETF temático |
| TLT / IEF | 81,64 / 91,81 | −0,84% / −0,39% | 1,23× / 0,92× | duración pierde en rebote |
| HYG / SHY | 76,09 / 81,49 | +0,03% / −0,01% | 0,96× / 0,90× | precios ETF no sustituyen OAS |
| DXY / USDJPY | 106,586 / 162,204 | +0,73% / +0,24% | — / 0,67× | dólar firme, FX en vigilancia |
| XAUUSD / SI1! | 3.655,485 / 42,515 | −1,30% / −1,89% | 0,70× / 0,64× | refugio de ayer no persiste hoy |
| MSTR / COIN | 53,68 / 86,58 | −5,43% / −4,12% | 0,87× / 0,70× | compañías, no spot BTC |

- EWY +3,47% y EWT +6,20% siguen a caídas inusuales del 15/12; sin ajuste corporativo corroborado no se deriva retorno acumulado ni causa. [met 15–16/12]
- El avance de QQQ sobre RSP y XLP muestra dispersión de ETFs; NBD no permite certificar breadth NYSE. [met, pan 16/12]

## §5 · Delta respecto del acta y scorecard

| Sección del acta | Cambio observable 16/12 | Decisión sobre tesis |
|---|---|---|
| A1 cobertura | décima sesión anterior pasa a once con hoy; no se reparan huecos 30/11–01/12 | racha total sigue desconocida |
| A2 crédito | cola sigue bajo 1.150, HY/IG suben otra observación | no reparar riesgo agregado |
| A3 vector | un día de rebote equity, VIX TV baja, mínimos NYSE empeoran | no segunda sesión de alivio general |
| A4 T1 | HY 3,91, IG 1,03, CCC−BB 1.129 | tesis de freno agregado sigue activa; cola sola es excepción |
| A4 T2 | MOVE 86,57, NBD 2/5, mínimos 455 | sin breadth válida, no evaluar éxito |
| A4 T3 | liquidación short 1/4h, CVD spot y ETF siguen negativos | vulnerabilidad no falsada; ritmo de purga se enfría |
| A4 T4 | XLK +2,96 vs XLP −0,24 | dispersión visible; criterio predictivo aún inconcluso |
| A4 T5 | retail 0,0 e IP −0,1; bonos TV caen, breakeven oficial obs 15/12 | contradicción parcial, faltan empleo y reacción alineada |
| A4 T6 | ya falsada; dólar sube y oro/duración caen hoy | no reabrir por una rueda |
| A7 Plan A | caja 75/IEF-TLT 15/RSP 10/defensivos 0 | mantener modelo; cobertura perdió hoy pero crédito no reparó |
| A7 Plan B | spot ejecutado sigue vendedor y ETF publicado −5.490 BTC | mantener 0% riesgo nuevo |

### §5-A · Pre-registros cerrados y pendientes

| Pre-registro del 15/12 | Evidencia de 16/12 | Calificación |
|---|---|---|
| siguiente ICE: ¿reparación conjunta? | HY/IG amplían, CCC−BB contrae | FALLA para reparación |
| retail 16/12 y definición | Census 0,0% y revisión octubre +0,3% | publicación verificada; calendario la omite |
| ETF 15/12 | −5.490 BTC publicado | FALLA para reentrada |
| CVD spot válido | 15m/1h/4h negativos, ventanas explícitas | FALLA para reentrada |
| amplitud y volumen | comprador 51,59, mínimos 455, participación N/A | conjunto NO EVALUABLE |
| Japón/carry | USDJPY en banda, JGB30 debajo de 4 | vigilancia, BOJ pendiente |
| MU consenso y definición | 38,22 USD sigue atípico, no corroborado | PENDIENTE |

- No se computa tasa de acierto: cada fila es una prueba diferente y las ventanas se solapan. [acta A6, arb, cg, pan 16/12]

## §6 · Semáforo por frente

**🔴 ROJO PROFUNDO ↓ — TABLERO INCOMPLETO.** El vector general no gira por un rebote de una sesión; NBD y RRP son dos frentes NO MEDIBLES. El color define régimen y despliegue de riesgo, no dirección esperada del próximo precio. [acta A3/A5, arb, pan 16/12]

| Frente | Color/vector | Evidencia | Falsador de mejora / deterioro |
|---|---|---|---|
| Crédito | 🔴 ↓, cola parcial ↑ | HY/IG amplían, CCC−BB <1.150 | mejora: ambos frenos apagados dos observaciones; deterioro: cola vuelve ≥1.150 y HY persiste |
| Volatilidad | 🔴 ↓ bajo presión | VIX oficial 2/2, MOVE TV <100 | mejora: VIX sale rama roja con MOVE calmo; deterioro: MOVE >105 y VIX alto |
| Equity | 🔴 ↓ bajo presión | QQQ/RSP rebotan, 455 mínimos | mejora: NBD válido, participación y comprador >50; deterioro: mínimos se expanden con cobertura válida |
| Fondeo | 🟡 → vigilancia | SOFR z +1,6, EFFR plano | mejora: spread normaliza; deterioro: persistencia corroborada con estrés de financiación |
| Duración | 🟡 → | IEF/TLT bajan hoy, correlación positiva previa | mejora: cubre en estrés durante dos horizontes; deterioro: acciones/bonos caen juntos repetidamente |
| Dólar/Japón | 🟡 → | USDJPY 160–168, JGB30 <4 | mejora: presión FX cede sin estrés; deterioro: salto confirmado FX/JGB y transmisión |
| Oro | 🟡 → | técnico semanal fuerte, precio de hoy baja | mejora: macro confirma breadth; deterioro: pierde breadth/técnico más allá de un día |
| BTC/cripto | 🔴 ↓ | spot CVD y ETF adversos, largos OKX crecientes | mejora: spot y ETF publicados positivos con sesgo largo menor; deterioro: ventas spot aceleran con nuevo desapalancamiento |

- La racha de cierres del color solo puede citar fechas documentadas 02–16/12 con huecos previos; no inventar contador desde noviembre. [acta A1/A3 16/12]
- Las dos ausencias NBD/RRP no se puntúan como neutras ni rojas por sustitución de ETF o REAL10. [pan 16/12]

## §7 · Dónde sí/no, foco 24–72 horas y escenarios 2–6 semanas

**Sí para vigilancia:** caja remunerada/corta en moneda elegida, crédito IG/HY, RSP frente a QQQ, estructura de duración y divergencia entre flujo spot BTC y liquidaciones de shorts. [acta A7, arb, met, cg 16/12]
**No para abrir riesgo nuevo:** HY por su rebote de precio, small caps o semis con apalancamiento por un día, BTC largo por mapa de liquidaciones, BTC corto persiguiendo una purga que ahora liquida shorts. [juicio, arb, cg 16/12]

| Próximo evento, BA | Fuente/corte | Qué invalidaría la lectura actual |
|---|---|---|
| 17/12 10:15/10:45 | calendario, BCE tasa/comunicado/rueda | decisión y guía primaria vs consenso 2,90%, FX y bonos |
| 17/12 10:30 | calendario, Philly Fed | actividad regional y consenso 12,3, definición exacta |
| 17/12 tras cierre | Nasdaq agenda Micron, Nike | filings y consenso comparable; MU 38,22 requiere auditoría antes de sorpresa |
| 18/12 00:30/03:30 | calendario, BOJ tasa/rueda | tasa decidida, JGB30 y USDJPY en secuencia |
| siguiente Estado | FRED/Estado | HY/IG, SOFR y VIX oficiales; revisiones 279 y sus efectos |
| siguiente ETF/CG | CoinGlass | si fila 16/12 publica, magnitud y signo; CVD spot ejecutado |
| próxima NBD/RRP | paneles | cobertura 50d/200d y atribución RRP, sin backfill |

| Escenario subjetivo 2–6 semanas | Peso | Condiciones de validación | Falsador observable |
|---|---:|---|---|
| A: deterioro con rebotes estrechos | **55%** | HY/IG adversos, VIX oficial rojo, breadth incompleta/adversa, BTC spot vendedor | compresión oficial conjunta y recuperación amplia con datos válidos |
| B: rango frágil, alivio táctico | **35%** | cola bajo umbral, MOVE bajo 100, equity rebota sin reparación crediticia | cola se reactiva o amplitud y crédito giran de modo conjunto |
| C: reparación ordenada | **10%** | HY/cola apagan frenos, NBD vuelve medible, VIX normaliza, spot+ETF confirman | HY rojo persiste o spot ejecutado vuelve a vender |

- Pesos suman 100%; frente a 60/30/10 del acta A6, se trasladan cinco puntos de deterioro a rango por el rebote de equity y la descompresión de liquidaciones, **no** por reparación de crédito. [acta A6, juicio 16/12]
- Son probabilidades de mesa, no estimaciones calibradas ni resultados derivados de los pocos racimos de Estado. [arb §8, juicio 16/12]
- El evento BOJ y emisiones de resultado pueden mover regímenes por información nueva; ninguna rama implica una orden anticipada. [arb calendario/resultados 16/12]

## §8 · Plan moderado — asignación modelo

| Bloque | Ayer modelo | Hoy modelo | Acción explícita |
|---|---:|---:|---|
| Cash / renta fija muy corta | 75% | **75%** | mantener; opcionalidad ante HY/VIX y cobertura incompleta |
| IEF/TLT | 15% | **15%** | mantener sin ampliar; cobertura no funcionó en rebote de hoy |
| RSP | 10% | **10%** | mantener, no elevar beta mientras crédito y NBD no reparan |
| Defensivos adicionales | 0% | **0%** | mantener cerrados desde 09/12 |
| Total | 100% | **100%** | asignación hipotética, tenencias reales desconocidas |

- El cash tiene carry dependiente de divisa, vehículo y costos reales; SOFR/EFFR no son rendimiento garantizado del usuario. [arb Estado, acta A7 16/12]
- La subas de SPY/RSP no activan entrada adicional: criterio previo de compresión crediticia oficial o NBD medible con volumen comprador persiste. [acta A7, arb/pan 16/12]
- IEF/TLT: repartir internamente no fue especificado; la invalidación de la tesis de cobertura es caída conjunta de acciones y precio del bono de forma persistente. [acta A7, met 16/12]
- RSP: invalidación operativa necesita entrada y estructura de precio contemporáneas; macro no es stop técnico. [acta A7, met 16/12]
- Presupuesto de pérdida B: tres stops consecutivos, cada uno ≤B/3 incluidos comisiones y deslizamiento. Tamaño máximo = (B/3)/(distancia relativa al stop + fricciones), sujeto a concentración. [acta A7]
- Exigir R/R neto ≥2:1 con entrada, stop anterior a la orden y objetivo independiente. Sin esos datos, tamaño nuevo cero y R/R N/D. [acta A7]
- La correlación +0,460 entre acciones y rendimiento a 20 pares no fija ganancia de IEF/TLT; duración, cupón y carry requieren instrumento y precio operativos. [arb Estado §7, met 16/12]

## §9 · Plan arriesgado — BTC, alts y beta

| Rama | Peso nuevo | Invalidación previa y requisito de activación |
|---|---:|---|
| BTC largo | **0%** | CVD spot ejecutado positivo en vistas comparables, ETF publicado no adverso, ratio largo menor; stop bajo pivote recotizado |
| BTC corto | **0%** | ruptura o pullback fallido confirmado, stop sobre pivote; squeeze de shorts actual impide perseguir caída |
| ETH/SOL y alts | **0%** | flujo spot propio, liquidez y BTC estable, sin selección por ranking de top 10 |
| Beta tech/crédito | **0%** | spreads oficiales y resultados reconciliados; sin confundir tokenizadas con acciones |

- El largo previo continúa cancelado y no se afirma que la posición spot personal del usuario haya sido vendida. No se observan saldos ni operaciones reales. [acta A7, cg 16/12]
- Precio TV BTCUSDT 43.838,16 a 18:05 y captura CMC BTC 44.051,32 a 19:14; ambos son <3h al corte, pero **ninguno es una recotización de BingX ni define pivote/stop**. [met, cap 16/12]
- Una operación hipotética exige volver a leer el contrato y pivote dentro de tres horas de ejecutarla; vencimiento de la referencia TV ~21:05 BA, CMC ~22:14:44 BA, sin sustituir precio de venue. [acta A7, met/cap 16/12]
- Funding BingX BTC vigente +0,0093% cada 8h, último cobrado +0,0065%, anualizado 30d **+5,2%**; positivo: largo paga corto. [arb Estado §5 16/12]
- ETH BingX vigente +0,0004% cada 8h, último +0,0045%, anualizado 30d **+4,8%**. [arb Estado §5 16/12]
- Estimación lineal 1x a ritmo anual 30d constante para 2–6 semanas: BTC ~0,20–0,60% nominal; ETH ~0,18–0,55%, antes de fees/slippage. Es ilustración del carry, no predicción. [arb Estado, estimación 16/12]
- Funding de CoinGlass +0,0083% y OKX +0,0092% no remplazan el costo propio de BingX. [arb, cg, rad 16/12]
- El mapa concentra shorts encima y longs debajo, pero no da probabilidad, objetivo ni invalidación de una orden. [cg liquidaciones 16/12]
- CVD spot negativo y L/S cuentas OKX en aumento impiden el largo; el squeeze reciente impide un corto sin confirmación posterior. [cg orderflow/liquidaciones, rad 16/12]
- R/R objetivo ≥2 neto, pérdida ≤B/3 por stop y tres stops sostenibles; sin pivote, coste y capital, R/R N/D y tamaño cero. [acta A7, juicio 16/12]

## §10 · Gaps y propuestas pendientes

| Brecha | Estado al corte | Siguiente control sin cambiar reglas |
|---|---|---|
| Calendario PPI/Empire | fechas mal ubicadas 16/12 | comparar timestamp primario y zona horaria del feed; corregir importador |
| Retail/IP/NAHB | faltan del calendario | extender cobertura con Census, Fed y NAHB sin introducir consenso inventado |
| TIC y API crudo | filas posteriores/mezcladas | verificar publicación primaria y hora antes de sorpresa |
| Revisiones Estado | 279 en 34 historias | inspeccionar `estado.json`, tipo de revisión NFCI/STLFSI4 y efecto versionado |
| Cron FRED | YAML tercera ventana 22:41 UTC vs instrucción 19:41 | acordar horario efectivo y actualizar contrato |
| Sync del proyecto | lectura GitHub sí, Sync ChatGPT no probado | verificar selección de archivos después de nueva publicación |
| NBD | 2/5, 50d/200d N/A | recuperar feed genuino; no imputar amplitud desde CORI/RSP |
| RRP | panel 1/3, atribución congelada | esperar data quality; REAL10 oficial sigue usable por separado |
| FCI y Gold Macro | obs 09/12 y 12/12 respectivamente | etiquetar rezago/1W abierto en UI |
| Risk Learning | tres feeds diario más nuevo que snapshot 1W | reevaluar al cierre semanal, no recomputar score |
| CORI | tabla/narrativa de categorías difieren | arreglar texto del indicador, sin restaurar umbral viejo 40% |
| CoinGlass sesión | C2 `Liquidated in 24h` null, Options OI N/D | usuario reanuda sesión antes de próxima captura si quiere esos campos |
| ETF 16/12 | fila sin publicar | releer siguiente sesión, no tratar cero como flujo |
| Orderflow B5 | ceros corregidos, venues 5/14 vs 8 vs 10 | auditar DOM y denominador; no usar 744.000 como muro cercano |
| On-chain | observación 15/12, direcciones ≠ usuarios/volumen | mantener latencia y evitar causalidad de compra/venta |
| Radar titulares | Defiant listado pese a aviso de bloqueo | auditar proveedor real del titular y fecha |
| COST | cifras SEC, sin consenso ni EPS vinculado | conciliar CIK/período/moneda/definición/accession si se desea sorpresa |
| MU | consenso Nasdaq 38,22 vs año anterior 4,61, atípico | confirmar EPS comparable antes del 17/12 post-cierre |
| X geopolítico/IA | claims repetidos no primarios | atribuir sentimiento, verificar por organismos antes de precio |
| Ken French | octubre, sin novedad, SHA bytes no recalculado | leer nuevo snapshot solo ante mes/revisión/investigación |
| Polymarket/Kalshi | sin archivo de probabilidades/volumen | excluir; <US$50.000 sería ruido aun con dato |
| Portfolio y licencias | capital/entradas desconocidos; ICE/CG propietarios | dimensionar solo con B verificado; revisar licencia antes de publicar extracto |

- No se activan propuestas como regla nueva: cualquier cambio de umbral debe registrarse en §10 con evidencia y aprobación del proceso, no en el semáforo del mismo día. [acta A9, juicio 16/12]
- La validación Ken French point-in-time exige disponibilidad fechada, retornos totales alineados, RF, costos y muestra fuera de período; cambio CRSP FIZ→CIZ desde 2025 no se borra. [contrato Ken, acta A9]

## §11 · Veredicto interpretativo

La sesión muestra **precio fuerte con crédito débil**. El rebote tecnológico y la caída de MOVE alivian la presión visible, pero el encarecimiento oficial de HY/IG y el VIX aún activo impiden interpretar una reparación general. La liquidez semanal favorable está fechada el 09/12; el movimiento de SOFR merece observación propia. BTC reúne dolor de precio y un rebote local que liquida cortos, mientras el spot ejecutado, ETF y sesgo largo de OKX no sostienen una reentrada. El progreso decisivo sería ver una observación de crédito que confirme alivio amplio junto a amplitud NYSE medible, seguida por flujo spot cripto comparable. Hasta entonces, preservar capacidad de actuar vale más que anticipar un giro. [arb, met, pan, cg, rad 16/12; acta A2–A7]

### Fuentes reproducibles y límites de redistribución

- Árbitro: [Estado](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/estado.md), [FRED README](https://github.com/Ragnarok5155/fred-arbitro/blob/main/README.md), [calendario](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md), [resultados](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/resultados.md), [SEC monitor](https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/estado/ultimo.md). [arb 16/12]
- Cripto: [radar](https://github.com/Ragnarok5155/cripto-radar/blob/main/ULTIMO.md), [captura](https://github.com/Ragnarok5155/cripto-radar/blob/main/CAPTURA_18_ULTIMA.md), [Ken French puntero](https://github.com/Ragnarok5155/ken-french-arbitro/blob/main/estado/current.json) y [snapshot mensual](https://github.com/Ragnarok5155/ken-french-arbitro/blob/main/data/snapshots/2026-12-15T113349Z-dab3eb2d7031e98fb54e/ultimo.md). [arb 16/12]
- Organismos: [Census retail](https://www.census.gov/retail/sales.html?release=CB26-203), [Fed G.17](https://www.federalreserve.gov/releases/g17/20261216/default.htm), [NAHB](https://www.nahb.org/news-and-economics/press-releases/2026/12/housing-market-in-deep-freeze-as-2027-approaches), [SEC COST](https://www.sec.gov/Archives/edgar/data/909832/000090983226000185/0000909832-26-000185-index.htm), [JPM](https://www.sec.gov/Archives/edgar/data/19617/000119312526497514/d167159d8k.htm), [UNH](https://www.sec.gov/Archives/edgar/data/731766/000073176626000288/0000731766-26-000288-index.htm). [ver 16/12]
- Cuatro archivos CoinGlass del adjunto son capturas privadas, no feeds oficiales gratuitos; revisar licencias de CG e ICE antes de publicar cifras, tablas o un extracto. [cg, arb 16/12]
