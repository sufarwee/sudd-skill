# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Sprachen:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | **Deutsch** | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **Schreiben Sie Prompts in Ihrer eigenen Sprache. Ihr Hauptmodell bekommt eine kurze englische Spezifikation.**

`sudd` macht aus einem Prompt auf Thai, Chinesisch, Japanisch, Arabisch, Russisch oder in weitschweifigem Englisch eine strukturierte technische Spezifikation, mithilfe eines kleinen Modells nebenbei.

- **Streicht Füllwörter:** Begrüßungen, Höflichkeitsfloskeln und Wiederholungen entfallen (ab Stufe `L1`). Anforderungen, Dateipfade und Fehlerdetails bleiben erhalten.
- **Token-Kontrolle:** Eingabe- und Antwortstufe getrennt einstellen. Sehr kurze Prompts können länger werden. *Im Auto-Modus im Chat erhält das Hauptmodell weiterhin Ihre ursprüngliche Nachricht und lädt den Skill.*
- **Kein Modellwechsel:** `/model` wird nie ausgeführt, Ihr Prompt Cache bleibt also erhalten.
- **Funktioniert mit:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi und Trae.

**Autor:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**Repo:** https://github.com/sufarwee/sudd-skill • **Lizenz:** Apache-2.0

---

## Schnellinstallation

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Einfügen → Enter → `y` → `1` → `1` → Fertig*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Einfügen → Enter → `1` → `1` → Fertig*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Einfügen → Enter → `1` → `1` → Fertig*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Einfügen → Enter → `1` → `1` → Fertig*

### Installationsoptionen
```bash
npx sudd-skill --manual                                            # Läuft nur bei /sudd
npx sudd-skill --output-translate                                  # Add-on: eigene Ausgabeübersetzung aktivieren
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Nur für erkannte CLIs/Apps installieren
npx sudd-skill --doctor                                            # Installationen, Berechtigungen & Konflikte prüfen
npx sudd-skill --uninstall [--purge]                               # Skills & Auto-Regeln sauber entfernen
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # Bestimmte CLIs
```

---

## Architektur & Ablauf

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Bildschirmfotos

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

## Vorschau (Claude Code & Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + `haiku`-Subprozess)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` & `-s`-Statistik)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## Was installiert wird

- **Konfiguration:** `~/.sudd/config.json`, gemeinsam für alle CLIs. Standardwerte: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Auto-Regel:** wird einmalig zu `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` und `QWEN.md` hinzugefügt.
- **Statistiken:** `~/.sudd/stats.json` und `history.jsonl`.
- **Skill** (`SKILL.md` + `distill.py`):

| Tool | Skill-Ordner |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (und der Datenordner der App, falls installiert) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## So funktioniert es

### Destillation der Eingabe

Thai- und CJK-Text kann 2–3× mehr Tokens benötigen als Englisch. `sudd` übersetzt und komprimiert ihn mit einem kleinen Modell in einem separaten Prozess:

| Sie nutzen | Kleines Modell |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, mit Rückfall auf `gemini-helium-medium` |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` oder Ihr Cloud-Anbieter |

Um Ihr Haiku-Kontingent zu schonen, wählen Sie Gemini 4 Hydrogen über die `agy` CLI: bei der Erstinstallation, mit `--provider=agy` oder mit `/sudd provider agy`.

Jeder Lauf zeigt, was er eingespart hat:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

Bildverweise und Dateipfade bleiben bei ihrem Schritt, und zusammengesetzte Anfragen werden in nummerierte Aufgaben aufgeteilt.

### Ausgabeübersetzung (optional)

Ausgabe-Tokens kosten bei Spitzenmodellen 3–5× mehr als Eingabe-Tokens. Aktivieren Sie die Funktion mit `/sudd output on`: Das Hauptmodell antwortet auf Englisch, dann übersetzt das kleine Modell die gesamte Antwort ohne Zusammenfassen in Ihre Sprache.

Ist sie deaktiviert (Standard), antwortet das Hauptmodell in Ihrer Sprache und `sudd` lässt die Ausgabe unverändert.

Die Antwortlänge wird getrennt von der Eingabestufe eingestellt: `/sudd output level L0|L1|L2|L3`.

**Gemessen:** Derselbe Fehlerbericht hatte auf Claude Sonnet 5.5 auf Thai 98 Token, auf Englisch 42 (auf Gemini Flash 33 und 30), Dezember 2026. Ob das Übersetzen der Antworten Geld spart, hängt vom Modell und der Antwortlänge ab; auch die Übersetzung kostet Token.

**Früher Benchmark (kleine Stichprobe):** Englische Antworten brauchten 24–50 % weniger Output-Tokens des Hauptmodells als thailändische. Die Rückübersetzung lohnt sich nur, wenn das kleine Modell deutlich billiger ist. Lassen Sie sie aus, bis Sie es selbst messen. Tabellen und Grenzen: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### Experimentell: dem Hauptmodell kurzes Englisch senden (lokaler Proxy, nur Claude Code)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` startet einen lokalen Proxy auf 127.0.0.1, schreibt nur den neuesten Prompt in kurzes Englisch um, bevor er die API erreicht, und spielt ältere Turns byte-identisch zurück, damit der Prompt-Cache gültig bleibt. Bei jedem Fehler wird das Original gesendet. Nur mit `claude -p` getestet; agy und Codex werden nicht unterstützt. Ehrliche Zahlen: Eine Claude-Code-Anfrage hat etwa 98k Input-Tokens (Skills, Tools, Kontext), die Umschreibung spart also nur einige zehn Tokens. Es wird nichts außer an die ohnehin genutzte Anthropic-API gesendet.

