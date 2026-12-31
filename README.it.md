# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Lingue:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | **Italiano** | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **Scrivi i prompt nella tua lingua. Il modello principale riceve una breve specifica in inglese.**

`sudd` trasforma un prompt in thailandese, cinese, giapponese, arabo, russo o in un inglese prolisso in una specifica tecnica strutturata, usando un piccolo modello a parte.

- **Taglia le parole di riempimento:** saluti, formule di cortesia e ripetizioni vengono eliminati (dal livello `L1` in su). Requisiti, percorsi dei file e dettagli degli errori restano.
- **Controllo dei token:** imposta separatamente il livello di input e quello della risposta. I prompt molto brevi possono allungarsi. *In modalità automatica in chat, il modello principale riceve comunque il messaggio originale e carica la skill.*
- **Nessun cambio di modello:** non esegue mai `/model`, quindi la prompt cache resta intatta.
- **Funziona con:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi e Trae.

**Autore:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**Repo:** https://github.com/sufarwee/sudd-skill • **Licenza:** Apache-2.0

---

## Installazione rapida

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Incolla → Invio → `y` → `1` → `1` → Fatto*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Incolla → Invio → `1` → `1` → Fatto*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Incolla → Invio → `1` → `1` → Fatto*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Incolla → Invio → `1` → `1` → Fatto*

### Opzioni di installazione
```bash
npx sudd-skill --manual                                            # Si esegue solo con /sudd
npx sudd-skill --output-translate                                  # Add-on: attiva la traduzione personalizzata dell'output
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Installa solo per le CLI/app rilevate
npx sudd-skill --doctor                                            # Verifica installazioni, permessi e conflitti
npx sudd-skill --uninstall [--purge]                               # Rimuove in modo pulito skill e regole automatiche
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # CLI specifiche
```

---

## Architettura e flusso di lavoro

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Schermate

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

## Anteprima (Claude Code e Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + sotto-processo `haiku`)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` e statistiche `-s`)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## Cosa viene installato

- **Configurazione:** `~/.sudd/config.json`, condivisa da tutte le CLI. Valori predefiniti: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Regola automatica:** aggiunta una sola volta a `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` e `QWEN.md`.
- **Statistiche:** `~/.sudd/stats.json` e `history.jsonl`.
- **Skill** (`SKILL.md` + `distill.py`):

