# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**언어:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | **한국어** | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **자신의 언어로 프롬프트를 작성하세요. 메인 모델은 짧은 영어 명세를 받습니다.**

`sudd`은 태국어, 중국어, 일본어, 아랍어, 러시아어 또는 장황한 영어로 작성한 프롬프트를, 별도의 소형 모델을 사용해 구조화된 기술 명세로 바꿉니다.

- **군더더기 제거:** 인사말, 공손 표현, 반복을 뺍니다(`L1` 레벨 이상). 요구사항, 파일 경로, 오류 세부 정보는 남깁니다.
- **토큰 조절:** 입력 수준과 답변 수준을 따로 설정합니다. 아주 짧은 프롬프트는 더 길어질 수 있습니다. *채팅 자동 모드에서는 메인 모델이 여전히 원본 메시지를 받고 스킬을 불러옵니다.*
- **모델 전환 없음:** `/model`을 실행하지 않으므로 프롬프트 캐시가 유지됩니다.
- **지원 도구:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi, Trae.

**작성자:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**저장소:** https://github.com/sufarwee/sudd-skill • **라이선스:** Apache-2.0

---

## 빠른 설치

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*붙여넣기 → Enter → `y` → `1` → `1` → 완료*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*붙여넣기 → Enter → `1` → `1` → 완료*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*붙여넣기 → Enter → `1` → `1` → 완료*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*붙여넣기 → Enter → `1` → `1` → 완료*

### 설치 옵션
```bash
npx sudd-skill --manual                                            # /sudd 입력 시에만 실행
npx sudd-skill --output-translate                                  # 추가 기능: 맞춤 출력 번역 활성화
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # 감지된 CLI/앱에만 설치
npx sudd-skill --doctor                                            # 설치, 권한, 충돌 점검
npx sudd-skill --uninstall [--purge]                               # 스킬과 자동 규칙을 깔끔하게 제거
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # 특정 CLI만
```

---

## 아키텍처 및 작동 흐름

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## 스크린샷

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

## 미리보기 (Claude Code 및 Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + `haiku` 서브프로세스)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` 및 `-s` 통계)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## 설치되는 항목

- **설정:** `~/.sudd/config.json`, 모든 CLI가 공유합니다. 기본값: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **자동 규칙:** `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, `QWEN.md`에 한 번만 추가됩니다.
- **통계:** `~/.sudd/stats.json`과 `history.jsonl`.
- **스킬** (`SKILL.md` + `distill.py`):

| 도구 | 스킬 폴더 |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (앱이 설치되어 있으면 앱의 데이터 폴더에도) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## 작동 방식

### 입력 정제

태국어와 CJK 텍스트는 영어보다 토큰을 2–3× 더 많이 쓸 수 있습니다. `sudd`은 별도 프로세스의 소형 모델로 이를 번역하고 압축합니다.

| 사용 도구 | 소형 모델 |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, 실패 시 `gemini-helium-medium`로 대체 |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` 또는 사용 중인 클라우드 프로바이더 |

Haiku 할당량을 아끼려면 `agy` CLI를 통한 Gemini 4 Hydrogen를 선택하세요. 최초 설치 때, `--provider=agy` 옵션으로, 또는 `/sudd provider agy`로 지정할 수 있습니다.

실행할 때마다 절감량이 표시됩니다.

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

이미지 참조와 파일 경로는 해당 단계에 그대로 붙어 있고, 복합 요청은 번호가 매겨진 작업으로 나뉩니다.

### 출력 번역 (선택 사항)

플래그십 모델의 출력 토큰은 입력 토큰보다 3–5× 비쌉니다. `/sudd output on`으로 켜면 메인 모델은 영어로 답하고, 소형 모델이 답변 전체를 요약 없이 사용자의 언어로 번역합니다.

꺼져 있으면(기본값) 메인 모델이 사용자의 언어로 답하며, `sudd`은 출력을 건드리지 않습니다.

답변 길이는 입력 레벨과 별도로 설정합니다: `/sudd output level L0|L1|L2|L3`.

**측정값:** 같은 버그 보고가 Claude Sonnet 5.5에서 태국어 98토큰, 영어 42토큰이었습니다(Gemini Flash는 33과 30, 2026년 12월). 답변 번역이 비용을 줄이는지는 모델과 답변 길이에 따라 다르며, 번역에도 토큰이 듭니다.

