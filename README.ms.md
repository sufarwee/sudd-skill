# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Bahasa:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | **Melayu** | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **Tulis prompt dalam bahasa anda sendiri. Model utama anda menerima spesifikasi ringkas dalam bahasa Inggeris.**

`sudd` menukar prompt dalam bahasa Thai, Cina, Jepun, Arab, Rusia, atau bahasa Inggeris yang berjela-jela kepada spesifikasi teknikal berstruktur, menggunakan model kecil secara sampingan.

- **Membuang kata pengisi:** sapaan, bahasa sopan, dan pengulangan digugurkan (tahap `L1` ke atas). Keperluan, laluan fail, dan butiran ralat dikekalkan.
- **Kawalan token:** tetapkan tahap input dan tahap jawapan secara berasingan. Prompt yang sangat pendek boleh menjadi lebih panjang. *Dalam mod auto di sembang, model utama masih menerima mesej asal anda dan memuatkan skill.*
- **Tiada pertukaran model:** ia tidak pernah menjalankan `/model`, jadi prompt cache anda kekal.
- **Berfungsi dengan:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi, dan Trae.

**Pengarang:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**Repositori:** https://github.com/sufarwee/sudd-skill • **Lesen:** Apache-2.0

---

## Pemasangan Pantas

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Tampal → Enter → `y` → `1` → `1` → Selesai*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Tampal → Enter → `1` → `1` → Selesai*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Tampal → Enter → `1` → `1` → Selesai*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Tampal → Enter → `1` → `1` → Selesai*

### Pilihan Pemasangan
```bash
npx sudd-skill --manual                                            # Jalankan hanya pada /sudd
npx sudd-skill --output-translate                                  # Tambahan: aktifkan terjemahan output tersuai
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Pasang hanya untuk CLI/App yang dikesan
npx sudd-skill --doctor                                            # Sahkan pemasangan, kebenaran & konflik
npx sudd-skill --uninstall [--purge]                               # Buang skill & peraturan auto dengan bersih
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # CLI tertentu
```

---

## Seni Bina & Aliran Kerja

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Tangkapan Skrin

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

## Pratonton (Claude Code & Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + sub-proses `haiku`)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` & statistik `-s`)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## Apa Yang Dipasang

- **Konfigurasi:** `~/.sudd/config.json`, dikongsi oleh semua CLI. Lalai: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Peraturan auto:** ditambah sekali ke `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, dan `QWEN.md`.
- **Statistik:** `~/.sudd/stats.json` dan `history.jsonl`.
- **Skill** (`SKILL.md` + `distill.py`):

| Alat | Folder skill |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (dan folder data aplikasi, jika dipasang) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## Cara Ia Berfungsi

### Penyulingan input

Teks Thai dan CJK boleh menggunakan 2–3× lebih banyak token daripada bahasa Inggeris. `sudd` menterjemah dan memampatkannya dengan model kecil dalam proses berasingan:

| Anda guna | Model kecil |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, beralih ke `gemini-helium-medium` jika gagal |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` atau penyedia awan anda |

Untuk menjimatkan kuota Haiku, pilih Gemini 4 Hydrogen melalui `agy` CLI semasa pemasangan pertama, dengan `--provider=agy`, atau dengan `/sudd provider agy`.

Setiap larian memaparkan jumlah yang dijimatkan:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

Rujukan imej dan laluan fail kekal bersama langkahnya, dan permintaan majmuk dipecahkan kepada tugasan bernombor.

### Terjemahan output (pilihan)

Token output pada model perdana berharga 3–5× lebih mahal daripada token input. Hidupkan ciri ini dengan `/sudd output on`: model utama menjawab dalam bahasa Inggeris, kemudian model kecil menterjemah keseluruhan jawapan, tanpa meringkaskan, ke dalam bahasa anda.

Apabila dimatikan (lalai), model utama membalas dalam bahasa anda dan `sudd` tidak mengusik output.

Panjang balasan ditetapkan berasingan daripada tahap input: `/sudd output level L0|L1|L2|L3`.

**Diukur:** satu laporan pepijat yang sama pada Claude Sonnet 5.5 menggunakan 98 token dalam bahasa Thai dan 42 dalam bahasa Inggeris (33 dan 30 pada Gemini Flash), Disember 2026. Sama ada menterjemah jawapan menjimatkan wang bergantung pada model dan panjang jawapan; terjemahan juga menggunakan token.

