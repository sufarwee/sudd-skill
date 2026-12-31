# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Langues :** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | **Français** | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **Rédigez vos prompts dans votre langue. Votre modèle principal reçoit une courte spécification en anglais.**

`sudd` transforme un prompt en thaï, chinois, japonais, arabe, russe ou en anglais verbeux en une spécification technique structurée, à l'aide d'un petit modèle exécuté à côté.

- **Supprime les mots de remplissage :** salutations, formules de politesse et répétitions sont retirées (à partir du niveau `L1`). Les exigences, les chemins de fichiers et les détails d'erreur sont conservés.
- **Maîtrise des tokens :** réglez séparément le niveau d'entrée et celui de la réponse. Les prompts très courts peuvent s'allonger. *En mode automatique dans le chat, le modèle principal reçoit toujours votre message d'origine et charge la skill.*
- **Aucun changement de modèle :** il n'exécute jamais `/model`, votre prompt cache est donc préservé.
- **Compatible avec :** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi et Trae.

**Auteur :** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**Dépôt :** https://github.com/sufarwee/sudd-skill • **Licence :** Apache-2.0

---

## Installation rapide

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Coller → Entrée → `y` → `1` → `1` → Terminé*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Coller → Entrée → `1` → `1` → Terminé*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Coller → Entrée → `1` → `1` → Terminé*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Coller → Entrée → `1` → `1` → Terminé*

### Options d'installation
```bash
npx sudd-skill --manual                                            # S'exécute uniquement avec /sudd
npx sudd-skill --output-translate                                  # Add-on : activer la traduction de sortie personnalisée
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Installer uniquement pour les CLI/applications détectés
npx sudd-skill --doctor                                            # Vérifier les installations, permissions et conflits
npx sudd-skill --uninstall [--purge]                               # Supprimer proprement les skills et les règles automatiques
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # CLI spécifiques
```

---

## Architecture et fonctionnement

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Captures d'écran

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

## Aperçu (Claude Code et Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + sous-processus `haiku`)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` et statistiques `-s`)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## Ce qui est installé

- **Configuration :** `~/.sudd/config.json`, partagée par tous les CLI. Valeurs par défaut : `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Règle automatique :** ajoutée une seule fois à `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` et `QWEN.md`.
- **Statistiques :** `~/.sudd/stats.json` et `history.jsonl`.
- **Skill** (`SKILL.md` + `distill.py`):

| Outil | Dossier du skill |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (et le dossier de données de l'application, si elle est installée) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## Fonctionnement

### Distillation de l'entrée

Un texte en thaï ou en CJK peut consommer 2 à 3 fois plus de tokens qu'en anglais. `sudd` le traduit et le compresse avec un petit modèle dans un processus séparé :

| Vous utilisez | Petit modèle |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, avec repli sur `gemini-helium-medium` |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` ou votre fournisseur cloud |

Pour économiser votre quota Haiku, choisissez Gemini 4 Hydrogen via `agy` CLI à la première installation, avec `--provider=agy` ou avec `/sudd provider agy`.

Chaque exécution indique ce qu'elle a économisé :

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

Les références d'images et les chemins de fichiers restent attachés à leur étape, et les demandes composées sont découpées en tâches numérotées.

### Traduction de la sortie (facultatif)

Sur les modèles phares, les tokens de sortie coûtent 3 à 5 fois plus que les tokens d'entrée. Activez cette fonction avec `/sudd output on` : le modèle principal répond en anglais, puis le petit modèle traduit la réponse entière dans votre langue, sans la résumer.

Lorsqu'elle est désactivée (par défaut), le modèle principal répond dans votre langue et `sudd` ne touche pas à la sortie.

La longueur des réponses se règle indépendamment du niveau d'entrée : `/sudd output level L0|L1|L2|L3`.

**Mesuré :** un même rapport de bug comptait sur Claude Sonnet 5.5 98 tokens en thaï et 42 en anglais (33 et 30 sur Gemini Flash), décembre 2026. Traduire les réponses fait économiser ou non selon le modèle et leur longueur ; la traduction coûte aussi des tokens.

