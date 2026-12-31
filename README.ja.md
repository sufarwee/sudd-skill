# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**言語:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | **日本語** | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **自分の言語でプロンプトを書けば、メインモデルには短い英語の仕様が渡ります。**

`sudd` は、タイ語、中国語、日本語、アラビア語、ロシア語、あるいは冗長な英語のプロンプトを、脇で動かす小さなモデルを使って構造化された技術仕様に変換します。

- **余分な言葉を削除:** 挨拶、丁寧表現、繰り返しを省きます（レベル `L1` 以上）。要件、ファイルパス、エラーの詳細は残ります。
- **トークンを調整:** 入力レベルと回答レベルを別々に設定できます。ごく短いプロンプトは長くなることがあります。*チャットの自動モードでは、メインモデルは元のメッセージを受け取り、スキルも読み込みます。*
- **モデルを切り替えない:** `/model` を一切実行しないため、プロンプトキャッシュが維持されます。
- **対応ツール:** Claude Code、Antigravity (`agy`)、Gemini CLI、OpenCode、Codex、JCode、Qwen、DeepSeek Harness (Mac/Windows)、GLM、Kimi、Trae。

**作成者:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**リポジトリ:** https://github.com/sufarwee/sudd-skill • **ライセンス:** Apache-2.0

---

## クイックインストール

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*貼り付け → Enter → `y` → `1` → `1` → 完了*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*貼り付け → Enter → `1` → `1` → 完了*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*貼り付け → Enter → `1` → `1` → 完了*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*貼り付け → Enter → `1` → `1` → 完了*

### インストールオプション
```bash
npx sudd-skill --manual                                            # /sudd 指定時のみ実行
npx sudd-skill --output-translate                                  # Add-on: カスタム出力翻訳を有効化
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # 検出された CLI/アプリにのみインストール
npx sudd-skill --doctor                                            # インストール状態・権限・競合を確認
npx sudd-skill --uninstall [--purge]                               # スキルと自動ルールをきれいに削除
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # 指定した CLI のみ
```

---

## アーキテクチャとワークフロー

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## スクリーンショット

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

## プレビュー（Claude Code & Antigravity `agy` CLI）

### Claude Code (`/model opusplan` + `haiku` sub-process)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` & `-s` stats)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## インストールされるもの

- **設定:** `~/.sudd/config.json`（全 CLI で共有）。デフォルト: `level: "L1"`、`trigger_mode: "auto"`、`output_translate: false`, `output_level: "L1"`、`provider: "auto"`。
- **自動ルール:** `CLAUDE.md`、`GEMINI.md`、`AGENTS.md`、`QWEN.md` に一度だけ追加されます。
- **統計:** `~/.sudd/stats.json` と `history.jsonl`。
- **スキル**（`SKILL.md` + `distill.py`）:

| ツール | スキルフォルダー |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd`（アプリがインストールされていれば、そのデータフォルダーも） |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## 仕組み

### 入力の蒸留

タイ語や CJK のテキストは、英語の 2–3× の token を消費することがあります。`sudd` は別プロセスの小さなモデルで翻訳・圧縮します。

| 使用ツール | 小型モデル |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`（フォールバックは `gemini-helium-medium`） |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` またはお使いのクラウドプロバイダー |

Haiku のクォータを節約するには、初回インストール時、`--provider=agy`、または `/sudd provider agy` で、`agy` CLI 経由の Gemini 4 Hydrogen を選択します。

実行のたびに削減量が表示されます。

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

画像参照とファイルパスは対応するステップに紐づいたまま保たれ、複合的な依頼は番号付きのタスクに分割されます。

### 出力翻訳（任意）

最上位モデルの出力 token は入力 token の 3–5× の料金です。`/sudd output on` で有効にすると、メインモデルは英語で回答し、小型モデルが回答全体を要約せずにあなたの言語へ翻訳します。

無効の場合（デフォルト）は、メインモデルがあなたの言語で返答し、`sudd` は出力に手を加えません。

返答の長さは入力レベルとは別に設定します: `/sudd output level L0|L1|L2|L3`。

**実測:** 同じ不具合報告は Claude Sonnet 5.5 でタイ語 98 トークン、英語 42 トークンでした（Gemini Flash では 33 と 30、2026年12月）。回答の翻訳で費用が下がるかはモデルと回答の長さ次第です。翻訳にもトークンがかかります。

**初期ベンチマーク (小さなサンプル):** 英語の回答は、タイ語の回答よりメインモデルの出力トークンが 24〜50% 少なくなりました。ただし翻訳し戻すのは、小さなモデルがはるかに安い場合に限り得になります。ご自身の利用で測定するまでオフのままにしてください。表と制約: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### 実験的: メインモデルに短い英語を送る（ローカルプロキシ、Claude Code のみ）

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` は 127.0.0.1 でローカルプロキシを起動し、最新のプロンプトだけを短い英語に書き換えて API へ送ります。過去のターンはバイト単位で同一に再送し、プロンプトキャッシュを保ちます。エラー時は元のテキストを送ります。`claude -p` でのみ検証済みで、agy と Codex は非対応です。実測: Claude Code の 1 リクエストは入力約 98k トークン（skills・ツール・コンテキスト）なので、書き換えで減るのは数十トークン程度です。すでに使っている Anthropic API 以外には何も送信しません。