| Strumento | Cartella della skill |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (e la cartella dati dell'app, se installata) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## Come funziona

### Distillazione dell'input

Il testo in thailandese e CJK può richiedere 2–3× più token rispetto all'inglese. `sudd` lo traduce e lo comprime con un piccolo modello in un processo separato:

| Se usi | Modello piccolo |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, con ripiego su `gemini-helium-medium` |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` o il tuo provider cloud |

Per risparmiare la quota di Haiku, scegli Gemini 4 Hydrogen tramite `agy` CLI alla prima installazione, con `--provider=agy` oppure con `/sudd provider agy`.

Ogni esecuzione mostra quanto ha risparmiato:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

I riferimenti alle immagini e i percorsi dei file restano legati al proprio passaggio, e le richieste composte vengono divise in attività numerate.

### Traduzione dell'output (facoltativa)

Sui modelli di punta i token di output costano 3–5× più di quelli di input. Attivala con `/sudd output on`: il modello principale risponde in inglese, poi il modello piccolo traduce l'intera risposta nella tua lingua, senza riassumere.

Quando è disattivata (impostazione predefinita), il modello principale risponde nella tua lingua e `sudd` non tocca l'output.

La lunghezza delle risposte si imposta separatamente dal livello di input: `/sudd output level L0|L1|L2|L3`.

**Misurato:** la stessa segnalazione di bug su Claude Sonnet 5.5 contava 98 token in thailandese e 42 in inglese (33 e 30 su Gemini Flash), dicembre 2026. Che tradurre le risposte faccia risparmiare dipende dal modello e dalla lunghezza; anche la traduzione consuma token.

**Benchmark preliminare (campione piccolo):** le risposte in inglese hanno usato dal 24% al 50% di token di output in meno del modello principale rispetto al tailandese. La ritraduzione conviene solo se il modello piccolo costa molto meno. Lasciala disattivata finché non misuri. Tabelle e limiti: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### Sperimentale: inviare inglese breve al modello principale (proxy locale, solo Claude Code)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` avvia un proxy locale su 127.0.0.1, riscrive solo l'ultimo prompt in inglese breve prima che raggiunga l'API e riproduce i turni precedenti identici byte per byte, così la cache dei prompt resta valida. In caso di errore invia l'originale. Provato solo con `claude -p`; agy e Codex non sono supportati. Numeri reali: una richiesta di Claude Code vale circa 98k token di input (skills, strumenti, contesto), quindi la riscrittura risparmia solo qualche decina di token. Non viene inviato nulla se non all'API Anthropic che già usi.

### Altri provider

`distill.py` non richiede pacchetti Python. Scegli un provider con `/sudd provider <name>`:

| Provider | `provider` nella configurazione | Modello lite predefinito | Autenticazione / variabile d'ambiente |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` or `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` or `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ `CLOUDFLARE_GATEWAY_ID` facoltativo) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | Nessuna (`LOCAL_LLM_BASE` facoltativo) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Esempio con Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **Chiavi API:** passale come variabili d'ambiente. `sudd` non le scrive nella sua configurazione e oscura i segreti nella cronologia. Per non usare alcuna chiave, usa `--provider=agy` o `--provider=local`.

---

## Subagenti e orchestratori

Con l'hook attivo, ogni subagente di Claude Code, Codex e Qwen CLI riceve una breve regola: non eseguire di nuovo sudd e riferire in inglese conciso. I rapporti degli agenti arrivano intatti all'agente principale. Provato dal vivo solo in Claude Code.

Se un orchestratore avvia i worker come processi separati (`claude -p`, `codex exec`...), imposta `SUDD_SWARM_WORKER=1`. Altrimenti un incarico che contiene `in folder` può essere trattato come lavoro sui file e il worker non parte:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

Aggiornando da una versione precedente, esegui di nuovo `/sudd hook on` e apri una nuova sessione. [Dettagli (in inglese)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## Come si usa

### Livelli di compressione (`L1` predefinito)
| Livello | Modalità | Comportamento |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | Traduzione tecnica accurata in inglese senza omettere alcun dettaglio. |
| **`L1`** | **Balanced *(Predefinito)*** | Inglese asciutto con compressione leggera; mantiene tutti i percorsi, gli errori e i casi limite. |
| **`L2`** | **Key Bullets** | Strutturato in 3–5 punti concisi in inglese che conservano ogni requisito. |
| **`L3`** | **Ultra Short** | Distillato in 1–3 righe ultracompatte (la lunghezza della risposta si imposta a parte con `output_level`). |

### Comandi in chat e CLI
```text
/sudd <prompt>             # Esegue subito (sia in modalità auto sia manuale)
/sudd L0|L2|L3 <prompt>    # Cambia il livello di compressione per un solo prompt
/sudd set L0|L1|L2|L3      # Imposta il livello predefinito in ~/.sudd/config.json
/sudd target en|same       # en = traduce in EN + comprime (predefinito) | same = solo compressione
/sudd output on|off        # Attiva/disattiva l'add-on di traduzione dell'output
/sudd show on|off          # Mostra la versione inglese del prompt, per controllarla o imparare l'inglese (disattivato di default). Claude Code: la mostra l'hook con il modello piccolo, senza costi extra. Altri CLI: la stampa il modello principale, con token di OUTPUT aggiuntivi al prezzo di output del modello (varia per provider e modello)
/sudd trigger list|add|rm  # Parole trigger: list | add <parola> | rm <parola> (attività su file e web senza token, vedi Word-trigger)
/sudd output level L0|L1|L2|L3  # Imposta la verbosità delle risposte indipendentemente dal livello di input
/sudd output lang <code>   # Imposta la lingua di destinazione della traduzione dell'output (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Imposta il provider di backend (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Passa tra modalità automatica in background e solo /sudd
/sudd log                  # Cronologia recente
/sudd stats daily|weekly|monthly  # Risparmio per giorno / settimana / mese
/sudd status               # Impostazioni: provider, modelli leggeri, barra di stato, hook
/sudd usage                # Token risparmiati oggi / ieri / settimana / mese / ultimi 7 giorni
/sudd stats                # Attività: serie, giorno più attivo
/sudd config               # Livelli, lingua, traduzione dell'output
/sudd tools                # Token risparmiati per strumento (Claude Code, agy ...)
/sudd stats today|yesterday  # Token risparmiati oggi / ieri
/sudd stats 7|14|30         # Ultimi N giorni, una riga per CLI
/sudd                      # Menu breve
/sudd help all             # Elenco di tutti i comandi
/sudd reset 7|14|30       # Tieni solo gli ultimi N giorni (→ ~/.sudd/backup/)
/sudd reset all           # Cancella tutto (→ ~/.sudd/backup/)
/sudd statusline on|off   # Mostra o nascondi la barra di stato in Claude Code, agy, Qwen CLI
/sudd hook on|off         # Distilla e conta automaticamente ogni prompt non inglese (Claude Code, Codex, Qwen CLI, agy; apri una nuova sessione)
raw: <prompt>                  # Salta sudd per un singolo messaggio
```

Statistiche da terminale, add-on di traduzione dell'output e cronologia (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Totale + dettaglio giornaliero / settimanale / mensile
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Solo dettaglio giornaliero (anche: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Cronologia recente (ultime 10)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Barra di stato compatta su 1 riga (con i risparmi di oggi)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Attiva l'add-on di traduzione dell'output
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Anteprima del meta-prompt senza chiamare un LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Aggiorna automaticamente le skill (mantiene config e statistiche)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Controlla se esiste una versione più recente
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Aiuto
```

| Dove vedere le statistiche | CLI |
|---|---|
| Barra di stato (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Ultima riga di ogni risposta o `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, altri (nessuna riga di stato personalizzabile) |


### App desktop e web

Eseguono solo le istruzioni, non `distill.py`. La chat di Gemini e ChatGPT non ha il comando `/sudd`: chiedilo con parole normali.

- **ChatGPT:** incolla [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) in Settings → Personalization → Custom Instructions.
- **Gemini (web e app per Mac):** su [gemini.google.com](https://gemini.google.com/), vai su Customize (o More) → Skills → Upload e scegli [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). In alternativa incolla `APP_PROMPT.md` in un nuovo Gem.
- **App Claude, scheda Chat:** carica `SKILL.md` in [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities), oppure incolla `APP_PROMPT.md` in un Progetto.
- **App Claude, scheda Code** (piani a pagamento): rileva automaticamente la skill installata.

### Aggiornamento e disinstallazione

L'aggiornamento mantiene configurazione e statistiche.

| Installato con | Aggiornamento | Disinstallazione |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | esegui di nuovo il comando di installazione | `npx sudd-skill --uninstall --purge` (richiede Node.js) |

Puoi anche aggiornare qualsiasi installazione con `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code).

Senza Node.js, elimina i file a mano, poi rimuovi il blocco `SUDD_AUTO_RULE` da `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` o `QWEN.md`.

Rimozione dei file della skill (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Rimozione dei file della skill (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**Autore e manutentore:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: attività senza token

Con una parola trigger (default `in folder` / `ในโฟลเดอร์`) nel prompt, le attività su file e web sono risolte da Python puro senza chiamare il modello principale (0 token, cache del prompt intatta). Ciò che il codice non riconosce va al modello più piccolo, sola lettura. Esempi: `find class LoginForm in folder`, `zip src in folder`. Gestione: `/sudd trigger list|add|rm`. Tabella completa: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### Parole trigger predefinite, avvisi e limiti

`/sudd trigger list` mostra tutte le parole trigger. Predefinite: `in folder`, `ในโฟลเดอร์` e le parole git `commit เลย`, `push เลย`, `commit push เลย` (intero prompt: commit dei file staged / commit e push; non fa mai lo stage al posto tuo).

- **Non iniziare con `/`.** Claude Code legge `/...` come un proprio comando; `/push เลย` non funziona. Vale solo `/sudd ...`.
- Gli spazi nelle parole git non contano (`push เลย`, `pushเลย`); i caratteri a larghezza zero sono ignorati.
- Deve coincidere tutto il prompt: `push เลยนะ` non è un trigger, va al modello e costa token.
- Non aggiungere come trigger una parola che è anche di un'attività (`zip`, `unzip`, `mkdir`, `move`, `git status`): sudd toglie i trigger prima del confronto e l'attività smette di funzionare.
- Una lista personale sostituisce del tutto quella predefinita; aggiungi con `/sudd trigger add "<parola>"`.

Novità: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` rinomina solo nella cartella corrente e non sovrascrive mai.

Non possibile a 0 token: eliminare, sovrascrivere, commit con messaggio proprio (`/sudd commit <msg>`), `git worktree`, creare/eliminare branch, `stash`, `reset`, `rebase` e tutto ciò che non è nelle tabelle. Scrivilo normalmente (costa token) o eseguilo nel terminale con `!<comando>`.

<!-- sudd-v1.17-sync -->
### Come aggiungere o creare un nuovo word trigger

**A. Aggiungere una parola trigger (senza codice, 1 minuto)**

1. Scegli una frase breve che non sia una parola di chore (non `zip`, `unzip`, `mkdir`, `move`, `git status`). Esempio: `in project`
2. Esegui `/sudd trigger add "in project"` (in Claude Code costa 0 token; funziona anche `/sudd wordtrigger add ...`)
3. Verifica: `/sudd trigger list` mostra tutte le parole, le parole git e tutti i chore
4. Usala in una frase: `list todo in project`
5. Rimuovila quando vuoi: `/sudd trigger rm "in project"`

Funziona dal prompt successivo: nessun riavvio, nessuna reinstallazione. L'elenco è salvato in `~/.sudd/config.json` e `/sudd update` lo mantiene.

Una parola trigger sposta solo il prompt sul percorso locale. Cosa può fare lo decidono i chore. Per insegnare un compito nuovo, crea un chore (B).

**B. Creare un nuovo chore (codice, per sviluppatori)**

1. Apri `skills/sudd/scripts/distill.py` e scrivi una funzione `fn(m, text, cwd) -> str` (modello: `_mkdir` o `_mv`)
2. Aggiungi una riga `(regex, fn)` a `CHORES`. Vince la prima corrispondenza: regole specifiche prima di quelle generali. Chiama ciò che cerchi `(?P<n>...)`
3. Resta sicuro: dentro `cwd` (`_is_within`), mai cancellare o sovrascrivere, limita l'output, restituisci `None` se hai dubbi
4. Aggiungi prompt e riga attesa a `test_web_dev_chores` in `tests/test_plugin_hook.py`, poi esegui `python3 -m unittest discover -s tests`
5. Copia gli script in `~/.claude/skills/sudd/scripts/`. Vale dal prompt successivo senza riavvio: l'hook avvia un processo nuovo a ogni prompt

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## App Desktop & Web (v1.17.0)

- **Git 0-token (solo hook Claude Code 100%):** `/sudd push` (o `git push` esatto) e `/sudd commit <msg>` (solo file in stage, nessun auto-add). Non disponibile in `agy` o app desktop.
- **App Desktop (Local MCP — parziale):** Nessun pre-submit hook — il testo grezzo raggiunge prima il modello principale. MCP serve solo per UX/strumenti/statistiche.
- **Vero risparmio di token in ingresso (piani gratuiti):** **Hotkey macOS (`hotkey/`, `⌥⇧S`)** per qualsiasi app/web, oppure **estensione del browser (`extension/`: Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — attiva Developer mode e poi *Load unpacked* su `extension/` — solo per: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox e download: [guida (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **Altre app/web (Qwen, DeepSeek, ecc.):** Solo prompt via `APP_PROMPT.md` (nessuno script locale né statistiche `~/.sudd/`).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
