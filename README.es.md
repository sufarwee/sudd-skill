# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Idiomas:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | **Español**</sub>

> **Escribe los prompts en tu propio idioma. Tu modelo principal recibe una especificación breve en inglés.**

`sudd` convierte un prompt en tailandés, chino, japonés, árabe, ruso o en un inglés farragoso en una especificación técnica estructurada, usando un modelo pequeño en paralelo.

- **Elimina las palabras de relleno:** se descartan saludos, fórmulas de cortesía y repeticiones (a partir del nivel `L1`). Se mantienen los requisitos, las rutas de archivos y los detalles de errores.
- **Control de tokens:** ajusta por separado el nivel de entrada y el de respuesta. Los prompts muy cortos pueden salir más largos. *En el modo automático del chat, el modelo principal sigue recibiendo tu mensaje original y carga la skill.*
- **Sin cambiar de modelo:** nunca ejecuta `/model`, así que tu prompt cache se conserva.
- **Funciona con:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi y Trae.

**Autor:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**Repo:** https://github.com/sufarwee/sudd-skill • **Licencia:** Apache-2.0

---

## Instalación rápida

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Pegar → Enter → `y` → `1` → `1` → Listo*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Pegar → Enter → `1` → `1` → Listo*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Pegar → Enter → `1` → `1` → Listo*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Pegar → Enter → `1` → `1` → Listo*

### Opciones de instalación
```bash
npx sudd-skill --manual                                            # Se ejecuta solo con /sudd
npx sudd-skill --output-translate                                  # Add-on: activar la traducción de salida personalizada
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Instalar solo para las CLI/apps detectadas
npx sudd-skill --doctor                                            # Verificar instalaciones, permisos y conflictos
npx sudd-skill --uninstall [--purge]                               # Eliminar limpiamente las skills y las reglas automáticas
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # CLI concretas
```

---

## Arquitectura y flujo de trabajo

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Capturas de pantalla

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/claude-code.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/claude-code.webp" alt="/sudd in Claude Code" width="100%"></a><br><sub>Claude Code</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-cli.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-cli.webp" alt="/sudd in Antigravity CLI" width="100%"></a><br><sub>Antigravity CLI</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-app.webp" alt="/sudd in Antigravity app" width="100%"></a><br><sub>Antigravity app</sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/gemini-cli.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/gemini-cli.webp" alt="/sudd in Gemini CLI" width="100%"></a><br><sub>Gemini CLI</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/codex-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/codex-app.webp" alt="/sudd in Codex (ChatGPT app)" width="100%"></a><br><sub>Codex (ChatGPT app)</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-cli.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-cli.webp" alt="/sudd in OpenCode CLI" width="100%"></a><br><sub>OpenCode CLI</sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-app.webp" alt="/sudd in OpenCode app" width="100%"></a><br><sub>OpenCode app</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/jcode.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/jcode.webp" alt="/sudd in JCode" width="100%"></a><br><sub>JCode</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/deepseek-harness.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/deepseek-harness.webp" alt="/sudd in DeepSeek Harness" width="100%"></a><br><sub>DeepSeek Harness</sub></td>
</tr>
</table>

## Vista previa (Claude Code y Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + subproceso `haiku`)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` y estadísticas `-s`)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## Qué se instala

- **Configuración:** `~/.sudd/config.json`, compartida por todas las CLI. Valores predeterminados: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Regla automática:** se añade una sola vez a `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` y `QWEN.md`.
- **Estadísticas:** `~/.sudd/stats.json` y `history.jsonl`.
- **Skill** (`SKILL.md` + `distill.py`):

| Herramienta | Carpeta de la skill |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (y la carpeta de datos de la app, si está instalada) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## Cómo funciona

### Destilación de la entrada

El texto en tailandés y CJK puede ocupar 2–3× más tokens que en inglés. `sudd` lo traduce y comprime con un modelo pequeño en un proceso aparte:

