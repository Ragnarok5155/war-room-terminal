# DAILY MARKET WAR ROOM — 17/12/2026

**Jueves 17 de diciembre de 2026 · post-cierre de acciones EE. UU. · Buenos Aires (UTC−3).**
**Corte operativo:** 19:47 BA; métricas TV 18:15, paneles 16:20, CoinGlass 19:10–19:23, radar 15:58, FRED/Estado 17:38–18:00, SEC 16:06, captura 18h vigente del 16/12.
**Método:** acta histórica de 112 líneas cerrada antes de abrir insumos de hoy; `arb` árbitro GitHub; `met` TradingView; `pan` panel; `cg` captura CoinGlass; `rad` radar; `ver` primario web; `X` sentimiento atribuido; `juicio` inferencia.
**Calidad:** archivo verificado significa que se leyó su contenido y fecha; no equivale a certificar cada feed, consenso o dato comercial subyacente. No se constató cartera real.

## §0 · Resumen ejecutivo

**🔴 EVITAR RIESGO NUEVO ↓ · TABLERO INCOMPLETO.** SPY/QQQ y BTC rebotan, pero HY oficial sigue en 3,89% y VIX conserva 2/2 sobre 22; NBD y RRP no permiten cerrar amplitud ni atribución. El BCE elevó tasas 25 pb, mientras vivienda estadounidense mostró debilidad. Micron publicó ingresos y guía muy fuertes; el consenso del repositorio falló y la reacción posterior al cierre es dispar. En BTC, el CVD spot de ~45 horas giró positivo, pero ETF del último día publicado sigue negativo y Coinbase Spot vende en ventanas largas. Próximo catalizador: BOJ durante la madrugada BA, seguido por apertura de semiconductores y nueva observación oficial de crédito. [arb, met, cg, ver, acta A2–A7 17/12]

## §1 · Archivos, cobertura, frescura y siete sellos

### §1-A · Inventario de entrada