### Weitere Anbieter

`distill.py` benötigt keine Python-Pakete. Wählen Sie einen Anbieter mit `/sudd provider <name>`:

| Anbieter | `provider` in der Konfiguration | Standard-Lite-Modell | Authentifizierung / Umgebungsvariable |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` or `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` or `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ optional `CLOUDFLARE_GATEWAY_ID`) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | Keine (`LOCAL_LLM_BASE` optional) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Beispiel mit Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API-Schlüssel:** Übergeben Sie sie als Umgebungsvariablen. `sudd` schreibt sie nicht in seine Konfiguration und schwärzt Geheimnisse in seinem Verlauf. Ganz ohne Schlüssel nutzen Sie `--provider=agy` oder `--provider=local`.

---

## Subagenten und Orchestratoren

Mit aktivem Hook erhält jeder Subagent in Claude Code, Codex und Qwen CLI eine kurze Regel: sudd nicht erneut ausführen, knapp auf Englisch berichten. Berichte von Agenten erreichen den Hauptagenten unverändert. Live getestet nur in Claude Code.

Startet ein Orchestrator Worker als eigene Prozesse (`claude -p`, `codex exec` ...), setzen Sie `SUDD_SWARM_WORKER=1`. Sonst kann ein Auftrag mit `in folder` als Dateiaufgabe beantwortet werden, und der Worker startet nicht:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

