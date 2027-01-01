#!/usr/bin/env python3
"""
@author SufarweeDeDev | Full Stack & AI Developer · SEO Specialist
Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
"""
from collections import defaultdict
from contextlib import contextmanager
from datetime import datetime, timedelta
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

try:
    import fcntl
except ImportError:
    fcntl = None

SUDD_VERSION = "1.20.0"
SUDD_DIR = os.path.expanduser("~/.sudd")
LEGACY_PDISTILL_DIR = os.path.expanduser("~/.pdistill")
CONFIG_PATH = os.path.join(SUDD_DIR, "config.json")
STATS_PATH = os.path.join(SUDD_DIR, "stats.json")
HISTORY_PATH = os.path.join(SUDD_DIR, "history.jsonl")
OPENROUTER_FREE_MODEL = "openrouter/free"
OPENROUTER_PAID_MODEL = "google/gemini-2.5-flash-lite"
OPENROUTER_TIER_CACHE_PATH = os.path.join(SUDD_DIR, "openrouter_tier.json")
OPENROUTER_TIER_TTL_SECONDS = 600

LEVEL_PROMPTS_EN = {
    "L0": "Translate accurately into technical English ONLY. Do not omit any detail or sub-task.",
    "L1": "Translate into crisp technical English with light compression. Keep all file paths, edge cases, and sub-tasks.",
    "L2": "Translate and compress into 3-5 concise technical English bullet points (Goal, Steps, Constraints).",
    "L3": "Distill into 1-3 ultra-compact imperative English lines for maximum token efficiency.",
}

LEVEL_PROMPTS_SAME = {
    "L0": "Keep the exact original language (DO NOT translate to English). Preserve the core intent and all details unchanged.",
    "L1": "Keep the exact original language (DO NOT translate to English). Compress lightly while ALWAYS preserving the core intent, file paths, edge cases, and sub-tasks.",
    "L2": "Keep the exact original language (DO NOT translate to English). Compress into 3-5 concise bullet points while ALWAYS preserving the core intent (Goal, Steps, Constraints).",
    "L3": "Keep the exact original language (DO NOT translate to English). Distill into 1-3 ultra-compact lines while ALWAYS preserving the core intent and main action.",
}

OUTPUT_LEVEL_DIRECTIVES = {  # sent with every prompt: keep them short
    "L0": "Reply thoroughly with full explanations and details.",
    "L1": "Concise and practical. No greeting, recap, hedging or sign-off. Keep security warnings, breaking changes, edge cases.",
    "L2": "Max 5 terse bullets: answer, exact fix/command, key caveat. No filler, greeting or recap. Keep security warnings, breaking changes, exact errors.",
    "L3": "Telegraphic: code, commands, paths, facts only. No filler or greeting. Keep security warnings, breaking changes, exact errors.",
}

# Opt-in conservative stopword sets for Latin-script non-English detection (only when config latin_detect=true)
LATIN_NON_EN_STOPWORDS = {
    "fr": {"bonjour", "merci", "pouvez", "fichier", "pourquoi", "comment", "avec", "dans", "pour", "faire", "modifier"},
    "de": {"bitte", "danke", "kannst", "datei", "warum", "nicht", "oder", "und", "einen", "eine", "prüfen", "ändern"},
    "es": {"hola", "gracias", "puedes", "archivo", "porque", "como", "para", "con", "hacer", "cambiar", "revisar"},
    "pt": {"obrigado", "pode", "arquivo", "porque", "como", "para", "com", "fazer", "alterar", "verificar", "nao"},
    "id": {"tolong", "bantu", "terima", "kasih", "dengan", "untuk", "yang", "tidak", "file", "buat", "perbaiki", "cek"},
    "ms": {"tolong", "bantu", "terima", "kasih", "dengan", "untuk", "yang", "tidak", "fail", "buat", "baiki", "semak"},
    "vi": {"khong", "giup", "kiem", "tra", "sua", "loi", "chay", "tep", "cho", "toi", "nay", "nhu"},
}


def looks_latin_non_en(text):
    """Conservative opt-in heuristic for Latin-script non-English prompts."""
    if not text or not text.isascii():
        return False
    tokens = re.findall(r"[a-z]{2,}", text.lower())
    if len(tokens) < 4:
        return False
    # Skip if mostly code punctuation
    punct = sum(1 for c in text if c in "{}();=<>[]")
    if punct > max(4, len(text) * 0.08):
        return False
    tok_set = set(tokens)
    best_hits = 0
    for words in LATIN_NON_EN_STOPWORDS.values():
        hits = len(tok_set & words)
        if hits > best_hits:
            best_hits = hits
    return best_hits >= 2

PROVIDER_PRESETS = {
    "alibaba": {
        "label": "Alibaba Cloud (DashScope)",
        "api_base": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "api_key_env": "DASHSCOPE_API_KEY",
        "model_key": "alibaba_translate_model",
        "default_model": "qwen3.8-flash",
    },
    "dashscope": {
        "label": "Alibaba Cloud (DashScope)",
        "api_base": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "api_key_env": "DASHSCOPE_API_KEY",
        "model_key": "alibaba_translate_model",
        "default_model": "qwen3.8-flash",
    },
    "alibaba-intl": {
        "label": "Alibaba Cloud Intl (DashScope)",
        "api_base": "https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
        "api_key_env": "DASHSCOPE_API_KEY",
        "model_key": "alibaba_translate_model",
        "default_model": "qwen3.8-flash",
    },
    "deepseek": {
        "label": "DeepSeek",
        "api_base": "https://api.deepseek.com/v1",
        "api_key_env": "DEEPSEEK_API_KEY",
        "model_key": "dsh_translate_model",
        "default_model": "deepseek-chat",
    },
    "zhipu": {
        "label": "Zhipu AI (GLM)",
        "api_base": "https://open.bigmodel.cn/api/paas/v4",
        "api_key_env": "ZHIPU_API_KEY",
        "model_key": "zhipu_translate_model",
        "default_model": "glm-4.7-flash",
    },
    "glm": {
        "label": "Zhipu AI (GLM)",
        "api_base": "https://open.bigmodel.cn/api/paas/v4",
        "api_key_env": "ZHIPU_API_KEY",
        "model_key": "zhipu_translate_model",
        "default_model": "glm-4.7-flash",
    },
    "moonshot": {
        "label": "Moonshot AI (Kimi)",
        "api_base": "https://api.moonshot.cn/v1",
        "api_key_env": "MOONSHOT_API_KEY",
        "model_key": "moonshot_translate_model",
        "default_model": "moonshot-v1-8k",
    },
    "kimi": {
        "label": "Moonshot AI (Kimi)",
        "api_base": "https://api.moonshot.cn/v1",
        "api_key_env": "MOONSHOT_API_KEY",
        "model_key": "moonshot_translate_model",
        "default_model": "moonshot-v1-8k",
    },
    "volcengine": {
        "label": "Volcano Engine (Doubao)",
        "api_base": "https://ark.cn-beijing.volces.com/api/v3",
        "api_key_env": "ARK_API_KEY",
        "model_key": "volcengine_translate_model",
        "default_model": "doubao-lite-4k",
    },
    "doubao": {
        "label": "Volcano Engine (Doubao)",
        "api_base": "https://ark.cn-beijing.volces.com/api/v3",
        "api_key_env": "ARK_API_KEY",
        "model_key": "volcengine_translate_model",
        "default_model": "doubao-lite-4k",
    },
    "minimax": {
        "label": "MiniMax",
        "api_base": "https://api.minimax.chat/v1",
        "api_key_env": "MINIMAX_API_KEY",
        "model_key": "minimax_translate_model",
        "default_model": "MiniMax-Text-01",
    },
    "siliconflow": {
        "label": "SiliconFlow",
        "api_base": "https://api.siliconflow.cn/v1",
        "api_key_env": "SILICONFLOW_API_KEY",
        "model_key": "siliconflow_translate_model",
        "default_model": "Qwen/Qwen2.5-7B-Instruct",
    },
    "google": {
        "label": "Google AI Studio (Gemini)",
        "api_base": "https://generativelanguage.googleapis.com/v1beta/openai",
        "api_key_env": "GEMINI_API_KEY",
        "model_key": "google_translate_model",
        "default_model": "gemini-3.5-flash-lite",
    },
    "aistudio": {
        "label": "Google AI Studio (Gemini)",
        "api_base": "https://generativelanguage.googleapis.com/v1beta/openai",
        "api_key_env": "GEMINI_API_KEY",
        "model_key": "google_translate_model",
        "default_model": "gemini-3.5-flash-lite",
    },
    "openrouter": {
        "label": "OpenRouter",
        "api_base": "https://openrouter.ai/api/v1",
        "api_key_env": "OPENROUTER_API_KEY",
        "model_key": "openrouter_translate_model",
        "default_model": "auto",
    },
    "local": {
        "label": "Local LLM (Ollama / LM Studio / vLLM)",
        "api_base": "http://localhost:11434/v1",
        "api_key_env": "LOCAL_LLM_API_KEY",
        "model_key": "local_translate_model",
        "default_model": "qwen2.5:7b",
        "no_auth_required": True,
    },
    "ollama": {
        "label": "Local LLM (Ollama)",
        "api_base": "http://localhost:11434/v1",
        "api_key_env": "LOCAL_LLM_API_KEY",
        "model_key": "local_translate_model",
        "default_model": "qwen2.5:7b",
        "no_auth_required": True,
    },
    "lmstudio": {
        "label": "Local LLM (LM Studio)",
        "api_base": "http://localhost:1234/v1",
        "api_key_env": "LOCAL_LLM_API_KEY",
        "model_key": "local_translate_model",
        "default_model": "local-model",
        "no_auth_required": True,
    },
    "openai-compat": {
        "label": "OpenAI-Compatible",
        "api_base": "",
        "api_key_env": "OPENAI_API_KEY",
        "model_key": "translate_model",
        "default_model": "gpt-4o-mini",
    },
}

ENV_AUTODETECT_ORDER = [
    ("GEMINI_API_KEY", "google"),
    ("GOOGLE_API_KEY", "google"),
    ("OPENROUTER_API_KEY", "openrouter"),
    ("DASHSCOPE_API_KEY", "alibaba"),
    ("DEEPSEEK_API_KEY", "deepseek"),
    ("ZHIPU_API_KEY", "zhipu"),
    ("MOONSHOT_API_KEY", "moonshot"),
    ("ARK_API_KEY", "volcengine"),
    ("MINIMAX_API_KEY", "minimax"),
    ("SILICONFLOW_API_KEY", "siliconflow"),
    ("OPENAI_API_KEY", "openai-compat"),
]

LANG_NAMES = {
    "th": "Thai (ภาษาไทย)",
    "zh": "Simplified Chinese (简体中文)",
    "zh-cn": "Simplified Chinese (简体中文)",
    "zh-tw": "Traditional Chinese (繁體中文)",
    "ja": "Japanese (日本語)",
    "ko": "Korean (한국어)",
    "vi": "Vietnamese (Tiếng Việt)",
    "es": "Spanish (Español)",
    "fr": "French (Français)",
    "de": "German (Deutsch)",
}


def is_high_density_char(c):
    """Return True for Thai and CJK scripts (~0.6 tokens/char vs ~0.25 for ASCII)."""
    cp = ord(c)
    return (
        (0x0E00 <= cp <= 0x0E7F)  # Thai
        or (0x4E00 <= cp <= 0x9FFF)  # CJK Unified Ideographs
        or (0x3400 <= cp <= 0x4DBF)  # CJK Extension A
        or (0x3040 <= cp <= 0x30FF)  # Hiragana & Katakana
        or (0xAC00 <= cp <= 0xD7AF)  # Hangul Syllables
    )


def is_medium_density_char(c):
    """Return True for Arabic/Cyrillic scripts (~0.45 tokens/char vs ~0.25 for Latin)."""
    cp = ord(c)
    return (0x0600 <= cp <= 0x06FF) or (0x0400 <= cp <= 0x04FF)


def detect_input_lang(text):
    """Detect primary non-English script in input text for reply-language instruction."""
    if any("\u0E00" <= c <= "\u0E7F" for c in text):
        return "Thai"
    if any("\u3040" <= c <= "\u30FF" for c in text):
        return "Japanese"
    if any("\uAC00" <= c <= "\uD7AF" for c in text):
        return "Korean"
    if any("\u4E00" <= c <= "\u9FFF" for c in text):
        return "Chinese"
    if any("\u0600" <= c <= "\u06FF" for c in text):
        return "Arabic"
    if any("\u0400" <= c <= "\u04FF" for c in text):
        return "Russian"
    return "the user's original input language"


# (Thai, Latin) tokens per character billed by each CLI, measured 2026-12-25 with bench/live/tokenizers.py; other scripts were not measured
MEASURED_RATIOS = {"Claude Code": (0.99, 0.35), "Codex": (0.37, 0.22), "agy": (0.32, 0.23), "Qwen CLI": (0.26, 0.22)}


def estimate_tokens(text, src=None):
    """Estimate token count (Thai/CJK ~0.6, Arabic/Cyrillic ~0.45, Latin/ASCII ~0.25 tok/char; Thai and Latin per CLI when measured)."""
    if not text:
        return 0
    thai_ratio, latin_ratio = MEASURED_RATIOS.get(src, (0.6, 0.25))
    dense_chars = 0
    med_chars = 0
    thai_chars = 0
    for c in text:
        if "\u0E00" <= c <= "\u0E7F":
            thai_chars += 1
        elif is_high_density_char(c):
            dense_chars += 1
        elif is_medium_density_char(c):
            med_chars += 1
    other_chars = len(text) - dense_chars - med_chars - thai_chars
    return max(1, round(thai_chars * thai_ratio + dense_chars * 0.6 + med_chars * 0.45 + other_chars * latin_ratio))


def make_bar(pct):
    filled = max(0, min(10, round(pct / 10)))
    return "▰" * filled + "▱" * (10 - filled)


def format_savings(raw_tok, out_tok, level, model):
    saved_pct = max(0, round((1 - out_tok / raw_tok) * 100)) if raw_tok > 0 else 0
    return f"⚡ sudd [{level}] {make_bar(saved_pct)} {saved_pct}% shorter prompt (est. ~{raw_tok}→{out_tok} tokens) • {model}"


DEFAULT_STATS = {
    "count": 0,
    "total_raw_tokens": 0,
    "total_distilled_tokens": 0,
    "total_saved_tokens": 0,
    "saved_pct": 0,
    "output_count": 0,
    "output_saved_tokens": 0,
    "chore_count": 0,  # prompts answered with no model call at all
}

HISTORY_MAX_BYTES = 5 * 1024 * 1024
HISTORY_KEEP_LINES = 10000
LOCK_PATH = os.path.join(SUDD_DIR, ".sudd.lock")
STATS_BAK_PATH = STATS_PATH + ".bak"


def _chmod_600(path):
    """Restrict file permissions to owner read/write on POSIX."""
    if os.name == "posix" and os.path.exists(path):
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass


def ensure_sudd_dir():
    os.makedirs(SUDD_DIR, mode=0o700, exist_ok=True)
    if os.name == "posix":
        try:
            os.chmod(SUDD_DIR, 0o700)
        except OSError:
            pass
    marker = os.path.join(SUDD_DIR, ".migrated_from_pdistill")
    if not os.path.exists(marker) and os.path.isdir(LEGACY_PDISTILL_DIR):
        for name in ("config.json", "stats.json", "stats.json.bak", "history.jsonl"):
            src = os.path.join(LEGACY_PDISTILL_DIR, name)
            dst = os.path.join(SUDD_DIR, name)
            if os.path.isfile(src) and not os.path.exists(dst):
                try:
                    shutil.copy2(src, dst)
                    _chmod_600(dst)
                except OSError:
                    pass
        try:
            with open(marker, "w", encoding="utf-8") as mf:
                mf.write("1\n")
            _chmod_600(marker)
        except OSError:
            pass