| Si usas | Modelo pequeño |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, con `gemini-helium-medium` como alternativa |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` o tu proveedor en la nube |

Para ahorrar tu cuota de Haiku, elige Gemini 4 Hydrogen mediante `agy` CLI en la primera instalación, con `--provider=agy` o con `/sudd provider agy`.

Cada ejecución muestra lo que ha ahorrado:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

Las referencias a imágenes y las rutas de archivos permanecen con su paso, y las peticiones compuestas se dividen en tareas numeradas.

### Traducción de la salida (opcional)

En los modelos insignia, los tokens de salida cuestan 3–5× más que los de entrada. Actívala con `/sudd output on`: el modelo principal responde en inglés y después el modelo pequeño traduce la respuesta completa a tu idioma, sin resumir.

Cuando está desactivada (valor predeterminado), el modelo principal responde en tu idioma y `sudd` no toca la salida.

La longitud de la respuesta se configura aparte del nivel de entrada: `/sudd output level L0|L1|L2|L3`.

**Medido:** un mismo informe de error ocupó en Claude Sonnet 5.5 98 tokens en tailandés y 42 en inglés (33 y 30 en Gemini Flash), diciembre de 2026. Que traducir las respuestas ahorre dinero depende del modelo y de la longitud; la traducción también consume tokens.

**Benchmark inicial (muestra pequeña):** las respuestas en inglés usaron entre 24 % y 50 % menos tokens de salida del modelo principal que en tailandés. Volver a traducir solo compensa si el modelo pequeño es mucho más barato. Déjalo desactivado hasta medirlo en tu uso. Tablas y límites: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### Experimental: enviar inglés corto al modelo principal (proxy local, solo Claude Code)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` inicia un proxy local en 127.0.0.1, reescribe solo el último prompt a inglés corto antes de que llegue a la API y reenvía los turnos anteriores idénticos byte a byte para que la caché de prompts siga siendo válida. Ante cualquier error envía el original. Probado solo con `claude -p`; agy y Codex no están soportados. Cifras reales: una petición de Claude Code son unos 98k tokens de entrada (skills, herramientas, contexto), así que la reescritura ahorra apenas decenas de tokens. No se envía nada salvo a la API de Anthropic que ya usas.

### Otros proveedores

`distill.py` no necesita paquetes de Python. Elige un proveedor con `/sudd provider <name>`:

| Proveedor | `provider` en la configuración | Modelo ligero predeterminado | Autenticación / variable de entorno |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` or `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` or `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ `CLOUDFLARE_GATEWAY_ID` opcional) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | Ninguna (`LOCAL_LLM_BASE` opcional) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Ejemplo con Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **Claves API:** pásalas como variables de entorno. `sudd` no las escribe en su configuración y oculta los secretos en su historial. Para no usar ninguna clave, usa `--provider=agy` o `--provider=local`.

---

## Subagentes y orquestadores

Con el hook activado, cada subagente de Claude Code, Codex y Qwen CLI recibe una regla corta: no volver a ejecutar sudd e informar en inglés conciso. Los informes de los agentes llegan intactos al agente principal. Probado en vivo solo en Claude Code.

Si un orquestador inicia trabajadores como procesos separados (`claude -p`, `codex exec`...), define `SUDD_SWARM_WORKER=1`. Sin ello, un encargo que contenga `in folder` puede responderse como tarea de archivos y el trabajador no arranca:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