### その他のプロバイダー

`distill.py` は Python パッケージを必要としません。`/sudd provider <name>` でプロバイダーを選びます。

| プロバイダー | `provider` 設定値 | デフォルト軽量モデル | 認証 / 環境変数 |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` または `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` または `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`（+ 任意で `CLOUDFLARE_GATEWAY_ID`） |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | 不要（`LOCAL_LLM_BASE` は任意） |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Alibaba Cloud での例:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API キー:** 環境変数で渡してください。`sudd` はキーを設定ファイルに書き込まず、履歴内の秘密情報は伏せ字にします。キーをまったく使いたくない場合は、`--provider=agy` または `--provider=local` を使用してください。

---

## サブエージェントとオーケストレーター

フックが有効なとき、Claude Code・Codex・Qwen CLI の各サブエージェントは「sudd を再実行しない、簡潔な英語で報告する」という短いルールを受け取ります。エージェントの報告はそのままメインエージェントに届きます。実機で確認したのは Claude Code のみです。

オーケストレーターがワーカーを別プロセス（`claude -p`、`codex exec` など）で起動する場合は `SUDD_SWARM_WORKER=1` を設定してください。設定しないと、`in folder` を含む指示がファイル作業として処理され、ワーカーが始まらないことがあります:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

旧バージョンから更新した場合は `/sudd hook on` をもう一度実行し、新しいセッションを開いてください。 [詳細（英語）](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## 使い方

### 圧縮レベル（デフォルト `L1`）
| レベル | モード | 動作 |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | 詳細を一切省かない、正確な技術英語への翻訳。 |
| **`L1`** | **Balanced *（デフォルト）*** | 軽く圧縮した簡潔な英語。パス、エラー、エッジケースはすべて保持。 |
| **`L2`** | **Key Bullets** | すべての要件を保ったまま、3–5 項目の簡潔な英語の箇条書きに構造化。 |
| **`L3`** | **Ultra Short** | 1–3 行の超コンパクトな形に蒸留（返答の長さは `output_level` で別途設定）。 |

### チャット内コマンドと CLI コマンド
```text
/sudd <prompt>             # 即時実行（auto と manual の両モードで動作）
/sudd L0|L2|L3 <prompt>    # 1 つのプロンプトだけ圧縮レベルを上書き
/sudd set L0|L1|L2|L3      # ~/.sudd/config.json のデフォルトレベルを設定
/sudd target en|same       # en = 英語に翻訳 + 圧縮（デフォルト） | same = 圧縮のみ
/sudd output on|off        # 出力翻訳 add-on の切り替え
/sudd show on|off          # プロンプトの英語版を表示 (確認や英語学習用、デフォルトはオフ)。Claude Code: hook が小型モデルの結果を表示、追加コストなし。他の CLI: メインモデルが出力するため、そのモデルの出力単価で OUTPUT トークンが追加でかかる (プロバイダとモデルで異なる)
/sudd trigger list|add|rm  # トリガー語: list | add <語> | rm <語> (トークン消費ゼロのファイル・Web 作業、Word-trigger 参照)
/sudd output level L0|L1|L2|L3  # 返答の詳しさを入力レベルとは独立して設定
/sudd output lang <code>   # 出力翻訳の対象言語を設定 (auto|th|zh|ja|ko|...)
/sudd provider <name>      # バックエンドプロバイダーを設定 (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # バックグラウンド自動モードと /sudd 限定を切り替え
/sudd log                  # 最近の履歴
/sudd stats daily|weekly|monthly  # 日 / 週 / 月ごとの節約
/sudd status               # 設定: プロバイダ、軽量モデル、ステータスバー、hook
/sudd usage                # 節約トークン 今日 / 昨日 / 週 / 月 / 直近7日
/sudd stats                # アクティビティ: 連続日数、最も多い日
/sudd config               # レベル、言語、出力翻訳
/sudd tools                # ツール別の削減トークン (Claude Code, agy ...)
/sudd stats today|yesterday  # 今日 / 昨日の削減トークン
/sudd stats 7|14|30         # 直近 N 日間、CLI ごとに 1 行
/sudd                      # 短いメニュー
/sudd help all             # 全コマンド一覧
/sudd reset 7|14|30       # 直近 N 日分だけ残す (→ ~/.sudd/backup/)
/sudd reset all           # すべて消去 (→ ~/.sudd/backup/)
/sudd statusline on|off   # Claude Code, agy, Qwen CLI のステータスバーを表示/非表示
/sudd hook on|off         # 英語以外のプロンプトを自動で圧縮・集計 (Claude Code, Codex, Qwen CLI, agy。新しいセッションを開く)
raw: <prompt>                  # 1 件のメッセージだけ sudd を回避
```

ターミナルでの統計、出力翻訳 add-on、履歴（`distill.py`）:
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # 全体 + 日別 / 週別 / 月別の内訳
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # 日別の内訳のみ（他に: weekly、monthly、--json）
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # 最近の履歴（直近 10 件）
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # 1 行のコンパクトなステータスバー（本日の削減量付き）
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # 出力翻訳 add-on を有効化
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # LLM を呼ばずに meta prompt を確認
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # スキルを自動更新（設定と統計は保持）
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # 新しいバージョンを確認
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # ヘルプ
```