**Penanda aras awal (sampel kecil):** jawapan bahasa Inggeris menggunakan 24–50% token output model utama yang lebih sedikit berbanding bahasa Thai. Menterjemah semula hanya berbaloi jika model kecil jauh lebih murah. Biarkan dimatikan sehingga anda mengukurnya sendiri. Jadual dan had: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### Eksperimen: hantar bahasa Inggeris ringkas kepada model utama (proksi tempatan, Claude Code sahaja)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` memulakan proksi tempatan di 127.0.0.1, menulis semula hanya prompt terkini kepada bahasa Inggeris ringkas sebelum sampai ke API, dan memainkan semula giliran lama sama bait demi bait supaya prompt cache kekal sah. Jika berlaku ralat, teks asal dihantar. Hanya diuji dengan `claude -p`; agy dan Codex tidak disokong. Angka sebenar: satu permintaan Claude Code lebih kurang 98k token input (skills, alat, konteks), jadi penulisan semula hanya menjimatkan puluhan token. Tiada apa-apa dihantar selain ke API Anthropic yang sudah anda guna.

### Penyedia lain

`distill.py` tidak memerlukan pakej Python. Pilih penyedia dengan `/sudd provider <name>`:

| Penyedia | Konfigurasi `provider` | Model Lite Lalai | Pengesahan / Env Var |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` atau `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` atau `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ `CLOUDFLARE_GATEWAY_ID` pilihan) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | Tiada (`LOCAL_LLM_BASE` pilihan) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Serasi OpenAI Tersuai** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Contoh pada Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **Kunci API:** hantarkannya sebagai pemboleh ubah persekitaran. `sudd` tidak menulisnya ke dalam konfigurasinya, dan ia menyunting keluar rahsia dalam sejarahnya. Jika mahu tanpa sebarang kunci, guna `--provider=agy` atau `--provider=local`.

---

## Subejen dan pengatur

Dengan hook dihidupkan, setiap subejen dalam Claude Code, Codex dan Qwen CLI menerima satu peraturan ringkas: jangan jalankan sudd lagi, dan lapor dalam bahasa Inggeris yang ringkas. Laporan ejen sampai kepada ejen utama tanpa diubah. Diuji secara langsung hanya dalam Claude Code.

Jika pengatur memulakan pekerja sebagai proses berasingan (`claude -p`, `codex exec`...), tetapkan `SUDD_SWARM_WORKER=1`. Tanpanya, arahan yang mengandungi `in folder` boleh dijawab sebagai tugas fail dan pekerja tidak bermula:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