@contextmanager
def _sudd_lock():
    """Acquire an advisory file lock on POSIX (no-op fallback if fcntl unavailable)."""
    ensure_sudd_dir()
    if fcntl is None:
        yield
        return
    with open(LOCK_PATH, "a+", encoding="utf-8") as lock_f:
        _chmod_600(LOCK_PATH)
        fcntl.flock(lock_f.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(lock_f.fileno(), fcntl.LOCK_UN)


def _atomic_write_json(path, payload):
    """Atomically write JSON with owner-only permissions (0o600)."""
    ensure_sudd_dir()
    fd, tmp_path = tempfile.mkstemp(prefix=".tmp-", suffix=".json", dir=SUDD_DIR)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
            f.write("\n")
        _chmod_600(tmp_path)
        os.replace(tmp_path, path)
        _chmod_600(path)
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def _normalize_stats(raw):
    """Merge partial/legacy stats dicts safely with all required numeric defaults."""
    stats = dict(DEFAULT_STATS)
    if isinstance(raw, dict):
        for k, default_val in DEFAULT_STATS.items():
            val = raw.get(k, default_val)
            stats[k] = val if isinstance(val, (int, float)) and not isinstance(val, bool) else default_val
        by = raw.get("chores_by_src")
        if isinstance(by, dict):
            stats["chores_by_src"] = {str(k): v for k, v in by.items() if isinstance(v, int)}
        days = raw.get("chores_by_day")
        if isinstance(days, dict):
            stats["chores_by_day"] = {str(d): {str(k): v for k, v in m.items() if isinstance(v, int)} for d, m in days.items() if isinstance(m, dict)}
    return stats


def _rebuild_stats_from_history():
    """Recover cumulative stats from history.jsonl when stats.json is corrupted."""
    entries = load_history_entries()
    if not entries:
        return dict(DEFAULT_STATS)
    stats = dict(DEFAULT_STATS)
    for e in entries:
        raw_tok = int(e.get("raw_tokens", 0) or 0)
        out_tok = int(e.get("distilled_tokens", 0) or 0)
        saved_tok = int(e.get("saved_tokens", max(0, raw_tok - out_tok)) or 0)
        if e.get("type") == "output":
            stats["output_count"] += 1
            stats["output_saved_tokens"] += saved_tok
        else:
            stats["count"] += 1
            stats["total_raw_tokens"] += raw_tok
            stats["total_distilled_tokens"] += out_tok
            stats["total_saved_tokens"] += saved_tok
    total_raw = stats["total_raw_tokens"]
    stats["saved_pct"] = (
        max(0, round((1 - stats["total_distilled_tokens"] / total_raw) * 100))
        if total_raw > 0
        else 0
    )
    return stats


def load_stats():
    try:
        ensure_sudd_dir()
    except OSError:
        pass
    for candidate in (STATS_PATH, STATS_BAK_PATH):
        if os.path.exists(candidate):
            try:
                with open(candidate, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, dict):
                    return _normalize_stats(data)
            except Exception:
                continue
    if os.path.exists(HISTORY_PATH):
        return _rebuild_stats_from_history()
    return dict(DEFAULT_STATS)


SECRET_RE = re.compile(
    r"("
    r"sk-[A-Za-z0-9_.-]{12,}"
    r"|AQ\.[A-Za-z0-9_-]{20,}"
    r"|AIza[0-9A-Za-z_-]{20,}"
    r"|gh[pousr]_[A-Za-z0-9]{20,}"
    r"|github_pat_[A-Za-z0-9_]{20,}"
    r"|pypi-[A-Za-z0-9_-]{20,}"
    r"|(?:AKIA|ASIA)[0-9A-Z]{16}"
    r"|xox[baprs]-[0-9A-Za-z-]{10,}"
    r"|[0-9a-fA-F]{16,}\.[A-Za-z0-9_-]{12,}"
    r"|eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
    r"|(?i:password|passwd|secret|api[_-]?key|token)[\"']?\s*[=:]\s*[\"']?[^\s,;\"']{6,}"
    r"|(?:Bearer|Basic)\s+[A-Za-z0-9._~+/=-]{16,}"
    r")"
)


def redact_secrets(text):
    return SECRET_RE.sub("[REDACTED]", text)


def _trim_history():
    """Drop the oldest entries once history.jsonl is large; totals stay in stats.json."""
    if os.path.getsize(HISTORY_PATH) <= HISTORY_MAX_BYTES:
        return
    with open(HISTORY_PATH, "r", encoding="utf-8", errors="replace") as f:
        lines = f.readlines()[-HISTORY_KEEP_LINES:]
    fd, tmp_path = tempfile.mkstemp(prefix=".tmp-", suffix=".jsonl", dir=SUDD_DIR)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.writelines(lines)
    os.replace(tmp_path, HISTORY_PATH)


def detect_source():
    """Best-effort name of the CLI that ran us. Claude Code is certain (CLAUDECODE=1); others come from env hints or the install folder."""
    env = os.environ
    if env.get("SUDD_SOURCE"):
        return env["SUDD_SOURCE"]
    if env.get("CLAUDECODE") == "1":
        return "Claude Code"
    if env.get("ANTIGRAVITY_AGENT"):
        return "agy"
    if env.get("DSH_HOME") or env.get("DSH_PROFILE"):
        return "DeepSeek Harness"
    if env.get("JCODE_SESSION_ID"):
        return "JCode"
    if env.get("OPENCODE"):
        return "OpenCode"
    here = os.path.abspath(__file__)
    for marker, name in ((".claude/", "Claude Code"), (".qwen/", "Qwen CLI"), (".codex/", "Codex"), ("opencode/", "OpenCode"), (".jcode/", "JCode"),
                         (".dsh/", "DeepSeek Harness"), (".kimi/", "Kimi CLI"), (".glm/", "GLM CLI"), (".trae/", "Trae"),
                         (".gemini/", "agy"), (".agents/", "agents dir (agy/Gemini/Codex)")):
        if marker in here:
            return name
    return "other"


def record_stats(raw_text, distilled_text, level, model, entry_type="input"):
    src = detect_source()
    raw_tok = estimate_tokens(raw_text, src)
    footer_tok = 0
    if entry_type != "output":
        # The fixed "Constraints:" rules line is added by the skill, not produced by distilling.
        # Count only the distilled prompt itself; the fixed part is logged apart as footer_tokens.
        idx = distilled_text.rfind("Constraints:")  # the footer is last; an L2 bullet may hold its own "Constraints:"
        if idx != -1:
            # Handle both newline-separated and inline "prompt. Constraints: ..." output
            line_start = distilled_text.rfind("\n", 0, idx)
            if line_start != -1 and distilled_text[line_start + 1:idx].strip() == "":
                body = distilled_text[:line_start].rstrip()
            else:
                body = distilled_text[:idx].rstrip()
            line_end = distilled_text.find("\n", idx)
            if line_end != -1:
                rest = distilled_text[line_end + 1:].strip()
                if rest:
                    body = (body + "\n" + rest).strip() if body else rest
            if body:
                footer_tok = max(0, estimate_tokens(distilled_text, src) - estimate_tokens(body, src))
                distilled_text = body
    out_tok = estimate_tokens(distilled_text, src)

    if entry_type == "output":
        # Phase 2: primary model wrote concise EN (raw_tok) instead of verbose native (out_tok)
        saved_tok = max(0, out_tok - raw_tok)
        saved_pct = max(0, round((1 - raw_tok / out_tok) * 100)) if out_tok > 0 else 0
    else:
        saved_tok = max(0, raw_tok - out_tok)
        saved_pct = max(0, round((1 - out_tok / raw_tok) * 100)) if raw_tok > 0 else 0

    entry = {
        "ts": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "type": entry_type,
        "level": level,
        "model": model,
        "src": src,
        "raw_tokens": raw_tok,
        "distilled_tokens": out_tok,
        "footer_tokens": max(0, footer_tok),
        "saved_tokens": saved_tok,
        "saved_pct": saved_pct,
        "preview": redact_secrets(raw_text.replace("\n", " "))[:60],
    }

    with _sudd_lock():
        stats = load_stats()
        if entry_type == "output":
            stats["output_count"] = stats.get("output_count", 0) + 1
            stats["output_saved_tokens"] = stats.get("output_saved_tokens", 0) + saved_tok
        else:
            stats["count"] += 1
            stats["total_raw_tokens"] += raw_tok
            stats["total_distilled_tokens"] += out_tok
            stats["total_saved_tokens"] += saved_tok
            total_raw = stats["total_raw_tokens"]
            stats["saved_pct"] = (
                max(0, round((1 - stats["total_distilled_tokens"] / total_raw) * 100))
                if total_raw > 0
                else 0
            )

        if os.path.exists(STATS_PATH):
            try:
                with open(STATS_PATH, "r", encoding="utf-8") as existing_f:
                    if isinstance(json.load(existing_f), dict):
                        shutil.copy2(STATS_PATH, STATS_BAK_PATH)
                        _chmod_600(STATS_BAK_PATH)
            except Exception:
                pass

        _atomic_write_json(STATS_PATH, stats)
        with open(HISTORY_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        _trim_history()
        _chmod_600(HISTORY_PATH)
    return raw_tok, out_tok, saved_tok, saved_pct


def record_chore():
    """Count a prompt the hook answered with no model call. Never fails the chore."""
    try:
        with _sudd_lock():
            stats = load_stats()
            stats["chore_count"] += 1
            by = stats.setdefault("chores_by_src", {})
            src = detect_source()
            by[src] = by.get(src, 0) + 1
            day = stats.setdefault("chores_by_day", {}).setdefault(datetime.now().strftime("%Y-%m-%d"), {})
            day[src] = day.get(src, 0) + 1
            _atomic_write_json(STATS_PATH, stats)
    except Exception as err:
        print(f"[WARN] Stats not saved: {err}", file=sys.stderr)


def record_stats_safe(raw_text, distilled_text, level, model, entry_type="input"):
    try:
        return record_stats(raw_text, distilled_text, level, model, entry_type=entry_type)
    except Exception as err:
        print(f"[WARN] Stats not saved: {err}", file=sys.stderr)
        raw_tok, out_tok = estimate_tokens(raw_text), estimate_tokens(distilled_text)
        saved = out_tok - raw_tok if entry_type == "output" else raw_tok - out_tok
        return raw_tok, out_tok, max(0, saved), 0


def load_history_entries():
    if not os.path.exists(HISTORY_PATH):
        return []
    entries = []
    with open(HISTORY_PATH, "r", encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                e = json.loads(ln)
                if isinstance(e, dict):
                    # drop hand-edited/corrupt values so every reader falls back to its default
                    for k in ("raw_tokens", "distilled_tokens", "saved_tokens", "saved_pct"):
                        if k in e and type(e[k]) is not int:
                            del e[k]
                    e["ts"] = str(e.get("ts", ""))
                    entries.append(e)
            except Exception:
                continue
    return entries


def aggregate_periods(entries):
    daily = defaultdict(lambda: {"count": 0, "raw": 0, "distilled": 0, "saved": 0})
    weekly = defaultdict(lambda: {"count": 0, "raw": 0, "distilled": 0, "saved": 0})
    monthly = defaultdict(lambda: {"count": 0, "raw": 0, "distilled": 0, "saved": 0})

    for e in entries:
        ts_str = e.get("ts", "")
        try:
            dt = datetime.strptime(ts_str[:16], "%Y-%m-%d %H:%M")
        except ValueError:
            try:
                dt = datetime.strptime(ts_str[:10], "%Y-%m-%d")
            except ValueError:
                continue

        raw_tok = e.get("raw_tokens", 0)
        dist_tok = e.get("distilled_tokens", 0)
        saved_tok = e.get("saved_tokens")
        if saved_tok is None:
            saved_tok = max(0, raw_tok - dist_tok)

        day_key = dt.strftime("%Y-%m-%d")
        iso_year, iso_week, _ = dt.isocalendar()
        week_key = f"{iso_year}-W{iso_week:02d}"
        month_key = dt.strftime("%Y-%m")

        for bucket, key in ((daily, day_key), (weekly, week_key), (monthly, month_key)):
            bucket[key]["count"] += 1
            if e.get("type", "input") == "input":
                bucket[key]["raw"] += raw_tok
                bucket[key]["distilled"] += dist_tok
                bucket[key]["saved"] += raw_tok - dist_tok  # net, like the status bar: a prompt that grew counts against the total

    return daily, weekly, monthly


MAIN_CLIS = ("Claude Code", "Codex", "Qwen CLI", "agy")  # always listed, so a CLI with no data shows 0 instead of going missing


def _by_cli(entries, stats, days=None):
    """{cli: [prompts, tokens before, tokens after, 0-token jobs]} for the last `days` days (today included), or all time."""
    today = datetime.now().date()
    first, last = (today - timedelta(days=days - 1)).isoformat() if days else "", today.isoformat()
    out = {name: [0, 0, 0, 0] for name in MAIN_CLIS}
    for e in entries:
        if e.get("type", "input") == "input" and (not days or first <= e.get("ts", "")[:10] <= last):
            t = out.setdefault(e.get("src") or "before tracking", [0, 0, 0, 0])
            t[0] += 1
            t[1] += e.get("raw_tokens", 0)
            t[2] += e.get("distilled_tokens", 0)
    jobs = [stats.get("chores_by_src", {})] if not days else [m for d, m in stats.get("chores_by_day", {}).items() if first <= d <= last]
    for m in jobs:
        for name, n in m.items():
            out.setdefault(name, [0, 0, 0, 0])[3] += n
    return out


def _cli_table(data):
    line = lambda k, n, r, d, j: f"  {k:<27}{n:>8}{'~{:,}'.format(r):>10}{'~{:,}'.format(d):>10}{'~{:,}'.format(r - d):>10}{(f'{round((1 - d / r) * 100)}%' if r else '-'):>9}{j:>14}"
    sep = "  " + "─" * 88
    rows = sorted(data.items(), key=lambda kv: -kv[1][0])
    return "\n".join([f"  {'By CLI':<27}{'Prompts':>8}{'Before':>10}{'After':>10}{'Fewer':>10}{'Shorter':>9}{'0-token jobs':>14}", sep]
                     + [line(k, *v) for k, v in rows] + [sep, line("Total", *(sum(c) for c in zip(*data.values())))])


def _cli_periods(entries, stats):
    """Fewer prompt tokens per CLI over the last 7, 14 and 30 days, side by side."""
    win = [_by_cli(entries, stats, d) for d in (7, 14, 30)]
    cell = lambda v: f"~{v[1] - v[2]:,} ({round((1 - v[2] / v[1]) * 100)}%)" if v[1] else "-"
    sep = "  " + "─" * 75
    rows = [f"  {k:<27}" + "".join(f"{cell(w.get(k, [0, 0, 0, 0])):>16}" for w in win) for k in sorted(win[2], key=lambda k: -win[2][k][0])]
    total = "  " + f"{'Total':<27}" + "".join(f"{cell([sum(c) for c in zip(*w.values())]):>16}" for w in win)
    return "\n".join([f"  {'Fewer tokens by CLI':<27}{'7 days':>16}{'14 days':>16}{'30 days':>16}", sep] + rows + [sep, total])


def _format_bucket_row(label, b):
    pct = max(0, round((1 - b["distilled"] / b["raw"]) * 100)) if b["raw"] > 0 else 0
    return (
        f"  {label:<10} | {b['count']:>3} reqs | {make_bar(pct)} {pct:>2}% | "
        f"saved ~{b['saved']:,} tokens"
    )


def show_stats(scope="all", as_json=False):
    s = load_stats()
    entries = load_history_entries()
    daily, weekly, monthly = aggregate_periods(entries)

    now = datetime.now()
    today_key = now.strftime("%Y-%m-%d")
    iso_y, iso_w, _ = now.isocalendar()
    this_week_key = f"{iso_y}-W{iso_w:02d}"
    this_month_key = now.strftime("%Y-%m")

    if as_json:
        payload = {
            "overall": s,
            "today": daily.get(today_key, {"count": 0, "raw": 0, "distilled": 0, "saved": 0}),
            "this_week": weekly.get(this_week_key, {"count": 0, "raw": 0, "distilled": 0, "saved": 0}),
            "this_month": monthly.get(this_month_key, {"count": 0, "raw": 0, "distilled": 0, "saved": 0}),
            "daily": dict(sorted(daily.items())[-7:]),
            "weekly": dict(sorted(weekly.items())[-4:]),
            "monthly": dict(sorted(monthly.items())[-6:]),
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return

    pct = s.get("saved_pct", 0)
    print(f"⚡ sudd stats | {make_bar(pct)} {pct}% saved overall")
    print(
        f"Prompts: {s.get('count', 0)} | Raw: ~{s.get('total_raw_tokens', 0):,} → "
        f"Distilled: ~{s.get('total_distilled_tokens', 0):,} | "
        f"Saved: ~{s.get('total_raw_tokens', 0) - s.get('total_distilled_tokens', 0):,} tokens"
    )
    if s.get("output_count", 0) > 0:
        print(
            f"Phase 2 Output Translations: {s.get('output_count', 0)} | "
            f"Primary-Model Output Saved: ~{s.get('output_saved_tokens', 0):,} tokens"
        )

    today_b = daily.get(today_key, {"count": 0, "saved": 0})
    week_b = weekly.get(this_week_key, {"count": 0, "saved": 0})
    month_b = monthly.get(this_month_key, {"count": 0, "saved": 0})
    print(
        f"Summary -> Today: ~{today_b['saved']:,} ({today_b['count']} reqs) | "
        f"This Week: ~{week_b['saved']:,} ({week_b['count']} reqs) | "
        f"This Month: ~{month_b['saved']:,} ({month_b['count']} reqs)"
    )

    if scope in ("all", "daily") and daily:
        print("\nDaily (last 7 days):")
        for k in sorted(daily.keys())[-7:]:
            print(_format_bucket_row(k, daily[k]))

    if scope in ("all", "weekly") and weekly:
        print("\nWeekly (last 4 weeks):")
        for k in sorted(weekly.keys())[-4:]:
            print(_format_bucket_row(k, weekly[k]))

    if scope in ("all", "monthly") and monthly:
        print("\nMonthly (last 6 months):")
        for k in sorted(monthly.keys())[-6:]:
            print(_format_bucket_row(k, monthly[k]))


COMMANDS = """⚡ sudd commands: cut tokens (type /sudd <command>)

Frequently used
  status                        Settings & active levels (provider, lite models, status bar, hook)
  stats [today|week|month|all]  Tokens saved, heatmap, streaks, daily/weekly/monthly (aliases: stat, usage)
  set L0|L1|L2|L3               Input compression level
  output on|off                 Answer in English, translate back
  output level L0-L3            Reply length (L0 detailed ... L3 code-only)
  trigger list|add <word>|rm <word>  Zero-token local triggers (find/list/zip/unzip)
  auto | manual                 Auto-run on non-English | only on /sudd
  raw: <prompt>                 Skip sudd for one message

More screens
  tools                         Per CLI: Claude Code, Codex, agy, Qwen (also in stats)
  config                        Levels, language, output translate (alias: setting)
  stats today|yesterday         Only that day
  stats 7 | 14 | 30             Last N days, each CLI on its own row (also: tools 7)
  log                           Recent distilled prompts
  show on|off                   Show the English version of your prompt (to check it or learn English). Default off.
                                Claude Code: shown by the hook from the small model, no extra cost. Other CLIs: the main
                                model prints it, which costs extra OUTPUT tokens at that model's output price (it differs
                                by provider and model, often several times the input price): keep off unless you use a
                                large model or want to check
  <prompt>  |  L0|L2|L3 <prompt>   Distill one prompt now (optionally at a level)

Setup
  provider <name>               Lite model backend (auto, claude, agy, alibaba...)
  target en|same                Translate to English, or compress in place
  lang auto|th  ·  output lang <code>
  statusline on|off             Status bar (Claude Code, agy, Qwen)
  hook on|off                   Prompt hook (Claude Code, Codex, Qwen, agy) and subagent rule (first three)
  line                          One-line savings (CLIs without a status bar)

Maintenance
  reset 7 | 14 | 30             Keep only the last N days, move older data to ~/.sudd/backup/
  reset all                     Clear all stats (moved to ~/.sudd/backup/)
  update                        Update skills, keep config and stats
  help                          Short menu (same as plain /sudd)  ·  help all: this list
"""

MENU = {
    "en": """⚡ sudd menu: type any of these

See
  /sudd stats               How much shorter your prompts got
  /sudd status              Your current settings
Adjust
  /sudd set L0-L3           How short your prompt becomes (L3 = shortest)
  /sudd output level L0-L3  How short the answers are
  raw: <prompt>             Skip sudd for one message
File and git jobs with no tokens (put a trigger word in the sentence; needs /sudd hook on)
  find file login in folder
  git status in folder
  /sudd trigger add "word"  Add your own trigger word
  Your trigger words: {words}
Sonnet works, Opus checks and fixes (Claude Code, uses tokens)
  /orchestvee <task>        The whole job, in a Sonnet or an Opus session
  @suddsummon-opus (or -sonnet, -haiku)  Call only one of them

More: /sudd trigger = every no-token job · /sudd help all = every command""",
    "th": """⚡ เมนู sudd: พิมพ์ตามนี้ได้เลย

ดู
  /sudd stats               ข้อความสั้นลงไปเท่าไร
  /sudd status              ตอนนี้ตั้งค่าอะไรไว้
ปรับ
  /sudd set L0-L3           ย่อข้อความมากแค่ไหน (L3 สั้นสุด)
  /sudd output level L0-L3  คำตอบสั้นแค่ไหน
  raw: <ข้อความ>             ข้าม sudd ครั้งนี้
งานไฟล์และ git แบบไม่ใช้ token (ใส่คำ trigger ในประโยค ต้องเปิด /sudd hook on)
  หาไฟล์ login ในโฟลเดอร์
  git status ในโฟลเดอร์
  push เลย                  commit ไฟล์ที่ stage ไว้แล้ว push ทันที (พิมพ์แค่นี้)
  /sudd trigger add "คำ"     ตั้งคำ trigger ของคุณเอง
  คำที่ใช้ได้ตอนนี้: {words}
Sonnet ทำ แล้ว Opus ตรวจและแก้ (Claude Code ใช้ token)
  /orchestvee <งาน>          ทำทั้งงาน ใช้ได้ทั้งห้อง Sonnet และ Opus
  @suddsummon-opus (หรือ -sonnet, -haiku)  เรียกแค่ตัวเดียว

ดูเพิ่ม: /sudd trigger = งานที่ไม่ใช้ token ทั้งหมด · /sudd help all = คำสั่งทั้งหมด""",
}


def show_commands(full=False):
    if full:
        print(COMMANDS.rstrip())
        return
    cfg = load_config()
    words = cfg.get("word_triggers")
    words = DEFAULT_WORD_TRIGGERS if not isinstance(words, list) else words
    recent = "".join(str(e.get("preview", "")) for e in load_history_entries()[-20:])
    lang = "th" if cfg.get("output_lang") == "th" or re.search("[\u0e01-\u0e5b]", recent) else "en"
    print(MENU[lang].replace("{words}", ", ".join(str(w) for w in words if not str(w).endswith("เลย")) or "-"))


def _kv(rows):
    w = max(len(k) for k, _ in rows)
    return "\n".join(f"  {k + ':':<{w + 2}}{v}" for k, v in rows)


def _file_has(path, needle):
    try:
        with open(os.path.expanduser(path), encoding="utf-8") as f:
            return needle in f.read()
    except OSError:
        return None  # file missing: that CLI is not installed


def _onoff(path, needle):
    r = _file_has(path, needle)
    return "not installed" if r is None else ("on" if r else "off")


def _streaks(days):
    ds = sorted(datetime.strptime(d, "%Y-%m-%d").date() for d in days)
    best = cur = 0
    prev = None
    for d in ds:
        cur = cur + 1 if prev and (d - prev).days == 1 else 1
        best, prev = max(best, cur), d
    today = datetime.now().date()
    live = prev is not None and (today - prev).days <= 1
    return best, (cur if live else 0)


def _heatmap(daily, weeks=14):
    today = datetime.now().date()
    start = today - timedelta(days=today.weekday() + 7 * (weeks - 1))
    vals = [b["saved"] for b in daily.values() if b["saved"] > 0]
    top = max(vals) if vals else 1
    rows = ["  Heatmap (tokens saved per day)"]
    for wd, name in enumerate(("Mon", "", "Wed", "", "Fri", "", "Sun")):
        cells = []
        for w in range(weeks):
            d = start + timedelta(days=w * 7 + wd)
            v = daily.get(d.strftime("%Y-%m-%d"), {}).get("saved", 0)
            cells.append(" " if d > today else ("·" if v <= 0 else "░▒▓█"[min(3, v * 4 // (top + 1))]))
        rows.append(f"  {name:<5}" + " ".join(cells))
    rows.append("")
    rows.append(f"  {'':<5}Less · ░ ▒ ▓ █ More   (last {weeks} weeks)")
    return "\n".join(rows)


def _status_tui():
    """Interactive status screen for a real terminal: Tab/Shift+Tab or arrows switch tabs, Up/Down scroll, a/w/m or Space switch Stats period, q quits."""
    import contextlib
    import curses
    import io

    tabs = [("Status", "status"), ("Config", "config"), ("Usage", "usage"), ("Tools", "tools"), ("Stats", "stats")]
    periods = [("All", "all"), ("Week", "weekly"), ("Month", "monthly")]
    pages = []
    stats_pages = []
    for _, name in tabs:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            show_status(name)
        pages.append(buf.getvalue().rstrip().splitlines()[1:] if name != "all" else buf.getvalue().rstrip().splitlines()[1:])
    for _, pname in periods:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            show_status("stats", period=pname)
        stats_pages.append(buf.getvalue().rstrip().splitlines()[1:])

    def run(scr):
        curses.curs_set(0)
        cur, top, period_idx = 0, 0, 0
        while True:
            h, w = scr.getmaxyx()
            scr.erase()
            x = 1
            title = f"⚡ sudd v{SUDD_VERSION}  "
            scr.addnstr(0, x, title, w - 2, curses.A_BOLD)
            x += len(title)
            for i, (label, _) in enumerate(tabs):
                txt = f" {i + 1} {label} "
                if x + len(txt) < w:
                    scr.addstr(0, x, txt, curses.A_REVERSE if i == cur else curses.A_NORMAL)
                x += len(txt) + 1
            scr.addnstr(1, 1, "─" * max(1, w - 2), w - 2, curses.A_DIM)
            body = stats_pages[period_idx] if tabs[cur][1] == "stats" else pages[cur]
            room = max(1, h - 3)
            top = max(0, min(top, len(body) - room))
            for r, line in enumerate(body[top:top + room]):
                scr.addnstr(2 + r, 0, line, w - 1)
            more = f"  ↑/↓ scroll ({top + 1}-{min(len(body), top + room)}/{len(body)})" if len(body) > room else ""
            if tabs[cur][1] == "stats":
                ptxt = " ".join(f"[{lbl}]" if i == period_idx else lbl for i, (lbl, _) in enumerate(periods))
                phelp = f" · a/w/m or Space: {ptxt}"
            else:
                phelp = ""
            scr.addnstr(h - 1, 0, f"←/→ or Tab/Shift+Tab: switch tab · 1-5: jump{phelp} · q: quit{more}", w - 1, curses.A_DIM)
            scr.refresh()
            k = scr.getch()
            if k in (ord("q"), ord("Q"), 27):
                return
            if k in (9, curses.KEY_RIGHT, ord("l")):
                cur, top = (cur + 1) % len(tabs), 0
            elif k in (curses.KEY_BTAB, curses.KEY_LEFT, ord("h")):
                cur, top = (cur - 1) % len(tabs), 0
            elif ord("1") <= k <= ord("5"):
                cur, top = k - ord("1"), 0
            elif tabs[cur][1] == "stats" and k in (ord("v"), ord("V"), ord(" ")):
                period_idx, top = (period_idx + 1) % len(periods), 0
            elif tabs[cur][1] == "stats" and k in (ord("a"), ord("A")):
                period_idx, top = 0, 0
            elif tabs[cur][1] == "stats" and k in (ord("w"), ord("W")):
                period_idx, top = 1, 0
            elif tabs[cur][1] == "stats" and k in (ord("m"), ord("M")):
                period_idx, top = 2, 0
            elif k in (curses.KEY_DOWN, ord("j")):
                top += 1
            elif k in (curses.KEY_UP, ord("k")):
                top -= 1
            elif k == curses.KEY_NPAGE:
                top += room
            elif k == curses.KEY_PPAGE:
                top -= room

    curses.wrapper(run)


def show_status(tab="all", period="all"):
    """Status screen like Claude Code's Settings tabs. Reads local files only, no model call."""
    plain = tab == "--plain"
    if tab == "all" and sys.stdin.isatty() and sys.stdout.isatty():
        return _status_tui()  # real terminal: tabs; chat tools and pipes get the static text below
    tab = "all" if plain else tab
    period = {"week": "weekly", "month": "monthly", "day": "daily"}.get((period or "all").lower(), (period or "all").lower())
    days = min(int(period), 3650) if period.isdecimal() and int(period) else None
    if period not in ("all", "daily", "weekly", "monthly"):
        period = "all"
    cfg, s = load_config(), load_stats()
    entries = load_history_entries()
    daily, weekly, monthly = aggregate_periods(entries)
    now = datetime.now()
    iy, iw, _ = now.isocalendar()
    zero = {"count": 0, "raw": 0, "distilled": 0, "saved": 0}
    pct = s.get("saved_pct", 0)
    models = ", ".join(f"{k[:-16]}={v}" for k, v in cfg.items() if k[:-16] in ("claude", "agy") and k.endswith("_translate_model") and v)
    sections = {}
    sections["status"] = _kv([
        ("Version", SUDD_VERSION),
        ("Provider", cfg.get("provider", "auto")),
        ("Lite models", models or "-"),
        ("Levels", f"in={cfg.get('level', 'L1')} · out={cfg.get('output_level', 'L1')} · translate={'on' if cfg.get('output_translate') else 'off'}"),
        ("Trigger", f"{cfg.get('trigger_mode', 'auto')} (non-English prompts)" if cfg.get("trigger_mode", "auto") == "auto" else "manual (/sudd only)"),
        ("Status bar", f"Claude Code {_onoff('~/.claude/settings.json', 'distill.py --statusline')} · agy {_onoff('~/.gemini/antigravity-cli/settings.json', 'distill.py --statusline')} · Qwen {_onoff('~/.qwen/settings.json', 'distill.py --statusline')}"),
        ("Auto hook", " · ".join(f"{n} {_onoff(p, 'prompt_hook.py')}" for n, p in (("Claude Code", "~/.claude/settings.json"), ("Codex", "~/.codex/hooks.json"), ("Qwen", "~/.qwen/settings.json"), ("agy", AGY_HOOKS_PATH)))),
        ("Zero-token jobs", s.get("chore_count", 0)),
        ("Files", "~/.sudd/config.json · stats.json · history.jsonl"),
    ])
    sections["config"] = _kv([
        ("Input level", cfg.get("level", "L1")),
        ("Output level", cfg.get("output_level", "L1")),
        ("Language", f"{cfg.get('source_lang', 'auto')} → {cfg.get('target_lang', 'en')}"),
        ("Output translate", f"{'on' if cfg.get('output_translate') else 'off'} (lang {cfg.get('output_lang', 'auto')})"),
        ("Show English", "on (other CLIs: extra output tokens)" if cfg.get("show_distilled") else "off (recommended)"),
        ("EN output rule", "on (L1-L3 · disable: --en-output off)" if cfg.get("en_output_directive", True) else "off (enable: --en-output on)"),
        ("Min chars", f"{cfg['min_chars']} (0 = off)" if "min_chars" in cfg else "200 in the CLI hook (default; 0 = off)"),
        ("Latin detect", "on (opt-in)" if cfg.get("latin_detect", False) else "off"),
        ("Keep images", cfg.get("preserve_images", True)),
        ("Split clauses", cfg.get("split_clauses", True)),
    ])
    def row(label, b):
        p = round(b["saved"] * 100 / b["raw"]) if b["raw"] else 0
        return f"  {label:<11}{b['count']:>8}   {'~{:,} of ~{:,}'.format(b['saved'], b['raw']):<20}{p:>3}% {make_bar(max(0, p))}"
    yday = (now.date() - timedelta(days=1)).strftime("%Y-%m-%d")
    allt = {"count": s.get("count", 0), "raw": s.get("total_raw_tokens", 0), "saved": s.get("total_raw_tokens", 0) - s.get("total_distilled_tokens", 0)}
    head = f"  {'Period':<11}{'Prompts':>8}   {'Tokens saved':<20}{'Fewer tokens'}"
    sep = "  " + "─" * 56
    table = [head, sep] + [row(l, b) for l, b in (("Today", daily.get(now.strftime("%Y-%m-%d"), zero)), ("Yesterday", daily.get(yday, zero)), ("This week", weekly.get(f"{iy}-W{iw:02d}", zero)), ("This month", monthly.get(now.strftime("%Y-%m"), zero)), ("All time", allt))]
    sections["usage"] = "\n".join(table)
    io_buckets = {
        "input": {"count": 0, "raw": 0, "saved": 0},
        "output": {"count": 0, "raw": 0, "saved": 0},
    }
    for e in entries:
        et = "output" if e.get("type") == "output" else "input"
        raw_t = int(e.get("raw_tokens", 0) or 0)
        dist_t = int(e.get("distilled_tokens", 0) or 0)
        io_buckets[et]["count"] += 1
        if et == "output":
            io_buckets[et]["raw"] += dist_t
            io_buckets[et]["saved"] += (dist_t - raw_t)
        else:
            io_buckets[et]["raw"] += raw_t
            io_buckets[et]["saved"] += (raw_t - dist_t)
    io_head = f"  {'Direction':<11}{'Items':>8}   {'Tokens saved':<20}{'Fewer tokens'}"
    sections["io"] = "\n".join([
        io_head,
        sep,
        row("Input", io_buckets["input"]),
        row("Output", io_buckets["output"]),
        "",
        "  Tip: disable output rule with `distill.py --en-output off` (or `--output off` for Phase 2 translate).",
    ])
    sections["days"] = "  Last 7 days\n" + sep + "\n" + "\n".join(row(k, b) for k, b in sorted(daily.items())[-7:])
    by = defaultdict(lambda: [0, 0])
    for e in entries:
        m = by[e.get("model") or "?"]
        m[0] += 1
        m[1] += (e.get("raw_tokens", 0) - e.get("distilled_tokens", 0)) if e.get("type", "input") == "input" else 0
    note = ("\n\n  Estimated size of your prompt text, not the bill. In a CLI the original prompt is still sent;\n"
            "  only the 0-token jobs skip the main model completely.")
    first_day = min((e["ts"][:10] for e in entries if e.get("ts")), default="-")
    if days:
        start = now.date() - timedelta(days=days - 1)
        sections["tools"] = f"  Last {days} days ({start} to {now.date()}) · data starts {first_day}\n\n" + _cli_table(_by_cli(entries, s, days)) + note
    else:
        sections["tools"] = _cli_periods(entries, s) + f"\n\n  All time (data starts {first_day})\n" + _cli_table(_by_cli(entries, s)) + note
    sections["models"] = "  By lite model: " + " · ".join(f"{k} {n} prompts, ~{t:,} tokens" for k, (n, t) in sorted(by.items(), key=lambda kv: -kv[1][0])) if by else ""
    best, cur = _streaks(daily)
    top_day = max(daily.items(), key=lambda kv: kv[1]["saved"])[0] if daily else "-"
    lv = defaultdict(int)
    for e in entries:
        lv[e.get("level", "L1")] += 1
    fav = max(lv, key=lv.get) if lv else "-"
    stats_parts = []
    if period == "weekly":
        w_rows = [row(k, b) for k, b in sorted(weekly.items())[-8:]] if weekly else ["  No weekly data yet."]
        stats_parts.append("  Period: Weekly (last 8 weeks)\n" + head + "\n" + sep + "\n" + "\n".join(w_rows))
    elif period == "monthly":
        m_rows = [row(k, b) for k, b in sorted(monthly.items())[-12:]] if monthly else ["  No monthly data yet."]
        stats_parts.append("  Period: Monthly (last 12 months)\n" + head + "\n" + sep + "\n" + "\n".join(m_rows))
    elif period == "daily":
        d_rows = [row(k, b) for k, b in sorted(daily.items())[-7:]] if daily else ["  No daily data yet."]
        stats_parts.append("  Period: Daily (last 7 days)\n" + head + "\n" + sep + "\n" + "\n".join(d_rows))
    else:
        stats_parts.append(sections["usage"])
        if weekly:
            stats_parts.append("  Weekly (last 4 weeks)\n" + sep + "\n" + "\n".join(row(k, b) for k, b in sorted(weekly.items())[-4:]))
        if monthly:
            stats_parts.append("  Monthly (last 6 months)\n" + sep + "\n" + "\n".join(row(k, b) for k, b in sorted(monthly.items())[-6:]))
    stats_parts.append(sections["tools"])
    if daily:
        stats_parts.append(_heatmap(daily))
    stats_parts.append(_kv([
        ("Active days", len(daily)),
        ("Most active day", top_day),
        ("Longest streak", f"{best} days"),
        ("Current streak", f"{cur} days"),
        ("Favorite level", fav),
    ]))
    sections["stats"] = sections["tools"] if days else "\n\n".join(stats_parts)
    names = ("status", "config", "usage", "tools", "stats")
    tab = {"stat": "stats", "setting": "config", "settings": "config", "sources": "tools", "source": "tools"}.get(tab, tab)
    tab = tab if tab in names else "all"
    if tab == "all":  # a bare status shows settings only: usage, stats and tools each have their own command
        tab = "status"
    print("⚡ sudd (cuts tokens)   " + "  ".join(f"[{n.title()}]" if n == tab else n.title() for n in names) + "")
    shown = {"usage": ("usage", "io", "days", "models")}.get(tab, (tab,))
    for n in shown:
        if n in ("days", "models") and not sections[n]:
            continue
        if n in names:
            print(f"\n── {n.title()} " + "─" * (52 - len(n)))
        elif n == "days":
            print()
        print(sections[n])
    if tab == "status":
        print("\n  Other screens: /sudd usage · stats · tools · config")


def show_day(which):
    """Token savings for today or yesterday, from local history."""
    day = datetime.now().date() - timedelta(days=1 if which == "yesterday" else 0)
    b = aggregate_periods(load_history_entries())[0].get(day.strftime("%Y-%m-%d"))
    if not b:
        print(f"⚡ sudd {which} ({day}): no prompts yet.")
        return
    pct = round(b["saved"] * 100 / b["raw"]) if b["raw"] else 0
    print(f"⚡ sudd {which} ({day}) | {make_bar(pct)} {pct}% fewer tokens")
    print(f"Prompts: {b['count']} | Saved: ~{b['saved']:,} of ~{b['raw']:,} tokens")


def show_log(limit=10):
    entries = load_history_entries()
    if not entries:
        print("No sudd history yet.")
        return
    recent = entries[-limit:]
    print(f"Recent sudd history (last {len(recent)}):")
    for e in recent:
        kind = "OUT" if e.get("type") == "output" else e.get("level", "L1")
        print(
            f"  [{e.get('ts', '?')}] {kind} -{e.get('saved_pct', 0)}% "
            f"(~{e.get('raw_tokens', 0)}→{e.get('distilled_tokens', 0)}) | {e.get('preview', '')}"
        )
    print()
    show_stats(scope="summary")


def show_statusline():
    tag = "sudd" if os.environ.get("NO_COLOR") else "\033[1;93msudd\033[0m"
    tag += " · /sudd = menu |"  # near the front: a narrow terminal cuts the end
    s = load_stats()
    if s.get("count", 0) == 0 and s.get("output_count", 0) > 0:
        print(f"{tag} output saved ~{s.get('output_saved_tokens', 0)} tokens | {s.get('output_count', 0)} total")
        return
    entries = load_history_entries()
    today_key = datetime.now().strftime("%Y-%m-%d")
    today_runs = sum(
        1 for e in entries
        if e.get("type", "input") == "input" and str(e.get("ts", "")).startswith(today_key)
    )
    raw, out = s.get("total_raw_tokens", 0), s.get("total_distilled_tokens", 0)
    runs = f"{today_runs} prompt today | {s.get('count', 0)} total"
    if s.get("chore_count"):
        runs = f"{s['chore_count']} zero-token | " + runs
    if out > raw > 0:
        # the saved counter clamps at 0, so show the real net growth instead of a misleading "0 saved"
        print(f"{tag} +{round((out / raw - 1) * 100)}% ({raw}->{out} tokens) | {runs}")
        return
    # "shorter", not "saved": in a hook the CLI still sends the original prompt too
    print(f"{tag} prompts {s.get('saved_pct', 0)}% shorter, est. ({raw}->{out} tokens) | {runs}")


RESET_HELP = """Choose what to clear. Everything cleared is moved to ~/.sudd/backup/ first; settings stay.
  /sudd reset 7      keep the last 7 days, move older data (also 14, 30 or any number of days)
  /sudd reset all    clear all stats and history"""


def reset_stats(keep_days=None):
    """Move stats and history to ~/.sudd/backup/<time>/: all of it, or only what is older than `keep_days` (today counts as day 1)."""
    with _sudd_lock():
        lines, old, kept = [], [], []
        if os.path.exists(HISTORY_PATH):
            with open(HISTORY_PATH, "r", encoding="utf-8", errors="replace") as f:
                lines = [ln if ln.endswith("\n") else ln + "\n" for ln in f if ln.strip()]
        stats = load_stats()
        first = (datetime.now().date() - timedelta(days=keep_days - 1)).isoformat() if keep_days else ""
        old_days = {}
        if keep_days:
            for ln in lines:
                try:
                    ts = str(json.loads(ln).get("ts", ""))[:10]
                except (ValueError, AttributeError):
                    ts = ""
                # a line with no readable date stays: never move what we cannot date
                (old if re.fullmatch(r"\d{4}-\d\d-\d\d", ts) and ts < first else kept).append(ln)
            old_days = {d: m for d, m in stats.get("chores_by_day", {}).items() if d < first}
            if not old and not old_days:
                print(f"Nothing older than {keep_days} days (before {first}). {len(kept)} prompts kept.")
                return
        elif not any(os.path.exists(p) for p in (STATS_PATH, STATS_BAK_PATH, HISTORY_PATH)):
            print("Nothing to reset.")
            return

        root = os.path.join(SUDD_DIR, "backup")
        os.makedirs(root, mode=0o700, exist_ok=True)
        backup = tempfile.mkdtemp(prefix=datetime.now().strftime("%Y%m%d-%H%M%S-") + (f"keep-{keep_days}-days-" if keep_days else "all-"), dir=root)
        for p in (STATS_PATH, STATS_BAK_PATH):
            if os.path.exists(p):
                shutil.copy2(p, backup)
        with open(os.path.join(backup, "history.jsonl"), "w", encoding="utf-8") as f:
            f.writelines(old if keep_days else lines)
        _chmod_600(os.path.join(backup, "history.jsonl"))

        if not keep_days:
            for p in (STATS_PATH, STATS_BAK_PATH, HISTORY_PATH):
                if os.path.exists(p):
                    os.remove(p)
            print(f"All stats and history cleared ({len(lines)} prompts). Settings kept. Backup: {backup}")
            return

        fd, tmp_path = tempfile.mkstemp(prefix=".tmp-", suffix=".jsonl", dir=SUDD_DIR)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.writelines(kept)
        _chmod_600(tmp_path)
        os.replace(tmp_path, HISTORY_PATH)
        new = _rebuild_stats_from_history()
        # 0-token jobs from before 2026-12-30 have no date, so only the dated old ones are taken off
        by = dict(stats.get("chores_by_src", {}))
        for m in old_days.values():
            for src, n in m.items():
                by[src] = max(0, by.get(src, 0) - n)
        new["chore_count"] = max(0, stats["chore_count"] - sum(n for m in old_days.values() for n in m.values()))
        new["chores_by_src"] = {k: v for k, v in by.items() if v}
        new["chores_by_day"] = {d: m for d, m in stats.get("chores_by_day", {}).items() if d >= first}
        _atomic_write_json(STATS_PATH, new)
        shutil.copy2(STATS_PATH, STATS_BAK_PATH)
        _chmod_600(STATS_BAK_PATH)
        print(f"Kept the last {keep_days} days (from {first}): {len(kept)} prompts. Moved {len(old)} older prompts to {backup}")


# (label, settings file, key path, skill dirs). Claude Code is always handled; the others only when their config folder exists.
STATUSLINE_TARGETS = [
    ("Claude Code", "~/.claude/settings.json", ("statusLine",), ["~/.claude/skills/sudd"]),
    ("agy", "~/.gemini/antigravity-cli/settings.json", ("statusLine",), ["~/.gemini/config/skills/sudd", "~/.agents/skills/sudd"]),
    ("Qwen CLI", "~/.qwen/settings.json", ("ui", "statusLine"), ["~/.qwen/skills/sudd"]),
]


def _statusline_cmd(skill_dirs):
    for d in skill_dirs:
        script = os.path.join(os.path.expanduser(d), "scripts", "distill.py")
        if os.path.exists(script):
            return f"python3 {script} --statusline"
    return f"python3 {os.path.abspath(__file__)} --statusline"


def _toggle_statusline_one(label, path, keys, skill_dirs, turn_on):
    """Add or remove our status line in one tool's settings.json. Never touches someone else's. Returns False on failure."""
    try:
        with open(path, encoding="utf-8") as f:
            settings = json.load(f)
    except FileNotFoundError:
        settings = {}
    except (OSError, ValueError):
        print(f"{label}: cannot read {path}; fix it first. Nothing changed.", file=sys.stderr)
        return False
    parent = settings
    for k in keys[:-1]:
        parent = parent.get(k) if isinstance(parent.get(k), dict) else {}
    current = parent.get(keys[-1])
    ours = isinstance(current, dict) and "distill.py --statusline" in str(current.get("command", ""))
    desired = _statusline_cmd(skill_dirs) if turn_on else None
    if turn_on and ours and current.get("command") == desired:
        print(f"{label}: status bar is already on.")
        return True
    if not turn_on and not current:
        print(f"{label}: status bar is already off.")
        return True
    if current and not ours:
        print(f"{label}: another status line is set in {path}; sudd leaves it alone.", file=sys.stderr)
        return False
    if os.path.exists(path):
        shutil.copy2(path, path + ".bak-sudd")
    node = settings
    for k in keys[:-1]:
        node = node.setdefault(k, {})
    if turn_on:
        node[keys[-1]] = {"type": "command", "command": desired}
    else:
        del node[keys[-1]]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"{label}: status bar {'on' if turn_on else 'off'}. Restart the CLI to see it. Backup: {os.path.basename(path)}.bak-sudd")
    return True


HOOK_TARGETS = [  # (label, hooks file, skill dir holding prompt_hook.py); same JSON shape in both CLIs
    ("Claude Code", "~/.claude/settings.json", "~/.claude/skills/sudd"),
    ("Codex", "~/.codex/hooks.json", "~/.codex/skills/sudd"),
    ("Qwen CLI", "~/.qwen/settings.json", "~/.qwen/skills/sudd"),
]

HOOK_EVENTS = ("UserPromptSubmit", "SubagentStart")  # typed prompts; subagents started by the main agent


def _toggle_hook_file(label, path, skill_dir, turn_on):
    """Add or remove the sudd hooks (HOOK_EVENTS) in one CLI's hooks file; other hooks stay untouched. Returns False on failure."""
    path = os.path.expanduser(path)
    script = os.path.join(os.path.expanduser(skill_dir), "scripts", "prompt_hook.py")
    try:
        with open(path, encoding="utf-8") as f:
            settings = json.load(f)
    except FileNotFoundError:
        settings = {}
    except (OSError, ValueError):
        print(f"{label}: cannot read {path}; fix it first. Nothing changed.", file=sys.stderr)
        return False
    has = lambda g: any("prompt_hook.py" in h.get("command", "") for h in g.get("hooks", []))
    desired_cmd = f"python3 {script}"
    has_exact = lambda g: any(h.get("command") == desired_cmd for h in g.get("hooks", []))
    hooks = settings.setdefault("hooks", {})
    found = [hooks.get(event, []) for event in HOOK_EVENTS]
    if turn_on and all(any(has_exact(g) for g in groups) for groups in found):
        print(f"{label}: hook is already on.")
        return True
    if not turn_on and not any(has(g) for groups in found for g in groups):
        print(f"{label}: hook is already off.")
        return True
    if os.path.exists(path):
        shutil.copy2(path, path + ".bak-sudd")
    for event in HOOK_EVENTS:
        groups = [g for g in hooks.get(event, []) if not has(g)]
        if turn_on:
            groups.append({"hooks": [{"type": "command", "command": desired_cmd, "timeout": 120}]})
        if groups:
            hooks[event] = groups
        else:
            hooks.pop(event, None)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2, ensure_ascii=False)
        f.write("\n")
    note = "Open a new session to apply." + (" Codex asks you to trust the hook on first start." if label == "Codex" and turn_on else "")
    print(f"{label}: hook " + ("on" if turn_on else "off") + f". {note} Backup: {os.path.basename(path)}.bak-sudd")
    return True


AGY_HOOKS_PATH = "~/.gemini/config/hooks.json"
AGY_SKILL_DIR = "~/.gemini/config/skills/sudd"


def _toggle_agy_hook(turn_on):
    """agy keeps hooks in its own shape: {"<name>": {"PreInvocation": [handler]}}. Only the "sudd" entry is touched."""
    path = os.path.expanduser(AGY_HOOKS_PATH)
    script = os.path.join(os.path.expanduser(AGY_SKILL_DIR), "scripts", "prompt_hook.py")
    try:
        with open(path, encoding="utf-8") as f:
            hooks = json.load(f)
        if not isinstance(hooks, dict):
            raise ValueError
    except FileNotFoundError:
        hooks = {}
    except (OSError, ValueError):
        print(f"agy: cannot read {path}; fix it first. Nothing changed.", file=sys.stderr)
        return False
    desired = {"PreInvocation": [{"type": "command", "command": f"python3 '{script}'", "timeout": 120}]} if turn_on else None
    if hooks.get("sudd") == desired:
        print(f"agy: hook is already {'on' if turn_on else 'off'}.")
        return True
    if os.path.exists(path):
        shutil.copy2(path, path + ".bak-sudd")
    if turn_on:
        hooks["sudd"] = desired
    else:
        del hooks["sudd"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    _atomic_write_json(path, hooks)
    print(f"agy: hook {'on' if turn_on else 'off'}. Open a new session to apply. Backup: hooks.json.bak-sudd")
    return True


def toggle_hook(turn_on):
    """Hook on/off for Claude Code always; for Codex, Qwen CLI and agy only when their sudd skill is installed."""
    ok = True
    if os.path.isfile(os.path.join(os.path.expanduser(AGY_SKILL_DIR), "scripts", "prompt_hook.py")):
        ok = _toggle_agy_hook(turn_on)
    for label, path, skill_dir in HOOK_TARGETS:
        if label != "Claude Code" and not os.path.isfile(os.path.join(os.path.expanduser(skill_dir), "scripts", "prompt_hook.py")):
            continue
        ok = _toggle_hook_file(label, path, skill_dir, turn_on) and ok
    if not ok:
        sys.exit(1)


def toggle_statusline(turn_on):
    ok = True
    for i, (label, path, keys, dirs) in enumerate(STATUSLINE_TARGETS):
        path = os.path.expanduser(path)
        if i and not os.path.isdir(os.path.dirname(path)):
            continue
        ok = _toggle_statusline_one(label, path, keys, dirs, turn_on) and ok
    if not ok:
        sys.exit(1)


def show_help():
    providers = ", ".join(sorted(set(PROVIDER_PRESETS.keys())))
    print(
        "Usage:\n"
        "  distill.py [--level L0|L1|L2|L3] '<prompt>' Distill & translate prompt (Phase 1)\n"
        "  distill.py --translate-out [--lang th]     Literal unsummarized output translation (Phase 2)\n"
        "  distill.py --output on|off                 Toggle output translation add-on in config.json\n"
        "  distill.py --show on|off                   Show the English version of the prompt (default off; Claude Code: free via hook; other CLIs: extra output tokens)\n"
        "  distill.py --output-level <L0|L1|L2|L3>    Set output verbosity independently from input level\n"
        "  distill.py --output-lang <code>            Set output translation target language (auto|th|zh|ja|ko|...)\n"
        "  distill.py --provider <name>               Override backend provider\n"
        "  distill.py --statusline [on|off]           Print the status bar line, or add/remove it in Claude Code, agy and Qwen CLI settings\n"
        "  distill.py --reset 7|14|30|all             Keep the last N days, or clear all (old data goes to ~/.sudd/backup/)\n"
        "  distill.py --dry-run                       Print meta prompt without calling any LLM or logging stats\n"
        "  distill.py --force                         Do not skip short English-only prompts\n"
        "  distill.py --update [--check]              Update sudd skills (keeps config & stats)\n"
        "  distill.py -v | --version                  Show sudd version\n"
        "  distill.py -s | --stats [daily|weekly|monthly|7|14|30] [--json]\n"
        "                                             Show cumulative + daily/weekly/monthly savings\n"
        "  distill.py --commands [all]                Short menu (Thai or English); all: every /sudd command\n"
        "  distill.py --status                        Status screen. In a real terminal: interactive tabs (Tab/Shift+Tab, arrows, q); piped: summary. --status config|usage|stats|--plain\n"
        "  distill.py -log | --log                    Show recent distill history\n"
        "  distill.py --hook [on|off]                 Auto-distill non-English prompts and count stats on every prompt (Claude Code, Codex, Qwen CLI hook)\n"
        "  distill.py --trigger [list|add <word>|rm <word>]  Words that send a file chore to the lite model and skip the main model\n"
        "  distill.py --swarm                         Turn one goal into a short English brief for several workers (set SUDD_SWARM_WORKER=1 on them)\n"
        "  distill.py --commit [--dry-run]            1-line conventional commit message from staged diff or stdin\n"
        "  distill.py --review [--dry-run]            1-line-per-finding code review from git diff or stdin\n"
        "  distill.py --compress <file> [--apply] [--dry-run]\n"
        "                                             Compress context file (CLAUDE.md/AGENTS.md); dry-run by default, backup on --apply\n"
        "  distill.py --statusline                    Compact 1-line status bar output\n"
        "  distill.py -h | --help                     Show this help message\n"
        f"\nSupported Cloud & Local Providers: claude, agy, gemini-cli, qwen-cli, dsh-cli, vertex, vertexai, cloudflare, workers-ai, {providers}"
    )


def _str_cfg(cfg, key, default):
    val = cfg.get(key)
    val = val.strip() if isinstance(val, str) and val.strip() else default
    # providers retired these; configs written by earlier installs still name them
    val = {"qwen-turbo": "qwen3.8-flash", "glm-4-flash": "glm-4.7-flash"}.get(val, val)
    return val.replace("gemini-2.5-flash-lite", "gemini-3.5-flash-lite")


def load_config():
    defaults = {"level": "L1", "claude_translate_model": "haiku", "provider": "auto"}
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                return data
            print(f"[WARN] Invalid config.json (expected object, got {type(data).__name__}); using defaults.", file=sys.stderr)
        except Exception as err:
            print(f"[WARN] Failed to parse {CONFIG_PATH}: {err}; using defaults.", file=sys.stderr)
    return defaults


def save_config(cfg):
    with _sudd_lock():
        if os.path.exists(CONFIG_PATH):
            try:
                with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                    valid = isinstance(json.load(f), dict)
            except ValueError:
                valid = False
            if not valid:
                shutil.copy2(CONFIG_PATH, CONFIG_PATH + ".bak")
                _chmod_600(CONFIG_PATH + ".bak")
        _atomic_write_json(CONFIG_PATH, cfg)


def resolve_backend(cfg, provider_override=None):
    provider = (
        provider_override
        or os.environ.get("SUDD_PROVIDER")
        or _str_cfg(cfg, "provider", "auto")
    ).strip().lower()

    if provider == "dsh":
        provider = "dsh-cli"

    if provider == "auto":
        if os.environ.get("SUDD_API_BASE") and os.environ.get("SUDD_API_KEY"):
            provider = "openai-compat"
        elif os.environ.get("ANTIGRAVITY_AGENT") and shutil.which("agy"):
            provider = "agy"
        elif os.environ.get("CLAUDECODE") and shutil.which("claude"):
            provider = "claude"
        elif (os.environ.get("DSH_HOME") or os.environ.get("DSH_PROFILE")) and shutil.which("dsh"):
            provider = "dsh-cli"
        elif shutil.which("claude"):
            provider = "claude"
        elif shutil.which("agy"):
            provider = "agy"
        elif shutil.which("qwen"):
            provider = "qwen-cli"
        elif shutil.which("dsh"):
            provider = "dsh-cli"
        else:
            for env_key, preset_name in ENV_AUTODETECT_ORDER:
                if os.environ.get(env_key):
                    provider = preset_name
                    break
            else:
                if os.environ.get("CLOUDFLARE_API_TOKEN") and os.environ.get("CLOUDFLARE_ACCOUNT_ID"):
                    provider = "cloudflare"
                else:
                    provider = "claude"

    return provider


def validate_api_base(api_base):
    parsed = urllib.parse.urlparse(api_base)
    host = (parsed.hostname or "").lower()
    if parsed.scheme == "https":
        return api_base
    if parsed.scheme == "http" and host in ("localhost", "127.0.0.1", "::1"):
        return api_base
    raise RuntimeError(
        f"Unsafe api_base '{api_base}': only https:// (or http:// on localhost/127.0.0.1) is allowed."
    )


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # urllib would forward Authorization to the redirect host


def call_openai_compat(api_base, api_key, model, prompt):
    safe_base = validate_api_base(api_base)
    url = safe_base.rstrip("/") + "/chat/completions"
    body = json.dumps(
        {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.1,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.build_opener(_NoRedirect).open(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            choices = data.get("choices") or []
            if choices and "message" in choices[0]:
                content = (choices[0]["message"].get("content") or "").strip()
                if content:
                    return content
            raise RuntimeError(f"Unexpected API response: {data}")
    except urllib.error.HTTPError as err:
        detail = err.read().decode("utf-8", errors="replace")
        host = urllib.parse.urlparse(url).hostname or url
        low = detail.lower()
        if err.code == 429 or any(k in low for k in ("resource_exhausted", "quota", "rate_limit", "rate limit", "insufficient_quota")):
            raise RuntimeError(
                f"[QUOTA] API quota exceeded / ใช้ API เต็มโควต้าแล้ว (HTTP {err.code}) for model '{model}' at {host}. "
                "Wait, switch model in ~/.sudd/config.json (translate_model / google_translate_model), or run /sudd provider auto."
            ) from err
        if err.code in (401, 403):
            raise RuntimeError(
                f"[AUTH] Invalid or unauthorized API key (HTTP {err.code}) for model '{model}' at {host}. "
                "Check your API key env var."
            ) from err
        if err.code == 402:
            raise RuntimeError(
                f"[BILLING] Insufficient credits (HTTP 402) for model '{model}' at {host}. "
                "Add credits or switch to a free model (e.g. openrouter/free)."
            ) from err
        if err.code == 404:
            raise RuntimeError(
                f"[MODEL] Model '{model}' not found (HTTP 404) at {host}. "
                "Check translate_model / google_translate_model in ~/.sudd/config.json."
            ) from err
        raise RuntimeError(f"HTTP {err.code} from {url}: {detail}") from err
    except urllib.error.URLError as err:
        raise RuntimeError(f"Connection error to {url}: {err.reason}") from err


def _run_cli(cmd, label, stdin_text=None, timeout=60):
    env = dict(os.environ)
    env["SUDD_SUBPROCESS"] = "1"
    try:
        res = subprocess.run(
            cmd,
            input=stdin_text,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=timeout,
            env=env,
        )
    except FileNotFoundError as err:
        raise RuntimeError(f"CLI not found for {label}: {cmd[0]}") from err
    except subprocess.TimeoutExpired as err:
        raise RuntimeError(f"Timed out after {timeout}s invoking {label}.") from err
    return res


DEFAULT_WORD_TRIGGERS = ["ในโฟลเดอร์", "in folder", "commit push เลย", "commit เลย", "push เลย"]
WORD_TRIGGER_RULES = (
    "You do read-only file chores in the current folder: find files, find images by what they show (open them with Read), "
    "search a word or phrase in the files (Grep), and zip. Reply in the user's language, at most 8 lines. "
    "List every match as a full absolute path, one per line, with the line number for text matches, so the user can open, delete or run it. "
    "Never delete, move, rename or overwrite anything; the user does that. "
    "Zip: a new .zip next to the source (pick a new name if it exists), skip .git, node_modules, .DS_Store, report path and size."
)


WORD_TRIGGER_RULES_RO = (
    "Read-only file chores in the current folder: find files, find images by what they show, search a word or phrase. "
    "Reply in the user's language, at most 8 lines, every match as a full absolute path (with line number for text), one per line. "
    "Never delete, move, rename, create or overwrite anything. If asked to zip, say zip needs the claude provider."
)


SKIP_DIRS = {".git", "node_modules", ".DS_Store", "__pycache__", ".venv"}


def _walk(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f not in SKIP_DIRS:
                yield os.path.join(d, f)


def _free_name(path):
    base, ext, n = os.path.splitext(path)[0], os.path.splitext(path)[1], 1
    while os.path.exists(path):
        path, n = f"{base}-{n}{ext}", n + 1
    return path


CAP = 50
CSS_EXT = (".css", ".scss", ".sass", ".less")
PKG_FILES = ("package.json", "pyproject.toml", "requirements.txt", "composer.json", "Gemfile", "go.mod", "Cargo.toml")


def _rel(path, cwd):
    return os.path.relpath(path, cwd)


def _capped(lines, empty):
    if not lines:
        return empty
    return "\n".join(lines[:CAP]) + (f"\n... {len(lines)} total, showing {CAP}" if len(lines) > CAP else "")


def _grep(cwd, pat, exts=None, names=None):
    """Lines `path:line: text` matching pat. exts / names narrow which files are read."""
    hits = []
    for f in _walk(cwd):
        base = os.path.basename(f)
        if (exts and not f.lower().endswith(exts)) or (names and base not in names):
            continue
        try:
            if os.path.getsize(f) > 2_000_000:
                continue
            with open(f, encoding="utf-8") as fh:
                hits += [f"{_rel(f, cwd)}:{n}: {line.strip()[:100]}" for n, line in enumerate(fh, 1) if pat.search(line)]
        except (OSError, UnicodeDecodeError):
            continue
    return hits


def _section(title, hits):
    return f"{title}\n" + ("\n".join(hits[:CAP]) if hits else "  (none)") + (f"\n... {len(hits)} total" if len(hits) > CAP else "")


def _files_by(cwd, key, reverse, n=20, keep=lambda f: True):
    fs = [f for f in _walk(cwd) if keep(f)]
    return sorted(fs, key=key, reverse=reverse)[:n], len(fs)


MAX_UNZIP_FILES = 5000
MAX_UNZIP_BYTES = 200 * 1024 * 1024


def _is_within(path, base):
    real_base = os.path.realpath(base)
    real_path = os.path.realpath(path)
    try:
        return os.path.commonpath([real_path, real_base]) == real_base
    except ValueError:
        return False


def _unzip(m, text, cwd):
    src = os.path.join(cwd, m.group("z"))
    if not _is_within(src, cwd):
        return f"Blocked unsafe path outside current folder: {src}"
    if not os.path.isfile(src):
        return f"Not found: {src}"
    dest = _free_name(os.path.splitext(src)[0])
    with zipfile.ZipFile(src) as z:
        infos = z.infolist()
        if len(infos) > MAX_UNZIP_FILES:
            return f"Blocked zip archive: too many entries ({len(infos)} > {MAX_UNZIP_FILES})."
        total_bytes = 0
        for info in infos:
            if (info.external_attr >> 16) & 0o170000 == 0o120000:
                return f"Blocked unsafe symlink entry in zip: {info.filename}"
            total_bytes += info.file_size
            if total_bytes > MAX_UNZIP_BYTES:
                return f"Blocked zip archive: uncompressed size exceeds limit ({MAX_UNZIP_BYTES} bytes)."
            member_path = os.path.join(dest, info.filename)
            if os.path.isabs(info.filename) or not _is_within(member_path, dest):
                return f"Blocked unsafe path traversal entry in zip: {info.filename}"
        z.extractall(dest)
    return f"Unzipped: {src}\n  -> {dest}"


def _zip(m, text, cwd):
    rest = [t.strip("\"'“”") for t in text.split() if os.path.exists(os.path.join(cwd, t.strip("\"'“”")))]
    src = os.path.abspath(os.path.join(cwd, rest[0])) if rest else cwd
    if not _is_within(src, cwd):
        return f"Blocked unsafe path outside current folder: {src}"
    out = _free_name(src.rstrip(os.sep) + ".zip")
    files = [src] if os.path.isfile(src) else list(_walk(src))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            if f != out:
                z.write(f, os.path.relpath(f, os.path.dirname(src)))
    return f"Zipped {len(files)} files: {out} ({os.path.getsize(out) // 1024} KB)"


def _tree(m, text, cwd):
    lines = []
    for d, dirs, files in os.walk(cwd):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        depth = _rel(d, cwd).count(os.sep) + (0 if d == cwd else 1)
        if depth >= 3:
            dirs[:] = []
        if d != cwd:
            lines.append("  " * (depth - 1) + os.path.basename(d) + "/")
        lines += ["  " * depth + f for f in sorted(files) if f not in SKIP_DIRS]
    return _capped(lines, "(empty)")


def _recent(m, text, cwd):
    fs, _ = _files_by(cwd, os.path.getmtime, True)
    return "\n".join(f"{datetime.fromtimestamp(os.path.getmtime(f)):%Y-%m-%d %H:%M}  {_rel(f, cwd)}" for f in fs) or "(no files)"


def _biggest(m, text, cwd):
    fs, _ = _files_by(cwd, os.path.getsize, True)
    return "\n".join(f"{os.path.getsize(f) / 1024:9.1f} KB  {_rel(f, cwd)}" for f in fs) or "(no files)"


def _count(m, text, cwd):
    by = defaultdict(int)
    total = 0
    for f in _walk(cwd):
        by[os.path.splitext(f)[1].lower() or "(none)"] += 1
        total += 1
    top = sorted(by.items(), key=lambda kv: -kv[1])[:10]
    return f"{total} files\n" + "\n".join(f"  {k}: {v}" for k, v in top)


def _older(m, text, cwd):
    days = int(m.group("d") or 30)
    cut = datetime.now().timestamp() - days * 86400
    fs, _ = _files_by(cwd, os.path.getmtime, False, n=CAP, keep=lambda f: os.path.getmtime(f) < cut)
    head = f"Files not changed for {days}+ days (report only, nothing deleted):\n"
    return head + ("\n".join(f"{datetime.fromtimestamp(os.path.getmtime(f)):%Y-%m-%d}  {_rel(f, cwd)}" for f in fs) or "(none)")


def _ext(m, text, cwd):
    e = "." + m.group("e").lower()
    return _capped([_rel(f, cwd) for f in _walk(cwd) if f.lower().endswith(e)], f"No {e} files under {cwd}")


def _filename(m, text, cwd):
    name = m.group("n").strip("\"'“”").lower()
    return _capped([_rel(f, cwd) for f in _walk(cwd) if name in os.path.basename(f).lower()], f"No file named like '{name}' under {cwd}")


def _search(builder):
    """Wrap a (match) -> (regex, label, exts, names) builder into a chore that greps the folder."""
    def run(m, text, cwd):
        pat, label, exts, names = builder(m)
        return _capped(_grep(cwd, pat, exts, names), f"No match for {label} under {cwd}")
    return run


def _tag(m):
    n, t = re.escape(m.group("n")), re.escape(m.group("t"))
    return re.compile(rf"<{t}\b[^>]*class(?:Name)?\s*=\s*[\"'{{`][^\"'`]*(?<![\w-]){n}(?![\w-])", re.I), f"<{m.group('t')} class {m.group('n')}>", None, None


def _id(m):
    n = re.escape(m.group("n"))
    return re.compile(rf"\bid\s*=\s*[\"']{n}[\"']|#{n}\b\s*[{{,]"), f"id {m.group('n')}", None, None


def _component(m):
    n = re.escape(m.group("n"))
    return re.compile(rf"(?:function|class|const|let|var)\s+{n}\b|<{n}[\s/>]|\b{n}\.(?:vue|jsx|tsx|svelte)"), f"component {m.group('n')}", None, None


def _function(m):
    n = re.escape(m.group("n"))
    return re.compile(rf"\b(?:function|def|func|fn)\s+{n}\b|\b(?:const|let|var)\s+{n}\s*=\s*(?:async\s*)?(?:\(|function|\w+\s*=>)"), f"function {m.group('n')}", None, None


def _class_def(m):
    n = re.escape(m.group("n"))
    return re.compile(rf"\b(?:class|interface|struct)\s+{n}\b"), f"class {m.group('n')}", None, None


def _route(m):
    return re.compile(r"[\"'`]" + re.escape(m.group("n"))), f"route {m.group('n')}", None, None


def _env(m):
    return re.compile(rf"\b{re.escape(m.group('n'))}\b"), f"env {m.group('n')}", None, None


def _imports(m):
    return re.compile(rf"\b(?:import|require|from|include|use)\b.*\b{re.escape(m.group('n'))}\b"), f"imports of {m.group('n')}", None, None


def _event(m):
    n = re.escape(m.group("n"))
    return re.compile(rf"\bon{n}\b|addEventListener\(\s*[\"']{n}|@{n}\b|v-on:{n}\b", re.I), f"event {m.group('n')}", None, None


def _meta(m):
    return re.compile(rf"<meta\b[^>]*(?:name|property)\s*=\s*[\"']{re.escape(m.group('n'))}", re.I), f"meta {m.group('n')}", None, None


def _img_alt(m):
    return re.compile(r"<img\b(?![^>]*\balt\s*=)[^>]*>", re.I), "<img> without alt", None, None


def _package(m):
    return re.compile(rf"\b{re.escape(m.group('n'))}\b", re.I), f"package {m.group('n')}", None, PKG_FILES


def _todo(m):
    return re.compile(r"\b(?:TODO|FIXME)\b"), "TODO/FIXME", None, None


def _word(m):
    n = m.group("n").strip("\"“”'‘’ ")
    return re.compile(re.escape(n), re.I), f"'{n}'", None, None


def _find_css(m, text, cwd):
    label = f"css class {m.group('n')}"
    n = re.escape(m.group("n"))
    defined = re.compile(rf"(?<![\w-])\.{n}(?![\w-])")
    used = re.compile(rf"class(?:Name)?\s*[=:]\s*[\"'{{`][^\"'`]*(?<![\w-]){n}(?![\w-])", re.I)
    html = (".html", ".htm", ".vue", ".jsx", ".tsx", ".svelte", ".php", ".js", ".ts", ".erb", ".twig")
    return _section(f"Defined ({label}):", _grep(cwd, defined, CSS_EXT)) + "\n" + _section("Used:", _grep(cwd, used, html))


def _run_readonly_git(args, cwd):
    """Run a fixed read-only git command with shell=False and no user input interpolation."""
    try:
        r = subprocess.run(
            ["git"] + args,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=5,
            stdin=subprocess.DEVNULL,
        )
    except (OSError, subprocess.SubprocessError) as err:
        return f"git unavailable: {err}"
    out = (r.stdout or "").strip()
    if r.returncode != 0:
        err = (r.stderr or "").strip() or f"exit {r.returncode}"
        return f"git error: {err}"
    return out or "(clean / empty)"


def _git_status(m, text, cwd):
    return _run_readonly_git(["status", "-sb"], cwd)


def _git_log(m, text, cwd):
    return _run_readonly_git(["log", "-n", "10", "--oneline"], cwd)


def _git_branch(m, text, cwd):
    return _run_readonly_git(["branch", "--show-current"], cwd)


def _git_diff(m, text, cwd):
    return _run_readonly_git(["diff", "--stat"], cwd)


def _git_push(m, text, cwd):
    """Run exact-match `git push` (no arbitrary args, shell=False)."""
    try:
        r = subprocess.run(
            ["git", "push"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=30,
            stdin=subprocess.DEVNULL,
        )
    except (OSError, subprocess.SubprocessError) as err:
        return f"git push unavailable: {err}"
    out = "\n".join(p.strip() for p in (r.stdout, r.stderr) if p and p.strip())
    if r.returncode != 0:
        return f"git push failed:\n{out or f'exit {r.returncode}'}"
    return out or "git push: up to date"


def _git_commit(msg, cwd):
    """Commit staged changes with a literal message (no auto-stage, shell=False)."""
    msg = (msg or "").strip()
    if len(msg) >= 2 and msg[0] == msg[-1] and msg[0] in ("\"", "'"):
        msg = msg[1:-1].strip()
    if not msg:
        return "Usage: /sudd commit <message> (commits staged changes only; nothing auto-staged)"
    try:
        staged = subprocess.run(
            ["git", "diff", "--cached", "--quiet"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=5,
            stdin=subprocess.DEVNULL,
        )
        if staged.returncode == 0:
            return "git commit: nothing staged (run `git add <files>` first)"
        r = subprocess.run(
            ["git", "commit", "-m", msg],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=15,
            stdin=subprocess.DEVNULL,
        )
    except (OSError, subprocess.SubprocessError) as err:
        return f"git commit unavailable: {err}"
    out = "\n".join(p.strip() for p in (r.stdout, r.stderr) if p and p.strip())
    if r.returncode != 0:
        return f"git commit failed:\n{out or f'exit {r.returncode}'}"
    return out or "git commit: done"


def _git_auto_msg(cwd):
    """No model here, so the commit message is built from the staged file names."""
    try:
        r = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=cwd, capture_output=True, text=True, timeout=5, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError):
        return "chore: update files"
    names = [n for n in r.stdout.split("\n") if n.strip()]
    shown = ", ".join(os.path.basename(n) for n in names[:3]) + (f" +{len(names) - 3} more" if len(names) > 3 else "")
    return f"chore: update {len(names)} file{'s' if len(names) != 1 else ''} ({shown})"


def _git_thai_words(prompt, cwd):
    """Whole-prompt Thai git words: 'commit เลย' = commit staged | 'push เลย' / 'commit push เลย' = commit staged (if any), then push.
    Never stages files. Returns text, or None when the prompt is anything else."""
    prompt = re.sub(r"[\u200b\u200c\u200d\ufeff]", "", prompt)  # zero-width chars some keyboards insert
    m = re.fullmatch(r"\s*(?:/sudd\s+)?(commit\s*push|commit|push)\s*เลย\s*", prompt, re.I)
    if not m:
        return None
    word = re.sub(r"\s+", " ", m.group(1).lower())
    try:
        has_staged = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=cwd, capture_output=True, timeout=5, stdin=subprocess.DEVNULL).returncode != 0
    except (OSError, subprocess.SubprocessError) as err:
        return f"git unavailable: {err}"
    out = []
    if has_staged:
        res = _git_commit(_git_auto_msg(cwd), cwd)
        out.append(res)
        if res.startswith("git commit failed") or "unavailable" in res:
            return res
    elif word == "commit":
        return "git commit: nothing staged (run `git add <files>` first)"
    if word != "commit":
        out.append(_git_push(None, prompt, cwd))
    return "\n".join(out)


def _mkdir(m, text, cwd):
    name = m.group("n").strip("\"'“”")
    target = os.path.abspath(os.path.join(cwd, name))
    if not name or os.path.isabs(name) or not _is_within(target, cwd):
        return f"Blocked unsafe folder path outside current folder: {name}"
    os.makedirs(target, exist_ok=True)
    return f"Created folder: {target}"


def _mv(m, text, cwd):
    src, dst = (m.group(k).strip("\"'“”") for k in ("a", "b"))
    a, b = os.path.abspath(os.path.join(cwd, src)), os.path.abspath(os.path.join(cwd, dst))
    if os.path.isabs(src) or os.path.isabs(dst) or not (_is_within(a, cwd) and _is_within(b, cwd)):
        return "Blocked unsafe path outside current folder"
    if not os.path.exists(a):
        return f"Move: not found: {src}"
    if os.path.exists(b):
        return f"Move: {dst} already exists (sudd never overwrites)"
    os.rename(a, b)
    return f"Moved: {src} -> {dst}"


W = r"[\w-]+"
Q = r"[\"“'‘]?"
# Ordered rules: first match wins. To add a chore: write a function (m, text, cwd) -> str, add a (regex, function) row.
# Group names: n = the name looked up, z = zip file, e = extension, d = days, t = tag.
CHORES = [
    (r"(?:^|\s)(?:git\s+status|เช็ค\s*git\s*status)\b", _git_status),
    (r"(?:^|\s)(?:git\s+log\s+short|git\s+log\s+ล่าสุด|ดู\s*commit\s*ล่าสุด)\b", _git_log),
    (r"(?:^|\s)(?:git\s+branch|อยู่\s*branch\s*ไหน|เช็ค\s*branch)\b", _git_branch),
    (r"(?:^|\s)(?:git\s+diff|ดู\s*git\s*diff|เช็ค\s*git\s*diff)\b", _git_diff),
    (r"^\s*git\s+push\s*$", _git_push),
    (r"(?:^|\s)(?:move|mv|ย้าย(?:โฟลเดอร์|ไฟล์)?)\s+[\"']?(?P<a>[^\s\"']+)[\"']?\s+(?:to|ไป)\s+[\"']?(?P<b>[^\s\"']+)[\"']?\s*$", _mv),
    (r"(?:^|\s)(?:new\s+folder|mkdir|สร้างโฟลเดอร์)\s+[\"']?(?P<n>[^\s\"']+)[\"']?", _mkdir),
    (r"(?:\bunzip\b|แตกไฟล์|แตก zip)\s*[\"']?(?P<z>[^\s\"']+\.zip)", _unzip),
    (r"\bzip\b|ซิป|บีบอัด", _zip),
    (r"(?:css\s*class|คลาส\s*css|class\s*name|class\s*css)\s+\.?(?P<n>" + W + ")", _find_css),
    (r"<?(?P<t>div|span|section|article|a|button|ul|li|p|img|input|form|header|footer|nav|main|h[1-6]|table)>?\s+class\s+\.?(?P<n>" + W + ")", _search(_tag)),
    (r"(?:find|หา|ค้นหา)\s*id\s+#?(?P<n>" + W + ")", _search(_id)),
    (r"(?:find|หา|ค้นหา)\s*(?:component|คอมโพเนนต์)\s+(?P<n>\w+)", _search(_component)),
    (r"(?:find|หา|ค้นหา)\s*(?:function|ฟังก์ชัน|def)\s+(?P<n>\w+)", _search(_function)),
    (r"(?:find|หา|ค้นหา)\s*(?:route|api|endpoint|url|เส้นทาง)\s+" + Q + r"(?P<n>/\S*?)" + Q + r"(?:\s|$)", _search(_route)),
    (r"(?:find|หา|ค้นหา)\s*(?:env|ตัวแปร)\s+(?P<n>\w+)", _search(_env)),
    (r"(?:who|ใคร)\s*(?:imports?|use|ใช้)\s+(?P<n>[\w./-]+)", _search(_imports)),
    (r"(?:find|หา|ค้นหา)\s*(?:event|handler|อีเวนต์)\s+(?P<n>\w+)", _search(_event)),
    (r"(?:img|image|รูป)\s+(?:without|no|missing|ไม่มี)\s*alt|alt\s*(?:ว่าง|empty|missing)", _search(_img_alt)),
    (r"(?:find|หา|ค้นหา)\s*meta\s+(?P<n>[\w:-]+)", _search(_meta)),
    (r"(?:find|หา|ค้นหา)\s*(?:package|dependency|แพ็กเกจ)\s+(?P<n>[\w@/.-]+)", _search(_package)),
    (r"(?:list|find|show|หา|แสดง)\s*(?:all\s*)?(?:todo|fixme)", _search(_todo)),
    (r"(?:find|หา|ค้นหา)\s*(?:file|ไฟล์)\s*(?:ชื่อ|named)?\s*(?P<n>\S+)", _filename),
    (r"(?:all|ทุกไฟล์|ไฟล์ทั้งหมด|list)\s*\*?\.(?P<e>\w+)\b", _ext),
    (r"(?:older than|เก่ากว่า)\s*(?P<d>\d+)|ไฟล์เก่า|old files", _older),
    (r"\b(?:recent|recently changed)|ล่าสุด", _recent),
    (r"\b(?:largest|biggest)|ใหญ่สุด|ไฟล์ใหญ่", _biggest),
    (r"กี่ไฟล์|how many files|count files", _count),
    (r"\b(?:list files|tree|ls)\b|แสดงไฟล์|โครงสร้าง", _tree),
    (r"(?:class|คลาส)\s*(?P<n>\w+)", _search(_class_def)),
    (r"(?:หาคำว่า|ค้นหาคำว่า|คำว่า|word|search|grep|ค้นหาคำ|ค้นหา|หาคำ)\s*(?P<n>.+?)(?:\s*(?:นี้|นี่|here|this|project|โปรเจกต์|อยู่ไฟล์ไหน|อยู่ที่ไหน|ที่ไหน|อยู่|where))*\s*$", _search(_word)),
]
CHORES = [(re.compile(r, re.I), fn) for r, fn in CHORES]


def local_chore(prompt, words, cwd):
    """Zero-token chores for web and file work. Returns text, or None to hand over to the lite model.
    shortcut: regex intent matching on the whole prompt, upgrade to the lite model only when a phrasing is missed (it falls through there)."""
    thai_git = _git_thai_words(prompt, cwd)
    if thai_git:
        return thai_git
    text = prompt
    for w in sorted(words, key=len, reverse=True):
        text = re.sub(re.escape(w), " ", text, flags=re.I)
    for rx, fn in CHORES:
        m = rx.search(text)
        if m:
            return fn(m, text, cwd)
    quoted = re.search(r"[\"“'‘]([^\"”'’]+)[\"”'’]", text)  # a bare "quoted text in folder" is a word search
    if quoted:
        return _capped(_grep(cwd, re.compile(re.escape(quoted.group(1)), re.I)), f"No match for '{quoted.group(1)}' under {cwd}")
    return None


# The small model may only look, so a job that changes files goes to the main model instead of being blocked with "I cannot do that".
CHANGES_FILES = re.compile(r"จัด|ย้าย|แก้|ลบ|เปลี่ยน|สร้าง|เขียน|เพิ่ม|แยก|\b(?:sort|organi[sz]e|move|rename|delete|remove|fix|edit|create|write|add|update|replace|refactor)\b", re.I)


def run_word_trigger(cfg, prompt):
    """Run a file chore with the lite model and return its reply, or None to let the main model take the prompt.
    shortcut: zip needs claude (agy and codex run read-only here), upgrade when they get a scoped write tool."""
    words = cfg.get("word_triggers") if isinstance(cfg.get("word_triggers"), list) else DEFAULT_WORD_TRIGGERS
    try:
        done = local_chore(prompt, [w for w in words if isinstance(w, str) and w], os.getcwd())
    except (OSError, zipfile.BadZipFile) as err:
        done = f"Failed: {err}"
    if done:
        record_chore()
        return done
    if CHANGES_FILES.search(prompt):
        return None
    provider = resolve_backend(cfg)
    if provider == "agy":
        model = _str_cfg(cfg, "word_trigger_model", "") or _str_cfg(cfg, "agy_translate_model", "gemini-helium-low")
        # plan mode is the read-only mode; unverified that agy -p keeps its read tools there
        res, text = _run_agy(shutil.which("agy") or "agy", model, WORD_TRIGGER_RULES_RO + "\n\n" + prompt, ("--mode", "plan"), 100)
        return text or None
    if provider == "codex":
        model = _str_cfg(cfg, "word_trigger_model", "gpt-5.6-luna")  # smallest codex model on ChatGPT accounts; auto-lite is rejected
        res = _run_cli([shutil.which("codex") or "codex", "exec", "-s", "read-only", "--skip-git-repo-check", "--ephemeral", "-m", model, "-"],
                       f"codex ({model})", stdin_text=WORD_TRIGGER_RULES_RO + "\n\n" + prompt, timeout=100)
        return res.stdout.strip() if res.returncode == 0 and res.stdout.strip() else None
    if provider != "claude":
        return None
    model = _str_cfg(cfg, "word_trigger_model", "haiku")
    res = _run_cli(
        [shutil.which("claude") or "claude", "-p", "--model", model, "--disable-slash-commands", "--strict-mcp-config",
         "--allowedTools", "Glob Grep Read Bash(zip:*) Bash(ls:*) Bash(du:*)", "--disallowedTools", "Bash(zip:* -m*)",
         "--append-system-prompt", WORD_TRIGGER_RULES],
        f"claude ({model})", stdin_text=prompt, timeout=100,
    )
    return res.stdout.strip() if res.returncode == 0 and res.stdout.strip() else None


def manage_triggers(cfg, args):
    words = cfg.get("word_triggers")
    words = list(DEFAULT_WORD_TRIGGERS if not isinstance(words, list) else words)
    action, word = (args[0] if args else "list").lower(), " ".join(args[1:]).strip()
    action = {"show": "list", "ls": "list", "remove": "rm", "del": "rm", "delete": "rm"}.get(action, action)
    if action in ("add", "rm") and not word:
        print("Usage: distill.py --trigger list|add <word>|rm <word>", file=sys.stderr)
        sys.exit(1)
    if action == "add" and word.lower() not in (w.lower() for w in words):
        words.append(word)
    elif action == "rm":
        words = [w for w in words if w.lower() != word.lower()]
    elif action not in ("list", "add"):
        print("Usage: distill.py --trigger list|add <word>|rm <word>", file=sys.stderr)
        sys.exit(1)
    if action != "list":
        cfg["word_triggers"] = words
        save_config(cfg)
    print("sudd word triggers: " + (", ".join(words) or "(none, off)"))
    if action == "list":
        print("""
Git words (type as the whole prompt, spaces optional, never start with "/"):
  commit เลย        commit the staged files
  push เลย          commit staged files (if any), then push
  commit push เลย   commit, then push
Chores (put a trigger word such as "in folder" in the sentence):
  git status | git diff | git log short | git branch | git push (exact)
  new folder X | move A to B | zip X | unzip X.zip
  find file/class/function/component/route/env/event/package/meta/css class/id | who imports X
  list todo | list files | recent | largest | how many files | older than N days | all .css | img without alt
Not available at 0 tokens: delete, overwrite, custom-message commit (use /sudd commit <msg>), worktree, branch create/delete, stash, reset, rebase.
Manage: /sudd trigger add "<word>" | /sudd trigger rm "<word>"   (do not add a word equal to a chore word such as zip)
Docs: web-suddskill/docs.html#default-triggers""")


# agy 1.5 dropped these short names; existing configs still use them
AGY_MODEL_ALIASES = {"flash-lite": "gemini-helium-low", "flash": "gemini-helium-medium"}


def _run_agy(agy_bin, model, prompt, extra=(), timeout=60):
    """Return (process, reply). stream-json keeps the prompt on stdin; `agy -p` only takes it as an argument."""
    res = _run_cli(
        [agy_bin, "--model", AGY_MODEL_ALIASES.get(model, model), "--disable-slash-commands", *extra,
         "--input-format", "stream-json", "--output-format", "stream-json"],
        f"agy ({model})",
        stdin_text=json.dumps({"event": "user", "message": {"role": "user", "content": prompt}}) + "\n",
        timeout=timeout,
    )
    for line in res.stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("event") == "result":
            result = event.get("result") or {}
            if result.get("status") == "SUCCESS":
                return res, (result.get("response") or "").strip()
    return res, ""


def _raise_cli_error(stderr, fallback_msg, label):
    err = (stderr or "").strip()
    low = err.lower()
    if any(k in low for k in ("429", "resource_exhausted", "quota", "rate_limit", "rate limit", "insufficient_quota")):
        raise RuntimeError(
            f"[QUOTA] API quota exceeded / ใช้ API เต็มโควต้าแล้ว (HTTP 429) for {label}. "
            "Wait, switch model in ~/.sudd/config.json, or run /sudd provider auto."
        )
    raise RuntimeError(err or fallback_msg)


def _detect_openrouter_is_free_tier(api_base, api_key):
    """Return True if OpenRouter key is on free tier (cached 10 min by key hash)."""
    key_hash = hashlib.sha256(api_key.encode("utf-8")).hexdigest()[:16]
    cache = {}
    try:
        with open(OPENROUTER_TIER_CACHE_PATH, encoding="utf-8") as fh:
            loaded = json.load(fh)
            if isinstance(loaded, dict):
                cache = loaded
    except (OSError, ValueError):
        cache = {}
    entry = cache.get(key_hash)
    if isinstance(entry, dict):
        try:
            if time.time() - float(entry.get("ts", 0)) < OPENROUTER_TIER_TTL_SECONDS:
                return bool(entry.get("is_free_tier", True))
        except (TypeError, ValueError):
            pass
    try:
        safe_base = validate_api_base(api_base)
        url = safe_base.rstrip("/") + "/auth/key"
        req = urllib.request.Request(
            url,
            headers={"Authorization": f"Bearer {api_key}"},
            method="GET",
        )
        with urllib.request.build_opener(_NoRedirect).open(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        is_free = (data.get("data") or {}).get("is_free_tier")
        if isinstance(is_free, bool):
            try:
                with _sudd_lock():
                    latest = {}
                    try:
                        with open(OPENROUTER_TIER_CACHE_PATH, encoding="utf-8") as fh:
                            loaded = json.load(fh)
                            if isinstance(loaded, dict):
                                latest = loaded
                    except (OSError, ValueError):
                        latest = {}
                    latest[key_hash] = {"is_free_tier": is_free, "ts": time.time()}
                    _atomic_write_json(OPENROUTER_TIER_CACHE_PATH, latest)
                    _chmod_600(OPENROUTER_TIER_CACHE_PATH)
            except OSError:
                pass
            return is_free
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError, RuntimeError):
        pass
    return True


def _resolve_openrouter_model(cfg, api_base, api_key, custom_host):
    """Pick OpenRouter model: explicit override > auto-detected free/paid tier."""
    explicit = os.environ.get("SUDD_MODEL") or _str_cfg(cfg, "translate_model", "")
    if explicit and explicit.lower() != "auto":
        return explicit
    configured = _str_cfg(cfg, "openrouter_translate_model", "")
    if configured and configured.lower() != "auto":
        return configured
    if custom_host:
        return OPENROUTER_FREE_MODEL
    if _detect_openrouter_is_free_tier(api_base, api_key):
        return OPENROUTER_FREE_MODEL
    return _str_cfg(cfg, "openrouter_paid_model", "") or OPENROUTER_PAID_MODEL


def invoke_lite_model(cfg, prompt, provider_override=None):
    provider = resolve_backend(cfg, provider_override)

    if provider == "agy":
        model = _str_cfg(cfg, "translate_model", "") or _str_cfg(cfg, "agy_translate_model", "gemini-helium-low")
        model = AGY_MODEL_ALIASES.get(model, model)  # a config written by an older install still says flash-lite
        agy_bin = shutil.which("agy") or "agy"
        res, text = _run_agy(agy_bin, model, prompt)
        if text:
            return text, f"agy/{model}"
        fallback = _str_cfg(cfg, "agy_fallback_model", "gemini-helium-medium")
        if fallback and fallback != model:
            res_fb, text = _run_agy(agy_bin, fallback, prompt)
            if text:
                return text, f"agy/{fallback}"
        _raise_cli_error(res.stderr, f"Failed to invoke agy ({model}).", f"agy ({model})")

    if provider == "gemini-cli":
        model = _str_cfg(cfg, "translate_model", "") or _str_cfg(cfg, "gemini_translate_model", "gemini-3.5-flash-lite")
        if model == "flash-lite":
            model = "gemini-3.5-flash-lite"
        gem_bin = shutil.which("gemini") or "gemini"
        res = _run_cli([gem_bin, "-m", model, "-p", ""], f"gemini CLI ({model})", stdin_text=prompt)
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip(), f"gemini/{model}"
        _raise_cli_error(res.stderr, f"Failed to invoke gemini CLI ({model}).", f"gemini CLI ({model})")

    if provider == "claude":
        model = _str_cfg(cfg, "translate_model", "") or _str_cfg(cfg, "claude_translate_model", "haiku")
        env_haiku = os.environ.get("ANTHROPIC_DEFAULT_HAIKU_MODEL", "").strip()
        if env_haiku and os.environ.get("ANTHROPIC_BASE_URL") and model == "haiku":
            model = env_haiku
        claude_bin = shutil.which("claude") or "claude"
        res = _run_cli(
            [claude_bin, "-p", "--model", model, "--disable-slash-commands", "--tools", "", "--strict-mcp-config"],
            f"claude ({model})",
            stdin_text=prompt,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip(), model
        _raise_cli_error(res.stderr, f"Failed to invoke claude ({model}).", f"claude ({model})")

    if provider == "qwen-cli":
        model = _str_cfg(cfg, "translate_model", "") or _str_cfg(cfg, "qwen_translate_model", "qwen3.8-flash")
        qwen_bin = shutil.which("qwen") or "qwen"
        res = _run_cli([qwen_bin, "-m", model, "-p", ""], f"qwen CLI ({model})", stdin_text=prompt)
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip(), f"qwen-cli/{model}"
        _raise_cli_error(res.stderr, f"Failed to invoke qwen CLI ({model}).", f"qwen CLI ({model})")

    if provider == "dsh-cli":
        model = _str_cfg(cfg, "translate_model", "") or _str_cfg(cfg, "dsh_translate_model", "deepseek-chat")
        dsh_bin = shutil.which("dsh") or "dsh"
        try:
            res = _run_cli([dsh_bin, "--profile", "headless", prompt], f"DeepSeek Harness (dsh/{model})")
        except RuntimeError as cli_err:
            ds_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
            if ds_key:
                out = call_openai_compat(PROVIDER_PRESETS["deepseek"]["api_base"], ds_key, model, prompt)
                return out, f"deepseek/{model}"
            raise cli_err
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip(), f"dsh/{model}"
        ds_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
        if ds_key:
            out = call_openai_compat(PROVIDER_PRESETS["deepseek"]["api_base"], ds_key, model, prompt)
            return out, f"deepseek/{model}"
        _raise_cli_error(res.stderr, "Failed to invoke DeepSeek Harness (dsh).", f"DeepSeek Harness (dsh/{model})")

    if provider in ("cloudflare", "workers-ai"):
        account_id = (
            os.environ.get("CLOUDFLARE_ACCOUNT_ID")
            or _str_cfg(cfg, "cloudflare_account_id", "")
        )
        if not account_id:
            raise RuntimeError(
                "Missing Cloudflare Account ID. Set CLOUDFLARE_ACCOUNT_ID (or cloudflare_account_id in ~/.sudd/config.json)."
            )
        gateway_id = (
            os.environ.get("CLOUDFLARE_GATEWAY_ID")
            or _str_cfg(cfg, "cloudflare_gateway_id", "")
        )
        default_cf_base = (
            f"https://gateway.ai.cloudflare.com/v1/{account_id}/{gateway_id}/compat"
            if gateway_id
            else f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1"
        )
        api_base = os.environ.get("SUDD_API_BASE") or _str_cfg(cfg, "api_base", "") or default_cf_base
        cf_host = (urllib.parse.urlparse(default_cf_base).hostname or "").lower()
        active_host = (urllib.parse.urlparse(api_base).hostname or "").lower()
        custom_host = bool(cf_host and active_host and active_host != cf_host)
        api_key = os.environ.get("SUDD_API_KEY") or (
            "" if custom_host else os.environ.get("CLOUDFLARE_API_TOKEN", "")
        )
        if not api_key:
            raise RuntimeError(
                "Missing Cloudflare API token. Set CLOUDFLARE_API_TOKEN (or SUDD_API_KEY)."
            )
        model = (
            os.environ.get("SUDD_MODEL")
            or _str_cfg(cfg, "translate_model", "")
            or _str_cfg(cfg, "cloudflare_translate_model", "@cf/meta/llama-3.1-8b-instruct")
        )
        return call_openai_compat(api_base, api_key, model, prompt), model

    if provider in ("vertex", "vertexai"):
        project = (
            os.environ.get("VERTEX_PROJECT")
            or os.environ.get("GOOGLE_CLOUD_PROJECT")
            or _str_cfg(cfg, "vertex_project", "")
        )
        location = (
            os.environ.get("VERTEX_LOCATION")
            or os.environ.get("GOOGLE_CLOUD_LOCATION")
            or _str_cfg(cfg, "vertex_location", "us-central1")
        )
        if not project:
            raise RuntimeError("Missing Vertex AI project. Set VERTEX_PROJECT or GOOGLE_CLOUD_PROJECT (or vertex_project in ~/.sudd/config.json).")
        prefix = "" if location == "global" else f"{location}-"
        default_base = f"https://{prefix}aiplatform.googleapis.com/v1beta1/projects/{project}/locations/{location}/endpoints/openapi"
        api_base = os.environ.get("SUDD_API_BASE") or _str_cfg(cfg, "api_base", "") or default_base
        host = urllib.parse.urlparse(api_base).hostname or ""
        custom_host = not re.fullmatch(r"(?:[a-z0-9-]+-)?aiplatform\.googleapis\.com", host)
        api_key = os.environ.get("SUDD_API_KEY", "")
        if custom_host and not api_key:
            raise RuntimeError("Custom api_base host for Vertex AI: set SUDD_API_KEY; Google tokens are not sent there.")
        api_key = api_key or os.environ.get("VERTEX_API_KEY") or os.environ.get("GOOGLE_ACCESS_TOKEN", "")
        if not api_key:
            gcloud_bin = shutil.which("gcloud")
            if gcloud_bin:
                try:
                    tok = subprocess.run(
                        [gcloud_bin, "auth", "print-access-token"],
                        capture_output=True,
                        text=True,
                        timeout=15,
                    )
                    if tok.returncode == 0:
                        api_key = tok.stdout.strip()
                except subprocess.TimeoutExpired as err:
                    raise RuntimeError("Timed out waiting for gcloud auth token.") from err
        if not api_key:
            raise RuntimeError("Missing Vertex AI credentials. Run 'gcloud auth login' or set VERTEX_API_KEY / GOOGLE_ACCESS_TOKEN.")
        model = (
            os.environ.get("SUDD_MODEL")
            or _str_cfg(cfg, "translate_model", "")
            or _str_cfg(cfg, "vertex_translate_model", "google/gemini-3.5-flash-lite")
        )
        return call_openai_compat(api_base, api_key, model, prompt), model

    preset = PROVIDER_PRESETS.get(provider)
    if not preset:
        raise RuntimeError(f"Unknown provider: {provider}")

    local_base = os.environ.get("LOCAL_LLM_BASE") if provider in ("local", "ollama", "lmstudio") else ""
    api_base = (
        os.environ.get("SUDD_API_BASE")
        or local_base
        or _str_cfg(cfg, "api_base", "")
        or preset["api_base"]
    )
    if not api_base:
        raise RuntimeError(f"Missing api_base for provider '{provider}'. Set SUDD_API_BASE or api_base in ~/.sudd/config.json.")

    preset_host = (urllib.parse.urlparse(preset["api_base"]).hostname or "").lower()
    active_host = (urllib.parse.urlparse(api_base).hostname or "").lower()
    custom_host = bool(preset_host and active_host and active_host != preset_host)

    api_key_env = _str_cfg(cfg, "api_key_env", "") or preset["api_key_env"]
    api_key = os.environ.get("SUDD_API_KEY") or (
        "" if custom_host else os.environ.get(api_key_env, "")
    )
    if not api_key and not custom_host and provider in ("google", "aistudio"):
        api_key = os.environ.get("GOOGLE_API_KEY", "")
    if not api_key and preset.get("no_auth_required"):
        api_key = "local-llm"
    if not api_key:
        if custom_host:
            raise RuntimeError(
                f"Custom api_base host '{active_host}' does not match preset host '{preset_host}'. "
                "Set SUDD_API_KEY explicitly instead of sending a preset key."
            )
        raise RuntimeError(
            f"Missing API key for {preset['label']}. Set {api_key_env} (or SUDD_API_KEY)."
        )

    if provider == "openrouter":
        model = _resolve_openrouter_model(cfg, api_base, api_key, custom_host)
        try:
            output = call_openai_compat(api_base, api_key, model, prompt)
            return output, model
        except RuntimeError as err:
            if "[BILLING]" in str(err) and model != OPENROUTER_FREE_MODEL and not custom_host:
                output = call_openai_compat(api_base, api_key, OPENROUTER_FREE_MODEL, prompt)
                return output, OPENROUTER_FREE_MODEL
            raise

    model = (
        os.environ.get("SUDD_MODEL")
        or _str_cfg(cfg, "translate_model", "")
        or _str_cfg(cfg, preset["model_key"], "")
        or preset["default_model"]
    )
    output = call_openai_compat(api_base, api_key, model, prompt)
    return output, model


def fetch_latest_version():
    """Check latest published version from PyPI or npm (best-effort)."""
    for url, key in (
        ("https://pypi.org/pypi/sudd-skill/json", "pypi"),
        ("https://registry.npmjs.org/sudd-skill/latest", "npm"),
    ):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "sudd-updater"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                ver = data["info"]["version"] if key == "pypi" else data.get("version")
                if ver:
                    return ver, key
        except Exception:
            continue
    return None, None


def _parse_ver(v):
    m = re.match(r"^v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?", str(v or "").strip())
    if not m:
        return (0, 0, 0, 0, "")
    major, minor, patch = int(m.group(1)), int(m.group(2)), int(m.group(3))
    pre = m.group(4) or ""
    is_final = 1 if not pre else 0
    return (major, minor, patch, is_final, pre)


def run_self_update(check_only=False):
    latest, source = fetch_latest_version()
    if latest:
        has_newer = _parse_ver(latest) > _parse_ver(SUDD_VERSION)
        status = (
            f"update available ({SUDD_VERSION} → {latest} on {source})"
            if has_newer
            else f"up to date (published: {latest} on {source})"
        )
        print(f"sudd v{SUDD_VERSION} | {status}")
        if check_only or not has_newer:
            return
    elif check_only:
        print(f"sudd v{SUDD_VERSION} | Could not reach npm/PyPI.")
        return

    print("Updating sudd skills (keeping ~/.sudd/config.json & stats intact)...")
    if shutil.which("npx"):
        cmd = [shutil.which("npx"), "--yes", "sudd-skill@latest", "--yes"]
    elif shutil.which("uvx"):
        cmd = [shutil.which("uvx"), "--from", "sudd-skill", "sudd-install", "--yes"]
    elif shutil.which("pip3") or shutil.which("pip"):
        pip_bin = shutil.which("pip3") or shutil.which("pip")
        try:
            subprocess.run([pip_bin, "install", "--upgrade", "sudd-skill"], check=True)
        except subprocess.CalledProcessError as err:
            print(
                f"pip upgrade failed (exit {err.returncode}). If using Homebrew/PEP 668 Python, run: "
                "uvx --refresh --from sudd-skill sudd-install --yes",
                file=sys.stderr,
            )
            sys.exit(1)
        inst = shutil.which("sudd-install")
        cmd = [inst, "--yes"] if inst else [sys.executable, "-m", "sudd_skill.install", "--yes"]
    elif shutil.which("curl") and shutil.which("bash"):
        cmd = [
            "bash",
            "-c",
            "set -o pipefail; curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash -s -- --yes",
        ]
    else:
        print("No supported updater found (npx, uvx, pip, curl). Run: npx sudd-skill@latest", file=sys.stderr)
        sys.exit(1)

    res = subprocess.run(cmd)
    sys.exit(res.returncode)


def _home_blocked():
    """True when a CLI sandbox (agy) forbids reading ~/.sudd: then settings and stats would look empty, not missing."""
    try:
        os.listdir(SUDD_DIR)
    except PermissionError:
        return True
    except OSError:
        return False
    return False


def _read_diff_input(git_args):
    """Read diff from piped stdin, or fall back to a read-only git command."""
    if not sys.stdin.isatty():
        data = sys.stdin.read().strip()
        if data:
            return data
    r = subprocess.run(
        ["git"] + git_args,
        capture_output=True,
        text=True,
        timeout=15,
        stdin=subprocess.DEVNULL,
    )
    if r.returncode != 0:
        raise RuntimeError((r.stderr or "").strip() or f"git {' '.join(git_args)} failed")
    return (r.stdout or "").strip()


def _compress_safety_check(original, compressed):
    """Return list of warnings if critical rules, paths, or code blocks were dropped."""
    warnings = []
    orig_fences = original.count("```")
    comp_fences = compressed.count("```")
    if orig_fences != comp_fences:
        warnings.append(f"code-fence count changed ({orig_fences} -> {comp_fences})")
    must_tokens = re.findall(r"(?im)^\s*[-*]?\s*.*\b(?:NEVER|DO NOT|DON'T|MUST NOT|STRICT)\b.*$", original)
    comp_lower = compressed.lower()
    for line in must_tokens:
        # Check if at least one distinctive keyword/path remains
        anchors = re.findall(r"`([^`]+)`|([~./][\w./-]{3,})", line)
        for a, b in anchors:
            token = (a or b).strip()
            if token and token.lower() not in comp_lower:
                warnings.append(f"missing rule anchor: {token}")
                break
    return warnings


def _handle_commit(cfg, args):
    dry_run = "--dry-run" in args
    provider_override = None
    try:
        diff = _read_diff_input(["diff", "--staged"])
    except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
        print(f"Error reading staged diff: {exc}", file=sys.stderr)
        sys.exit(1)
    if not diff:
        print("No staged diff found (stage changes or pipe a diff on stdin).", file=sys.stderr)
        sys.exit(1)
    meta = (
        "Write ONE single-line Conventional Commit message (max 72 chars) for the diff below.\n"
        "Format: type(scope): concise summary\n"
        "Rules: Output ONLY the single line. No markdown fences, no body, no quotes, no explanation.\n\n"
        f"Diff:\n{diff[:12000]}"
    )
    if dry_run:
        print(meta)
        return
    msg, model = invoke_lite_model(cfg, meta, provider_override)
    first_line = msg.strip().splitlines()[0].strip() if msg.strip() else ""
    print(first_line)
    print(f"⚡ sudd [commit] {model} (1-line)")


def _handle_review(cfg, args):
    dry_run = "--dry-run" in args
    provider_override = None
    try:
        diff = _read_diff_input(["diff"])
    except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
        print(f"Error reading diff: {exc}", file=sys.stderr)
        sys.exit(1)
    if not diff:
        print("No diff found (modify files or pipe code/diff on stdin).", file=sys.stderr)
        sys.exit(1)
    meta = (
        "Review the diff below for real bugs, security issues, regressions, and edge cases.\n"
        "Strict format: ONE line per finding: `file:line [high|med|low] issue -> fix`\n"
        "Rules: No greeting, no praise, no summary, no markdown headers. "
        "If no issues found, output: `OK: no issues found`.\n\n"
        f"Diff:\n{diff[:16000]}"
    )
    if dry_run:
        print(meta)
        return
    out, model = invoke_lite_model(cfg, meta, provider_override)
    print(out.strip())
    print(f"⚡ sudd [review] {model} (terse)")


def _handle_compress(cfg, args):
    import difflib

    apply_write = "--apply" in args
    dry_run = "--dry-run" in args
    paths = [a for a in args if not a.startswith("-")]
    if not paths:
        print("Usage: distill.py --compress <file> [--apply] [--dry-run]", file=sys.stderr)
        sys.exit(1)
    target = os.path.expanduser(paths[0])
    if not os.path.isfile(target):
        print(f"File not found: {target}", file=sys.stderr)
        sys.exit(1)
    with open(target, encoding="utf-8") as f:
        original = f.read()
    if not original.strip():
        print("File is empty; nothing to compress.", file=sys.stderr)
        sys.exit(1)
    meta = (
        "Compress the Markdown instruction/context file below to save input tokens while keeping 100% of its rules.\n"
        "Strict Rules:\n"
        "- Remove filler, repetition, and wordy phrasing.\n"
        "- NEVER drop rules, prohibitions (NEVER/DO NOT/MUST), file paths, commands, regexes, env vars, or code blocks.\n"
        "- Output ONLY the compressed file content (no intro, no outer markdown fences).\n\n"
        f"File:\n{original}"
    )
    if dry_run:
        print(meta)
        return
    compressed, model = invoke_lite_model(cfg, meta, None)
    compressed = compressed.rstrip() + "\n"
    orig_tok = estimate_tokens(original)
    comp_tok = estimate_tokens(compressed)
    pct = round((orig_tok - comp_tok) * 100 / orig_tok) if orig_tok else 0
    warnings = _compress_safety_check(original, compressed)
    diff_lines = list(
        difflib.unified_diff(
            original.splitlines(True),
            compressed.splitlines(True),
            fromfile=f"{target} (before)",
            tofile=f"{target} (after)",
        )
    )
    if diff_lines:
        print("".join(diff_lines))
    else:
        print("(no changes)")
    print(f"⚡ sudd [compress] ~{orig_tok}->{comp_tok} tokens ({pct}% saved) • {model}")
    if warnings:
        print("WARNING: safety check flagged possible dropped rules:")
        for w in warnings:
            print(f"  - {w}")
    if apply_write:
        bak_path = target + ".bak-sudd"
        with open(bak_path, "w", encoding="utf-8") as f:
            f.write(original)
        with open(target, "w", encoding="utf-8") as f:
            f.write(compressed)
        print(f"Applied to {target} (backup saved: {bak_path})")
    else:
        print("Dry-run only (no file modified). Re-run with --apply to write (creates .bak-sudd backup).")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    args = sys.argv[1:]
    if not args and sys.stdin.isatty():
        show_help()
        return
    if args and args[0] in ("-h", "--help"):
        show_help()
        return
    if args and args[0] in ("-v", "--version"):
        print(f"sudd v{SUDD_VERSION}")
        return
    if args and args[0] == "--update":
        run_self_update(check_only="--check" in args[1:])
        return
    if args and args[0] == "--statusline" and len(args) == 1 and _home_blocked():
        print("sudd: stats hidden by this CLI's sandbox (run /sudd usage in a normal terminal)")  # one line: it ends every reply
        return
    if args and args[0] in ("-s", "--stats", "--status", "-log", "--log") and _home_blocked():
        print(f"sudd cannot read {SUDD_DIR}: this CLI's sandbox blocks your home folder, so settings and stats would show as empty.\n"
              f"Run `python3 {os.path.abspath(__file__)} --status --plain` in a normal terminal, or allow {SUDD_DIR} in the CLI's sandbox settings.")
        return
    if args and args[0] in ("-s", "--stats"):
        scope = "all"
        as_json = "--json" in args[1:]
        if len(args) > 1 and args[1] in ("today", "yesterday"):
            show_day(args[1])
            return
        if as_json and "--by-cli" in args[1:]:
            entries, stats = load_history_entries(), load_stats()
            print(json.dumps({"level": load_config().get("level", "L1"), "days": {d: _by_cli(entries, stats, int(d)) for d in ("1", "7", "14", "30")}}, ensure_ascii=False))
            return
        if len(args) > 1 and args[1].isdecimal():
            show_status("stats", period=args[1])
            return
        for a in args[1:]:
            norm = {"week": "weekly", "month": "monthly", "day": "daily"}.get(a, a)
            if norm in ("daily", "weekly", "monthly"):
                scope = norm
        show_stats(scope=scope, as_json=as_json)
        return
    if args and args[0] == "--commands":
        show_commands(full=args[1:2] == ["all"])
        return
    if args and args[0] == "--status":
        show_status(args[1] if len(args) > 1 else "all", period=args[2] if len(args) > 2 else "all")
        return
    if args and args[0] in ("-log", "--log"):
        show_log()
        return
    if args and args[0] == "--reset":
        what = args[1].lower() if len(args) == 2 else ""
        if what == "all":
            reset_stats()
        elif re.fullmatch(r"[1-9][0-9]{0,3}", what):
            reset_stats(int(what))
        else:  # clearing is never the default: a bare or mistyped command only shows the choices
            print(RESET_HELP)
        return
    if args and args[0] == "--hook" and len(args) > 1 and args[1] in ("on", "off"):
        toggle_hook(args[1] == "on")
        return
    if args and args[0] == "--statusline" and len(args) > 1 and args[1] in ("on", "off"):
        toggle_statusline(args[1] == "on")
        return
    if args and args[0] == "--statusline":
        show_statusline()
        return

    cfg = load_config()

    if args and args[0] == "--trigger":
        manage_triggers(cfg, args[1:])
        return

    if args and args[0] == "--word-trigger":
        try:
            reply = run_word_trigger(cfg, sys.stdin.read())
        except RuntimeError:
            reply = None
        if reply:
            print(reply)
        else:
            sys.exit(1)
        return

    if args and args[0] == "--commit":
        _handle_commit(cfg, args[1:])
        return

    if args and args[0] == "--review":
        _handle_review(cfg, args[1:])
        return

    if args and args[0] == "--compress":
        _handle_compress(cfg, args[1:])
        return

    if args and args[0] == "--min-chars":
        if len(args) < 2 or not args[1].isdigit():
            print("Usage: distill.py --min-chars <integer >= 0>", file=sys.stderr)
            sys.exit(1)
        cfg["min_chars"] = int(args[1])
        save_config(cfg)
        print(f"sudd min_chars: {cfg['min_chars']} (0 = disabled)")
        return

    if args and args[0] == "--en-output":
        if len(args) < 2 or args[1].lower() not in ("on", "off", "true", "false"):
            print("Usage: distill.py --en-output on|off", file=sys.stderr)
            sys.exit(1)
        cfg["en_output_directive"] = args[1].lower() in ("on", "true")
        save_config(cfg)
        print(f"sudd en_output_directive: {'ON (L1-L3)' if cfg['en_output_directive'] else 'OFF'}")
        return

    if args and args[0] == "--latin-detect":
        if len(args) < 2 or args[1].lower() not in ("on", "off", "true", "false"):
            print("Usage: distill.py --latin-detect on|off", file=sys.stderr)
            sys.exit(1)
        cfg["latin_detect"] = args[1].lower() in ("on", "true")
        save_config(cfg)
        print(f"sudd latin_detect: {'ON (opt-in heuristic)' if cfg['latin_detect'] else 'OFF'}")
        return

    if args and args[0] == "--output":
        if len(args) < 2 or args[1].lower() not in ("on", "off", "true", "false"):
            print("Usage: distill.py --output on|off", file=sys.stderr)
            sys.exit(1)
        enabled = args[1].lower() in ("on", "true")
        cfg["output_translate"] = enabled
        save_config(cfg)
        state = "ON (EN → literal native via lite model)" if enabled else "OFF"
        print(f"sudd Phase 2 output_translate: {state}")
        return

    if args and args[0] == "--show":
        if len(args) < 2 or args[1].lower() not in ("on", "off", "true", "false"):
            print("Usage: distill.py --show on|off", file=sys.stderr)
            sys.exit(1)
        cfg["show_distilled"] = args[1].lower() in ("on", "true")
        save_config(cfg)
        print("sudd show_distilled: " + ("ON. Claude Code: the hook shows the English version from the small model, no extra cost. Other CLIs: the main model prints it, which costs extra OUTPUT tokens at that model's output price (differs by provider and model). Keep off unless you use a large model or want to check." if cfg["show_distilled"] else "OFF (status bar only; recommended)"))
        return

    if args and args[0] == "--output-level":
        if len(args) < 2:
            print("Usage: distill.py --output-level <L0|L1|L2|L3>", file=sys.stderr)
            sys.exit(1)
        out_lvl = args[1].strip().upper()
        if out_lvl not in OUTPUT_LEVEL_DIRECTIVES:
            print("Invalid output level. Use L0, L1, L2, or L3.", file=sys.stderr)
            sys.exit(1)
        cfg["output_level"] = out_lvl
        save_config(cfg)
        print(f"sudd output_level: {out_lvl}")
        return

    if args and args[0] == "--output-lang":
        if len(args) < 2:
            print("Usage: distill.py --output-lang <auto|th|zh|ja|ko|...>", file=sys.stderr)
            sys.exit(1)
        cfg["output_lang"] = args[1].strip().lower()
        save_config(cfg)
        print(f"sudd output_lang: {cfg['output_lang']}")
        return

    provider_override = None
    explicit_level = None
    translate_out = False
    out_lang = None
    dry_run = False
    force = False
    swarm_mode = False
    remaining = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--swarm":
            swarm_mode = True
            i += 1
        elif a == "--provider":
            if i + 1 >= len(args):
                print("Missing value for --provider", file=sys.stderr)
                sys.exit(1)
            provider_override = args[i + 1]
            i += 2
        elif a.startswith("--provider="):
            provider_override = a.split("=", 1)[1].strip()
            if not provider_override:
                print("Missing value for --provider=", file=sys.stderr)
                sys.exit(1)
            i += 1
        elif a == "--level":
            if i + 1 >= len(args):
                print("Missing value for --level", file=sys.stderr)
                sys.exit(1)
            explicit_level = args[i + 1].strip().upper()
            i += 2
        elif a.startswith("--level="):
            explicit_level = a.split("=", 1)[1].strip().upper()
            i += 1
        elif a in ("--translate-out", "-to"):
            translate_out = True
            i += 1
        elif a == "--dry-run":
            dry_run = True
            i += 1
        elif a == "--force":
            force = True
            i += 1
        elif a == "--lang":
            if i + 1 >= len(args):
                print("Missing value for --lang", file=sys.stderr)
                sys.exit(1)
            out_lang = args[i + 1]
            i += 2
        elif a.startswith("--lang="):
            out_lang = a.split("=", 1)[1].strip()
            if not out_lang:
                print("Missing value for --lang=", file=sys.stderr)
                sys.exit(1)
            i += 1
        else:
            remaining.append(a)
            i += 1

    if translate_out:
        raw_en = " ".join(remaining).strip()
        if not raw_en and not sys.stdin.isatty():
            raw_en = sys.stdin.read().strip()
        if not raw_en:
            print("Usage: distill.py --translate-out [--lang th] '<english_response>'", file=sys.stderr)
            sys.exit(1)
        if os.environ.get("SUDD_SUBPROCESS") == "1":
            print(raw_en)
            return
        lang_code = (out_lang or _str_cfg(cfg, "output_lang", "th")).lower()
        if lang_code == "auto":
            src_lang = _str_cfg(cfg, "source_lang", "auto")
            lang_code = "th" if src_lang in ("auto", "th") else src_lang
        lang_label = LANG_NAMES.get(lang_code, lang_code)
        meta = f"""Translate the following technical English response into {lang_label} literally and completely.
Strict Rules:
- Translate ONLY; DO NOT summarize, shorten, condense, or omit any detail, step, warning, or explanation.
- Keep all code blocks, inline code, file paths, CLI commands, URLs, and identifiers completely unchanged.
- Preserve exact Markdown structure (headings, lists, tables, bold/italic).
- Output ONLY the translated response (no intro, no extra commentary).

English Response:
{raw_en}"""
        if dry_run:
            print(meta)
            return
        try:
            translated, model = invoke_lite_model(cfg, meta, provider_override)
            raw_tok, out_tok, saved_tok, saved_pct = record_stats_safe(
                raw_en, translated, f"OUT:{lang_code}", model, entry_type="output"
            )
            print(translated)
            print(
                f"⚡ sudd [output→{lang_code}] literal • ~{saved_tok} primary-model tokens saved "
                f"(~{out_tok}→{raw_tok} EN) • {model} (no summary)"
            )
        except Exception as exc:
            print(str(exc), file=sys.stderr)
            sys.exit(1)
        return

    level = (explicit_level or _str_cfg(cfg, "level", "L1")).upper()
    if explicit_level and level not in LEVEL_PROMPTS_EN:
        print(f"Invalid --level '{explicit_level}'. Use L0, L1, L2, or L3.", file=sys.stderr)
        sys.exit(1)
    target_lang = _str_cfg(cfg, "target_lang", "en").lower()
    # Positional level syntax: `distill.py L1 "<prompt>"` (only when exactly 2 args so `L1 cache miss ...` isn't eaten)
    if not explicit_level and len(remaining) == 2 and remaining[0].upper() in LEVEL_PROMPTS_EN:
        level = remaining[0].upper()
        remaining = remaining[1:]

    raw_text = " ".join(remaining).strip()
    if not raw_text and not sys.stdin.isatty():
        raw_text = sys.stdin.read().strip()

    if not raw_text:
        show_help()
        sys.exit(1)

    if os.environ.get("SUDD_SUBPROCESS") == "1":
        print(raw_text)
        return

    if os.environ.get("SUDD_SWARM_WORKER") == "1" and not swarm_mode and not force and not explicit_level and raw_text.isascii():
        print(raw_text)
        return

    min_chars = int(cfg.get("min_chars", 0) or 0)
    if not force and not dry_run and not explicit_level and min_chars > 0 and len(raw_text) < min_chars:
        print(raw_text)
        print(f"⚡ sudd [skip] below min_chars ({len(raw_text)}<{min_chars})")
        return

    latin_opt_in = str(cfg.get("latin_detect", False)).lower() in ("true", "on", "1")
    is_latin_other = latin_opt_in and looks_latin_non_en(raw_text)
    if not force and not dry_run and not explicit_level and raw_text.isascii() and not is_latin_other and estimate_tokens(raw_text) < 20:
        print(raw_text)
        print(f"⚡ sudd [skip] already short EN (~{estimate_tokens(raw_text)} tokens)")
        return

    prompts = LEVEL_PROMPTS_SAME if target_lang == "same" else LEVEL_PROMPTS_EN
    rule = prompts.get(level, prompts["L1"])
    out_rule = (
        "Output ONLY the final compressed prompt in the original language"
        if target_lang == "same"
        else "Output ONLY the final English prompt"
    )
    output_translate = str(cfg.get("output_translate", False)).lower() in ("true", "on")
    output_level = _str_cfg(cfg, "output_level", "L1").upper()
    if output_level not in OUTPUT_LEVEL_DIRECTIVES:
        output_level = "L1"

    if output_translate:
        reply_constraint = "Respond strictly in English (EN) for output translation."
    elif target_lang == "same":
        reply_constraint = "Respond in the user's original input language."
    else:
        in_lang = detect_input_lang(raw_text)
        reply_constraint = f"Respond strictly in {in_lang}."

    reply_constraint += " " + OUTPUT_LEVEL_DIRECTIVES[output_level]

    if swarm_mode:
        meta = f"""Distill this goal ONCE into a compact English multi-agent swarm brief for parallel workers.
Strict Rules:
- Output ONLY the brief (no intro, no markdown fences).
- Use exact sections:
  Goal: <1 line>
  Scope: <files/modules/roles to split across workers>
  Constraints: No git commands; preserve existing UI/colors/styles; keep SUDD_SWARM_WORKER=1 on workers so English briefs are not re-distilled.
  Verification: <exact check/test command or criterion>
- Keep every image tag/path ([Image #n], file paths) intact.

Input:
{raw_text}"""
    else:
        meta = f"""{rule}
Strict Rules:
- {out_rule} (no intro, no markdown fences).
- Keep every image tag/path ([Image #n], file paths) anchored to its exact step.
- Remove greetings, politeness, honorifics, hedging and repetition. Never add steps, causes, checks, tests or requirements the input does not state.
- Never make the output longer than needed: one short request stays one short line.
- Only when the input itself holds several separate tasks (split by ',' or '.'), list them as numbered steps.

Input:
{raw_text}"""

    if dry_run:
        print(meta)
        return

    try:
        distilled, model = invoke_lite_model(cfg, meta, provider_override)
        if os.environ.get("SUDD_PRESEND") == "1":  # pasted into a chat box: only the reply language matters, and it counts in the size shown
            if target_lang != "same":
                distilled += f"\n(Reply in {detect_input_lang(raw_text)}{'' if output_level == 'L0' else ', concisely'}.)"
        elif not swarm_mode:  # fixed text is added here: the small model neither spends output tokens on it nor rewords it
            distilled += f"\nConstraints: {reply_constraint}"
        raw_tok, out_tok, _, _ = record_stats_safe(raw_text, distilled, level, model, entry_type="input")
        print(distilled)
        if swarm_mode:  # stdout holds the brief alone, so a script can hand it to the workers as it is
            print(format_savings(raw_tok, out_tok, level, model), file=sys.stderr)
            return
        # the reply note costs ~12 input tokens; echoing the English version costs more output tokens on the (expensive) main model
        # in the Claude Code hook the hook itself shows the English version (systemMessage), so the main model never has to
        shown = str(cfg.get("show_distilled", False)).lower() in ("true", "on") and os.environ.get("SUDD_HOOK") != "1"
        print("Reply note: print the English version above your answer." if shown else "Reply note: do not repeat the English version in your reply.")
        print(format_savings(raw_tok, out_tok, level, model))
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
