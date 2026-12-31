# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Языки:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | **Русский** | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **Пишите запросы на своём языке. Основная модель получает короткую спецификацию на английском.**

`sudd` превращает запрос на тайском, китайском, японском, арабском, русском или многословном английском в структурированную техническую спецификацию с помощью небольшой вспомогательной модели.

- **Убирает слова-паразиты:** приветствия, вежливые обороты и повторы отбрасываются (уровень `L1` и выше). Требования, пути к файлам и подробности ошибок остаются.
- **Контроль токенов:** уровень запроса и уровень ответа задаются отдельно. Очень короткие запросы могут стать длиннее. *В автоматическом режиме в чате основная модель всё равно получает исходное сообщение и загружает навык.*
- **Без переключения модели:** `/model` никогда не запускается, поэтому кэш промптов сохраняется.
- **Работает с:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi и Trae.

**Автор:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**Репозиторий:** https://github.com/sufarwee/sudd-skill • **Лицензия:** Apache-2.0

---

## Быстрая установка

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Вставить → Enter → `y` → `1` → `1` → Готово*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Вставить → Enter → `1` → `1` → Готово*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Вставить → Enter → `1` → `1` → Готово*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Вставить → Enter → `1` → `1` → Готово*

### Параметры установки
```bash
npx sudd-skill --manual                                            # Запуск только по /sudd
npx sudd-skill --output-translate                                  # Дополнение: включить настраиваемый перевод ответов
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Установить только для обнаруженных CLI/приложений
npx sudd-skill --doctor                                            # Проверить установку, права и конфликты
npx sudd-skill --uninstall [--purge]                               # Чисто удалить навыки и авто-правила
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # Конкретные CLI
```

---

## Архитектура и схема работы

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Скриншоты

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

## Предпросмотр (Claude Code и Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + подпроцесс `haiku`)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` и статистика `-s`)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## Что устанавливается

- **Конфиг:** `~/.sudd/config.json`, общий для всех CLI. Значения по умолчанию: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Авто-правило:** добавляется один раз в `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` и `QWEN.md`.
- **Статистика:** `~/.sudd/stats.json` и `history.jsonl`.
- **Навык** (`SKILL.md` + `distill.py`):

| Инструмент | Папка навыка |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (и папка данных приложения, если оно установлено) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## Как это работает

### Дистилляция ввода

Тайский и CJK-текст может занимать в 2–3× больше токенов, чем английский. `sudd` переводит и сжимает его небольшой моделью в отдельном процессе:

| Что вы используете | Малая модель |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, резервный вариант — `gemini-helium-medium` |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` или ваш облачный провайдер |

Чтобы сберечь квоту Haiku, выберите Gemini 4 Hydrogen через `agy` CLI при первой установке, с помощью `--provider=agy` или `/sudd provider agy`.

Каждый запуск показывает, сколько удалось сэкономить:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

Ссылки на изображения и пути к файлам остаются при своём шаге, а составные запросы разбиваются на пронумерованные задачи.

### Перевод вывода (опционально)

Выходные токены флагманских моделей стоят в 3–5× дороже входных. Включается командой `/sudd output on`: основная модель отвечает на английском, затем малая модель переводит весь ответ на ваш язык, без сокращений.

Когда функция выключена (по умолчанию), основная модель отвечает на вашем языке, а `sudd` не трогает вывод.

Длина ответа задаётся отдельно от уровня ввода: `/sudd output level L0|L1|L2|L3`.

**Измерено:** один и тот же отчёт об ошибке на Claude Sonnet 5.5 занял 98 токенов на тайском и 42 на английском (на Gemini Flash 33 и 30), декабрь 2026. Экономит ли перевод ответов деньги, зависит от модели и длины ответа: перевод тоже расходует токены.

**Ранний бенчмарк (малая выборка):** ответы на английском использовали на 24–50% меньше выходных токенов основной модели, чем ответы на тайском. Обратный перевод окупается, только если малая модель намного дешевле. Держите его выключенным, пока не измерите на своих задачах. Таблицы и ограничения: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### Экспериментально: отправлять основной модели короткий английский (локальный прокси, только Claude Code)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` запускает локальный прокси на 127.0.0.1, переписывает на короткий английский только последний промпт перед отправкой в API, а прошлые ходы воспроизводит побайтно, чтобы кеш промптов оставался валидным. При любой ошибке уходит оригинал. Проверено только с `claude -p`; agy и Codex не поддерживаются. Реальные цифры: один запрос Claude Code — около 98k входных токенов (skills, инструменты, контекст), поэтому переписывание экономит лишь десятки токенов. Ничего не отправляется, кроме уже используемого API Anthropic.

