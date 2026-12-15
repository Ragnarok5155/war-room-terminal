# WAR ROOM · plan de publicaciones sin suscripciones

## 1. Contrato y trazabilidad (iniciado)

- Normalizar publicaciones macro y EPS de los recolectores existentes en `hoy.json`.
- Conservar dato, consenso, anterior, fecha y fuente. Reservar la última consulta exitosa como `null` hasta que el recolector la informe; la hora de generación del archivo no equivale a una consulta exitosa. Calcular diferencias solo si las unidades son comparables.
- Publicar los registros en `hoy.md` para lectura por IA. Señalar explícitamente lo pendiente de verificación oficial.
- No reciclar el z-score de una serie FRED como z-score de sorpresa, ni llamar oficial al EPS de Nasdaq.
- Criterio de cierre: build y verificador pasan; ausencia de consenso produce `null`, sin inventar cifras.

## 2. Verificación macro oficial y revisiones

- Priorizar CPI, empleo, PPI y ventas minoristas de EE. UU. para mantener un universo acotado.
- Usar publicaciones y datos públicos de BLS (API v1 sin registro), Census y BEA según el indicador. El calendario ya conectado aporta expectativas de terceros; guardar su captura previa al evento para evitar usar consensos revisados después.
- Guardar primera publicación y revisiones como observaciones distintas, con hora y URL oficial. Unir por indicador, período y unidad; lo no comparable queda pendiente.
- Crear historial de sorpresas por indicador. Calcular z-score solo con una muestra anterior suficiente, usando consenso conocido antes de cada publicación.

## 3. Resultados empresariales verificados

- Enlazar Nasdaq con SEC EDGAR mediante CIK, período fiscal y definición de EPS. Los datos EDGAR/XBRL son públicos y no requieren clave.
- Extraer ingresos y EPS del trimestre con base y unidad explícitas; conservar EPS estimado e ingresos esperados como dato de terceros si está disponible gratuitamente.
- Guidance: solo declaración atribuible al comunicado o presentación; ausencia como `null`.
- Mostrar estado oficial/tercero/pendiente en la vista y en JSON. Evitar agregados sectoriales hasta tener cobertura comparable.

## 4. Vistas consultables

- Crear ventanas MACRO RELEASES y EARNINGS INTELLIGENCE desde el mismo contrato JSON, y ampliar `hoy.md`.
- Historial persistente por evento, no solo la última corrida; filtros por fecha, importancia, ticker y estado.
- Añadir pruebas de esquema, frescura, unidades y duplicados al verificador antes de publicar.

## 5. Reacción de mercado

- Guardar precios gratuitos con sello temporal de SPY, QQQ, DXY, rendimiento US10Y y BTC alrededor del evento, sujetos a cobertura y condiciones de uso de cada fuente.
- Calcular cambios en ventanas 15 min, 1 h y 24 h con horarios y calendario de negociación. Marcar ventanas sin datos y distinguir observación de causalidad.
- No reconstruir reacción intradía a partir de cierres diarios de TradingView/FRED.

## 6. Expectativas Fed y amplitud

- FedWatch: usar descargas históricas accesibles del sitio CME si el formato y permiso de uso son aptos. Guardar capturas antes y después; sin histórico previo no hay comparación retrospectiva fiable. No contratar API.
- Amplitud de EPS: calcular solo entre empresas con EPS y consenso comparables; mostrar tamaño y cobertura. Revisiones sectoriales requieren un historial de estimaciones capturadas antes del reporte.

## Fuentes gratuitas confirmadas

- SEC EDGAR: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- BLS API v1: https://www.bls.gov/developers/
- FRED: cuenta y clave gratuitas, no suscripción: https://fred.stlouisfed.org/help/account/fred-account-features/register
- CME FedWatch (herramienta e histórico): https://www.cmegroup.com/tools-information/quikstrike/cme-fedwatch-tool-user-guide.html

Las fuentes gratuitas pueden exigir registro, límites de consulta o condiciones de redistribución. Se comprueban antes de integrarlas al sitio público.