Apabila mengemas kini daripada versi lama, jalankan `/sudd hook on` sekali lagi dan buka sesi baharu. [Butiran (bahasa Inggeris)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## Cara Menggunakan

### Tahap Pemampatan (`L1` Lalai)
| Tahap | Mod | Kelakuan |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | Terjemahan Inggeris teknikal yang tepat tanpa menggugurkan sebarang butiran. |
| **`L1`** | **Balanced *(Lalai)*** | Inggeris padat dengan pemampatan ringan; mengekalkan semua laluan, ralat, dan kes pinggir. |
| **`L2`** | **Key Bullets** | Disusun kepada 3–5 poin ringkas bahasa Inggeris yang mengekalkan setiap keperluan. |
| **`L3`** | **Ultra Short** | Disuling kepada 1–3 baris ultra padat (panjang balasan ditetapkan berasingan melalui `output_level`). |

### Arahan Dalam Sembang & CLI
```text
/sudd <prompt>             # Jalankan serta-merta (berfungsi dalam mod auto & manual)
/sudd L0|L2|L3 <prompt>    # Ubah tahap pemampatan untuk satu prompt
/sudd set L0|L1|L2|L3      # Tetapkan tahap lalai dalam ~/.sudd/config.json
/sudd target en|same       # en = terjemah ke EN + mampatkan (lalai) | same = mampatkan sahaja
/sudd output on|off        # Hidup/matikan tambahan terjemahan output
/sudd show on|off          # Papar versi Inggeris prompt anda, untuk semakan atau belajar bahasa Inggeris (mati secara lalai). Claude Code: hook memaparkannya daripada model kecil, tanpa kos tambahan. CLI lain: model utama mencetaknya, jadi token OUTPUT tambahan dikenakan pada harga output model (berbeza mengikut pembekal dan model)
/sudd trigger list|add|rm  # Perkataan pencetus: list | add <perkataan> | rm <perkataan> (tugas fail dan web tanpa token, lihat Word-trigger)
/sudd output level L0|L1|L2|L3  # Tetapkan kepanjangan balasan secara berasingan daripada tahap input
/sudd output lang <code>   # Tetapkan bahasa sasaran terjemahan output (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Tetapkan penyedia backend (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Tukar antara mod latar auto dan /sudd sahaja
/sudd log                  # Sejarah terkini
/sudd stats daily|weekly|monthly  # Penjimatan mengikut hari / minggu / bulan
/sudd status               # Tetapan: pembekal, model ringan, bar status, hook
/sudd usage                # Token dijimatkan hari ini / semalam / minggu / bulan / 7 hari lepas
/sudd stats                # Aktiviti: streak, hari paling aktif
/sudd config               # Tahap, bahasa, terjemahan output
/sudd tools                # Token dijimat mengikut alat (Claude Code, agy ...)
/sudd stats today|yesterday  # Token dijimat hari ini / semalam
/sudd stats 7|14|30         # N hari terakhir, satu baris setiap CLI
/sudd                      # Menu ringkas
/sudd help all             # Senarai semua arahan
/sudd reset 7|14|30       # Simpan N hari terakhir sahaja (→ ~/.sudd/backup/)
/sudd reset all           # Kosongkan semua (→ ~/.sudd/backup/)
/sudd statusline on|off   # Tunjuk atau sembunyi bar status dalam Claude Code, agy, Qwen CLI
/sudd hook on|off         # Suling dan kira secara automatik setiap prompt bukan Inggeris (Claude Code, Codex, Qwen CLI, agy; buka sesi baharu)
raw: <prompt>                  # Langkau sudd untuk satu mesej
```

Statistik terminal, tambahan terjemahan output & sejarah (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Keseluruhan + pecahan Harian / Mingguan / Bulanan
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Pecahan harian sahaja (juga: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Sejarah terkini (10 terakhir)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Bar status padat 1 baris (dengan penjimatan hari ini)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Aktifkan tambahan terjemahan output
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Pratonton meta prompt tanpa memanggil LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Kemas kini skill secara automatik (konfigurasi & statistik kekal)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Semak versi lebih baharu
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Bantuan
```

| Tempat melihat statistik | CLI |
|---|---|
| Bar status (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Baris terakhir setiap balasan atau `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, lain-lain (tiada status line tersuai) |


### Aplikasi desktop dan web

Aplikasi ini hanya menjalankan arahan, bukan `distill.py`. Sembang Gemini dan ChatGPT tiada arahan `/sudd`: minta dengan ayat biasa.

- **ChatGPT:** tampal [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) ke dalam Settings → Personalization → Custom Instructions.
- **Gemini (web dan aplikasi Mac):** di [gemini.google.com](https://gemini.google.com/), pergi ke Customize (atau More) → Skills → Upload, dan pilih [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). Atau tampal `APP_PROMPT.md` ke dalam Gem baharu.
- **Aplikasi Claude, tab Chat:** muat naik `SKILL.md` di bawah [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities), atau tampal `APP_PROMPT.md` ke dalam Project.
- **Aplikasi Claude, tab Code** (pelan berbayar): mengesan skill yang dipasang secara automatik.

### Kemas kini dan nyahpasang

Mengemas kini mengekalkan konfigurasi dan statistik anda.

| Dipasang dengan | Kemas kini | Nyahpasang |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | jalankan arahan pemasangan sekali lagi | `npx sudd-skill --uninstall --purge` (perlukan Node.js) |

Anda juga boleh mengemas kini daripada mana-mana pemasangan dengan `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code).

Tanpa Node.js, padam fail secara manual, kemudian buang blok `SUDD_AUTO_RULE` daripada `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, atau `QWEN.md` anda.

Bersihkan fail skill (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Bersihkan fail skill (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**Pengarang & Penyelenggara:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: tugas tanpa token

Letakkan perkataan pencetus (lalai `in folder` / `ในโฟลเดอร์`) dalam prompt, maka tugas fail dan web dilakukan oleh Python biasa tanpa memanggil model utama (0 token, cache prompt tidak terusik). Apa yang tidak dikenali kod diserahkan kepada model terkecil, baca sahaja. Contoh: `find class LoginForm in folder`, `zip src in folder`. Urus: `/sudd trigger list|add|rm`. Jadual penuh: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### Perkataan pencetus lalai, amaran dan had

`/sudd trigger list` memaparkan semua perkataan pencetus. Lalai: `in folder`, `ในโฟลเดอร์` dan perkataan git `commit เลย`, `push เลย`, `commit push เลย` (seluruh prompt: commit fail staged / commit kemudian push; tidak pernah stage untuk anda).

- **Jangan mulakan dengan `/`.** Claude Code membaca `/...` sebagai arahannya sendiri; `/push เลย` tidak berfungsi. Hanya `/sudd ...` sah.
- Ruang dalam perkataan git tidak penting (`push เลย`, `pushเลย`); aksara lebar sifar diabaikan.
- Seluruh prompt mesti sepadan: `push เลยนะ` bukan pencetus, ia pergi ke model dan guna token.
- Jangan tambah pencetus yang sama dengan perkataan tugas (`zip`, `unzip`, `mkdir`, `move`, `git status`): sudd membuang pencetus sebelum padanan jadi tugas itu tidak berfungsi.
- Senarai sendiri menggantikan semua lalai; tambah dengan `/sudd trigger add "<perkataan>"`.

Baharu: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` menamakan semula dalam folder semasa sahaja dan tidak pernah menimpa.

Tidak boleh dengan 0 token: padam, timpa, commit dengan mesej sendiri (`/sudd commit <msg>`), `git worktree`, cipta/padam branch, `stash`, `reset`, `rebase` dan apa sahaja yang tiada dalam jadual. Taip biasa (guna token) atau jalankan di terminal dengan `!<arahan>`.

<!-- sudd-v1.17-sync -->
### Cara menambah atau mencipta word trigger baharu

**A. Tambah perkataan trigger (tanpa kod, 1 minit)**

1. Pilih frasa pendek yang bukan perkataan chore (bukan `zip`, `unzip`, `mkdir`, `move`, `git status`). Contoh: `in project`
2. Jalankan `/sudd trigger add "in project"` (dalam Claude Code ia berjalan dengan 0 token; `/sudd wordtrigger add ...` juga boleh)
3. Semak: `/sudd trigger list` memaparkan semua perkataan, perkataan git dan semua chore
4. Guna dalam ayat: `list todo in project`
5. Buang bila-bila masa: `/sudd trigger rm "in project"`

Berkuat kuasa pada prompt seterusnya: tanpa mula semula, tanpa pasang semula. Senarai disimpan dalam `~/.sudd/config.json` dan `/sudd update` mengekalkannya.

Perkataan trigger hanya menukar prompt ke laluan tempatan. Apa yang boleh dilakukan ditentukan oleh chore. Untuk mengajar tugas baharu, cipta chore (B).

**B. Cipta chore baharu (kod, untuk pembangun)**

1. Buka `skills/sudd/scripts/distill.py` dan tulis fungsi `fn(m, text, cwd) -> str` (contoh: `_mkdir` atau `_mv`)
2. Tambah satu baris `(regex, fn)` ke `CHORES`. Padanan pertama menang, jadi letak peraturan khusus sebelum yang umum. Namakan apa yang dicari `(?P<n>...)`
3. Kekalkan keselamatan: kekal dalam `cwd` (`_is_within`), jangan padam atau tulis ganti, hadkan output, pulangkan `None` jika ragu
4. Tambah prompt dan baris dijangka ke `test_web_dev_chores` dalam `tests/test_plugin_hook.py`, kemudian jalankan `python3 -m unittest discover -s tests`
5. Salin skrip ke `~/.claude/skills/sudd/scripts/`. Berkuat kuasa pada prompt seterusnya tanpa mula semula: hook memulakan proses baharu setiap prompt

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## Aplikasi Desktop & Web (v1.17.0)

- **Git 0-token (hook Claude Code 100% sahaja):** `/sudd push` (atau `git push` tepat) dan `/sudd commit <msg>` (perubahan staged sahaja, tiada auto-add). Tidak disokong dalam `agy` atau aplikasi desktop.
- **Aplikasi Desktop (Local MCP — separa):** Tiada pre-submit hook — teks asal sampai ke model utama dahulu. MCP hanya untuk UX/alat/statistik.
- **Penjimatan token input sebenar (pelan percuma):** **Hotkey macOS (`hotkey/`, `⌥⇧S`)** untuk mana-mana app/web, atau **sambungan pelayar (`extension/`: Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — aktifkan Developer mode dan *Load unpacked* folder `extension/` — hanya untuk: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox dan muat turun: [panduan (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **Web/Chat lain (Qwen, DeepSeek, dll.):** Prompt-only melalui `APP_PROMPT.md` (tiada skrip tempatan atau statistik `~/.sudd/`).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
