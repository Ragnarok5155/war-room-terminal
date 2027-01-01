# Reglas editoriales

## Qué nunca se publica

Nada de esto puede aparecer en `lectura_*.md`, `x-curado_*.md` ni en la página:

1. **Umbrales y reglas propias:** niveles de corte, bandas, contadores ("1/2", "×2"), condiciones de activación o de salida, distancias a un umbral ("a 32 pb de…").
2. **Funcionamiento interno** de indicadores, paneles o repos: componentes, ponderaciones, ventanas de cálculo, versiones, métodos de extracción.
3. **Referencias internas:** nombres de archivos, repos, carpetas, scripts, commits, horarios de corrida, enlaces a ChatGPT, Drive o GitHub.
4. **Proceso:** inventarios, arbitraje entre fuentes, errores, brechas y controles.
5. **Datos inventados.** Si no está en un insumo, no existe.

Se puede publicar todo dato de mercado (precios, spreads, tasas, flujos, volatilidad), el semáforo, el régimen, los escenarios con sus pesos y cualquier lectura cualitativa ("el crédito sigue ampliándose").

El **Trader** se publica como resultado (ideas, lectura, niveles de confirmación y descarte, ruedas que quedan, y tendencias), siempre con la marca "sin validar" mientras su archivo lo diga. Los niveles y el plazo de cada idea son la única excepción a la prohibición de condiciones de activación y de salida, y solo salen en la ventana TRD y en la versión para IA: el lector los necesita para saber cuándo una idea deja de valer. Nunca sus reglas ni un porcentaje de aciertos. No gobierna el semáforo ni cuenta como confirmación: en la Lectura solo sirve para contrastar.

Los **informes anual y semestral** se publican en edición corta, sin la receta (decisión de Elías, 30/12/2026):

- **Sí:** los planes con su postura, activo, plazo y resultado; el boletín de junio con aciertos y fallas; tesis, escenarios y pronóstico.
- **No:** umbrales, niveles de entrada, salida o descarte, tamaños, condiciones que activan un plan, ni cómo se mide el semáforo.

## Voz

- Español neutro, directo. Frases cortas. Primero el dato, después la lectura.
- Sin relleno ni frases de IA ("en un contexto de", "cabe destacar", "es importante señalar", "en resumen").
- Antítesis del tipo "X, no Y": máximo 3 por texto y 1 por sección.
- Palabras de función sin tope: régimen, vector, hilo, tesis, cartera. "Estructural": máximo 3 por texto.
- Sin emojis, salvo el semáforo del frontmatter (que no se muestra).
- Siglas: la primera mención se explica ("HY, high yield"), salvo VIX, BTC, ETF, Fed, IPC.
- Cierre de la Lectura: siempre *No es asesoramiento financiero.*

## Números

- Formato argentino: `1.154`, `3,76%`, `US$46.749`, `−0,33%` (signo menos tipográfico).
- Fechas `DD/MM`. Horas en Buenos Aires.
- Puntos básicos como `pb`. Variaciones con signo explícito.
- Cada cifra con su fecha si no es del día.

## Coherencia

- El semáforo, el veredicto y los escenarios cuentan la misma historia. Si el semáforo es rojo, la postura no puede ser agresiva.
- La etiqueta del semáforo describe el mercado: el color y su motivo principal ("Rojo, crédito en mejora"). Nunca el estado de los paneles: "Tablero incompleto" no se usa, aunque lo diga el informe.
- Es habitual que los paneles de amplitud y de tasas reales lleguen sin datos o atrasados. No es excluyente: no cambia la etiqueta ni frena el corte. Si importa para la lectura, se menciona una vez en el cuerpo, sin completar el dato faltante.
- Los pesos de los escenarios suman exactamente 100%.
- Lo que la Lectura afirma sobre el período tiene que coincidir con el panel **MES** (que se calcula solo).

## Lista X

- Fuente única: los archivos de X del día. Los lunes se suman los del sábado y el domingo: manda lo del lunes, cada punto del fin de semana lleva su fecha y se omite lo que el lunes ya superó. El límite de palabras no cambia. El contraste con datos usa solo `metricas`, `coinglass-*` y `docs/hoy.json`.
- Cada punto lleva una sola marca: **◆ dato**, **▲ consenso**, **▼ contraria**, **◇ rumor**.
- Un número roto o dudoso del original se omite o se reemplaza por el de los datos, aclarándolo.
- La lista X es el **canal de rumores**: el violeta del terminal le pertenece solo a ella.

## Hitos del gráfico

- Los hitos de EVO se agregan **solo cuando Elías los pide**. Nunca por iniciativa propia ni como parte de un corte.
- Cada uno lleva fecha, título corto y una frase con el dato, tomados de un insumo o de una Lectura ya publicada.

## Memoria y continuidad

- Los hilos tienen nombre estable, número de orden y uno de tres estados: **abierto**, **girado** o **cerrado**. Ningún hilo desaparece sin pasar por *cerrado*.
- Renombrar un hilo exige publicar los dos nombres una vez.
- La memoria guarda estado y decisiones, no datos que ya están en `entrada/`.
