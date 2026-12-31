# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Bahasa:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | **Indonesia** | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **Tulis prompt dalam bahasa Anda sendiri. Model utama Anda menerima spesifikasi singkat berbahasa Inggris.**

`sudd` mengubah prompt berbahasa Thai, Mandarin, Jepang, Arab, Rusia, atau bahasa Inggris yang bertele-tele menjadi spesifikasi teknis terstruktur, menggunakan model kecil di samping model utama.

- **Memangkas kata pengisi:** sapaan, basa-basi, dan pengulangan dibuang (level `L1` ke atas). Persyaratan, path file, dan detail error tetap dipertahankan.
- **Kendali token:** atur level input dan level jawaban secara terpisah. Prompt yang sangat pendek bisa jadi lebih panjang. *Dalam mode auto di chat, model utama tetap menerima pesan asli Anda dan memuat skill.*
- **Tanpa ganti model:** tidak pernah menjalankan `/model`, sehingga prompt cache Anda tetap ada.
- **Berfungsi dengan:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi, dan Trae.

**Penulis:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**Repo:** https://github.com/sufarwee/sudd-skill • **Lisensi:** Apache-2.0

---

## Instalasi Cepat

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Tempel → Enter → `y` → `1` → `1` → Selesai*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Tempel → Enter → `1` → `1` → Selesai*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Tempel → Enter → `1` → `1` → Selesai*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Tempel → Enter → `1` → `1` → Selesai*

### Opsi Instalasi
```bash
npx sudd-skill --manual                                            # Jalankan hanya saat /sudd
npx sudd-skill --output-translate                                  # Add-on: aktifkan terjemahan output kustom
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Hanya pasang untuk CLI/Aplikasi yang terdeteksi
npx sudd-skill --doctor                                            # Verifikasi instalasi, izin & konflik
npx sudd-skill --uninstall [--purge]                               # Hapus skill & auto-rule dengan bersih
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # CLI tertentu
```

---

## Arsitektur & Alur Kerja

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Tangkapan Layar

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

## Pratinjau (Claude Code & Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + sub-proses `haiku`)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` & statistik `-s`)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## Apa yang Dipasang

- **Konfigurasi:** `~/.sudd/config.json`, dipakai bersama semua CLI. Default: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Auto rule:** ditambahkan sekali ke `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, dan `QWEN.md`.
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
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (dan folder data aplikasi, jika terpasang) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## Cara Kerja

### Distilasi input

Teks Thai dan CJK bisa memakan 2–3× lebih banyak token daripada bahasa Inggris. `sudd` menerjemahkan dan memadatkannya dengan model kecil dalam proses terpisah:

| Yang Anda pakai | Model kecil |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, dengan cadangan `gemini-helium-medium` |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` atau penyedia cloud Anda |

Untuk menghemat kuota Haiku, pilih Gemini 4 Hydrogen lewat `agy` CLI saat instalasi pertama, dengan `--provider=agy`, atau dengan `/sudd provider agy`.

Setiap kali berjalan, ditampilkan apa yang dihemat:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

Referensi gambar dan path file tetap melekat pada langkahnya, dan permintaan majemuk dipecah menjadi tugas bernomor.

### Terjemahan output (opsional)

Token output pada model flagship berharga 3–5× lebih mahal daripada token input. Aktifkan dengan `/sudd output on`: model utama menjawab dalam bahasa Inggris, lalu model kecil menerjemahkan seluruh jawaban, tanpa meringkas, ke bahasa Anda.

Saat nonaktif (default), model utama membalas dalam bahasa Anda dan `sudd` tidak menyentuh output.

Panjang balasan diatur terpisah dari level input: `/sudd output level L0|L1|L2|L3`.

**Hasil ukur:** satu laporan bug yang sama pada Claude Sonnet 5.5 memakai 98 token dalam bahasa Thai dan 42 dalam bahasa Inggris (33 dan 30 pada Gemini Flash), Desember 2026. Hemat tidaknya menerjemahkan jawaban bergantung pada model dan panjang jawaban; penerjemahan juga memakai token.