### Другие провайдеры

`distill.py` не требует никаких пакетов Python. Провайдер выбирается командой `/sudd provider <name>`:

| Провайдер | `provider` в конфиге | Lite-модель по умолчанию | Авторизация / переменная окружения |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` или `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` или `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ необязательно `CLOUDFLARE_GATEWAY_ID`) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | Не требуется (`LOCAL_LLM_BASE` необязательно) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Свой (совместимый с OpenAI)** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Пример для Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API-ключи:** передавайте их через переменные окружения. `sudd` не записывает их в свой конфиг и скрывает секреты в истории. Чтобы обойтись вообще без ключа, используйте `--provider=agy` или `--provider=local`.

---

## Субагенты и оркестраторы

При включённом хуке каждый субагент в Claude Code, Codex и Qwen CLI получает короткое правило: не запускать sudd повторно и отчитываться кратко на английском. Отчёты агентов доходят до основного агента без изменений. Вживую проверено только в Claude Code.

Если оркестратор запускает исполнителей отдельными процессами (`claude -p`, `codex exec` и т. п.), задайте `SUDD_SWARM_WORKER=1`. Иначе задание со словами `in folder` может быть обработано как файловая задача, и исполнитель не запустится:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

После обновления со старой версии ещё раз выполните `/sudd hook on` и откройте новую сессию. [Подробнее (на английском)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## Как пользоваться

### Уровни сжатия (по умолчанию `L1`)
| Уровень | Режим | Поведение |
| :--- | :--- | :--- |
| **`L0`** | **Все детали** | Точный перевод на технический английский без пропуска каких-либо деталей. |
| **`L1`** | **Сбалансированный *(по умолчанию)*** | Чёткий английский с лёгким сжатием; сохраняет все пути, ошибки и граничные случаи. |
| **`L2`** | **Ключевые пункты** | 3–5 кратких пунктов на английском с сохранением всех требований. |
| **`L3`** | **Сверхкратко** | Дистиллируется в 1–3 сверхкомпактные строки (длина ответа задаётся отдельно через `output_level`). |

### Команды в чате и CLI
```text
/sudd <prompt>             # Выполнить сразу (работает и в авто-, и в ручном режиме)
/sudd L0|L2|L3 <prompt>    # Переопределить уровень сжатия для одного запроса
/sudd set L0|L1|L2|L3      # Задать уровень по умолчанию в ~/.sudd/config.json
/sudd target en|same       # en = перевод на EN + сжатие (по умолчанию) | same = только сжатие
/sudd output on|off        # Вкл/выкл дополнение для перевода вывода
/sudd show on|off          # Показать английскую версию промпта, чтобы проверить её или учить английский (по умолчанию выключено). Claude Code: показывает hook от малой модели, без доп. затрат. Другие CLI: печатает основная модель, это стоит дополнительных OUTPUT-токенов по выходной цене модели (зависит от провайдера и модели)
/sudd trigger list|add|rm  # Слова-триггеры: list | add <слово> | rm <слово> (файловые и веб-задачи без токенов, см. Word-trigger)
/sudd output level L0|L1|L2|L3  # Задать подробность ответа независимо от уровня ввода
/sudd output lang <code>   # Задать язык перевода вывода (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Задать бэкенд-провайдера (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Переключить между фоновым авторежимом и запуском только по /sudd
/sudd log                  # Недавняя история
/sudd stats daily|weekly|monthly  # Экономия по дням / неделям / месяцам
/sudd status               # Настройки: провайдер, лёгкие модели, строка состояния, hook
/sudd usage                # Сэкономлено токенов сегодня / вчера / неделя / месяц / последние 7 дней
/sudd stats                # Активность: серии, самый активный день
/sudd config               # Уровни, язык, перевод вывода
/sudd tools                # Сэкономленные токены по инструментам (Claude Code, agy ...)
/sudd stats today|yesterday  # Сэкономленные токены сегодня / вчера
/sudd stats 7|14|30         # Последние N дней, по строке на каждый CLI
/sudd                      # Краткое меню
/sudd help all             # Список всех команд
/sudd reset 7|14|30       # Оставить только последние N дней (→ ~/.sudd/backup/)
/sudd reset all           # Очистить всё (→ ~/.sudd/backup/)
/sudd statusline on|off   # Показать или скрыть строку состояния в Claude Code, agy, Qwen CLI
/sudd hook on|off         # Автоматически сжимать и считать каждый неанглийский запрос (Claude Code, Codex, Qwen CLI, agy; откройте новую сессию)
raw: <prompt>                  # Обойти sudd для одного сообщения
```

Статистика в терминале, дополнение для перевода вывода и история (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Общая сводка + разбивка по дням / неделям / месяцам
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Только по дням (также: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Недавняя история (последние 10)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Компактная строка статуса в 1 строку (с экономией за сегодня)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Включить дополнение для перевода вывода
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Посмотреть мета-промпт без вызова LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Автообновление навыков (конфиг и статистика сохраняются)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Проверить наличие новой версии
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Справка
```

| Где видна статистика | CLI |
|---|---|
| Строка состояния (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Последняя строка каждого ответа или `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, другие (без настраиваемой строки состояния) |


### Настольные и веб-приложения

В них работают только инструкции, но не `distill.py`. В чате Gemini и ChatGPT нет команды `/sudd`: просите обычными словами.

- **ChatGPT:** вставьте [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) в Settings → Personalization → Custom Instructions.
- **Gemini (веб и приложение для Mac):** на [gemini.google.com](https://gemini.google.com/) откройте Customize (или More) → Skills → Upload и выберите [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). Или вставьте `APP_PROMPT.md` в новый Gem.
- **Приложение Claude, вкладка Chat:** загрузите `SKILL.md` в [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities) или вставьте `APP_PROMPT.md` в Project.
- **Приложение Claude, вкладка Code** (платные тарифы): подхватывает установленный навык автоматически.

### Обновление и удаление

При обновлении конфиг и статистика сохраняются.

| Способ установки | Обновление | Удаление |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | запустите команду установки ещё раз | `npx sudd-skill --uninstall --purge` (нужен Node.js) |

Обновиться при любом способе установки можно также командой `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code).

Без Node.js удалите файлы вручную, а затем уберите блок `SUDD_AUTO_RULE` из своих `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` или `QWEN.md`.

Очистка файлов навыка (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Очистка файлов навыка (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**Автор и сопровождающий:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: задачи без токенов

Добавьте слово-триггер (по умолчанию `in folder` / `ในโฟลเดอร์`) в промпт, и файловые и веб-задачи выполнит чистый Python без вызова основной модели (0 токенов, кэш промпта не затрагивается). Что код не распознал, уходит самой маленькой модели, только чтение. Примеры: `find class LoginForm in folder`, `zip src in folder`. Управление: `/sudd trigger list|add|rm`. Полная таблица: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### Слова-триггеры по умолчанию, предупреждения и ограничения

`/sudd trigger list` показывает все слова-триггеры. По умолчанию: `in folder`, `ในโฟลเดอร์` и git-слова `commit เลย`, `push เลย`, `commit push เลย` (весь промпт: коммит staged-файлов / коммит и push; сам ничего не добавляет в stage).

- **Не начинайте с `/`.** Claude Code читает `/...` как свою команду; `/push เลย` не работает. Допустимо только `/sudd ...`.
- Пробелы в git-словах не важны (`push เลย`, `pushเลย`); символы нулевой ширины игнорируются.
- Должен совпасть весь промпт: `push เลยนะ` — не триггер, уходит в модель и тратит токены.
- Не добавляйте триггер, совпадающий со словом задачи (`zip`, `unzip`, `mkdir`, `move`, `git status`): sudd вырезает триггеры до сопоставления, и задача перестаёт срабатывать.
- Собственный список полностью заменяет список по умолчанию; добавляйте через `/sudd trigger add "<слово>"`.

Новое: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` переименовывает только внутри текущей папки и никогда не перезаписывает.

За 0 токенов нельзя: удаление, перезапись, коммит со своим сообщением (`/sudd commit <msg>`), `git worktree`, создание/удаление веток, `stash`, `reset`, `rebase` и всё, чего нет в таблицах. Пишите обычным текстом (тратит токены) или запускайте в терминале через `!<команда>`.

<!-- sudd-v1.17-sync -->
### Как добавить или создать новый word trigger

**A. Добавить слово-триггер (без кода, 1 минута)**

1. Выберите короткую фразу, которая не является словом chore (не `zip`, `unzip`, `mkdir`, `move`, `git status`). Пример: `in project`
2. Выполните `/sudd trigger add "in project"` (в Claude Code это 0 токенов; `/sudd wordtrigger add ...` тоже работает)
3. Проверьте: `/sudd trigger list` показывает все слова, git-слова и все chore
4. Используйте в предложении: `list todo in project`
5. Удалить можно в любой момент: `/sudd trigger rm "in project"`

Работает со следующего промпта: без перезапуска и переустановки. Список хранится в `~/.sudd/config.json`, `/sudd update` его сохраняет.

Слово-триггер лишь переключает промпт на локальный путь. Что он умеет, определяют chore. Чтобы научить sudd новой задаче, создайте chore (B).

**B. Создать новый chore (код, для разработчиков)**

1. Откройте `skills/sudd/scripts/distill.py` и напишите функцию `fn(m, text, cwd) -> str` (образец: `_mkdir` или `_mv`)
2. Добавьте строку `(regex, fn)` в `CHORES`. Побеждает первое совпадение: специфичные правила ставьте перед общими. Искомое назовите `(?P<n>...)`
3. Соблюдайте безопасность: только внутри `cwd` (`_is_within`), ничего не удалять и не перезаписывать, ограничить вывод, при сомнении вернуть `None`
4. Добавьте промпт и ожидаемую строку в `test_web_dev_chores` в `tests/test_plugin_hook.py`, затем запустите `python3 -m unittest discover -s tests`
5. Скопируйте скрипты в `~/.claude/skills/sudd/scripts/`. Работает со следующего промпта без перезапуска: hook запускает новый процесс на каждый промпт

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## Десктоп-приложения и Web (v1.17.0)

- **Git за 0 токенов (только hook Claude Code 100%):** `/sudd push` (или точный `git push`) и `/sudd commit <msg>` (только staged-изменения, без auto-add). Не работает в `agy` и десктоп-приложениях.
- **Десктоп-приложения (Local MCP — частично):** Нет pre-submit hook — исходный текст сначала попадает в основную модель. MCP нужен только для UX/инструментов/статистики.
- **Реальная экономия входных токенов (бесплатные планы):** **macOS Hotkey (`hotkey/`, `⌥⇧S`)** для любых приложений и сайтов или **расширение для браузера (`extension/`: Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — включите Developer mode и нажмите *Load unpacked* для папки `extension/` — только для: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox и загрузки: [руководство (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **Другие сайты/чаты (Qwen, DeepSeek и др.):** Только промпт `APP_PROMPT.md` (без локального скрипта и статистики `~/.sudd/`).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