Beim Update von einer älteren Version `/sudd hook on` erneut ausführen und eine neue Sitzung öffnen. [Details (Englisch)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## Verwendung

### Komprimierungsstufen (`L1` Standard)
| Stufe | Modus | Verhalten |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | Genaue technische Übersetzung ins Englische, ohne Details auszulassen. |
| **`L1`** | **Balanced *(Standard)*** | Prägnantes Englisch mit leichter Komprimierung; behält alle Pfade, Fehler und Randfälle. |
| **`L2`** | **Key Bullets** | Gegliedert in 3–5 knappe englische Stichpunkte, die jede Anforderung bewahren. |
| **`L3`** | **Ultra Short** | Verdichtet auf 1–3 äußerst kompakte Zeilen (die Antwortlänge wird separat über `output_level` eingestellt). |

### Befehle im Chat & in der CLI
```text
/sudd <prompt>             # Sofort ausführen (im Auto- und im manuellen Modus)
/sudd L0|L2|L3 <prompt>    # Komprimierungsstufe für einen Prompt überschreiben
/sudd set L0|L1|L2|L3      # Standardstufe in ~/.sudd/config.json setzen
/sudd target en|same       # en = ins EN übersetzen + komprimieren (Standard) | same = nur komprimieren
/sudd output on|off        # Add-on Ausgabeübersetzung ein-/ausschalten
/sudd show on|off          # Englische Version deines Prompts anzeigen, zum Prüfen oder Englischlernen (standardmäßig aus). Claude Code: der Hook zeigt sie vom kleinen Modell, ohne Mehrkosten. Andere CLIs: das Hauptmodell gibt sie aus, das kostet zusätzliche OUTPUT-Tokens zum Output-Preis des Modells (je nach Anbieter und Modell verschieden)
/sudd trigger list|add|rm  # Trigger-Wörter: list | add <Wort> | rm <Wort> (Datei- und Web-Aufgaben ohne Tokens, siehe Word-trigger)
/sudd output level L0|L1|L2|L3  # Ausführlichkeit der Antwort unabhängig von der Eingabestufe setzen
/sudd output lang <code>   # Zielsprache der Ausgabeübersetzung setzen (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Backend-Anbieter setzen (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Zwischen automatischem Hintergrundmodus und nur /sudd wechseln
/sudd log                  # Letzter Destillations-Verlauf
/sudd stats daily|weekly|monthly  # Einsparung pro Tag / Woche / Monat
/sudd status               # Einstellungen: Provider, Lite-Modelle, Statusleiste, Hook
/sudd usage                # Gesparte Tokens heute / gestern / Woche / Monat / letzte 7 Tage
/sudd stats                # Aktivität: Serien, aktivster Tag
/sudd config               # Stufen, Sprache, Ausgabeübersetzung
/sudd tools                # Gesparte Tokens je Tool (Claude Code, agy ...)
/sudd stats today|yesterday  # Gesparte Tokens heute / gestern
/sudd stats 7|14|30         # Letzte N Tage, eine Zeile pro CLI
/sudd                      # Kurzes Menü
/sudd help all             # Liste aller Befehle
/sudd reset 7|14|30       # Nur die letzten N Tage behalten (→ ~/.sudd/backup/)
/sudd reset all           # Alles löschen (→ ~/.sudd/backup/)
/sudd statusline on|off   # Statusleiste in Claude Code, agy, Qwen CLI ein- oder ausblenden
/sudd hook on|off         # Jeden nicht-englischen Prompt automatisch destillieren und zählen (Claude Code, Codex, Qwen CLI, agy; neue Sitzung öffnen)
raw: <prompt>                  # sudd für eine einzelne Nachricht umgehen
```

Statistiken im Terminal, Add-on Ausgabeübersetzung & Verlauf (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Gesamt + Aufschlüsselung nach Tag / Woche / Monat
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Nur nach Tagen (auch: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Letzter Verlauf (10 Einträge)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Kompakte 1-zeilige Statusleiste (mit heutigen Einsparungen)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Add-on Ausgabeübersetzung aktivieren
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Meta-Prompt ansehen, ohne ein LLM aufzurufen
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Skills automatisch aktualisieren (Konfiguration & Statistiken bleiben)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Auf neuere Version prüfen
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Hilfe
```

| Wo die Statistik erscheint | CLI |
|---|---|
| Statusleiste (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Letzte Zeile jeder Antwort oder `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, weitere (keine benutzerdefinierte Statuszeile) |


### Desktop- und Web-Apps

Diese führen nur die Anweisungen aus, nicht `distill.py`. Im Chat von Gemini und ChatGPT gibt es keinen Befehl `/sudd`: Bitten Sie in normalen Worten darum.

- **ChatGPT:** Fügen Sie [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) unter Settings → Personalization → Custom Instructions ein.
- **Gemini (Web und Mac-App):** Gehen Sie auf [gemini.google.com](https://gemini.google.com/) zu Customize (oder More) → Skills → Upload und wählen Sie [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). Oder fügen Sie `APP_PROMPT.md` in ein neues Gem ein.
- **Claude-App, Tab Chat:** Laden Sie `SKILL.md` unter [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities) hoch oder fügen Sie `APP_PROMPT.md` in ein Projekt ein.
- **Claude-App, Tab Code** (kostenpflichtige Tarife): übernimmt den installierten Skill automatisch.

### Aktualisieren und deinstallieren

Beim Aktualisieren bleiben Konfiguration und Statistiken erhalten.

| Installiert mit | Aktualisieren | Deinstallieren |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | Installationsbefehl erneut ausführen | `npx sudd-skill --uninstall --purge` (benötigt Node.js) |

Sie können auch bei jeder Installationsart mit `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code) aktualisieren.

Ohne Node.js löschen Sie die Dateien von Hand und entfernen dann den Block `SUDD_AUTO_RULE` aus Ihrer `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` oder `QWEN.md`.

Skill-Dateien entfernen (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Skill-Dateien entfernen (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**Autor & Maintainer:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: Aufgaben ohne Tokens

Mit einem Trigger-Wort (Standard `in folder` / `ในโฟลเดอร์`) im Prompt werden Datei- und Web-Aufgaben von reinem Python erledigt, ohne das Hauptmodell (0 Tokens, Prompt-Cache bleibt unberührt). Was der Code nicht kennt, geht an das kleinste Modell, nur lesend. Beispiele: `find class LoginForm in folder`, `zip src in folder`. Verwaltung: `/sudd trigger list|add|rm`. Vollständige Tabelle: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### Standard-Trigger-Wörter, Warnungen und Grenzen

`/sudd trigger list` zeigt alle Trigger-Wörter. Standard: `in folder`, `ในโฟลเดอร์` sowie die Git-Wörter `commit เลย`, `push เลย`, `commit push เลย` (ganzer Prompt: gestagte Dateien committen / committen und pushen; es wird nie automatisch gestaged).

- **Nicht mit `/` beginnen.** Claude Code liest `/...` als eigenen Slash-Befehl; `/push เลย` funktioniert nicht. Nur `/sudd ...` ist erlaubt.
- Leerzeichen in den Git-Wörtern sind egal (`push เลย`, `pushเลย`); Zero-Width-Zeichen werden ignoriert.
- Der ganze Prompt muss passen: `push เลยนะ` ist kein Trigger, geht ans Modell und kostet Tokens.
- Kein Trigger-Wort setzen, das auch ein Aufgabenwort ist (`zip`, `unzip`, `mkdir`, `move`, `git status`): sudd entfernt Trigger-Wörter vor dem Abgleich, die Aufgabe greift dann nicht mehr.
- Eine selbst gesetzte Liste ersetzt die Standardwörter komplett; neue ergänzt `/sudd trigger add "<Wort>"`.

Neu: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` benennt nur im aktuellen Ordner um und überschreibt nie.

Mit 0 Tokens nicht möglich: Löschen, Überschreiben, Commit mit eigener Nachricht (`/sudd commit <msg>`), `git worktree`, Branch anlegen/löschen, `stash`, `reset`, `rebase` und alles, was nicht in den Tabellen steht. Dafür normal schreiben (kostet Tokens) oder im Terminal mit `!<Befehl>` ausführen.

<!-- sudd-v1.17-sync -->
### Wie man ein neues Word-Trigger hinzufügt oder erstellt

**A. Trigger-Wort hinzufügen (ohne Code, 1 Minute)**

1. Wähle eine kurze Wendung, die kein Chore-Wort ist (nicht `zip`, `unzip`, `mkdir`, `move`, `git status`). Beispiel: `in project`
2. Führe `/sudd trigger add "in project"` aus (in Claude Code mit 0 Tokens; `/sudd wordtrigger add ...` geht auch)
3. Prüfen: `/sudd trigger list` zeigt alle Wörter, die Git-Wörter und alle Chores
4. Im Satz verwenden: `list todo in project`
5. Jederzeit entfernen: `/sudd trigger rm "in project"`

Es gilt ab dem nächsten Prompt: kein Neustart, keine Neuinstallation. Die Liste liegt in `~/.sudd/config.json`, `/sudd update` behält sie.

Ein Trigger-Wort schaltet den Prompt nur auf den lokalen Pfad. Was möglich ist, bestimmen die Chores. Für eine neue Aufgabe erstelle einen Chore (B).

**B. Neuen Chore erstellen (Code, für Entwickler)**

1. Öffne `skills/sudd/scripts/distill.py` und schreibe eine Funktion `fn(m, text, cwd) -> str` (Vorbild: `_mkdir` oder `_mv`)
2. Füge eine Zeile `(regex, fn)` in `CHORES` ein. Der erste Treffer gewinnt, also spezifische Regeln vor allgemeinen. Das Gesuchte heißt `(?P<n>...)`
3. Sicher bleiben: innerhalb von `cwd` (`_is_within`), nie löschen oder überschreiben, Ausgabe begrenzen, bei Unsicherheit `None` zurückgeben
4. Prompt und erwartete Zeile in `test_web_dev_chores` in `tests/test_plugin_hook.py` ergänzen, dann `python3 -m unittest discover -s tests` ausführen
5. Skripte nach `~/.claude/skills/sudd/scripts/` kopieren. Gilt ab dem nächsten Prompt ohne Neustart: der Hook startet pro Prompt einen neuen Prozess

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## Desktop-Apps & Web (v1.17.0)

- **0-Token-Git (nur Claude Code Hook 100%):** `/sudd push` (oder exaktes `git push`) und `/sudd commit <msg>` (nur gestagte Änderungen, kein auto-add). Nicht verfügbar in `agy` oder Desktop-Apps.
- **Desktop-Apps (Local MCP — teilweise):** Kein Pre-Submit-Hook — der Rohtext erreicht das Hauptmodell zuerst. MCP dient nur UX/Tools/Statistiken.
- **Echte Input-Token-Ersparnis (auch Free-Plans):** **macOS Hotkey (`hotkey/`, `⌥⇧S`)** für jede App/Website oder **Browser-Erweiterung (`extension/`: Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — Developer mode aktivieren, dann *Load unpacked* auf `extension/` — nur für: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox und Downloads: [Anleitung (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **Andere Web/Chat-Apps (Qwen, DeepSeek usw.):** Prompt-only via `APP_PROMPT.md` (kein lokales Skript, keine `~/.sudd/`-Statistik).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