**Benchmark awal (sampel kecil):** jawaban bahasa Inggris memakai 24–50% lebih sedikit token output model utama dibanding bahasa Thai. Menerjemahkan balik hanya sepadan jika model kecil jauh lebih murah. Biarkan nonaktif sampai Anda mengukurnya sendiri. Tabel dan batasan: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### Eksperimental: kirim bahasa Inggris singkat ke model utama (proxy lokal, hanya Claude Code)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` menjalankan proxy lokal di 127.0.0.1, menulis ulang hanya prompt terbaru menjadi bahasa Inggris singkat sebelum sampai ke API, dan memutar ulang giliran lama persis sama byte demi byte agar prompt cache tetap valid. Jika terjadi error, teks asli yang dikirim. Hanya diuji dengan `claude -p`; agy dan Codex tidak didukung. Angka sebenarnya: satu permintaan Claude Code sekitar 98k token input (skills, tools, konteks), jadi penulisan ulang hanya menghemat puluhan token. Tidak ada yang dikirim selain ke API Anthropic yang sudah Anda pakai.

### Penyedia lain

`distill.py` tidak memerlukan paket Python apa pun. Pilih penyedia dengan `/sudd provider <name>`:

| Penyedia | `provider` di konfigurasi | Model Lite Default | Auth / Env Var |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` atau `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` atau `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ `CLOUDFLARE_GATEWAY_ID` opsional) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | Tidak ada (`LOCAL_LLM_BASE` opsional) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Kustom (kompatibel OpenAI)** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Contoh di Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API key:** berikan sebagai environment variable. `sudd` tidak menuliskannya ke konfigurasi, dan menyamarkan rahasia di riwayatnya. Jika tidak ingin memakai key sama sekali, gunakan `--provider=agy` atau `--provider=local`.

---

## Subagen dan orkestrator

Dengan hook aktif, setiap subagen di Claude Code, Codex, dan Qwen CLI menerima satu aturan singkat: jangan jalankan sudd lagi, dan laporkan dalam bahasa Inggris ringkas. Laporan agen sampai ke agen utama tanpa diubah. Diuji langsung hanya di Claude Code.

Jika orkestrator menjalankan worker sebagai proses terpisah (`claude -p`, `codex exec`...), setel `SUDD_SWARM_WORKER=1`. Tanpa itu, tugas yang memuat `in folder` bisa dijawab sebagai tugas file dan worker tidak mulai:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

