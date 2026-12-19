# Puesta en marcha del editor diario

El editor es **Claude Code trabajando sobre este repo**. Lo elegimos en lugar de un proyecto de chat porque Claude Code puede leer los insumos, correr el build y el verificador, y hacer commit y push. Un proyecto de chat puede escribir los textos, pero no publicarlos.

Lo que le da continuidad entre días no es la conversación: es `memoria/memoria.md`, que se actualiza y se sube en cada corte. Cada sesión puede empezar de cero y retomar exactamente donde quedó.

## Una sola vez

1. **Repo.** Crear `war-room-terminal` público en GitHub y subir todo el contenido de esta carpeta (renombrar `_github` a `.github`).
2. **Pages.** Settings → Pages → rama `main`, carpeta `/docs`.
3. **Secretos.** Settings → Secrets and variables → Actions:
   - `REPOS_TOKEN`: token *fine-grained* con **Contents: Read** sobre fred-arbitro, cripto-radar y ken-french-arbitro (solo si siguen privados).
   - `DISCORD_WEBHOOK`: URL del webhook del canal.
4. **Claude Code.** Abrir el repo en Claude Code: en la web (claude.ai/code, conectando GitHub) o en tu PC complementaria (`git clone` y `claude` dentro de la carpeta). Claude lee `CLAUDE.md` solo al abrir el repo.

## Cada día (unos 10 minutos tuyos)

1. **Subir los insumos.** En GitHub, en el repo **privado** `war-room-entrada` → *Add file → Upload files* → arrastrar los archivos del día dentro de una carpeta `AAAA-MM-DD/`. Nunca al repo público. Los nombres pueden venir como salen de cada herramienta: el editor los normaliza.
2. **Pedir el corte.** En Claude Code, escribir:

   > corte de hoy

3. **Revisar.** Claude muestra el inventario, la salida del verificador y el diff. Si todo está en verde, publica solo. Si algo falla, se detiene y te muestra el error.

## Qué controla cada cosa

| Riesgo | Protección |
|---|---|
| Que se rompa el diseño | `site/terminal.html` sellado con `operacion/candado.sha256`; el verificador corta el proceso si cambió |
| Que se filtren umbrales o fuentes | Filtro en el build + chequeo de la página publicada |
| Que la memoria crezca sin fin | Tope de 6.000 caracteres, 6 hilos, 5 tesis, 10 sesiones; el verificador rechaza si se pasa |
| Que se acumulen páginas viejas | El build guarda solo las últimas 30 en `docs/archivo/` |
| Que se invente un dato o el semáforo | Reglas en `CLAUDE.md`: cada cifra debe estar en un insumo; el semáforo sale de tu informe |
| Que se publique algo roto | El workflow de GitHub vuelve a correr el verificador antes de publicar |

## Cambiar el diseño más adelante

Pedirlo en una sesión aparte (*"quiero cambiar el diseño de…"*). Al terminar, Claude sella el nuevo diseño con `python build/verificar.py --sellar`. Sin ese paso, ningún corte posterior pasa la verificación.