**Benchmark préliminaire (petit échantillon) :** les réponses en anglais ont utilisé 24 % à 50 % de tokens de sortie en moins du modèle principal que celles en thaï. La retraduction n'est rentable que si le petit modèle est bien moins cher. Laissez-la désactivée tant que vous n'avez pas mesuré. Tableaux et limites : [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### Expérimental : envoyer un anglais court au modèle principal (proxy local, Claude Code uniquement)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` lance un proxy local sur 127.0.0.1, réécrit uniquement le dernier prompt en anglais court avant l'API et rejoue les tours précédents à l'octet près pour que le cache de prompt reste valide. En cas d'erreur, l'original est envoyé. Testé uniquement avec `claude -p` ; agy et Codex ne sont pas pris en charge. Chiffres réels : une requête Claude Code représente environ 98k tokens d'entrée (skills, outils, contexte), la réécriture n'économise donc que quelques dizaines de tokens. Rien n'est envoyé ailleurs qu'à l'API Anthropic que vous utilisez déjà.

### Autres fournisseurs

`distill.py` ne nécessite aucun paquet Python. Choisissez un fournisseur avec `/sudd provider <name>` :

| Fournisseur | `provider` dans la configuration | Modèle léger par défaut | Authentification / variable d'environnement |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` or `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` or `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ `CLOUDFLARE_GATEWAY_ID` facultatif) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | Aucune (`LOCAL_LLM_BASE` facultatif) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Exemple avec Alibaba Cloud :
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **Clés API :** transmettez-les par variables d'environnement. `sudd` ne les écrit pas dans sa configuration et masque les secrets dans son historique. Pour vous passer de clé, utilisez `--provider=agy` ou `--provider=local`.

---

## Sous-agents et orchestrateurs

Avec le hook activé, chaque sous-agent de Claude Code, Codex et Qwen CLI reçoit une règle courte : ne pas relancer sudd et répondre en anglais concis. Les rapports des agents arrivent intacts à l'agent principal. Testé en conditions réelles uniquement dans Claude Code.

Si un orchestrateur lance des workers comme processus séparés (`claude -p`, `codex exec`...), définissez `SUDD_SWARM_WORKER=1`. Sinon, une consigne contenant `in folder` peut être traitée comme une tâche de fichiers et le worker ne démarre pas :

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

Après une mise à jour depuis une ancienne version, relancez `/sudd hook on` et ouvrez une nouvelle session. [Détails (en anglais)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## Utilisation

### Niveaux de compression (`L1` par défaut)
| Niveau | Mode | Comportement |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | Traduction technique fidèle en anglais, sans omettre aucun détail. |
| **`L1`** | **Balanced *(Par défaut)*** | Anglais net avec compression légère ; conserve tous les chemins, erreurs et cas limites. |
| **`L2`** | **Key Bullets** | Structuré en 3 à 5 puces concises en anglais préservant chaque exigence. |
| **`L3`** | **Ultra Short** | Condensé en 1 à 3 lignes ultra-compactes (la longueur des réponses se règle à part avec `output_level`). |

### Commandes dans le chat et le CLI
```text
/sudd <prompt>             # Exécuter immédiatement (en mode auto comme manuel)
/sudd L0|L2|L3 <prompt>    # Changer le niveau de compression pour un seul prompt
/sudd set L0|L1|L2|L3      # Définir le niveau par défaut dans ~/.sudd/config.json
/sudd target en|same       # en = traduire en EN + compresser (par défaut) | same = compresser seulement
/sudd output on|off        # Activer/désactiver l'add-on de traduction de sortie
/sudd show on|off          # Affiche la version anglaise de votre prompt, pour la vérifier ou apprendre l'anglais (désactivé par défaut). Claude Code : le hook l'affiche via le petit modèle, sans surcoût. Autres CLI : le modèle principal l'écrit, ce qui coûte des tokens de SORTIE supplémentaires au tarif de sortie du modèle (variable selon le fournisseur et le modèle)
/sudd trigger list|add|rm  # Mots déclencheurs : list | add <mot> | rm <mot> (tâches fichiers et web sans tokens, voir Word-trigger)
/sudd output level L0|L1|L2|L3  # Régler la verbosité des réponses indépendamment du niveau d'entrée
/sudd output lang <code>   # Définir la langue cible de la traduction de sortie (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Définir le fournisseur backend (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Basculer entre le mode auto en arrière-plan et /sudd seul
/sudd log                  # Historique récent
/sudd stats daily|weekly|monthly  # Économies par jour / semaine / mois
/sudd status               # Réglages : fournisseur, modèles légers, barre d'état, hook
/sudd usage                # Tokens économisés aujourd'hui / hier / semaine / mois / 7 derniers jours
/sudd stats                # Activité : séries, jour le plus actif
/sudd config               # Niveaux, langue, traduction de sortie
/sudd tools                # Tokens économisés par outil (Claude Code, agy ...)
/sudd stats today|yesterday  # Tokens économisés aujourd'hui / hier
/sudd stats 7|14|30         # N derniers jours, une ligne par CLI
/sudd                      # Menu court
/sudd help all             # Liste de toutes les commandes
/sudd reset 7|14|30       # Garder seulement les N derniers jours (→ ~/.sudd/backup/)
/sudd reset all           # Tout effacer (→ ~/.sudd/backup/)
/sudd statusline on|off   # Afficher ou masquer la barre d'état dans Claude Code, agy, Qwen CLI
/sudd hook on|off         # Distiller et compter automatiquement chaque prompt non anglais (Claude Code, Codex, Qwen CLI, agy ; ouvrir une nouvelle session)
raw: <prompt>                  # Contourner sudd pour un seul message
```

Statistiques en terminal, add-on de traduction de sortie et historique (`distill.py`) :
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Total + détail par jour / semaine / mois
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Détail par jour uniquement (aussi : weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Historique récent (10 derniers)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Barre d'état compacte sur 1 ligne (avec les économies du jour)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Activer l'add-on de traduction de sortie
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Prévisualiser le méta-prompt sans appeler de LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Mise à jour automatique des skills (conserve config et statistiques)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Vérifier si une version plus récente existe
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Aide
```

| Où voir les statistiques | CLI |
|---|---|
| Barre d'état (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Dernière ligne de chaque réponse ou `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, autres (pas de ligne d'état personnalisable) |


### Applications de bureau et web

Elles exécutent uniquement les instructions, pas `distill.py`. Le chat Gemini et ChatGPT n'a pas de commande `/sudd` : demandez-le en langage courant.

- **ChatGPT :** collez [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) dans Settings → Personalization → Custom Instructions.
- **Gemini (web et application Mac) :** sur [gemini.google.com](https://gemini.google.com/), allez dans Customize (ou More) → Skills → Upload et choisissez [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). Ou collez `APP_PROMPT.md` dans un nouveau Gem.
- **Application Claude, onglet Chat :** téléversez `SKILL.md` dans [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities), ou collez `APP_PROMPT.md` dans un Projet.
- **Application Claude, onglet Code** (offres payantes) : détecte automatiquement le skill installé.

### Mise à jour et désinstallation

La mise à jour conserve votre configuration et vos statistiques.

| Installé avec | Mise à jour | Désinstallation |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | relancez la commande d'installation | `npx sudd-skill --uninstall --purge` (nécessite Node.js) |

Vous pouvez aussi mettre à jour n'importe quelle installation avec `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code).

Sans Node.js, supprimez les fichiers à la main, puis retirez le bloc `SUDD_AUTO_RULE` de votre `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` ou `QWEN.md`.

Supprimer les fichiers du skill (macOS / Linux)  (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Supprimer les fichiers du skill (Windows PowerShell)  (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**Auteur et mainteneur :** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger : tâches sans tokens

Avec un mot déclencheur (par défaut `in folder` / `ในโฟลเดอร์`) dans votre prompt, les tâches fichiers et web sont traitées par du Python pur sans appeler le modèle principal (0 token, cache du prompt intact). Ce que le code ne reconnaît pas va au plus petit modèle, en lecture seule. Exemples : `find class LoginForm in folder`, `zip src in folder`. Gestion : `/sudd trigger list|add|rm`. Tableau complet : [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### Mots déclencheurs par défaut, avertissements et limites

`/sudd trigger list` affiche tous les mots déclencheurs. Par défaut : `in folder`, `ในโฟลเดอร์` et les mots git `commit เลย`, `push เลย`, `commit push เลย` (prompt entier : commit des fichiers stagés / commit puis push ; ne stage jamais à votre place).

- **Ne commencez pas par `/`.** Claude Code lit `/...` comme sa propre commande ; `/push เลย` ne marche pas. Seul `/sudd ...` est valide.
- Les espaces dans les mots git sont sans effet (`push เลย`, `pushเลย`) ; les caractères de largeur nulle sont ignorés.
- Tout le prompt doit correspondre : `push เลยนะ` n'est pas un déclencheur, il va au modèle et coûte des tokens.
- N'ajoutez pas comme déclencheur un mot qui sert aussi à une tâche (`zip`, `unzip`, `mkdir`, `move`, `git status`) : sudd retire les déclencheurs avant la correspondance et la tâche ne marche plus.
- Une liste personnalisée remplace entièrement celle par défaut ; ajoutez avec `/sudd trigger add "<mot>"`.

Nouveau : `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` renomme uniquement dans le dossier courant et n'écrase jamais.

Impossible à 0 token : supprimer, écraser, commit avec message perso (`/sudd commit <msg>`), `git worktree`, créer/supprimer une branche, `stash`, `reset`, `rebase` et tout ce qui n'est pas dans les tableaux. Écrivez-le normalement (coûte des tokens) ou lancez-le dans le terminal avec `!<commande>`.

<!-- sudd-v1.17-sync -->
### Comment ajouter ou créer un nouveau word trigger

**A. Ajouter un mot trigger (sans code, 1 minute)**

1. Choisissez une courte expression qui n'est pas un mot de chore (pas `zip`, `unzip`, `mkdir`, `move`, `git status`). Exemple : `in project`
2. Lancez `/sudd trigger add "in project"` (dans Claude Code : 0 token ; `/sudd wordtrigger add ...` marche aussi)
3. Vérifiez : `/sudd trigger list` affiche tous les mots, les mots git et tous les chores
4. Utilisez-le dans une phrase : `list todo in project`
5. Retirez-le quand vous voulez : `/sudd trigger rm "in project"`

Effet dès le prochain prompt : ni redémarrage ni réinstallation. La liste est enregistrée dans `~/.sudd/config.json` et `/sudd update` la conserve.

Un mot trigger bascule seulement le prompt vers la voie locale. Ce qu'il peut faire dépend des chores. Pour apprendre une nouvelle tâche, créez un chore (B).

**B. Créer un nouveau chore (code, pour développeurs)**

1. Ouvrez `skills/sudd/scripts/distill.py` et écrivez une fonction `fn(m, text, cwd) -> str` (modèle : `_mkdir` ou `_mv`)
2. Ajoutez une ligne `(regex, fn)` à `CHORES`. La première correspondance gagne : règles spécifiques avant les générales. Nommez ce que vous cherchez `(?P<n>...)`
3. Restez sûr : dans `cwd` (`_is_within`), ne supprimez ni n'écrasez jamais, limitez la sortie, renvoyez `None` dans le doute
4. Ajoutez le prompt et la ligne attendue à `test_web_dev_chores` dans `tests/test_plugin_hook.py`, puis lancez `python3 -m unittest discover -s tests`
5. Copiez les scripts vers `~/.claude/skills/sudd/scripts/`. Effet au prompt suivant sans redémarrage : le hook lance un nouveau processus à chaque prompt

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## Applications de bureau & Web (v1.17.0)

- **Git 0-token (hook Claude Code 100% uniquement) :** `/sudd push` (ou `git push` exact) et `/sudd commit <msg>` (fichiers stagés uniquement, pas d'auto-add). Indisponible dans `agy` ou les apps bureau.
- **Apps de bureau (Local MCP — partiel) :** Pas de hook avant envoi ; le prompt brut atteint d'abord le modèle principal. MCP sert uniquement à l'UX/outils/stats.
- **Vraies économies de tokens d'entrée (offres gratuites) :** **Hotkey macOS (`hotkey/`, `⌥⇧S`)** pour toute app/web, ou **extension de navigateur (`extension/` : Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — activer Developer mode puis *Load unpacked* sur `extension/` — uniquement sur : `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox et téléchargements : [guide (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **Autres apps/sites (Qwen, DeepSeek, etc.) :** Mode prompt uniquement via `APP_PROMPT.md` (sans script local ni stats `~/.sudd/`).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