Saat memperbarui dari versi lama, jalankan `/sudd hook on` sekali lagi dan buka sesi baru. [Detail (bahasa Inggris)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## Cara Menggunakan

### Level Kompresi (Default `L1`)
| Level | Mode | Perilaku |
| :--- | :--- | :--- |
| **`L0`** | **Detail Penuh** | Terjemahan bahasa Inggris teknis yang akurat tanpa menghilangkan detail apa pun. |
| **`L1`** | **Seimbang *(Default)*** | Bahasa Inggris lugas dengan kompresi ringan; mempertahankan semua path, error, dan edge case. |
| **`L2`** | **Poin Utama** | Disusun menjadi 3–5 poin ringkas berbahasa Inggris dengan setiap persyaratan terjaga. |
| **`L3`** | **Sangat Singkat** | Didistilasi menjadi 1–3 baris yang sangat padat (panjang balasan diatur terpisah lewat `output_level`). |

### Perintah di Chat & CLI
```text
/sudd <prompt>             # Jalankan segera (berfungsi di mode auto & manual)
/sudd L0|L2|L3 <prompt>    # Ganti level kompresi untuk satu prompt
/sudd set L0|L1|L2|L3      # Atur level default di ~/.sudd/config.json
/sudd target en|same       # en = terjemahkan ke EN + kompres (default) | same = kompres saja
/sudd output on|off        # Aktif/nonaktifkan add-on terjemahan output
/sudd show on|off          # Tampilkan versi Inggris dari prompt Anda, untuk memeriksa atau belajar bahasa Inggris (nonaktif secara default). Claude Code: hook menampilkannya dari model kecil, tanpa biaya tambahan. CLI lain: model utama yang mencetaknya, sehingga menambah token OUTPUT dengan harga output model (berbeda per penyedia dan model)
/sudd trigger list|add|rm  # Kata pemicu: list | add <kata> | rm <kata> (tugas file dan web tanpa token, lihat Word-trigger)
/sudd output level L0|L1|L2|L3  # Atur panjang balasan terpisah dari level input
/sudd output lang <code>   # Atur bahasa target terjemahan output (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Atur penyedia backend (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Beralih antara mode auto di latar belakang dan hanya /sudd
/sudd log                  # Riwayat terbaru
/sudd stats daily|weekly|monthly  # Penghematan per hari / minggu / bulan
/sudd status               # Pengaturan: provider, model ringan, bilah status, hook
/sudd usage                # Token dihemat hari ini / kemarin / minggu / bulan / 7 hari terakhir
/sudd stats                # Aktivitas: streak, hari paling aktif
/sudd config               # Level, bahasa, terjemahan output
/sudd tools                # Token yang dihemat per alat (Claude Code, agy ...)
/sudd stats today|yesterday  # Token yang dihemat hari ini / kemarin
/sudd stats 7|14|30         # N hari terakhir, satu baris per CLI
/sudd                      # Menu singkat
/sudd help all             # Daftar semua perintah
/sudd reset 7|14|30       # Simpan hanya N hari terakhir (→ ~/.sudd/backup/)
/sudd reset all           # Hapus semua (→ ~/.sudd/backup/)
/sudd statusline on|off   # Tampilkan atau sembunyikan bilah status di Claude Code, agy, Qwen CLI
/sudd hook on|off         # Distilasi dan hitung otomatis setiap prompt non-Inggris (Claude Code, Codex, Qwen CLI, agy; buka sesi baru)
raw: <prompt>                  # Lewati sudd untuk satu pesan
```

Statistik terminal, add-on terjemahan output & riwayat (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Total + rincian harian / mingguan / bulanan
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Rincian harian saja (juga: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Riwayat terbaru (10 terakhir)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Status bar ringkas 1 baris (dengan penghematan hari ini)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Aktifkan add-on terjemahan output
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Pratinjau meta prompt tanpa memanggil LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Perbarui skill otomatis (konfigurasi & statistik tetap)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Periksa versi yang lebih baru
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Bantuan
```

| Tempat melihat statistik | CLI |
|---|---|
| Bilah status (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Baris terakhir setiap balasan atau `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, lainnya (tanpa status line kustom) |


### Aplikasi desktop dan web

Aplikasi ini hanya menjalankan instruksinya, bukan `distill.py`. Chat Gemini dan ChatGPT tidak punya perintah `/sudd`: minta dengan kalimat biasa.

- **ChatGPT:** tempel [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) ke Settings → Personalization → Custom Instructions.
- **Gemini (web dan aplikasi Mac):** di [gemini.google.com](https://gemini.google.com/), buka Customize (atau More) → Skills → Upload, lalu pilih [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). Atau tempel `APP_PROMPT.md` ke Gem baru.
- **Aplikasi Claude, tab Chat:** unggah `SKILL.md` di [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities), atau tempel `APP_PROMPT.md` ke sebuah Project.
- **Aplikasi Claude, tab Code** (paket berbayar): otomatis memakai skill yang sudah terpasang.

### Pembaruan dan hapus instalasi

Pembaruan mempertahankan konfigurasi dan statistik Anda.

| Dipasang dengan | Pembaruan | Hapus instalasi |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | jalankan lagi perintah instalasi | `npx sudd-skill --uninstall --purge` (butuh Node.js) |

Anda juga bisa memperbarui dari instalasi mana pun dengan `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code).

Tanpa Node.js, hapus file secara manual, lalu buang blok `SUDD_AUTO_RULE` dari `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, atau `QWEN.md` Anda.

Bersihkan file skill (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Bersihkan file skill (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**Penulis & Pengelola:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: tugas tanpa token

Tambahkan kata pemicu (default `in folder` / `ในโฟลเดอร์`) di prompt, maka tugas file dan web dikerjakan Python biasa tanpa memanggil model utama (0 token, prompt cache tidak tersentuh). Yang tidak dikenali kode diserahkan ke model terkecil, hanya baca. Contoh: `find class LoginForm in folder`, `zip src in folder`. Kelola: `/sudd trigger list|add|rm`. Tabel lengkap: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### Kata pemicu default, peringatan, dan batasan

`/sudd trigger list` menampilkan semua kata pemicu. Default: `in folder`, `ในโฟลเดอร์` dan kata git `commit เลย`, `push เลย`, `commit push เลย` (seluruh prompt: commit file staged / commit lalu push; tidak pernah men-stage untuk Anda).

- **Jangan diawali `/`.** Claude Code membaca `/...` sebagai perintahnya sendiri; `/push เลย` tidak berfungsi. Hanya `/sudd ...` yang valid.
- Spasi pada kata git tidak berpengaruh (`push เลย`, `pushเลย`); karakter lebar nol diabaikan.
- Seluruh prompt harus cocok: `push เลยนะ` bukan pemicu, masuk ke model dan memakai token.
- Jangan menambah kata pemicu yang sama dengan kata tugas (`zip`, `unzip`, `mkdir`, `move`, `git status`): sudd menghapus kata pemicu sebelum mencocokkan sehingga tugas itu tidak jalan.
- Daftar buatan sendiri menggantikan seluruh default; tambahkan dengan `/sudd trigger add "<kata>"`.

Baru: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` mengganti nama hanya di folder saat ini dan tidak pernah menimpa.

Tidak bisa dengan 0 token: menghapus, menimpa, commit dengan pesan sendiri (`/sudd commit <msg>`), `git worktree`, membuat/menghapus branch, `stash`, `reset`, `rebase`, dan apa pun yang tidak ada di tabel. Tulis biasa (memakai token) atau jalankan di terminal dengan `!<perintah>`.

<!-- sudd-v1.17-sync -->
### Cara menambah atau membuat word trigger baru

**A. Menambah kata trigger (tanpa kode, 1 menit)**

1. Pilih frasa pendek yang bukan kata chore (bukan `zip`, `unzip`, `mkdir`, `move`, `git status`). Contoh: `in project`
2. Jalankan `/sudd trigger add "in project"` (di Claude Code berjalan dengan 0 token; `/sudd wordtrigger add ...` juga bisa)
3. Cek: `/sudd trigger list` menampilkan semua kata, kata git, dan semua chore
4. Pakai dalam kalimat: `list todo in project`
5. Hapus kapan saja: `/sudd trigger rm "in project"`

Langsung berlaku di prompt berikutnya: tanpa restart, tanpa instal ulang. Daftar disimpan di `~/.sudd/config.json` dan `/sudd update` tetap menyimpannya.

Kata trigger hanya mengalihkan prompt ke jalur lokal. Apa yang bisa dilakukan ditentukan oleh chore. Untuk mengajarkan tugas baru, buat chore (B).

**B. Membuat chore baru (kode, untuk pengembang)**

1. Buka `skills/sudd/scripts/distill.py` dan tulis fungsi `fn(m, text, cwd) -> str` (contoh: `_mkdir` atau `_mv`)
2. Tambahkan satu baris `(regex, fn)` ke `CHORES`. Kecocokan pertama menang, jadi taruh aturan spesifik sebelum yang umum. Beri nama yang dicari `(?P<n>...)`
3. Jaga keamanan: tetap di dalam `cwd` (`_is_within`), jangan hapus atau timpa, batasi output, kembalikan `None` jika ragu
4. Tambahkan prompt dan baris yang diharapkan ke `test_web_dev_chores` di `tests/test_plugin_hook.py`, lalu jalankan `python3 -m unittest discover -s tests`
5. Salin skrip ke `~/.claude/skills/sudd/scripts/`. Berlaku di prompt berikutnya tanpa restart: hook memulai proses baru tiap prompt

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## Aplikasi Desktop & Web (v1.17.0)

- **Git 0-token (hanya hook Claude Code 100%):** `/sudd push` (atau `git push` persis) dan `/sudd commit <msg>` (hanya perubahan staged, tanpa auto-add). Tidak tersedia di `agy` atau aplikasi desktop.
- **Aplikasi Desktop (Local MCP — parsial):** Tanpa pre-submit hook — teks asli masuk ke model utama lebih dulu. MCP hanya untuk UX/tools/statistik.
- **Penghematan input token nyata (paket gratis):** **Hotkey macOS (`hotkey/`, `⌥⇧S`)** untuk semua app/web, atau **ekstensi browser (`extension/`: Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — aktifkan Developer mode lalu *Load unpacked* folder `extension/` — khusus: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox dan unduhan: [panduan (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **Web/Chat lain (Qwen, DeepSeek, dll.):** Prompt-only via `APP_PROMPT.md` (tanpa skrip lokal atau statistik `~/.sudd/`).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
