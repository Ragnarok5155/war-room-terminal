# DAILY MARKET WAR ROOM — 11/12/2026

**Corte del informe:** viernes 11/12/2026, después del cierre de EE. UU. (Buenos Aires, UTC−3). **Horizonte:** semanas a meses; niveles tácticos sujetos a recotización. **Antecedente:** [ACTA_SEMANAL_11dic2026.md](https://chatgpt.com/library?file_id=libfile_ac14643960488191872acfb08b033e37&account_id=personal), cerrada antes de los insumos de hoy. Los diez archivos de `war room / 11-12-26` fueron leídos. Las cifras de mercado son fotografías con horas distintas, no una cinta simultánea.

## §0 · Resumen ejecutivo

**🔴 Rojo profundo, vector ↓.** El rebote tecnológico y el descenso del VIX del viernes no neutralizan el crédito: HY OAS oficial subió a **3,76%** y CCC−BB a **1.154 pb**, ambos frenos activos. La amplitud NYSE sigue sin cobertura suficiente, aunque 254 mínimos frente a 14 máximos muestran deterioro. BTC ronda **US$46,7 mil** en la captura CoinGlass, con miedo extremo, salida ETF del último día publicado y purga de largos; la absorción no tiene CVD spot con ventana válida. Liquidez neta semanal mejoró, pero no demuestra transmisión a crédito ni demanda spot. Plan A conserva defensa y evita nuevas compras de beta; Plan B permanece apagado. Se requiere precio fresco y confirmación de crédito/flujo antes de ejecutar.

## §1 · Inventario, actualización y frescura

| Sello | Corrida manual y resultado | Archivo/commit comprobado | Hora real / alcance |
|---|---|---|---|
| Radar diario | [#153](https://github.com/Ragnarok5155/cripto-radar/actions/runs/48886083560), éxito | [ULTIMO.md](https://github.com/Ragnarok5155/cripto-radar/blob/main/ULTIMO.md), [`dfd2a42`](https://github.com/Ragnarok5155/cripto-radar/commit/dfd2a42e55da04496a2b9527bc0936c28ae98934) | Datos 19:08 BA; commit 19:08:58 BA; 72 días de serie. |
| Captura cripto 18:00 AR | [#37](https://github.com/Ragnarok5155/cripto-radar/actions/runs/48886137973), éxito | [CAPTURA_18_ULTIMA.md](https://github.com/Ragnarok5155/cripto-radar/blob/main/CAPTURA_18_ULTIMA.md), [`23e083f`](https://github.com/Ragnarok5155/cripto-radar/commit/23e083f6c0d97f8440913e83bfe4bc6cfd15e1a8) | **Hora real 19:08:55 BA**, 0 errores; el nombre «18:00» no es la extracción. |
| FRED arbitro | [#177](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/48886227917), éxito | [`a25bd5d`](https://github.com/Ragnarok5155/fred-arbitro/commit/a25bd5d9b44fb3349f53701715322cfad9ebf8a2) | Verificación 19:09:26 BA; commit 19:09:41. |
| SEC EDGAR monitor | [#37](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/48886268432), éxito | [ultimo.md](https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/estado/ultimo.md), [`cff317a`](https://github.com/Ragnarok5155/fred-arbitro/commit/cff317a7adb76d0a060f5fc70b2d5d4fb37560a2) | Consulta 19:09:43 BA; commit 19:09:57; 33/33, 0 fallos, vigente hasta 12/12 13:09:43 BA. |
| Estado | [#119](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/48888707577), éxito, 2m09s | [estado.md](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/estado.md), [calendario.md](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md), [resultados.md](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/resultados.md); [`0863a17`](https://github.com/Ragnarok5155/fred-arbitro/commit/0863a175224b3e41386c90c415421b256b8a3a72) | Estado 19:24:52, calendario 19:25:22, resultados 19:26:48 BA; commit 19:26 BA. [fallos.txt](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/fallos.txt) vacío. |

Las corridas de Estado #117 y #118 fallaron por un marcador `-` de BLS. Con la excepción aprobada se corrigió la lectura y se agregó una prueba de vigencia mensual; commits [`a79dcec`](https://github.com/Ragnarok5155/fred-arbitro/commit/a79dceceefb30ae33d6351a6909808a840966bbe) y [`a1d879f`](https://github.com/Ragnarok5155/fred-arbitro/commit/a1d879f06cfaf6ac2d59a98eca87107ede341abb). Tres pruebas locales pasaron y #119 publicó las siete salidas sin fallos. No se modificaron configuraciones. La hora de publicación de cada dato económico se separa de la de extracción.

| Insumo del día en Drive | Ventana de captura BA | Uso y límite |
|---|---|---|
| `metricas_2026-12-11.md` | 18:08 | 94 símbolos; 22 sin técnicos. Cierres de acciones, precios cripto de esa foto. |
| `mercado_2026-12-11.md`, `riesgo-credito_2026-12-11.md`, `regimen-macro_2026-12-11.md` | 18:22 | Paneles TradingView; semanal WIP y rezagos internos señalados por cada panel. |
| `coinglass-mercado_2026-12-11.md` | 18:36–18:38 | Precio, ETF, OI, sentimiento; ETF 11/12 sin fila publicada. |
| `coinglass-orderflow_2026-12-11.md` | 18:39–18:43 | Footprint y libros; CVD 15m/1h sin ventana válida, 4h vacío. |
| `coinglass-liquidaciones_2026-12-11.md` | 18:44–18:46 | Barridos y mapas, con niveles dinámicos. |
| `coinglass-onchain_2026-12-11.md` | 18:46–18:48 | Diez paneles íntegros; observación on-chain **10/12**. |
| Dos documentos X (análisis y posts) | hasta ~18:00 | Narrativa atribuida, no árbitro de precios o publicaciones. |

## §2 · Arbitraje web, error y jerarquía

1. El [comunicado BLS del CPI de noviembre](https://www.bls.gov/news.release/cpi.htm) confirma **publicación el jueves 10/12 a las 08:30 ET**: general −0,1% m/m y 3,7% a/a; núcleo +0,2% y 2,9%. El árbitro BLS del repositorio valida **las cifras y período 2026-11**, pero `calendario.md` asigna sus filas Nasdaq al **11/12 10:30 BA**. **La fecha de esa fila está desplazada; no se presenta como dato nuevo del viernes.**
2. La [nota oficial de implementación de la Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm) está fechada **09/12** y fija rango objetivo **4–4,25% desde 10/12**. La fila Nasdaq ubica la decisión el 10/12 16:00 BA: mismo defecto cronológico. El +25 pb en DFF/EFFR y +24 pb en SOFR, observados 10/12 en `estado.md`, son transmisión de la decisión; el z elevado en fondeo no se interpreta por sí solo como corrida bancaria.
3. `calendario.md` indica «todas las fuentes respondieron» y **30 publicados con consenso**, pero esa integridad técnica no valida el día de cada evento. Tampoco se usa su agenda «0 hasta sábado» para afirmar que no haya publicaciones oficiales la semana entrante: el [cronograma BLS](https://www.bls.gov/schedule/2026/12_sched_list.htm) lista PPI de noviembre el **martes 15/12 08:30 ET**.
4. Nasdaq, CoinGlass, TradingView y los resúmenes de X tienen definiciones y latencias distintas. El arbitraje SEC no verifica el EPS/consenso de Nasdaq; el arbitraje Ken French es mensual. Ningún `0` de la fila ETF del día sin publicar se considera flujo cero.

## §3 · Cuadrante macro y catalizadores

**Cuadrante: desaceleración con condiciones restrictivas y cola de crédito.** El CPI general bajó por energía (−4,6% m/m), mientras refugio/shelter subió +0,4% y el núcleo +0,2%: desinflación de titular, persistencia subyacente. No hay sorpresa frente al consenso del calendario para sus cuatro filas, pero sí error en fecha; la Fed elevó el rango y el fondeo efectivo siguió. [BLS](https://www.bls.gov/news.release/cpi.htm) · [Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm) · `estado/calendario.md`.

| Eje oficial (`estado.md`) | Nivel / cambio / z | Observación | Lectura |
|---|---|---|---|
| HY OAS | **3,76%, +11 pb, z +1,8**, pct 99 | 10/12 | Freno rojo >3,50%, 1/1; se aleja 96 pb del criterio <2,80% ×2. |
| BB / B / CCC | 2,27% (+10 pb, z +1,9); 4,17% (+13, z +1,8); 13,81% (+12, z +0,9) | 10/12 | El deterioro atraviesa calidades; CCC−BB **1.154 pb**, +2, freno ≥1.150 1/1, sin z significativo propio. |
| IG OAS | 0,97%, +2 pb, z +1,7 | 10/12 | Riesgo también en calidad alta, magnitud menor. |
| DGS10 / real10 / breakeven | 4,93%; 2,80%; 2,09% (breakeven −4 pb, z −1,9) | 10/12, 10/12, 11/12 | UST10 a 32 pb del umbral 5,25; duración no es cobertura mecánica. |
| VIXCLS / VXN / VVIX | 26,23 (z +2,9); 34,14 (+2,5); 115,52 (+2,4) | 10/12 | Un cierre VIX >22 de dos; la mejora provisional del viernes no borra esa observación. |
| Fondeo | DFF/EFFR 4,14% (+25 pb); SOFR 4,15% (+24 pb) | 10/12 | Cambio de tasa, no evidencia aislada de estrés de repo. |
| Liquidez neta / TGA / RRP | 5.875,3 bn (+101,1 bn, z +1,5); TGA 867,5 bn (−95,2 bn, z −1,6); RRP 0,4 bn | 09/12, 09/12, 11/12 | Mejora contable con mezcla de fechas; falta transmisión a crédito. |

**Piezas que movieron el diagnóstico:** (i) ampliación simultánea de HY, BB, B e IG; (ii) CPI titular débil y núcleo persistente tras la suba Fed; (iii) VIX del viernes alrededor de 23,4–23,6 y MOVE 87,6, alivio intradía/provisional que convive con la observación oficial del 10/12; (iv) petróleo futuro Brent −6,0% a 84,77 y WTI −5,3% a 77,47, con XLE −4,81% y volumen 2,06×; **no** comparar esos futuros con Brent spot EIA 101,36 del 08/12 como si fueran misma fecha/contrato; (v) QQQ +1,24% y SPY +0,26%, pero RSP −0,17%, IWM −0,35% y 254 mínimos NYSE: rebote estrecho. Fuentes: `metricas`, paneles y `estado.md`.

La correlación Nasdaq–cambio del rendimiento 10Y del árbitro es **+0,477 (20 pares), +0,341 (60), −0,083 (252)** al 10/12. En ventanas cortas la duración puede cubrir caídas de acciones, pero la muestra cambia de signo a 252 y la cobertura debe evaluarse por precio y fuente, no asumirse. La tabla histórica de gatillos tiene solo **4 racimos HY** y **1 CCC−BB**: insuficiente para probabilidades calibradas.

### §3-C · BTC, ETH, altcoins y derivados

**BTC.** CoinMarketCap en radar 19:08 BA: **US$46.579,38, −1,69% 24h**; CoinGlass 18:36: US$46.748,7, −1,62%; TradingView 18:08: 46.508,65. Son fotos, no discrepancia a resolver con un promedio. El radar marca RSI 4h 42,48 y BTC −12,0% semanal en TradingView. Coinbase premium CoinGlass −0,09%, **79 días negativos**; ETF último publicado **10/12 −809,47 BTC**, con FBTC −817,40; fila 11/12 **pendiente**. F&G CoinGlass 6, CMC 4, alternative.me 5: metodologías separadas, todas miedo extremo.

**ETH y altcoins.** Radar ETH **US$1.439,52, −1,48%**, SOL 56,89 (−3,33%); 4 de las 20 mayores en positivo. RSI promedio 4h 42,62. Dominancia BTC CMC 55,15% (−0,19 pp), ETH 10,36%; índice de temporada altcoin **65 CMC** y **72 CoinGlass**, ambos no constituyen por sí solos entrada. ETH/BTC calculado solo como referencia de esas dos cotizaciones del radar ≈0,0309, sin señal estadística propia. ZEC −5,65%, SOL −3,33%, XLM +3,61% y BCH +3,22% reflejan dispersión, no amplitud sana. No extrapolar OI de acciones tokenizadas al mercado spot de acciones.

| Derivado / fuente | Lectura | Decisión de uso |
|---|---|---|
| OKX radar, 19:08 BA | BTC OI ~US$1,46 bn, funding −0,0043% por período / −4,67% anualizado, **z −1,8**; ratio cuentas long/short 2,15. ETH OI US$957,51 M, funding −0,0003% / −0,31%, ratio 2,91. | Funding negativo BTC es señal candidata estadística, no autorización de largo; ratios muestran crowding. |
| BingX árbitro Estado | BTC funding vigente +0,0017% / 8h, último cobrado +0,0005%, 7d 2,7% y 30d 5,3% anualizado; ETH +0,0006% / 8h, 30d 4,8%. | Para un largo en BingX **el carry local es positivo a pagar**; no sustituirlo por OKX. |
| CoinGlass 18:36 | OI total US$91,66 bn +0,17%; BTC ~US$35,01 bn −0,82% en panel agregado; opciones OI ausente. | Universos/medidas distintos de CoinGecko OI perpetuos US$61,63 bn. Sin inferencia de flujo de opciones. |
| Deribit radar | DVOL BTC cierre UTC 10/12 **73,31**, pct 98 de 252; ETH 75,39, pct 98. Vigente BTC 70,40 en barra abierta. | Volatilidad implícita muy alta; no pagar prima de opciones sin tesis de volatilidad. |
| CoinGlass liquidaciones 18:44–18:46 | US$373,49 M / 24h; **US$264,03 M largos (70,7%)**, US$109,46 M cortos; BTC 156,40 M, ETH 53,45 M; última hora 3,72 M (1,00% del total). | Purga concentrada y desacelerando al corte; debajo del piso US$1,14 bn del top 50 histórico. |

**Microestructura.** El mapa CoinGlass muestra **US$283,1 M de shorts arriba (62%)** y US$171 M de longs abajo (38%); el campo cercano favorece shorts 69/31. Imán short 47.048–47.377 (+1,16% aproximado desde esa foto), imán long 45.274–45.668 (−2,55%). Son áreas de liquidación móviles, no objetivos garantizados. Libro spot agregado +3,5% bids, Coinbase spot +25,9%; perpetuos agregados −0,4%; muro bid US$29,6 M a 45.000. El footprint 4h registra delta +1,4K BTC en ventana 10/12 16:00–11/12 20:00 UTC y señal «seller exhaustion», pero **CVD 15m/1h tiene ventana degenerada y 4h está vacío**. Por contrato del setup, falta la confirmación de compras spot ejecutadas 1h y 4h; los bids pasivos pueden retirarse.

**On-chain, observación 10/12:** 25,99 M direcciones en pérdida (+6,15% diario; percentil 100 en cuatro años), solo 54,61% en beneficio (percentil 2); acumulación 2,085 M BTC (+2,83% semanal), ballenas 1.385 (+1,09% semanal). A la vez, oferta altamente líquida 4,298 M BTC (percentil 100 en cuatro años) y monedas inmóviles >1 año 64,86% (−4,58% semanal): acumulación y oferta vendible coexisten. Direcciones activas 655 mil (−23,27% semanal) y depósitos a exchanges 57,3 mil (−33,09% semanal) describen menor actividad, no piso probado.

### §3-D · SEC y resultados

- SEC [ultimo.md](https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/estado/ultimo.md): consulta completa **33/33**, **0 nuevos**, **0 fallos**, vigencia hasta 12/12 13:09 BA. «0 nuevos» se refiere a esa consulta, no a todo EDGAR.
- Histórico siete días preserva [COST 8-K de resultados del 10/12](https://www.sec.gov/Archives/edgar/data/909832/000090983226000181/0000909832-26-000181-index.htm), [NVDA 10-Q del 09/12](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/0001045810-26-000101-index.htm), y otros filings; prioridad no implica sorpresa ni dirección.
- Nasdaq `estado/resultados.md`: COST EPS **4,93 vs consenso 4,92**, +0,20%, «batió» según Nasdaq; CIEN **1,60 vs 1,77**, −9,60%. No vincular estas cifras al filing SEC sin reconciliación de período, definición y accession.
- Agenda Nasdaq próximos cinco días hábiles: **ORCL 14/12** después del cierre, **HEI 15/12**, **JBL/LEN 16/12**, **MU/ACN/NKE 17/12**, **CCL/DRI 18/12**. Horario y consenso sujetos a confirmación; el propio archivo contiene anomalías de calendario y cifras llamativas, por lo que no se opera solo con esa agenda.

### §3-E · Contrato Ken French

- [Contrato `estado/current.json`](https://github.com/Ragnarok5155/ken-french-arbitro/blob/main/estado/current.json): `schema_version=1`, `integrity=COMPLETA`, `usable_as_monthly_context=true`, `verdict=SIN_NUEVA_PUBLICACION`; snapshot `2026-12-11T145538Z-dab3eb2d7031c15b6278` y [commit `6a530d8`](https://github.com/Ragnarok5155/ken-french-arbitro/commit/6a530d85e76bdeabe4297a1aebe70a03aeb480e0).
- Última consulta exitosa 11/12 11:55:38 BA; último cambio 00:16 BA; vigencia hasta **21/12 11:55:38 BA**. FF3, FF5 y Mom tienen último mes **octubre 2026**.
- Integridad y ruta del snapshot existen. Se usa **solo como contexto mensual**; no altera gatillos diarios, vector ni tamaño. Sin verificación independiente de bytes contra hash en esta lectura, no se reproducen aquí sus retornos factor por factor.

## §4 · Paneles y transmisión

| Panel | Dato observado | Peso en la decisión |
|---|---|---|
| NBD, cierre 11/12 | **DATOS INSUFICIENTES**, coherencia 2/5; comprador 46,93% (ayer 12,51%), nuevos máximos 14 / mínimos **254** (ayer 10/235); 50d/200d N/A, McClellan −59,69 parcial. | El volumen mejora pero sigue <50%; amplitud de participación conjunta **no evaluable**. No declarar breadth positiva. |
| Volatility Analyzer diario | VIX 23,43, percentil 87; MOVE 87,6 pct 75; BVIV 76,46 pct 97; total ELEVATED 60,9/100, cripto hotspot. | Alivio de VIX y tensión cripto simultáneos; distinta hora del VIXCLS oficial 10/12. |
| Risk Learning semanal WIP | STRESSED 27,6; crédito 7,7 crítico, liquidez 16, transmisión 100. HY/IG/SOFR en snapshot semanal **viejo** (HY 3,55). | Su «mejorando» es provisional y no sustituye HY 3,76 oficial al 10/12. |
| CORI semanal | Cierre confirmado 04/12 39,2 NORMAL; live 46,5 provisional. | Sin capitulación semanal confirmada. |
| MRI / FCI semanal WIP | SLOWDOWN −39,9, EMA −42,23, breadth 1/5; FCI −1,45 pct 11 RESTRICTIVO, datos hasta 09/12, tendencia deteriorando. | Régimen, no señal diaria. Crédito de MRI aún 3,55. |
| RRP / DXY / Japón | RRP solo parte 1/3 y datos atrasados; DXY Narrator +1,61σ con fuente 10/12; JPC último confirmado 10/12 USDJPY 161,643 y JGB30 3,890, auditoría histórica no-vintage. | Atribución real10 congelada; dólar fuerte de fondo aunque DXY de TradingView 11/12 baja a 105,503; JGB30 oficial FRED/MOF 3,95 al 10/12. |

## §5 · Deltas, tesis y scorecard

| Comparación con acta al 10/12 | Resultado al corte | Evaluación |
|---|---|---|
| T1 crédito frena reentrada | HY **3,65 → 3,76**, CCC−BB **1.152 → 1.154** (ambas observaciones oficiales avanzan un día). | **Confirmada y reforzada.** Sin apagar los dos frenos. |
| T2 alivio de volatilidad precede amplitud | VIX provisional cae ~26,3 → 23,43; volumen comprador 12,51 → 46,93, pero mínimos 235 → 254 y 50d N/A. | Alivio parcial; **no confirma amplitud**. Sigue en falla como tesis de secuencia hasta datos medibles. |
| T3 BTC vulnerable a purga de largos | Otra ventana con 70,7% de largos liquidados; ratio OKX BTC 1,98 → 2,15, ETH 2,66 → 2,91. | A favor; última hora se calma, falta falsador de compras spot. |
| T4 dispersión XLK−XLP | XLK +1,19% vs XLP −0,69%, diferencial +188 pb; QQQ vs RSP +141 pb. | Descriptiva, **inconclusa** sin criterio y muestra histórica. |
| T5 empleo débil pesa más que inflación implícita | Breakeven 2,13 → 2,09%, VIX provisional cede; CPI titular baja, núcleo persiste. | Mixta: desinflación implícita sigue, no nueva observación de nóminas. |
| T6 dólar único refugio | DXY −0,18%, TLT +0,27%, IEF +0,23%, oro spot +1,04% en TradingView. | **Primera rueda contra la tesis**; requiere segunda para falsarla por su regla. |

El pre-registro 10→11/12 se resuelve así: **compresión de crédito falló**; **volumen comprador >50% falló** aunque mejora; **RSP como detector acertó** mostrando rebote concentrado; duración subió con rendimiento 10Y de TradingView ligeramente abajo, pero la observación oficial DGS10 del 11/12 aún no está y no se certifica el segundo cierre de la regla; rotación cíclica no apareció con XLE −4,81% e IWM −0,35%. Los huecos históricos 30/11 y 01/12 impiden calcular tasa total de acierto o racha completa.

## §6 · Semáforo y gatillos

**🔴 ROJO PROFUNDO ↓**, **octava fecha comprobable** en la secuencia 02, 03, 04, 07, 08, 09, 10 y 11/12. No se certifican las sesiones ausentes. El vector ↓, girado el 07/12, permanece; la mejora de un viernes no cumple la regla de dos sesiones para girarlo. Hay al menos cuatro frentes de amplitud no medibles en NBD; el panel no permite puntuar el conjunto.

| Regla | Estado al corte | Condición de cambio |
|---|---|---|
| HY >3,50 ×1; CCC−BB ≥1.150 ×1 | **Ambos disparados:** 3,76%; 1.154 pb (10/12). | Salida del rojo profundo exige apagado simultáneo con observaciones oficiales. |
| HY <2,80 ×2; CCC−BB <900 ×2 | Ambos **0/2**, a 96 y 254 pb respectivamente. | Dos observaciones consecutivas de cada umbral. |
| VIXCLS >22 ×2 | 26,23 al 10/12, **1/2**; viernes TV 23,43 no oficial para contador. | Segunda observación oficial >22 o reinicio si ≤22. |
| DGS10 >5,25 ×1 | 4,93 al 10/12, **0/1**. | Cruce oficial, 32 pb de margen. |
| MOVE <100 ×2; USDJPY 160–168 | MOVE 87,6 y USDJPY ~161,38 el viernes en TV; banda japonesa dentro. | Confirmar cierres y fuente antes de usar duración/carry. |
| Mínimos NYSE <100; participación 50d >50% **y** comprador >50% | 254 falla; participación N/A; comprador 46,93 falla. | Requiere cobertura NBD y ambos componentes conjuntos. |

## §7 · Dónde estamos, próximas 24–72 horas y escenarios

El precio descontó estrés y tecnología rebotó, pero el árbitro de crédito observa ampliación, no reparación. La liquidez neta de 09/12 es una mejora de balance y el libro spot de 18:40 es demanda **pasiva**: ninguna invalida por sí sola el régimen. El viernes al cierre la ventana inmediata pasa al fin de semana; las cotizaciones cripto siguen abiertas, las de ETF y crédito no. El lunes se miran nuevos precios y, cuando existan, las observaciones oficiales posteriores; el martes 15/12 llega PPI BLS, verificado en su agenda oficial.

| Escenario subjetivo, 2–6 semanas | Peso | Evidencia que lo confirma / invalida |
|---|---:|---|
| Deterioro con rebotes estrechos | **60%** | HY y CCC−BB siguen encendidos, mínimos >100, QQQ supera RSP sin participación; se debilita si ambos frenos se apagan. |
| Lateral frágil con alivio de volatilidad | **30%** | VIX/MOVE ceden, pero crédito deja de ampliar y BTC estabiliza sin CVD confirmatorio; se rompe si crédito acelera. |
| Recuperación amplia y ordenada | **10%** | Dos compresiones oficiales de crédito, NBD medible >50% junto a volumen comprador >50%, demanda spot BTC 1h/4h y ETF sin nueva salida. |

Estos pesos son juicio de mesa, **no frecuencias estimadas** de los gatillos; suman 100%. Catalizadores: actualización oficial de crédito/VIX, primera fila ETF del 11/12 cuando se publique, cierre semanal de paneles, ORCL lunes, PPI martes. La hipótesis geopolítica de X permanece **sin arbitraje primario** y fuera de la probabilidad base.

## §8 · Plan A — moderado (marco, no tenencias constatadas)

**Objetivo:** preservar capital y opcionalidad con la asignación ilustrativa heredada: **75% efectivo/renta fija corta, 15% IEF/TLT, 10% RSP, 0% defensivos adicionales**. Con capital operativo acotado y el HY rojo, no aumentar beta ni HY por el rebote del viernes. La duración existente se mantiene con presupuesto de pérdida definido, no se suma solo por un día de TLT positivo; 10Y 4,93% y correlación cambiante exigen monitorizar tasas reales y break-even.

**Reentrada escalonada:** primero compresión oficial de HY **y** CCC−BB bajo sus umbrales durante dos observaciones, o NBD 50d medible >50% **junto** a comprador >50%, más control de mínimos. Luego evaluar una primera fracción pequeña de RSP/índice y validar al siguiente cierre; sin dato de participación, esa rama sigue bloqueada. **Invalidación:** HY vuelve >3,50 o CCC−BB ≥1.150, o deterioro de precio y amplitud; cerrar incremento nuevo según riesgo definido, no promediar automáticamente. Cualquier orden requiere precio recotizado y confirmación de presupuesto efectivo.

## §9 · Plan B — agresivo (0% habilitado)

**BTC spot:** observar 47.048–47.377 como zona de shorts y 45.274–45.668 como área de longs de la foto CoinGlass; **no órdenes permanentes derivadas del mapa**. Para abrir, exigir CVD **spot ejecutado** positivo y con ventana registrable tanto 1h como 4h, ETF cuarta fila comparable sin reversión a negativo y reducción de sesgo largo de cuentas; hoy CVD falla el filtro y la fila 11/12 está pendiente. Confirmar precio <3 horas antes de definir entrada, stop e invalidación. Si se pierde el área inferior con ventas spot, esperar; el muro 45.000 no garantiza soporte. El límite personal de pérdida cripto y tamaño de capital se verifica antes de cualquier posición; no se presume tenencia.

**ETH/altcoins:** ETH ratio long/short 2,91 y DVOL pct 98; SOL cae más que BTC y la amplitud top20 es 4/20. Ninguna alta de beta hasta que BTC cumpla los filtros y la amplitud deje de deteriorarse. **Perpetuos:** posición base 0%; en BingX un largo paga el funding vigente, y la asimetría de liquidaciones es dinámica. No trasladar el funding negativo OKX a un carry BingX; evitar apalancamiento por miedo extremo o por la señal de agotamiento de una vela.

## §10 · Brechas y controles de próxima lectura

- **Calendario Nasdaq desplazado un día** en CPI y FOMC pese a árbitro BLS de valores `OK`; fecha oficial BLS/Fed prevalece. El repositorio de Estado fue verificado y el problema cronológico queda documentado, sin reescribir historia desde este informe.
- **ETF 11/12 no publicado** en la captura; la última salida validada es la fila 10/12. No proyectar su cierre.
- **CVD 15m/1h sin ventana y 4h vacío**; setup spot bloqueado. Mapa de liquidaciones y libros son instantáneos; precio del mayor nivel de C2 no expuesto.
- **NBD 2/5**, participación 50/200d y avances/descensos sin datos; RRP 1/3, Risk Learning/MRI/FCI semanales WIP y con crédito anterior al árbitro.
- **CoinGlass opciones OI ausente**; radar DVOL es Deribit y no el mismo universo que BVIV; OI CoinGecko/CoinGlass usan universos distintos. Tokenizadas de liquidación suman al menos US$22,0 M, parcial.
- **SEC:** EPS/consenso Nasdaq no reconciliados con filings; `0 nuevos` vale solo al 19:09 BA. **Ken:** último factor mensual octubre y snapshot vigente, sin convertir en señal diaria.
- **Observaciones:** crudo EIA 08/12, liquidez neta 09/12, crédito/VIXCLS 10/12, on-chain 10/12; precios TV/CoinGlass 11/12. Las horas de extracción no son fechas de observación.

## §11 · Veredicto operativo

Mantener **rojo profundo ↓** y exposición nueva a beta **en cero** hasta que crédito oficial y amplitud se reparen. El rebote de QQQ y la calma de liquidaciones son hechos del viernes, útiles para vigilar un giro, pero no satisfacen las reglas de entrada. BTC conserva posible rebote táctico hacia liquidez de shorts, sin confirmación spot ejecutada ni ETF del día; Plan B continúa 0%. Recotizar precio y reabrir el tablero con las próximas publicaciones oficiales antes de actuar.

**Fuentes de trabajo:** los diez archivos de [Drive, `war room / 11-12-26`](https://drive.google.com/drive/folders/1ivs8vmicIPPgxadoToO00gHIp1efwiDe); [radar](https://github.com/Ragnarok5155/cripto-radar/blob/main/ULTIMO.md), [captura](https://github.com/Ragnarok5155/cripto-radar/blob/main/CAPTURA_18_ULTIMA.md), [árbitro FRED/Estado](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/estado.md), [calendario](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md), [resultados](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/resultados.md), [SEC](https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/estado/ultimo.md), [Ken French](https://github.com/Ragnarok5155/ken-french-arbitro/blob/main/estado/current.json), BLS y Fed enlazados arriba. Acta histórica citada en el encabezado.