| 統計の表示場所 | CLI |
|---|---|
| ステータスバー (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| 各返信の最終行、または `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, その他 (カスタムステータスライン非対応) |


### デスクトップアプリと Web アプリ

これらは指示文のみに従って動作し、`distill.py` は実行しません。 Gemini と ChatGPT のチャットには `/sudd` コマンドはありません。普通の言葉で依頼してください。

- **ChatGPT:** [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) を Settings → Personalization → Custom Instructions に貼り付けます。
- **Gemini（Web と Mac アプリ）:** [gemini.google.com](https://gemini.google.com/) で Customize（または More）→ Skills → Upload に進み、[`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md) を選択します。または `APP_PROMPT.md` を新しい Gem に貼り付けます。
- **Claude アプリの Chat タブ:** [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities) で `SKILL.md` をアップロードするか、`APP_PROMPT.md` を Project に貼り付けます。
- **Claude アプリの Code タブ**（有料プラン）: インストール済みのスキルを自動的に読み込みます。

### 更新とアンインストール

更新しても設定と統計は保持されます。

| インストール方法 | 更新 | アンインストール |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | インストールコマンドを再実行 | `npx sudd-skill --uninstall --purge`（Node.js が必要） |

どのインストール方法でも、`python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code) で更新できます。

Node.js がない場合は、ファイルを手動で削除してから、`CLAUDE.md`、`GEMINI.md`、`AGENTS.md`、`QWEN.md` の `SUDD_AUTO_RULE` ブロックを削除してください。

スキルファイルの削除（macOS / Linux） (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
スキルファイルの削除（Windows PowerShell） (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**作成者・メンテナー:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: トークン0の作業

プロンプトにトリガー語 (既定は `in folder` / `ในโฟลเดอร์`) を入れると、ファイル・Web 作業はメインモデルを呼ばず純粋な Python が処理します (0 トークン、プロンプトキャッシュも影響なし)。コードで判別できないものは最小モデルが読み取り専用で処理。例: `find class LoginForm in folder`, `zip src in folder`。管理: `/sudd trigger list|add|rm`。完全な表: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### デフォルトのトリガー語・注意・できないこと

`/sudd trigger list` で全トリガー語を表示します。既定は `in folder`、`ในโฟลเดอร์`、git 用語 `commit เลย`、`push เลย`、`commit push เลย`（プロンプト全体: ステージ済みをコミット / コミットして push。自動ではステージしません）。

- **`/` で始めない。** Claude Code は `/...` を自身のスラッシュコマンドとして扱うため `/push เลย` は動きません。使えるのは `/sudd ...` のみ。
- git 用語の空白は問いません（`push เลย`、`pushเลย`）。ゼロ幅文字は無視されます。
- プロンプト全体が一致する必要があります。`push เลยนะ` はトリガーにならず、モデルに渡ってトークンを消費します。
- 作業用の語（`zip`、`unzip`、`mkdir`、`move`、`git status`）と同じトリガー語は追加しない: sudd は照合前にトリガー語を除去するため、その作業が一致しなくなります。
- 自分で設定したリストは既定を丸ごと置き換えます。追加は `/sudd trigger add "<語>"`。

新機能: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` は現在のフォルダ内だけで名前変更/移動し、上書きは決してしません。