- Carpeta verificada: [war room / 17-12-26](https://drive.google.com/drive/folders/1aa6qJ1Llb-wE2egMpeoKID2ppQq8_VeS), once documentos; nueve `.md` de mercado/paneles y dos documentos de X. [Drive 17/12]
- Se leyeron además once copias `.md` adjuntas al chat, que gobiernan frente a Drive; las dos piezas de X en Drive se cotejaron. [adjuntos, Drive 17/12]
- Nuevo quinto bloque CoinGlass **institucional** (`schema 4`); los cuatro bloques exigidos siguen presentes. [cg institucional/mercado 17/12]
- Ningún archivo de Polymarket/Kalshi con mercado, volumen y fecha; no hay probabilidades utilizables. [inventario 17/12]
- Carpetas HTML e `informes md generados` no son fuentes de esta sesión. [inventario 17/12]
- Scan de inyección: posts, notas de panel, README, artículo y titulares se trataron como contenido externo; ninguna orden embebida gobernó herramientas ni decisión. [inventario 17/12]
- La hipótesis editorial de Mugalli se leyó sólo en la vista pública; el resto del artículo requiere suscripción institucional. [artículo 17/12]

| Insumo | Hora de extracción BA | Ámbito y `Data as of` | Limitación decisiva |
|---|---|---|---|
| `metricas_2026-12-17.md` | 18:15 | 94 símbolos TV, 1D base; 1W indicadores abiertos | ETF e índice no equivalen; precio de contrato propio N/D |
| `mercado_2026-12-17.md` | 16:20 | NBD SPY 1W; VOL SPY 1D; Gold XAUUSD 1W; JPC USDJPY 1D | NBD 2/5; JPC último confirmado 16/12 |
| `regimen-macro_2026-12-17.md` | 16:20 | MRI/FCI SPY 1W; DXY SPY 1D | FCI 09/12; DXY 16/12 |
| `riesgo-credito_2026-12-17.md` | 16:20 | Risk/CORI SPY 1W; RRP SPY 1D | 1W WIP; RRP 1/3, obs 15/12 |
| `coinglass-mercado_2026-12-17.md` | 19:10–19:12 | BTC global, 24h móvil, ETF último publicado 16/12 | 3 anomalías; OI BTC con signos opuestos |
| `coinglass-orderflow_2026-12-17.md` | 19:12–19:16 | BTC CVD 8/21; ventanas ~45h, 7,5d, 30d | 2 anomalías B5; 15m/4H abiertos |
| `coinglass-liquidaciones_2026-12-17.md` | 19:16–19:18 | BTC global/Model 1 Binance y 3D/1m | 3 anomalías; mapa no es stop |
| `coinglass-onchain_2026-12-17.md` | 19:18–19:21 | BTC, diez paneles con observación 16/12 | rezago estructural |
| `coinglass-institucional_2026-12-17.md` | 19:21–19:23 | ETF, COT 14/12, reservas, opciones, equity | 2 anomalías; cierre vs perp/AH |
| `x-posts_2026-12-17.md` y `-2.md` | hasta ~18:00 | X, distintas cuentas/horas | atribución, no prueba de precio ni consenso |

### §1-B · Sellos directos de GitHub, hora real BA

| # | Archivo y workflow | Último sello real BA | Estado al corte | Motivo y acción si vence |
|---|---|---|---|---|
| 1 | `cripto-radar/ULTIMO.md` · Radar diario | 17/12 **15:58**, cron retrasado | **AL DÍA** | datos de hoy, run [50132402859](https://github.com/Ragnarok5155/cripto-radar/actions/runs/50132402859) exitoso |
| 2 | `cripto-radar/CAPTURA_18_ULTIMA.md` · Captura cripto 18:00 AR | 16/12 **22:44:28** | **VENCIDO; corrida de hoy no registrada aún** | cron puede demorarse; no usar foto como 17/12 |
| 3 | `fred-arbitro/README.md` · FRED arbitro | 17/12 **17:38:52**, obs crédito 16/12 | **AL DÍA en consulta** | run [50152311473](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/50152311473) éxito; ICE con rezago |
| 4 | `fred-arbitro/estado/estado.md` · Estado | 17/12 **17:39:19** | **GENERADO HOY, corrida fallida** | Estado calculado; run [50152423087](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/50152423087) falla en control final |
| 5 | `estado/calendario.md` + `resultados.md` · Estado | 17/12 **17:39:52 / 18:00:40** | **INCOMPLETOS** | Nasdaq timeout; publicados/consenso/agenda de earnings N/D |
| 6 | `fred-arbitro/edgar-arbitro/estado/ultimo.md` · SEC EDGAR monitor | 17/12 **16:06:46**, vence 18/12 10:06:46 | **AL DÍA, COMPLETA** | 33/33; run [50134050232](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/50134050232) éxito |
| 7 | `ken-french-arbitro/estado/current.json` · Ken French arbitro | éxito 15/12 **08:33:49**, vence 25/12 08:33:49 | **AL DÍA por vigencia propia** | integridad COMPLETA; último mes 2026-10 |

- Estado [run 50152423087](https://github.com/Ragnarok5155/fred-arbitro/actions/runs/50152423087): pasos de cálculo y commit exitosos; falló `Fallar si alguna fuente no se pudo leer`. Publicación y éxito del workflow son hechos distintos. [arb 17/12]
- `estado.md` declara 38 series dentro de plazo; calendario registra dos timeouts de Nasdaq y resultados siete. No contaminar las series FRED con ese fallo de cobertura. [arb Estado/calendario/resultados 17/12]
- Captura 18h: la última corrida exitosa es la noche del 16/12; al corte no consta ejecución correspondiente al 17/12, aunque el workflow está activo. [arb Actions 17/12]
- **Acción manual si persiste el atraso:** `Ragnarok5155/cripto-radar` → Actions → **Captura cripto 18:00 AR** → Run workflow → Sync del proyecto → releer `CAPTURA_18_ULTIMA.md`. [arb 17/12]
- **Acción para cobertura fallida:** `Ragnarok5155/fred-arbitro` → Actions → **Estado** → Run workflow después de revisar timeout Nasdaq → Sync del proyecto → releer calendario y resultados. [arb 17/12]
- Ken: `integrity=COMPLETA`, `usable_as_monthly_context=true`, `valid_until_utc=2026-12-25T11:33:49Z`, veredicto `SIN_NUEVA_PUBLICACION`. [arb Ken 17/12]
- Se abrió `contract.source_markdown` del snapshot con mes octubre; no se calculó SHA-256 de bytes, así que no se elevan cifras de factores a verificadas. No hay §3-E por mes/revisión nueva. [arb Ken 17/12]

## §2 · Verificación web, errores y conflictos

### §2-A · Publicaciones primarias del día

| Fuente primaria | Publicado y anterior | Lectura y límite |
|---|---|---|
| [BCE, decisión](https://www.ecb.europa.eu/press/press_conference/monetary-policy-statement/2026/html/ecb.is261217~6ec8abb070.fi.html) | +25 pb; facilidad de depósito **2,75%**, refinanciación 2,90%, marginal 3,15%, efecto 23/12 | inflación energía persistente; no inferir respuesta mecánica de activos |
| [DOL, seguro desempleo](https://www.dol.gov/ui/data.pdf) | iniciales **181 mil**, −14 mil; semana 12/12, anterior revisado 193→195 mil | asegurados 1,683 M, +30 mil, semana 05/12; ventanas distintas |
| [Census, construcción](https://www.census.gov/construction/nrc/pdf/newresconst_202611.pdf) | inicios noviembre **1,191 M SAAR**, −7,1% vs octubre revisado 1,282 M | margen ±12,6%: caída mensual no estadísticamente concluyente |
| [Census, permisos](https://www.census.gov/construction/nrc/pdf/newresconst_202611.pdf) | **1,191 M SAAR**, −8,2% vs 1,297 M revisado | serie diferente de inicios; no sumarlas |
| [NAR, pendientes](https://www.nar.realtor/research-and-statistics/housing-statistics/pending-home-sales) | noviembre **−0,6% m/m**, −18,8% a/a | contratos, no cierre de ventas; restricciones de redistribución |
| [Fed Philadelphia](https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/MBOS/2026/bos1226.pdf) | actividad diciembre **2,3** vs 6,3; órdenes 21,5 | encuesta regional, precios pagados 51,3 elevados |
| [Micron IR](https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/default.aspx) | FQ1-27 ingresos **US$63,613 bn** vs 54,229 bn previo; EPS GAAP 41,19 / no-GAAP 39,93 | guía FQ2 ingresos 68,0 ±1,5 bn; consenso externo no validado |

- La estimación de consenso **62,16 bn y EPS 38,38** circuló en X; `resultados.md` no pudo consultar Nasdaq. Sorpresa frente a consenso queda **NO VERIFICADA**. [X, arb resultados 17/12]
- Micron publicó después del cierre regular; el avance de MU durante la rueda no es reacción a ese comunicado. El after-hours −5,96% en captura es otra ventana e instrumento. [ver Micron, cg institucional 17/12]
- Calendario automatizado reporta cero publicados por timeout, mientras BCE, DOL, Census y Philly sí publicaron; **cero filas no significa cero eventos**. [arb calendario, ver 17/12]
- X atribuye guerra/Ormuz, chips y tasas de la Fed a cuentas y titulares; sin fuente primaria de cada incidente no se eleva a hecho del informe. [X 17/12]

### §2-B · Artículo abierto: tesis sectorial separada del régimen

- [Nicholas Mugalli, *Beyond the Shrink*](https://nicholasmugalli.substack.com/p/beyond-the-shrink), publicado 17/12: sostiene que el frenazo del escalado de transistores eleva gasto en empaquetado avanzado, test, memoria e interconexiones. [artículo 17/12]
- Su escenario propone que el capex de IA se prolonga más allá de 2028; favorece cuellos de botella de wafers de punta, packaging y memoria, con TSMC como preferencia editorial. **Es tesis, no pronóstico validado.** [artículo 17/12]
- La parte pública no aporta metodología completa, sensibilidad de valoración ni los diez nombres de Taiwán tras el paywall; no se replica target de ADR como objetivo operativo. [artículo 17/12]
- Micron confirma demanda actual de memoria y menciona nueva planta de packaging; **inferencia:** apoya el canal temático, no prueba crecimiento de capex hasta 2028 ni retornos futuros. [ver Micron, artículo 17/12]

### §2-C · Contradicciones que gobiernan

| Tensión | Resolución de evidencia |
|---|---|
| SPY +3,30%/QQQ +4,48% vs HY 3,89% y VIX 2/2 | precio hoy no borra régimen oficial de ayer |
| VIX TV 20,31 hoy vs VIXCLS 23,77 obs 16/12 | no recalcular contador oficial con pantalla |
| CoinGlass SPY 717,11/QQQ 663,60 vs TV 719,12/667,57 | misma variación aproximada, niveles difieren; no fusionar cotizaciones |
| NBD volumen comprador 82,96% vs 146 mínimos y 50d N/A | amplitud estructural NO EVALUABLE |
| CoinGlass up/down 9.018/2.742 vs NBD 2/5 | universo del sitio no reemplaza NYSE |
| CORI 14/14 vs NBD 2/5 | marcos y metodologías diferentes |
| DXY Narrator z +1,92 obs 16/12 vs DXY TV −0,51% hoy | extensión de nivel rezagada y cambio diario distintos |
| BTC CVD spot +171,1 M en ~45h vs −441,3 M en 7,5d | ventanas solapadas de distinto largo, no sumables |
| Coinbase Spot negativo mientras spot agregado corto positivo | compra en otros venues, sin demanda estadounidense consistente |
| OI BTC CG A1 +1,20% vs A3 −2,78% | excluir dirección del OI BTC; OI agregado +4,66% por separado |
| ETF IBIT +5,21% hoy vs flujo último publicado −6.360 BTC | ETF es marca de mercado, flujo de 16/12 |
| Oro +1,17% hoy vs panel macro 39 bajista obs 12/12 | precio actual y score semanal rezagado divergen |
| Micron IR fuerte vs MU after-hours negativo en CG | valoración/posicionamiento y horarios; no atribuir causa sin cinta |
| BCE alza y dólar TV baja | no convertir noticia de política en dirección forzosa |

- CoinGlass Options OI **+837,47%** es defecto declarado, no variación utilizable; el bloque E4 trae stock de calls/puts, no resuelve ese delta. [cg mercado/institucional 17/12]
- CoinGlass B5 corrigió tres ceros por identidad interna; su muro mayor a 744.000 USDT queda fuera de alcance operativo. [cg orderflow 17/12]
- Liquidación de acciones tokenizadas no es transacción de acciones Nasdaq; 37,80 M es suma parcial de tickers con cifra, no universo entero. [cg liquidaciones 17/12]
- Reserva Coinbase en CoinGlass no prueba por sí sola transferencias *hacia* Binance ni flujos de ETF: custodias, etiquetas y cohortes pueden cambiar. [cg institucional, juicio 17/12]

## §3 · Tableau macro: cuatro piezas y clasificación

| Frente | Nivel/cambio de Estado | z del cambio | Fecha de observación y lectura |
|---|---|---|---|
| Crédito ICE | HY 3,89% **−2 pb**, IG 1,03% **0 pb** | −0,4 / −0,1: **ruido** | 16/12; freno HY activo |
| Cola de crédito | CCC−BB **1.131 pb +2 pb**; BB 2,39% −2 pb | +0,0 / −0,4: **ruido** | 16/12; cola debajo de 1.150 |
| Volatilidad oficial | VIXCLS **23,77 −1,63**, VVIX 99,89 −5,93 | −0,9 / −0,9: **ruido** | 16/12; nivel VIX mantiene 2/2 rojo |
| Liquidez semanal | LIQ_NETA 5.875,3 bn +101,1; TGA 867,5 bn −95,2 | **+1,5 / −1,6 candidatos** | 09/12; mismo conjunto de componentes |

### §3-A · Crédito, tasas, fondeo y amplitud de la lectura

- La pequeña compresión HY contrasta con las ampliaciones del 15/12; dos puntos básicos no son salida del régimen >3,50%. [arb Estado, acta A2/A5 17/12]
- IG permanece en percentil anual 100 y HY también, pero el z de cambio de ambos hoy es ruido. [arb Estado 17/12]
- CCC 13,70% plano, B 4,37% plano y BB 2,39% −2 pb: la cola relativa sube 2 pb. [arb Estado 17/12]
- El freno de cola continúa apagado; la mejora de crédito conjunto del acta A4 exige también apagar HY. [arb Estado, acta A4 17/12]
- VIXCLS baja a 23,77 pero conserva dos cierres oficiales sobre 22; pantalla TV de hoy 20,31 es provisional para el contador. [arb Estado, met 17/12]
- SKEW 139,52 +3,89 z +1,1; el candidato −2,1 del día previo no persiste como cambio extremo. [arb Estado, acta A2 17/12]
- SOFR 4,18% −2 pb z −0,6; se revierte parte del salto +6 pb anterior, sin mecanismo de tensión demostrado. [arb Estado, acta A2 17/12]
- DGS10 4,84% y REAL10 2,77% observan 15/12, mientras T10YIE 2,09% observa 16/12; no descomponer movimiento diario con fechas desalineadas. [arb Estado 17/12]
- Curva T10Y2Y 0,19% +2 pb z +0,7 y T10Y3M 0,51% +6 pb z +1,3: ambas ruido bajo umbral. [arb Estado 17/12]
- JGB30 3,87% −1,2 pb obs 16/12; todavía no refleja decisión BOJ de 18/12. [arb Estado 17/12]
- RRPONTSYD 19,5 bn +9,6 bn z +1,0 obs 17/12; no actualizar LIQ_NETA semanal con un solo componente diario. [arb Estado 17/12]
- Correlación positiva acciones–rendimiento implica precio del bono inverso al índice; TLT/IEF cayeron cuando equity subió. [arb Estado, met 17/12]
- Publicaciones DOL/Census/Philly/BCE no tienen z oficial de Estado ni consenso confiable en calendario; se analizan como niveles y revisiones, no sorpresa construida. [arb calendario, ver 17/12]
- Inicio de vivienda −7,1% tiene intervalo amplio; permisos −8,2% y pendientes −0,6% añaden contexto, no tres confirmaciones de una misma muestra. [ver Census/NAR 17/12]
- Reclamos iniciales bajos y asegurados arriba señalan mezcla de flujos laborales, con semanas de referencia distintas. [ver DOL 17/12]

### §3-B · Gatillos de Estado y niveles de vigilancia

| Regla | Nivel/contador oficial | Dictamen de régimen |
|---|---|---|
| HY >3,50% ×1 | 3,89%, **1/1**, obs 16/12 | 🔴 activo, distancia −39 pb |
| CCC−BB ≥1.150 pb ×1 | 1.131, **0/1** | apagado, faltan 19 pb |
| HY <2,80% ×2 | 3,89%, **0/2** | no neutraliza, distancia −109 pb |
| CCC−BB <900 ×2 | 1.131, **0/2** | no, distancia −231 pb |
| VIX >22 ×2 | 23,77, **2/2**, obs 16/12 | 🔴 activo; pantalla 17/12 no altera contador |
| DGS10 >5,25% ×1 | 4,84%, **0/1**, obs 15/12 | no, distancia +41 pb |
| MOVE <100 | TV 86,68 / panel 87,84 | vigilancia favorable; fuentes/horas distintas |
| Mínimos NYSE <100 | NBD 146 parciales | no cumple; régimen 2/5 bloqueado |
| Participación 50d y comprador >50% | 50d N/A, comprador 82,96% | conjunto **NO EVALUABLE** |
| USDJPY 160–168 / JGB30 >4% | TV 161,541; Estado JGB30 3,87 | FX en banda; bono no activado |

- Ningún gatillo estima dirección de precio del día siguiente; los contadores son de observaciones oficiales, no runs repetidos. [arb Estado, acta A5 17/12]
- El avance de QQQ no sustituye amplitud NYSE; el freno HY y VIX no se desactivan por una sola rueda de equity. [arb Estado, met, pan 17/12]

### §3-C · Cripto condicional: radar del día y CoinGlass

#### Precio, ámbito, hora y sentimiento

| Fuente/hora BA | BTC | ETH | Uso permitido |
|---|---:|---:|---|
| Radar CMC 15:58 | **46.141,78 USD** | 1.485,55 USD | series diarias y z del radar |
| TV 18:15 | **46.102,34 USDT** | 1.491,35 USDT | símbolo TV, cierre/lectura de métricas |
| CG mercado 19:10 | **45.810,6 USD** | — | foto móvil de 24h |
| CG institucional 19:21 | **45.864,7 USD** | — | foto de panel; no cotización BingX |

- BTC radar +6,43% 24h a 15:58 y CG +4,10% a 19:10: la ventana móvil y hora cambiaron; no restar como retorno intradía exacto. [rad, cg mercado 17/12]
- ETH radar +10,88% 24h, TV +9,62% a otras horas; impulso más alto que BTC, sin extrapolar a todas las alts. [rad, met 17/12]
- Radar top 20 muestra varios activos en verde, pero incluye stablecoins y no representa todo el universo de la captura ausente de 18h. [rad 17/12]
- F&G CMC 6, alternative.me 8, CoinGlass 9: tres metodologías; extrema cautela, sin promedio. [rad, cg mercado 17/12]
- Altcoin Season CMC 64 y CG 72 difieren por método/hora; ninguno certifica amplitud global de 93 activos. [rad, cg mercado 17/12]
- Dominancia BTC radar 54,51%, CG 54,38%, fuentes ligadas al mismo mercado; no contarlas como dos confirmaciones independientes. [rad, cg mercado 17/12]
- La captura 18h vigente es del **16/12 22:44**; sus top 10/93 no forman semáforo ni setup cripto hoy. [arb captura 17/12]

#### Radar: movimientos con muestra y límites

| Serie radar | Nivel/cambio | z, muestra | Lectura |
|---|---|---|---|
| CAP_TOTAL CMC | 1,704 T, +3,03% | +1,4, 61 pares | ruido cercano al umbral |
| RSI 4h promedio OKX | 60,42, +13,92 pt | **+1,7**, 76 | candidato de impulso, no señal aislada |
| L/S ETH cuentas OKX | 2,02, −1,38 | **−2,7**, 76 | reducción marcada del sesgo largo |
| L/S BTC cuentas OKX | 2,24, −0,53 | −1,3, 76 | ruido del cambio, nivel aún largo |
| Funding ETH OKX anualizado | 10,95%, +11,76 pp | **+1,5**, 76 | candidato de carry mercado, no costo BingX |
| OI BTC OKX | 1,5 B USD, +3,45% | +0,8, 76 | venue específico, ruido |
| DVOL BTC/ETH | 73,98 / 79,28 | +0,0 / +0,8, 252 | obs 16/12, nivel alto, cambios ruido |

- Las 78 observaciones diarias del radar empiezan 01/10; percentil de esta muestra no equivale a máximo histórico. [rad 17/12]
- L/S ETH z −2,7 no prueba entrada de cortos nueva: ratio de cuentas y cambio de composición. [rad, juicio 17/12]

#### ETF, posicionamiento y opciones

- Último día ETF spot publicado **16/12: −6.360 BTC / −281,60 M USD**; fila 17/12 sin publicar, no cero. [cg mercado/institucional 17/12]
- FBTC aportó −3.110 BTC; 6 de 9 filas diarias publicadas negativas, sin tratar fila acumulada como décimo día. [cg mercado 17/12]
- AUM de 20 filas 66,19 B vs total 66,21 B (diferencia 0,03%); el ETF es vehículo, no índice BTC. [cg institucional 17/12]
- COT CME obs 14/12: leveraged funds **−2.689 contratos netos**, asset managers **+2.224**; contratos, no USD ni BTC spot. [cg institucional 17/12]
- Posicionamiento COT de la CFTC es semanal y llega con rezago; no explica por sí solo el rebote 17/12. [cg institucional 17/12]
- OI opciones E4: calls 378.611 BTC, puts 307.836 BTC (55,16/44,84); interés abierto no es demanda direccional limpia. [cg institucional 17/12]
- Strike mayor de OI en put Deribit BTC-25DEC26-40000-P; puede reflejar cobertura o venta de puts, sin inferir dirección del titular. [cg institucional 17/12]
- Reservas etiquetadas Coinbase Pro −37.803 BTC 7d, −106.231 30d; Binance +31.731 30d: destinos y causalidad N/D. [cg institucional 17/12]

#### Derivados, liquidaciones y ejecución

| Ventana CG | Total | Long | Short | Lectura limitada |
|---|---:|---:|---:|---|
| 24h móvil | **477,70 M USD** | 89,27 M | 388,43 M | 81,3% shorts |
| 12h | 311,88 M | 66,79 M | 245,08 M | solapa 24h |
| 4h | 34,81 M | 15,12 M | 19,68 M | purga desacelera |
| 1h | **4,37 M** | 3,74 M | 0,63 M | mayormente largos localmente |

- Última hora = 0,91% del total 24h, menor al 4,17% uniforme; la intensidad inmediata se redujo, sin declarar terminado el proceso. [cg liquidaciones 17/12]
- BTC 193,49 M y ETH 143,80 M, 84,1% y 82,1% shorts respectivamente; total por activos no se extrapola a otro ámbito. [cg liquidaciones 17/12]
- Mapa Binance Model 1: niveles abiertos 417,9 M, 70% largos debajo/30% shorts arriba; no son liquidaciones ejecutadas. [cg liquidaciones 17/12]
- En ese mapa `Liquidated in 24h` **42,3 M** para BTCUSDT Binance; no equiparar con BTC global 193,49 M. [cg liquidaciones 17/12]
- Imán de shorts 46.559,5–46.728,8 (+1,58%) y largos 44.471,7–44.669,2 (−2,94%) desde su foto; no son objetivo/stop. [cg liquidaciones 17/12]

| CVD BTC, granulado | Ventana total UTC | Perp | Spot | Coinbase Spot |
|---|---|---:|---:|---:|
| 15m | 16/12 00:45 → 17/12 22:00 (~45h) | **+565,3 M** | **+171,1 M** | −33,69 M |
| 1h | 10/12 09:00 → 17/12 22:00 (~7,5d) | −61,21 M | **−441,3 M** | −442,3 M |
| 4h | 17/11 16:00 → 17/12 20:00 (~30d) | −10,45 B | **−1,55 B** | −1,26 B |

- CVD spot ~45h es el primer giro positivo de la prueba corta del acta A6; 7,5d y 30d siguen vendedores. [cg orderflow, acta A6 17/12]
- Las vistas 15m/1h/4h son granularidad de barra, no ventana total; no comparar montos como si fueran tres intervalos disjuntos. [cg orderflow 17/12]
- Barra footprint 15m abierta a 19:12 BA: delta −273 BTC y POC 45.800; no usar como cierre de vela. [cg orderflow 17/12]
- Profundidad pasiva ±1% futuros +11,4%, spot agregado −1,1%, Coinbase −0,2%; no demuestra compras ejecutadas. [cg orderflow 17/12]
- Binance Perp pasó de +18,6% a +2,1% en cinco minutos; libro movible, sin absorción estable. [cg orderflow 17/12]
- B4 agregado 6/27 a ±0,5%, imbalance +3,4%: no promediar con libros B3 ±1%. [cg orderflow 17/12]
- Ninguna pared del libro define invalidación antes de un pivote de precio y una recotización BingX. [cg orderflow, juicio 17/12]

#### On-chain: observación 16/12, rezago de un día

- Diez paneles on-chain CoinGlass sin anomalía de extracción, pero todos observan 16/12. [cg onchain 17/12]
- Accumulation Balance por cohorte no prueba compras netas ejecutadas el 17/12. [cg onchain 17/12]

### §3-D · SEC EDGAR condicional

- Consulta **COMPLETA** 33/33 a 16:06:46 BA, vigente hasta 18/12 10:06:46; **cero nuevos** desde la corrida anterior. [arb SEC 17/12]
- Historial NUEVO 7d conserva COST 10-Q del 16/12, JPM/UNH 8-K del 15/12, EQIX/JNJ 8-K del 14/12 y COST 8-K del 10/12; persistencia no es noticia nueva. [arb SEC 17/12]
- Índices SEC JNJ 8-K muestran ítems 5.02/9.01 y EX-99.1; EQIX 8-K 8.01/9.01 y anexos EX-1.1/4.2/5.1. Índice no sustituye lectura sustantiva de anexos. [ver SEC 17/12]
- EPS/ingresos de COST de filing histórico no se comparan con consenso ausente; prioridad ALTA sólo ordena lectura. [arb SEC, acta A9 17/12]

## §4 · Paneles, delta y frescura

### §4-A · NBD, volatilidad, Japón y oro

| Panel | Lectura 17/12 | Cambio vs acta | Calidad |
|---|---|---|---|
| NBD SPY 1W | **DATOS INSUFICIENTES 2/5**; comprador 82,96% | 51,59→82,96%; mínimos 455→146 | A/D alternativo y participación 50/200 N/A |
| VOL SPY 1D | ELEVATED 52,3, 7/7; VIX 20,26 | VIX pantalla −3,51 | fuente panel, no VIXCLS oficial de hoy |
| MOVE panel | 87,84 +1,27 | debajo de 100 | fuente comercial, sin gatillo Estado |
| BVIV panel | 73,72 pct 95,6 EXTREME | −6,91 | IV no es DVOL radar |
| JPC USDJPY 1D | PRESIÓN FX; USDJPY 162,222, JGB30 3,788 | JGB bajo 4% | último cierre 16/12, audit N/E |
| Gold Macro XAU 1W | score 39 bajista, técnico 80 alcista | sin actualización de dato | `Data as of` 12/12, WALCL 07/12 |

- NBD declara cierre confirmado pero sólo 2/5 capas; 82,96% comprador no es 90% day y 146 mínimos supera umbral <100. [pan mercado 17/12]
- JPC advierte historia insuficiente + CPI non-vintage y muestra barra actual provisional; no anticipar BOJ desde 3,788 del 16/12. [pan mercado 17/12]
- Gold Macro dice «divergencia» y «sin divergencias notables» en textos distintos; conflicto interno persistente. [pan mercado, acta A9 17/12]
- Oro TV +1,17%, DXY −0,51% hoy; el panel semanal antiguo no explica ni valida causalidad de ese par. [met, pan mercado 17/12]

### §4-B · MRI, FCI, DXY, Risk Learning, CORI, RRP

| Panel | Valor y fecha efectiva | Uso limitado |
|---|---|---|
| MRI SPY 1W | SLOWDOWN EMA −39,7, confianza 97,5%, amplitud 1/5 | semana abierta, modelo propio |
| FCI SPY 1W | −1,45, percentil 11, restrictivo | Data as of **09/12** |
| DXY Narrator SPY 1D | z nivel +1,92σ, índice custom 105,02 | obs FX/DXY/VIX **16/12** |
| Risk Learning SPY 1W | Overall 24,5, STRESSED; liquidez 3,8 | HY/IG/SOFR snapshot mixto WIP |
| CORI SPY 1W | confirmado 41,3 NORMAL; vivo 39,9 | cierre confirmado 11/12; 14/14 propio |
| RRP SPY 1D | panel 1/3, real10 2,77% | cierre 15/12, atribución congelada |

- FCI «LIVE» describe fuentes disponibles, no que el nivel del 09/12 incorpore el rally o BCE del 17. [pan régimen 17/12]
- Risk Learning declara DATA OK y a la vez tres fuentes diarias nuevas no incorporadas al snapshot 1W; preservar esa reserva. [pan riesgo 17/12]
- CORI categoría Market Sentiment **13%** mientras narrativa dice **50%**; no corregir inventando promedio. [pan riesgo 17/12]
- RRP no publica paneles 2/3; la disponibilidad de REAL10 en Estado no permite atribución desde panel bloqueado. [pan riesgo, arb Estado 17/12]

### §4-C · Precio y participación por ETF, TV 18:15

| ETF/instrumento | Variación | Vol/prom 10 | Lectura específica |
|---|---:|---:|---|
| SPY | +3,30% | 1,10× | rebote con volumen algo mayor |
| QQQ | +4,48% | 0,97× | liderazgo growth |
| RSP | +1,74% | 0,86× | equiponderado positivo, rezaga |
| IWM | +2,47% | 0,93× | small caps suben, sin breadth NYSE certificada |
| XLK | +5,73% | 0,90× | dispersión tech |
| XLP | +0,32% | 0,73× | defensivo rezaga |
| XLF | +2,01% | 0,75× | precio positivo vs HY rojo |
| HYG | +0,22% | 1,02× | ETF no sustituye spread OAS |
| TLT / IEF | −1,31% / −0,70% | 1,11× / 1,01× | duración pierde con rally |
| DXY / USDJPY | −0,51% / −0,42% | — / 0,92× | dólar cede, FX aún zona vigilancia |
| XAUUSD / Brent futuro | +1,17% / +4,04% | 0,65× / 0,94× | oro y energía divergen de ayer |

- SPY, QQQ y XLK registran dos sesiones positivas documentadas, pero vector general exige dos sesiones de reparación **multifrente**, no sólo precio. [met 16–17/12, acta A3]
- Un QQQ +4,48 con RSP +1,74 y NBD bloqueado es mejor cinta, sin probar expansión estructural NYSE. [met, pan mercado 17/12]

## §5 · Delta contra el acta y scorecard

| Acta | Delta comprobable 17/12 | Tesis/decisión |
|---|---|---|
| A1 cobertura | sesión documentada 12; captura 18h atrasada | racha previa a 02/12 desconocida |
| A2 crédito | HY −2 pb, IG plano, cola +2 pb | mejora parcial, sin cruce de umbral |
| A2 volatilidad | VIX oficial 25,40→23,77 obs 16/12; pantalla ~20 hoy | 2/2 rojo aún |
| A2 fondeo | SOFR 4,20→4,18 | z −0,6, no tensión persistente demostrada |
| A3 vector | segunda rueda de alza equity, no segunda reparación de crédito/amplitud | general ↓ retenido |
| A4 T1 | HY >3,5, CCC−BB 1.131 | freno de crédito **a favor**, cola excepción |
| A4 T2 | MOVE <100, NBD 2/5, 146 mínimos | éxito de amplitud **NO EVALUABLE** |
| A4 T3 | CVD spot ~45h +171,1 M, ETF 16/12 negativo | tesis BTC **debilitada en corto**, no falsada |
| A4 T4 | XLK +5,73 vs XLP +0,32 | dispersión fuerte, criterio predictivo pendiente |
| A4 T5 | housing débil, claims iniciales bajos, bonos pierden | mezcla; empleo/bonos/breakeven alineados N/D |
| A4 T6 | ya FALSADA al 15/12; dólar baja hoy | mantener cerrada |
| A6 escenarios | rally amplio de ETFs, sin spread/NYSE | ajustar pesos subjetivos con cautela |
| A7 modelo A | caja 75 / duración 15 / RSP 10 | mantener pesos, revisar duración |
| A7 modelo B | no hay pivote BingX ni ETF 17 publicado | 0% nuevo, vigilar spot |

### §5-A · Pruebas prerregistradas

| Prueba de acta A10 | Evidencia de hoy | Calificación |
|---|---|---|
| compresión conjunta HY/IG | HY −2 pb, IG plano, freno HY activo | **PARCIAL, no reparación** |
| BCE y transmisión | +25 pb confirmado, precio FX/bonos mixto | evento verificado, causalidad N/D |
| Philly regional | actividad 2,3 vs 6,3 | enfriamiento regional confirmado |
| MU definición | GAAP 41,19; no-GAAP 39,93; revenue 63,613 bn | publicado primario; sorpresa consenso N/D |
| ETF 16/12 | −6.360 BTC publicado | **FALLA** para reentrada |
| CVD spot | +171,1 M ~45h; negativo 7,5d/30d | **PASA corto; FALLA persistencia** |
| NBD | comprador 82,96, 50d N/A, 146 mínimos | conjunto **NO EVALUABLE** |
| BOJ | decisión futura al corte | **PENDIENTE** |
| Ken mes/revisión | octubre, SIN_NUEVA_PUBLICACION | sin cambio de tesis |

- No sumar nueve pruebas de unidades y tiempos diferentes para fabricar porcentaje de acierto. [acta A6, arb/cg/ver 17/12]
- La frase «AI Revolution» de X es sentimiento; la validación primaria de Micron corresponde al trimestre fiscal y guía, no a todas las empresas de la cadena. [X, ver Micron 17/12]

## §6 · Semáforo por frente

**🔴 EVITAR riesgo nuevo ↓ — TABLERO INCOMPLETO.** HY y VIX oficiales mantienen frenos; NBD y RRP son dos frentes NO MEDIBLES. El rebote mejora la cinta y reduce la presión inmediata, sin segunda sesión de reparación macro confirmada. [acta A3/A5, arb, pan, met 17/12]

| Frente | Color/vector | Evidencia que gobierna | Falsadores en ambas direcciones |
|---|---|---|---|
| Crédito | 🔴 ↓; cola parcial → | HY 3,89 >3,50, IG plano, CCC−BB <1.150 | mejora: HY apaga freno y cola permanece bajo umbral; deterioro: cola ≥1.150 con HY rojo |
| Volatilidad | 🔴 ↓ bajo presión | VIX oficial 2/2, pantalla hoy ~20, MOVE <100 | mejora: VIX oficial sale de rojo en observaciones válidas; deterioro: VIX y MOVE >105 juntos |
| Equity | 🟡 ↑ táctico, estructura N/D | SPY/QQQ fuertes, RSP rezaga, NBD 2/5 | mejora: amplitud NYSE medible + comprador >50; deterioro: mínimos se expanden con cobertura válida |
| Fondeo | 🟡 → | SOFR −2 pb, EFFR estable | mejora: diferencia normaliza sostenida; deterioro: tensión persistente corroborada |
| Duración | 🟡 ↓ táctico | TLT/IEF caen al subir equity | mejora: cubre estrés en 20/60 días; deterioro: cae junto a acciones repetidamente |
| Dólar/Japón | 🟡 → | USDJPY en banda, JGB30 <4; BOJ pendiente | mejora: FX cede sin salto JGB; deterioro: FX/JGB y transmisión corroborados |
| Oro | 🟡 → | precio +1,17%, panel macro rezagado | mejora: drivers frescos alineados; deterioro: pierde fuerza multimoneda y precio |
| BTC/cripto | 🟡 ↑ táctico, riesgo estructural 🔴 | CVD ~45h positivo, ETF negativo, Coinbase largo vendedor | mejora: ETF publicado no adverso + spot persistente + ratio largo menor; deterioro: spot revierte con nuevo OI/liquidación |

- Color general no es el promedio de colores locales; el vector ↑ táctico de equity/BTC no reemplaza la regla de dos sesiones de régimen. [acta A3, juicio 17/12]

## §7 · Dónde sí/no, 24–72 horas y escenarios de 2–6 semanas

**Sí para observación:** efectivo y tasa corta según moneda/vehículo, próximas observaciones HY/VIX, breadth NYSE, respuesta de semiconductores a Micron y cadena de packaging/memoria. [acta A7, arb, met, artículo 17/12]

**No para ejecución hoy:** aumentar beta por rebote aislado, perseguir MU tras after-hours, comprar BTC por mapa de shorts, vender BTC por ETF de ayer, o operar FX con setup 1,5:1 del panel. [juicio, met, cg, pan 17/12]

| Foco 24–72h BA | Fuente necesaria | Qué cambia el diagnóstico |
|---|---|---|
| 18/12 00:30 tasa BOJ; 03:30 conferencia | [agenda](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md) y BOJ primario | tasa, tono, JGB30/USDJPY en secuencia, no rumor |
| 18/12 apertura EE. UU. | precio y volumen MU/NVDA/QQQ/RSP | si guía Micron se transmite más allá de after-hours |
| próxima publicación ICE/FRED | Estado con `observation_date` | HY/IG y cola juntos, VIX contador |
| siguiente NBD/RRP | paneles propios | 50d/200d genuino y atribución real |
| ETF 17/12 cuando publique | CoinGlass con timestamp | signo/magnitud; no imputar guion |
| nueva captura 18h | repo cripto-radar tras corrida | amplitud real y foto del día |
| próxima encuesta/vivienda | fuente primaria + calendario reparado | si debilidad actividad se amplía o revisa |

| Escenario subjetivo 2–6 semanas | Peso | Condiciones | Falsador observable |
|---|---:|---|---|
| A: rebotes potentes dentro de régimen frágil | **50%** | HY/VIX siguen rojos, tecnología lidera, breadth incompleta | compresión oficial conjunta y participación NYSE válida |
| B: rango con alivio crediticio gradual | **35%** | HY empieza a ceder, MOVE <100, ETF/spot mejoran | cola se reactiva o spot vuelve a vender con fuerza |
| C: reparación ordenada | **15%** | frenos apagados, amplitud amplia, volatilidad normaliza | HY permanece rojo o breadth falla tras cobertura |

- Los pesos suman 100%; desde 55/35/10 del acta, cinco puntos pasan de deterioro a reparación por la fuerza de precio, manteniendo el escenario base frágil. [acta A6, juicio 17/12]
- Son probabilidades de mesa sin calibración estadística; el artículo sectorial amplía escenarios de beneficiarios, no cambia las probabilidades por sí mismo. [artículo, juicio 17/12]
- Si BOJ sube tasas o modifica guía, revisar FX/JGB y duración después de la publicación; no inferir el resultado antes de 00:30 BA. [arb calendario, juicio 17/12]

## §8 · Plan moderado: cartera modelo, no tenencias constatadas

| Bloque | Acta A7 | Hoy modelo | Acción |
|---|---:|---:|---|
| Cash / renta fija muy corta | 75% | **75%** | mantener opcionalidad ante BOJ, HY y dos frentes bloqueados |
| IEF/TLT | 15% | **15%** | mantener sin ampliar; duración pierde hoy |
| RSP | 10% | **10%** | mantener sin perseguir rebote; NBD no valida amplitud |
| Defensivos adicionales | 0% | **0%** | seguir cerrados hasta transmisión corroborada |
| Total | 100% | **100%** | asignación hipotética |

- **Cash** preserva capacidad de entrar cuando se apaguen frenos; carry real depende de divisa, instrumento, impuestos y comisiones. [acta A7, juicio 17/12]
- SOFR/EFFR publicados no son tasa garantizada para el usuario ni sustituyen rentabilidad neta de una colocación argentina o en USD. [arb Estado 17/12]
- **RSP:** invalidación de una entrada nueva requiere precio, estructura y stop anterior a la orden; semáforo macro sólo limita tamaño. [acta A7, met 17/12]
- **IEF/TLT:** invalidar tesis de cobertura si en estrés nuevo acciones y precio de bonos caen juntos repetidamente; la caída de hoy con acciones arriba no es ese test. [arb Estado, met 17/12]
- Presupuesto de pérdida **B**: tres stops consecutivos dentro de B; pérdida máxima por stop ≤B/3 con comisiones/deslizamiento. [acta A7]
- Tamaño nominal máximo = (B/3)/(distancia porcentual al stop + fricciones), sujeto a límites de concentración. [acta A7]
- R/R neto ≥2:1 desde entrada a objetivo independiente; sin entrada/stop/objetivo recientes, R/R N/D y **ninguna adición accionable**. [acta A7, juicio 17/12]
- La tesis de Mugalli sugiere una lista de investigación de TSMC, packaging/test/memoria; no altera pesos modelo sin valoración, cotización, riesgo de divisa y régimen. [artículo, juicio 17/12]

## §9 · Plan arriesgado: condiciones antes de cualquier orden

| Rama | Riesgo nuevo ahora | Activación y stop previo |
|---|---:|---|
| BTC largo táctico | **0%** | CVD spot persiste en ventanas comparables, ETF publicado no adverso, L/S menos cargado; stop bajo pivote del contrato BingX |
| BTC corto táctico | **0%** | ruptura/pullback fallido y spot vendedor; stop sobre pivote, sin perseguir purga de shorts |
| ETH/SOL/alts | **0%** | flujo propio, liquidez, BTC estable y precio del instrumento, no top 10 extrapolado |
| Beta semis/tech | **0%** | reacción post-Micron sostenida, amplitud y crédito convergentes, stop técnico independiente |
| Crédito HY | **0%** | spreads oficiales comprimen y freno HY se apaga; ETF HYG positivo solo no basta |

- El largo táctico cancelado en el acta A7 **continúa cancelado**; no se afirma cierre del BTC spot de largo plazo del usuario. [acta A7, cg 17/12]
- BTC TV 46.102,34 USDT 18:15 y CG ~45.865 USD 19:21 son fotos <3h al corte, pero **ninguna es una cotización del contrato BingX** ni define stop. [met, cg 17/12]
- Funding BingX BTC vigente **+0,0085%/8h**, último +0,0061%, anualizado 30d **+5,3%**; largo paga corto. [arb Estado §5 17/12]
- ETH BingX vigente **+0,0100%/8h**, último +0,0100%, anualizado 30d **+5,1%**. [arb Estado §5 17/12]
- Hold ilustrativo 1x por 2–6 semanas al ritmo anual 30d constante: BTC ~0,20–0,61%; ETH ~0,20–0,59% nominal, antes de fees. [arb Estado, estimación 17/12]
- Funding OKX radar 7,15% BTC y 10,95% ETH anualizados miden otro venue y no costo personal BingX. [rad, arb Estado 17/12]
- Con tres stops ≤B y R/R neto ≥2:1, faltan B, pivote, objetivo y precio de contrato; tamaño y R/R concretos **N/D**, por eso cero ejecución nueva. [acta A7, juicio 17/12]

## §10 · Gaps y propuestas pendientes

| Brecha | Estado 17/12 | Próxima acción de control, sin cambiar regla |
|---|---|---|
| Captura 18h | sólo 16/12 22:44 | observar cron demorado; si persiste, Run workflow + Sync + releer |
| Estado workflow | cálculo/commit sí, control final falla | revisar timeout Nasdaq; reintentar Estado tras reparar acceso |
| Calendario Nasdaq | 16–17 timeout, cero filas | fuentes primarias y recolección manual hasta reparación |
| Resultados Nasdaq | siete fechas timeout | no construir consenso/sorpresa; conservar comunicado MU aparte |
| MU consenso | X 38,38/62,16; repo N/D | verificar proveedor, período, GAAP/no-GAAP y timestamp prepublicación |
| MU SEC | comunicado después de consulta monitor | CIK/accession/período cuando haya filing, sin atribuir fallo prematuro |
| Housing | inicios −7,1 con ±12,6 | observar revisión y permisos/pendientes por definición |
| NBD | 2/5, 50d/200d N/A | recuperar feed NYSE genuino, no rellenar con CG 9.018/2.742 |
| RRP | 1/3, atribución congelada | esperar paneles 2/3, mantener REAL10 separado |
| CORI | sentimiento 13 vs narrativa 50 | corregir texto del indicador sin reactivar umbral viejo |
| FCI/Gold | obs 09/12 y 12/12 | mostrar rezago explícito en UI y esperar cierre 1W |
| Risk Learning | HY/IG/SOFR mixtos WIP | reevaluar cierre semanal, no recalibrar score |
| OI BTC CG | A1 +1,20 vs A3 −2,78 | auditar unidad, ventana y denominador; excluir dirección |
| Options OI delta | +837,47% artefacto | usar E4 para stock, no cambio 24h |
| B5 orderflow | ceros corregidos, muro 744.000 | auditar formato y filtro de distancia |
| Captura institucional nueva | primera serie schema 4 | no comparar COT/reservas con inexistente histórico capturado |
| Coinbase reserve | salida etiquetada, destino desconocido | no afirmar transferencia a Binance/ETF sin trazabilidad |
| On-chain | obs 16/12 | preservar rezago y separación direcciones/usuarios |
| Ken French | 2026-10, sin mes nuevo | snapshot y SHA sólo si cambio o investigación |
| Artículo Mugalli | público parcial, resto pago | contrastar tesis con capex/guidance oficiales y valoración |
| Polymarket/Kalshi | sin archivo y volumen | excluir; <US$50.000 sería ruido |
| Sincronización proyecto | no certificada | verificar selección y versiones tras próximo Sync |
| Licencias | ICE, CG y NAR restringen reproducción | revisar antes de publicar extracto o tablas |

- Propuesta, sin activarla: crear ficha temática de semiconductores con capex, packaging, memoria, concentración de clientes y valoración; medir también falsadores. [artículo, ver Micron, juicio 17/12]
- Ningún umbral nuevo, z, contador o probabilidad automática se deriva del artículo ni del rally. [acta A5, juicio 17/12]

## §11 · Veredicto interpretativo

La rueda cambió la **cinta**, no todavía el **régimen**. La caída del VIX de pantalla y el rebote de tecnología conviven con el último HY oficial en zona roja y con amplitud NYSE incompleta. El giro del spot BTC en ~45 horas es el hecho táctico más interesante, pero falta persistencia en la ventana larga y flujo ETF nuevo. El comunicado de Micron respalda demanda actual de memoria y da contexto a la tesis de cuellos de botella de Mugalli; no valida sus proyecciones de 2028 ni compensa por sí solo crédito, tipos y valoración. Preservar caja mantiene flexibilidad mientras BOJ, crédito y amplitud resuelven estas contradicciones. [arb, met, cg, ver Micron, artículo, acta A2–A7 17/12]

### Fuentes y uso privado

- GitHub: [Estado](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/estado.md), [FRED](https://github.com/Ragnarok5155/fred-arbitro/blob/main/README.md), [calendario](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/calendario.md), [resultados](https://github.com/Ragnarok5155/fred-arbitro/blob/main/estado/resultados.md), [SEC](https://github.com/Ragnarok5155/fred-arbitro/blob/main/edgar-arbitro/estado/ultimo.md). [arb 17/12]
- Cripto: [radar](https://github.com/Ragnarok5155/cripto-radar/blob/main/ULTIMO.md), [captura](https://github.com/Ragnarok5155/cripto-radar/blob/main/CAPTURA_18_ULTIMA.md), [Ken puntero](https://github.com/Ragnarok5155/ken-french-arbitro/blob/main/estado/current.json). [arb 17/12]
- Primarias: [Micron IR](https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/default.aspx), [BCE](https://www.ecb.europa.eu/press/press_conference/monetary-policy-statement/2026/html/ecb.is261217~6ec8abb070.fi.html), [DOL](https://www.dol.gov/ui/data.pdf), [Census](https://www.census.gov/construction/nrc/pdf/newresconst_202611.pdf), [Philly Fed](https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/MBOS/2026/bos1226.pdf). [ver 17/12]
- Este informe es privado; antes de publicar un extracto o replicar datos ICE/CoinGlass/NAR, revisar sus licencias y restricciones. [arb, cg, ver 17/12]