**초기 벤치마크 (작은 표본):** 영어 답변은 태국어 답변보다 메인 모델 출력 토큰이 24~50% 적었습니다. 다시 번역하는 단계는 작은 모델이 훨씬 저렴할 때만 이득입니다. 직접 측정하기 전까지는 꺼 두세요. 표와 한계: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### 실험적: 메인 모델에 짧은 영어 보내기 (로컬 프록시, Claude Code 전용)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` 는 127.0.0.1 에 로컬 프록시를 띄워 최신 프롬프트만 짧은 영어로 바꿔 API 로 보내고, 이전 턴은 바이트 단위로 동일하게 재전송해 프롬프트 캐시를 유지합니다. 오류가 나면 원문을 보냅니다. `claude -p` 로만 테스트했으며 agy 와 Codex 는 지원하지 않습니다. 실제 수치: Claude Code 요청 한 번은 입력 약 98k 토큰(skills, 도구, 컨텍스트)이라 다시 쓰기로 줄어드는 것은 수십 토큰에 불과합니다. 이미 쓰는 Anthropic API 외에는 아무것도 전송하지 않습니다.

### 기타 프로바이더

`distill.py`는 Python 패키지가 필요 없습니다. `/sudd provider <name>`으로 프로바이더를 선택하세요.

| 프로바이더 | 설정 `provider` | 기본 경량 모델 | 인증 / 환경 변수 |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` 또는 `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` 또는 `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ 선택 사항 `CLOUDFLARE_GATEWAY_ID`) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | 없음 (`LOCAL_LLM_BASE` 선택 사항) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **커스텀 OpenAI 호환** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Alibaba Cloud 예시:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API 키:** 환경 변수로 전달하세요. `sudd`은 키를 설정 파일에 기록하지 않으며, 기록(history)에서는 비밀 값을 가립니다. 키를 전혀 쓰지 않으려면 `--provider=agy` 또는 `--provider=local`을 사용하세요.

---

## 서브에이전트와 오케스트레이터

훅이 켜져 있으면 Claude Code, Codex, Qwen CLI의 각 서브에이전트가 짧은 규칙을 받습니다: sudd를 다시 실행하지 말고 간결한 영어로 보고할 것. 에이전트의 보고는 그대로 메인 에이전트에 전달됩니다. 실제 실행 테스트는 Claude Code에서만 했습니다.

오케스트레이터가 워커를 별도 프로세스(`claude -p`, `codex exec` 등)로 실행한다면 `SUDD_SWARM_WORKER=1`을 설정하세요. 설정하지 않으면 `in folder`가 들어 있는 지시가 파일 작업으로 처리되어 워커가 시작되지 않을 수 있습니다:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