Al actualizar desde una versión anterior, ejecuta `/sudd hook on` otra vez y abre una sesión nueva. [Detalles (en inglés)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## Cómo usarlo

### Niveles de compresión (`L1` predeterminado)
| Nivel | Modo | Comportamiento |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | Traducción técnica precisa al inglés sin omitir ningún detalle. |
| **`L1`** | **Balanced *(Predeterminado)*** | Inglés conciso con compresión ligera; conserva todas las rutas, errores y casos límite. |
| **`L2`** | **Key Bullets** | Estructurado en 3–5 viñetas concisas en inglés que preservan cada requisito. |
| **`L3`** | **Ultra Short** | Destilado en 1–3 líneas ultracompactas (la longitud de la respuesta se ajusta aparte con `output_level`). |

### Comandos en el chat y la CLI
```text
/sudd <prompt>             # Ejecutar al instante (en modo auto y manual)
/sudd L0|L2|L3 <prompt>    # Cambiar el nivel de compresión para un solo prompt
/sudd set L0|L1|L2|L3      # Definir el nivel predeterminado en ~/.sudd/config.json
/sudd target en|same       # en = traducir a EN + comprimir (predeterminado) | same = solo comprimir
/sudd output on|off        # Activar/desactivar el add-on de traducción de salida
/sudd show on|off          # Muestra la versión en inglés de tu prompt, para revisarla o aprender inglés (desactivado por defecto). Claude Code: la muestra el hook con el modelo pequeño, sin coste extra. Otros CLI: la imprime el modelo principal, lo que cuesta tokens de SALIDA extra al precio de salida del modelo (varía según proveedor y modelo)
/sudd trigger list|add|rm  # Palabras trigger: list | add <palabra> | rm <palabra> (tareas de archivos y web sin tokens, ver Word-trigger)
/sudd output level L0|L1|L2|L3  # Ajustar la extensión de las respuestas con independencia del nivel de entrada
/sudd output lang <code>   # Definir el idioma destino de la traducción de salida (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Definir el proveedor backend (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Alternar entre modo automático en segundo plano y solo /sudd
/sudd log                  # Historial reciente
/sudd stats daily|weekly|monthly  # Ahorro por día / semana / mes
/sudd status               # Ajustes: proveedor, modelos ligeros, barra de estado, hook
/sudd usage                # Tokens ahorrados hoy / ayer / semana / mes / últimos 7 días
/sudd stats                # Actividad: rachas, día más activo
/sudd config               # Niveles, idioma, traducción de salida
/sudd tools                # Tokens ahorrados por herramienta (Claude Code, agy ...)
/sudd stats today|yesterday  # Tokens ahorrados hoy / ayer
/sudd stats 7|14|30         # Últimos N días, una fila por CLI
/sudd                      # Menú corto
/sudd help all             # Lista de todos los comandos
/sudd reset 7|14|30       # Conservar solo los últimos N días (→ ~/.sudd/backup/)
/sudd reset all           # Borrar todo (→ ~/.sudd/backup/)
/sudd statusline on|off   # Mostrar u ocultar la barra de estado en Claude Code, agy, Qwen CLI
/sudd hook on|off         # Destilar y contar automáticamente cada prompt que no esté en inglés (Claude Code, Codex, Qwen CLI, agy; abre una sesión nueva)
raw: <prompt>                  # Saltarse sudd en un solo mensaje
```

Estadísticas en terminal, add-on de traducción de salida e historial (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Total + desglose diario / semanal / mensual
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Solo desglose diario (también: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Historial reciente (últimos 10)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Barra de estado compacta de 1 línea (con el ahorro de hoy)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Activar el add-on de traducción de salida
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Previsualizar el metaprompt sin llamar a un LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Actualizar las skills automáticamente (conserva config y estadísticas)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Comprobar si hay una versión más reciente
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Ayuda
```

| Dónde ver las estadísticas | CLI |
|---|---|
| Barra de estado (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Última línea de cada respuesta o `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, otros (sin línea de estado personalizable) |


### Apps de escritorio y web

Estas ejecutan solo las instrucciones, no `distill.py`. El chat de Gemini y de ChatGPT no tiene el comando `/sudd`: pídelo con palabras normales.

- **ChatGPT:** pega [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) en Settings → Personalization → Custom Instructions.
- **Gemini (web y app para Mac):** en [gemini.google.com](https://gemini.google.com/), ve a Customize (o More) → Skills → Upload y elige [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). O pega `APP_PROMPT.md` en un Gem nuevo.
- **App de Claude, pestaña Chat:** sube `SKILL.md` en [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities), o pega `APP_PROMPT.md` en un Proyecto.
- **App de Claude, pestaña Code** (planes de pago): detecta automáticamente la skill instalada.

### Actualizar y desinstalar

Al actualizar se conservan tu configuración y tus estadísticas.

| Instalado con | Actualizar | Desinstalar |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | vuelve a ejecutar el comando de instalación | `npx sudd-skill --uninstall --purge` (requiere Node.js) |

También puedes actualizar desde cualquier instalación con `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code).

Sin Node.js, borra los archivos a mano y después elimina el bloque `SUDD_AUTO_RULE` de tu `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` o `QWEN.md`.

Limpieza de los archivos de la skill (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Limpieza de los archivos de la skill (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**Autor y responsable del mantenimiento:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: tareas sin tokens

Con una palabra trigger (por defecto `in folder` / `ในโฟลเดอร์`) en tu prompt, las tareas de archivos y web las resuelve Python puro sin llamar al modelo principal (0 tokens, la caché del prompt queda intacta). Lo que el código no reconoce va al modelo más pequeño, solo lectura. Ejemplos: `find class LoginForm in folder`, `zip src in folder`. Gestión: `/sudd trigger list|add|rm`. Tabla completa: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### Palabras trigger por defecto, avisos y límites

`/sudd trigger list` muestra todas las palabras trigger. Por defecto: `in folder`, `ในโฟลเดอร์` y las palabras git `commit เลย`, `push เลย`, `commit push เลย` (prompt completo: commit de lo staged / commit y push; nunca hace stage por ti).

- **No empieces con `/`.** Claude Code lee `/...` como su propio comando; `/push เลย` no funciona. Solo `/sudd ...` es válido.
- Los espacios en las palabras git no importan (`push เลย`, `pushเลย`); los caracteres de ancho cero se ignoran.
- Debe coincidir todo el prompt: `push เลยนะ` no es trigger, va al modelo y gasta tokens.
- No añadas como trigger una palabra que sea también de una tarea (`zip`, `unzip`, `mkdir`, `move`, `git status`): sudd quita los triggers antes de comparar y esa tarea deja de funcionar.
- Una lista propia sustituye por completo a la de por defecto; añade con `/sudd trigger add "<palabra>"`.

Nuevo: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` renombra solo dentro de la carpeta actual y nunca sobrescribe.

No se puede con 0 tokens: borrar, sobrescribir, commit con mensaje propio (`/sudd commit <msg>`), `git worktree`, crear o borrar ramas, `stash`, `reset`, `rebase` y todo lo que no esté en las tablas. Escríbelo normal (gasta tokens) o ejecútalo en la terminal con `!<comando>`.

<!-- sudd-v1.17-sync -->
### Cómo añadir o crear un nuevo word trigger

**A. Añadir una palabra trigger (sin código, 1 minuto)**

1. Elige una frase corta que no sea una palabra de chore (no `zip`, `unzip`, `mkdir`, `move`, `git status`). Ejemplo: `in project`
2. Ejecuta `/sudd trigger add "in project"` (en Claude Code cuesta 0 tokens; `/sudd wordtrigger add ...` también sirve)
3. Compruébalo: `/sudd trigger list` muestra todas las palabras, las palabras git y todos los chores
4. Úsala en una frase: `list todo in project`
5. Quítala cuando quieras: `/sudd trigger rm "in project"`

Funciona desde el siguiente prompt: sin reiniciar ni reinstalar. La lista se guarda en `~/.sudd/config.json` y `/sudd update` la conserva.

Una palabra trigger solo pasa el prompt a la vía local. Lo que puede hacer lo deciden los chores. Para enseñar una tarea nueva, crea un chore (B).

**B. Crear un chore nuevo (código, para desarrolladores)**

1. Abre `skills/sudd/scripts/distill.py` y escribe una función `fn(m, text, cwd) -> str` (modelo: `_mkdir` o `_mv`)
2. Añade una fila `(regex, fn)` a `CHORES`. Gana la primera coincidencia: pon las reglas específicas antes de las generales. Nombra lo que buscas `(?P<n>...)`
3. Mantenlo seguro: dentro de `cwd` (`_is_within`), nunca borres ni sobrescribas, limita la salida, devuelve `None` si dudas
4. Añade el prompt y la línea esperada a `test_web_dev_chores` en `tests/test_plugin_hook.py` y ejecuta `python3 -m unittest discover -s tests`
5. Copia los scripts a `~/.claude/skills/sudd/scripts/`. Funciona en el siguiente prompt sin reiniciar: el hook lanza un proceso nuevo por prompt

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## Apps de escritorio y Web (v1.17.0)

- **Git 0-token (solo hook de Claude Code 100%):** `/sudd push` (o `git push` exacto) y `/sudd commit <msg>` (solo cambios en stage, sin auto-add). No disponible en `agy` ni en apps de escritorio.
- **Apps de escritorio (Local MCP — parcial):** Sin hook previo al envío; el texto original llega primero al modelo principal. MCP es solo para UX/herramientas/estadísticas.
- **Ahorro real de tokens de entrada (planes gratis):** **Hotkey de macOS (`hotkey/`, `⌥⇧S`)** para cualquier app/web, o **extensión del navegador (`extension/`: Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — activar Developer mode y *Load unpacked* en `extension/` — solo en: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox y descargas: [guía (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **Otras apps/webs (Qwen, DeepSeek, etc.):** Solo instrucciones con `APP_PROMPT.md` (sin script local ni estadísticas `~/.sudd/`).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