トークン0でできないこと: 削除、上書き、独自メッセージでのコミット（`/sudd commit <msg>`）、`git worktree`、ブランチの作成/削除、`stash`、`reset`、`rebase`、表にない全て。通常の文で頼む（トークン消費）か、ターミナルで `!<コマンド>` を実行してください。

<!-- sudd-v1.17-sync -->
### 新しいワードトリガーの追加・作成方法

**A. トリガー語を追加する(コード不要・1分)**

1. chore の語ではない短いフレーズを選びます(`zip`、`unzip`、`mkdir`、`move`、`git status` は不可)。例: `in project`
2. `/sudd trigger add "in project"` を実行します(Claude Code では 0 トークン。`/sudd wordtrigger add ...` も可)
3. 確認: `/sudd trigger list` で全ての語、git ワード、全 chore を表示します
4. 文中で使います: `list todo in project`
5. いつでも削除できます: `/sudd trigger rm "in project"`

次のプロンプトからすぐ有効です。再起動も再インストールも不要です。リストは `~/.sudd/config.json` に保存され、`/sudd update` でも保持されます。

トリガー語はプロンプトをローカル経路に切り替えるだけです。できることは chore が決めます。新しいタスクを教えるには chore を作ります(B)。

**B. 新しい chore を作る(コード・開発者向け)**

1. `skills/sudd/scripts/distill.py` を開き、関数 `fn(m, text, cwd) -> str` を書きます(`_mkdir` か `_mv` を手本に)
2. `CHORES` に `(regex, fn)` を1行追加します。最初に一致したものが優先なので、具体的なルールを一般的なものより前に置きます。探す対象は `(?P<n>...)` と名付けます
3. 安全に保ちます: `cwd` の中だけ(`_is_within`)、削除や上書きは禁止、出力を制限、迷ったら `None` を返す
4. `tests/test_plugin_hook.py` の `test_web_dev_chores` にプロンプトと期待する行を追加し、`python3 -m unittest discover -s tests` を実行します
5. スクリプトを `~/.claude/skills/sudd/scripts/` にコピーします。再起動なしで次のプロンプトから有効です(hook はプロンプトごとに新しいプロセスを起動します)

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## デスクトップアプリ & Web (v1.17.0)

- **0トークン Git（Claude Code hook 100% のみ）:** `/sudd push`（または完全一致 `git push`）と `/sudd commit <msg>`（stage 済みのみ、auto-add なし）。`agy` やデスクトップアプリでは非対応。
- **デスクトップアプリ（Local MCP — 一部対応）:** 送信前フックがないため原文が先にメインモデルへ送られます。MCP は UX・ツール・統計用です。
- **実際の入力トークン削減（無料プラン可）:** どのアプリ/Webでも使える **macOS Hotkey（`hotkey/`、`⌥⇧S`）**、または **ブラウザ拡張機能（`extension/`: Chrome・Brave・Edge・Arc・Vivaldi・Opera・Firefox）**（Developer mode を有効にして `extension/` を *Load unpacked*）を使用。対応サイト: `claude.ai` / `chatgpt.com` / `gemini.google.com` / `meta.ai` / `chat.qwen.ai` / `chat.deepseek.com` / `kimi.com` / `manus.im`。 Firefox とダウンロード: [ガイド (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **その他の Web/チャット（Qwen・DeepSeek など）:** `APP_PROMPT.md` のみ（ローカルスクリプト・`~/.sudd/` 統計なし）。

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