이전 버전에서 업데이트했다면 `/sudd hook on`을 다시 실행하고 새 세션을 여세요. [자세한 내용 (영어)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## 사용 방법

### 압축 레벨 (기본값 `L1`)
| 레벨 | 모드 | 동작 |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | 어떤 세부 사항도 생략하지 않는 정확한 기술 영어 번역. |
| **`L1`** | **Balanced *(기본값)*** | 가볍게 압축한 간결한 영어. 모든 경로, 오류, 엣지 케이스를 유지합니다. |
| **`L2`** | **Key Bullets** | 모든 요구사항을 보존하며 3–5개의 간결한 영어 요점으로 구조화합니다. |
| **`L3`** | **Ultra Short** | 1–3줄의 초압축 형태로 정제합니다 (답변 길이는 `output_level`로 별도 설정). |

### 채팅 및 CLI 명령어
```text
/sudd <prompt>             # 즉시 실행 (auto, manual 모드 모두에서 동작)
/sudd L0|L2|L3 <prompt>    # 프롬프트 하나에만 압축 레벨 변경
/sudd set L0|L1|L2|L3      # ~/.sudd/config.json의 기본 레벨 설정
/sudd target en|same       # en = 영어 번역 + 압축 (기본값) | same = 압축만
/sudd output on|off        # 출력 번역 추가 기능 켜기/끄기
/sudd show on|off          # 프롬프트의 영어 버전을 표시 (확인 또는 영어 학습용, 기본값 꺼짐). Claude Code: hook이 작은 모델 결과를 표시하며 추가 비용 없음. 다른 CLI: 메인 모델이 출력하므로 해당 모델의 출력 단가로 OUTPUT 토큰이 추가로 듦 (제공자와 모델마다 다름)
/sudd trigger list|add|rm  # 트리거 단어: list | add <단어> | rm <단어> (토큰 0의 파일·웹 작업, Word-trigger 참조)
/sudd output level L0|L1|L2|L3  # 입력 레벨과 별개로 답변 상세도 설정
/sudd output lang <code>   # 출력 번역 대상 언어 설정 (auto|th|zh|ja|ko|...)
/sudd provider <name>      # 백엔드 프로바이더 설정 (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # 자동 백그라운드 모드와 /sudd 전용 모드 전환
/sudd log                  # 최근 기록
/sudd stats daily|weekly|monthly  # 일 / 주 / 월별 절약
/sudd status               # 설정: 제공자, 경량 모델, 상태 표시줄, hook
/sudd usage                # 절약한 토큰 오늘 / 어제 / 주 / 월 / 최근 7일
/sudd stats                # 활동: 연속 일수, 가장 활발한 날
/sudd config               # 레벨, 언어, 출력 번역
/sudd tools                # 도구별 절감 토큰 (Claude Code, agy ...)
/sudd stats today|yesterday  # 오늘 / 어제 절감 토큰
/sudd stats 7|14|30         # 최근 N일, CLI별 한 줄
/sudd                      # 간단한 메뉴
/sudd help all             # 전체 명령 목록
/sudd reset 7|14|30       # 최근 N일만 남기기 (→ ~/.sudd/backup/)
/sudd reset all           # 모두 삭제 (→ ~/.sudd/backup/)
/sudd statusline on|off   # Claude Code, agy, Qwen CLI 상태 표시줄 표시/숨김
/sudd hook on|off         # 영어가 아닌 모든 프롬프트를 자동으로 압축하고 집계 (Claude Code, Codex, Qwen CLI, agy, 새 세션 열기)
raw: <prompt>                  # 메시지 하나만 sudd 건너뛰기
```

터미널 통계, 출력 번역 추가 기능, 기록 (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # 전체 + 일별 / 주별 / 월별 내역
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # 일별 내역만 (weekly, monthly, --json도 가능)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # 최근 기록 (마지막 10건)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # 1줄 요약 상태바 (오늘 절감량 포함)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # 출력 번역 추가 기능 활성화
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # LLM 호출 없이 메타 프롬프트 미리보기
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # 스킬 자동 업데이트 (설정 및 통계 유지)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # 새 버전 확인
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # 도움말
```

| 통계 표시 위치 | CLI |
|---|---|
| 상태 표시줄 (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| 각 응답의 마지막 줄 또는 `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, 기타 (사용자 지정 상태 표시줄 미지원) |


### 데스크톱 및 웹 앱

이 환경에서는 `distill.py` 없이 지시문만 실행됩니다. Gemini와 ChatGPT 채팅에는 `/sudd` 명령이 없습니다. 평범한 말로 요청하세요.

- **ChatGPT:** [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md)를 Settings → Personalization → Custom Instructions에 붙여넣으세요.
- **Gemini (웹 및 Mac 앱):** [gemini.google.com](https://gemini.google.com/)에서 Customize(또는 More) → Skills → Upload로 이동해 [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md)를 선택하세요. 또는 `APP_PROMPT.md`를 새 Gem에 붙여넣으세요.
- **Claude 앱, Chat 탭:** [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities)에서 `SKILL.md`를 업로드하거나, `APP_PROMPT.md`를 Project에 붙여넣으세요.
- **Claude 앱, Code 탭** (유료 플랜): 설치된 스킬을 자동으로 인식합니다.

### 업데이트 및 제거

업데이트해도 설정과 통계는 유지됩니다.

| 설치 방법 | 업데이트 | 제거 |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | 설치 명령을 다시 실행 | `npx sudd-skill --uninstall --purge` (Node.js 필요) |

어떤 방법으로 설치했든 `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code)로도 업데이트할 수 있습니다.

Node.js가 없으면 파일을 직접 삭제한 다음, `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, `QWEN.md`에서 `SUDD_AUTO_RULE` 블록을 제거하세요.

스킬 파일 정리 (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
스킬 파일 정리 (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**작성자 및 관리자:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: 토큰 0 작업

프롬프트에 트리거 단어(기본 `in folder` / `ในโฟลเดอร์`)를 넣으면 파일·웹 작업을 메인 모델 호출 없이 순수 Python이 처리합니다 (토큰 0, 프롬프트 캐시 영향 없음). 코드가 알아보지 못하면 가장 작은 모델이 읽기 전용으로 처리합니다. 예: `find class LoginForm in folder`, `zip src in folder`. 관리: `/sudd trigger list|add|rm`. 전체 표: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### 기본 트리거 단어, 주의 사항, 불가능한 작업

`/sudd trigger list`로 모든 트리거 단어를 봅니다. 기본값: `in folder`, `ในโฟลเดอร์`, git 단어 `commit เลย`, `push เลย`, `commit push เลย`(프롬프트 전체: 스테이징된 파일 커밋 / 커밋 후 push, 자동 스테이징 없음).

- **`/`로 시작하지 마세요.** Claude Code는 `/...`를 자체 슬래시 명령으로 읽어 `/push เลย`는 동작하지 않습니다. `/sudd ...`만 가능합니다.
- git 단어의 공백은 상관없습니다(`push เลย`, `pushเลย`). 제로 위드스 문자는 무시됩니다.
- 프롬프트 전체가 일치해야 합니다. `push เลยนะ`는 트리거가 아니며 모델로 가서 토큰을 씁니다.
- 작업 단어(`zip`, `unzip`, `mkdir`, `move`, `git status`)와 같은 트리거 단어는 추가하지 마세요. sudd가 매칭 전에 트리거 단어를 제거해 해당 작업이 동작하지 않습니다.
- 직접 설정한 목록은 기본값을 완전히 대체합니다. 추가는 `/sudd trigger add "<단어>"`.

신규: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์`는 현재 폴더 안에서만 이름 변경/이동하며 덮어쓰지 않습니다.

토큰 0으로 불가능한 것: 삭제, 덮어쓰기, 직접 쓴 메시지로 커밋(`/sudd commit <msg>`), `git worktree`, 브랜치 생성/삭제, `stash`, `reset`, `rebase`, 표에 없는 모든 것. 일반 문장으로 요청하거나(토큰 소모) 터미널에서 `!<명령>`으로 실행하세요.

<!-- sudd-v1.17-sync -->
### 새 word trigger 추가·생성 방법

**A. 트리거 단어 추가 (코드 없이 1분)**

1. chore 단어가 아닌 짧은 문구를 고릅니다(`zip`, `unzip`, `mkdir`, `move`, `git status` 제외). 예: `in project`
2. `/sudd trigger add "in project"`를 실행합니다(Claude Code에서는 0 토큰, `/sudd wordtrigger add ...`도 가능)
3. 확인: `/sudd trigger list`가 모든 단어, git 단어, 모든 chore를 보여 줍니다
4. 문장에서 사용: `list todo in project`
5. 언제든 삭제: `/sudd trigger rm "in project"`

다음 프롬프트부터 바로 적용됩니다. 재시작이나 재설치가 필요 없습니다. 목록은 `~/.sudd/config.json`에 저장되며 `/sudd update`로도 유지됩니다.

트리거 단어는 프롬프트를 로컬 경로로 전환할 뿐입니다. 할 수 있는 일은 chore가 정합니다. 새 작업을 가르치려면 chore를 만드세요(B).

**B. 새 chore 만들기 (코드, 개발자용)**

1. `skills/sudd/scripts/distill.py`를 열고 함수 `fn(m, text, cwd) -> str`를 작성합니다(`_mkdir` 또는 `_mv` 참고)
2. `CHORES`에 `(regex, fn)` 한 줄을 추가합니다. 처음 일치하는 것이 우선이므로 구체적인 규칙을 일반 규칙보다 앞에 둡니다. 찾는 대상은 `(?P<n>...)`로 이름 붙입니다
3. 안전하게: `cwd` 안에서만(`_is_within`), 삭제·덮어쓰기 금지, 출력 길이 제한, 불확실하면 `None` 반환
4. `tests/test_plugin_hook.py`의 `test_web_dev_chores`에 프롬프트와 기대 출력을 추가하고 `python3 -m unittest discover -s tests`를 실행합니다
5. 스크립트를 `~/.claude/skills/sudd/scripts/`에 복사합니다. 재시작 없이 다음 프롬프트부터 적용됩니다(hook은 프롬프트마다 새 프로세스를 시작합니다)

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## 데스크톱 앱 & 웹 (v1.17.0)

- **0토큰 Git (Claude Code hook 100% 전용):** `/sudd push` (또는 정확한 `git push`) 및 `/sudd commit <msg>` (staged 파일만 커밋, auto-add 없음). `agy` 및 데스크톱 앱 미지원.
- **데스크톱 앱 (Local MCP — 부분 지원):** 전송 전 훅이 없어 원문이 먼저 메인 모델에 도달합니다. MCP는 UX/도구/통계 전용입니다.
- **실제 입력 토큰 절감 (무료 플랜 가능):** 모든 앱/웹용 **macOS Hotkey (`hotkey/`, `⌥⇧S`)**, 또는 **브라우저 확장 프로그램 (`extension/`: Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — Developer mode 켜고 `extension/` 폴더를 *Load unpacked* — 지원 사이트: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox 및 다운로드: [가이드 (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **기타 웹/채팅 (Qwen, DeepSeek 등):** `APP_PROMPT.md` 전용 (로컬 스크립트 및 `~/.sudd/` 통계 없음).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
