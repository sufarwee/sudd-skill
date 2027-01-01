#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
"""Zero-dependency Local MCP server (JSON-RPC 2.0 over stdio) wrapping sudd's distill.py.

Usage:
  python3 mcp_server.py                 # Run MCP stdio server
  python3 mcp_server.py --print-config  # Print ready-to-paste mcpServers JSON snippet
"""
import json
import os
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DISTILL_PY = os.path.join(SCRIPT_DIR, "distill.py")
SERVER_NAME = "sudd-mcp"
SERVER_VERSION = "1.20.0"
DEFAULT_PROTOCOL_VERSION = "2024-11-05"

VALID_LEVELS = ("L0", "L1", "L2", "L3")
VALID_TARGETS = ("en", "same")
VALID_SCREENS = ("status", "usage", "stats", "tools", "config", "statusline", "commands", "log")
VALID_TRIGGER_MODES = ("auto", "manual")

if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)


TOOLS = [
    {
        "name": "sudd_distill",
        "description": "Translate and compress a prompt (any language) into crisp technical English using sudd's configured lite provider, recording token savings in ~/.sudd/.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "description": "The raw user prompt to distill.",
                },
                "level": {
                    "type": "string",
                    "enum": list(VALID_LEVELS),
                    "description": "Optional compression level override (L0=translate only, L1=light, L2=bullets, L3=ultra-short).",
                },
                "target": {
                    "type": "string",
                    "enum": list(VALID_TARGETS),
                    "description": "Optional target language mode ('en' to translate to English, 'same' to compress in original language).",
                },
                "dry_run": {
                    "type": "boolean",
                    "description": "If true, preview the meta-prompt without calling the lite model.",
                },
            },
            "required": ["prompt"],
        },
    },
    {
        "name": "sudd_translate_out",
        "description": "Literally translate an English response back into the target language without summarizing or omitting details, code blocks, or paths.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "The English response text to translate.",
                },
                "lang": {
                    "type": "string",
                    "description": "Target language code (e.g. 'th', 'ja', 'zh', 'auto'). Defaults to 'auto'.",
                },
            },
            "required": ["text"],
        },
    },
    {
        "name": "sudd_status",
        "description": "Read sudd settings, token savings, activity stats, per-CLI breakdown, status bar line, command list, or recent history from ~/.sudd/.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "screen": {
                    "type": "string",
                    "enum": list(VALID_SCREENS),
                    "description": "Screen to display. Defaults to 'usage'.",
                },
            },
        },
    },
    {
        "name": "sudd_chore",
        "description": "Run sudd's zero-token local word-trigger chores (find files/classes/words/CSS/routes/env/TODO, list/recent/largest files, zip/unzip) or read-only lite fallback.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Chore query containing a trigger word (e.g. 'list files in folder', 'find class LoginForm in folder').",
                },
                "cwd": {
                    "type": "string",
                    "description": "Optional working directory path to run the chore in. Defaults to current directory.",
                },
            },
            "required": ["query"],
        },
    },
    {
        "name": "sudd_config",
        "description": "Update sudd settings in ~/.sudd/config.json with validation and return the updated summary.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "level": {
                    "type": "string",
                    "enum": list(VALID_LEVELS),
                    "description": "Input compression level (L0-L3).",
                },
                "output_level": {
                    "type": "string",
                    "enum": list(VALID_LEVELS),
                    "description": "Output reply verbosity level (L0-L3).",
                },
                "output_translate": {
                    "type": "boolean",
                    "description": "Enable/disable Phase 2 output translation.",
                },
                "show_distilled": {
                    "type": "boolean",
                    "description": "Show or hide the Distilled (EN) block above replies.",
                },
                "trigger_mode": {
                    "type": "string",
                    "enum": list(VALID_TRIGGER_MODES),
                    "description": "Auto-trigger mode ('auto' or 'manual').",
                },
                "provider": {
                    "type": "string",
                    "description": "Lite model provider name (e.g. 'auto', 'claude', 'agy', 'cloudflare', 'ollama', 'zhipu').",
                },
                "min_chars": {
                    "type": "integer",
                    "minimum": 0,
                    "description": "Skip distillation for prompts shorter than this character count (0 = disabled; not set = 200 in the CLI hook).",
                },
                "en_output_directive": {
                    "type": "boolean",
                    "description": "Enable/disable English/ASCII output discipline directive.",
                },
                "latin_detect": {
                    "type": "boolean",
                    "description": "Enable/disable opt-in Latin-script language detection.",
                },
            },
        },
    },
]


class RpcError(Exception):
    def __init__(self, code, message, data=None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.data = data


def _run_distill(args, stdin_text=None, cwd=None, timeout=120):
    env = os.environ.copy()
    env["NO_COLOR"] = "1"
    env.setdefault("PYTHONIOENCODING", "utf-8")
    return subprocess.run(
        [sys.executable, DISTILL_PY] + args,
        input=stdin_text,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        cwd=cwd,
        env=env,
        timeout=timeout,
    )


def _tool_result(text, is_error=False):
    return {
        "content": [{"type": "text", "text": text}],
        "isError": bool(is_error),
    }


def _handle_distill(args):
    prompt = args.get("prompt")
    if not isinstance(prompt, str) or not prompt.strip():
        raise RpcError(-32602, "Missing or empty required string argument: 'prompt'")

    cmd_args = []
    level = args.get("level")
    if level is not None:
        if not isinstance(level, str) or level.upper() not in VALID_LEVELS:
            raise RpcError(-32602, f"Invalid 'level': must be one of {VALID_LEVELS}")
        cmd_args.extend(["--level", level.upper()])

    target = args.get("target")
    if target is not None:
        if not isinstance(target, str) or target.lower() not in VALID_TARGETS:
            raise RpcError(-32602, f"Invalid 'target': must be one of {VALID_TARGETS}")

    if args.get("dry_run"):
        cmd_args.append("--dry-run")

    proc = _run_distill(cmd_args, stdin_text=prompt, timeout=120)
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if proc.returncode != 0:
        return _tool_result(err or out or f"distill.py exited with code {proc.returncode}", is_error=True)
    return _tool_result(out, is_error=False)


def _handle_translate_out(args):
    text = args.get("text")
    if not isinstance(text, str) or not text.strip():
        raise RpcError(-32602, "Missing or empty required string argument: 'text'")

    lang = args.get("lang", "auto")
    if not isinstance(lang, str) or not lang.strip():
        raise RpcError(-32602, "Invalid 'lang': must be a non-empty string")

    proc = _run_distill(["--translate-out", "--lang", lang.strip()], stdin_text=text, timeout=120)
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if proc.returncode != 0:
        return _tool_result(err or out or f"distill.py exited with code {proc.returncode}", is_error=True)
    return _tool_result(out, is_error=False)


def _handle_status(args):
    screen = args.get("screen", "usage")
    if not isinstance(screen, str) or screen not in VALID_SCREENS:
        raise RpcError(-32602, f"Invalid 'screen': must be one of {VALID_SCREENS}")

    if screen == "status":
        cmd_args = ["--status", "--plain"]
    elif screen in ("usage", "stats", "tools", "config"):
        cmd_args = ["--status", screen]
    elif screen == "statusline":
        cmd_args = ["--statusline"]
    elif screen == "commands":
        cmd_args = ["--commands", "all"]
    else:
        cmd_args = ["--log"]

    proc = _run_distill(cmd_args, timeout=30)
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if proc.returncode != 0:
        return _tool_result(err or out or f"distill.py exited with code {proc.returncode}", is_error=True)
    return _tool_result(out or "(empty)", is_error=False)


def _handle_chore(args):
    query = args.get("query")
    if not isinstance(query, str) or not query.strip():
        raise RpcError(-32602, "Missing or empty required string argument: 'query'")

    cwd = args.get("cwd")
    if cwd is not None:
        if not isinstance(cwd, str) or not os.path.isdir(cwd):
            raise RpcError(-32602, f"Invalid 'cwd': directory does not exist: {cwd!r}")
    else:
        cwd = os.getcwd()

    proc = _run_distill(["--word-trigger"], stdin_text=query, cwd=cwd, timeout=120)
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if proc.returncode != 0:
        if not out and not err:
            return _tool_result("No matching local chore for this query.", is_error=False)
        return _tool_result(err or out, is_error=True)
    return _tool_result(out or "No matching local chore for this query.", is_error=False)


def _handle_config(args):
    import distill  # Local import keeps server startup instant and respects HOME overrides

    cfg = distill.load_config()
    changed = []

    if "level" in args and args["level"] is not None:
        val = args["level"]
        if not isinstance(val, str) or val.upper() not in VALID_LEVELS:
            raise RpcError(-32602, f"Invalid 'level': must be one of {VALID_LEVELS}")
        cfg["level"] = val.upper()
        changed.append(f"level={cfg['level']}")

    if "output_level" in args and args["output_level"] is not None:
        val = args["output_level"]
        if not isinstance(val, str) or val.upper() not in VALID_LEVELS:
            raise RpcError(-32602, f"Invalid 'output_level': must be one of {VALID_LEVELS}")
        cfg["output_level"] = val.upper()
        changed.append(f"output_level={cfg['output_level']}")

    for bool_key in ("output_translate", "show_distilled", "en_output_directive", "latin_detect"):
        if bool_key in args and args[bool_key] is not None:
            val = args[bool_key]
            if not isinstance(val, bool):
                raise RpcError(-32602, f"Invalid '{bool_key}': must be a boolean")
            cfg[bool_key] = val
            changed.append(f"{bool_key}={val}")

    if "trigger_mode" in args and args["trigger_mode"] is not None:
        val = args["trigger_mode"]
        if not isinstance(val, str) or val not in VALID_TRIGGER_MODES:
            raise RpcError(-32602, f"Invalid 'trigger_mode': must be one of {VALID_TRIGGER_MODES}")
        cfg["trigger_mode"] = val
        changed.append(f"trigger_mode={val}")

    if "provider" in args and args["provider"] is not None:
        val = args["provider"]
        if not isinstance(val, str) or not val.strip():
            raise RpcError(-32602, "Invalid 'provider': must be a non-empty string")
        cfg["provider"] = val.strip()
        changed.append(f"provider={cfg['provider']}")

    if "min_chars" in args and args["min_chars"] is not None:
        val = args["min_chars"]
        if isinstance(val, bool) or not isinstance(val, int) or val < 0:
            raise RpcError(-32602, "Invalid 'min_chars': must be an integer >= 0")
        cfg["min_chars"] = val
        changed.append(f"min_chars={val}")

    if changed:
        distill.save_config(cfg)

    summary_lines = [
        f"Updated: {', '.join(changed)}" if changed else "No changes specified; current config:",
        f"  level: {cfg.get('level', 'L1')}",
        f"  output_level: {cfg.get('output_level', 'L1')}",
        f"  output_translate: {cfg.get('output_translate', False)}",
        f"  show_distilled: {cfg.get('show_distilled', False)}",
        f"  trigger_mode: {cfg.get('trigger_mode', 'auto')}",
        f"  provider: {cfg.get('provider', 'auto')}",
        f"  min_chars: {cfg.get('min_chars', '200 in the CLI hook (default)')}",
        f"  en_output_directive: {cfg.get('en_output_directive', True)}",
        f"  latin_detect: {cfg.get('latin_detect', False)}",
    ]
    return _tool_result("\n".join(summary_lines), is_error=False)


TOOL_HANDLERS = {
    "sudd_distill": _handle_distill,
    "sudd_translate_out": _handle_translate_out,
    "sudd_status": _handle_status,
    "sudd_chore": _handle_chore,
    "sudd_config": _handle_config,
}


def _write_message(msg):
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def _send_result(req_id, result):
    _write_message({"jsonrpc": "2.0", "id": req_id, "result": result})


def _send_error(req_id, code, message, data=None):
    err = {"code": code, "message": message}
    if data is not None:
        err["data"] = data
    _write_message({"jsonrpc": "2.0", "id": req_id, "error": err})


def _handle_request(msg):
    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0":
        _send_error(msg.get("id") if isinstance(msg, dict) else None, -32600, "Invalid Request")
        return

    method = msg.get("method")
    req_id = msg.get("id")
    params = msg.get("params")
    if params is None:
        params = {}
    if not isinstance(params, dict):
        if req_id is not None:
            _send_error(req_id, -32602, "Invalid params: expected object")
        return

    # Notifications have no "id"; do not reply.
    if "id" not in msg:
        return

    if method == "initialize":
        proto = params.get("protocolVersion")
        if not isinstance(proto, str) or not proto.strip():
            proto = DEFAULT_PROTOCOL_VERSION
        _send_result(
            req_id,
            {
                "protocolVersion": proto,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )
        return

    if method == "ping":
        _send_result(req_id, {})
        return

    if method == "tools/list":
        _send_result(req_id, {"tools": TOOLS})
        return

    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments")
        if args is None:
            args = {}
        if not isinstance(name, str) or name not in TOOL_HANDLERS:
            _send_error(req_id, -32601, f"Unknown tool: {name!r}")
            return
        if not isinstance(args, dict):
            _send_error(req_id, -32602, "Invalid tool arguments: expected object")
            return
        try:
            result = TOOL_HANDLERS[name](args)
        except RpcError as exc:
            _send_error(req_id, exc.code, exc.message, exc.data)
            return
        except subprocess.TimeoutExpired:
            result = _tool_result("Timed out waiting for distill.py", is_error=True)
        except Exception as exc:
            result = _tool_result(f"Internal error: {exc}", is_error=True)
        _send_result(req_id, result)
        return

    _send_error(req_id, -32601, f"Method not found: {method!r}")


def print_config():
    script_path = os.path.abspath(__file__)
    snippet = {
        "mcpServers": {
            "sudd": {
                "command": "python3",
                "args": [script_path],
            }
        }
    }
    alt_snippet = {
        "mcpServers": {
            "sudd": {
                "command": "npx",
                "args": ["-y", "sudd-skill", "--mcp"],
            }
        }
    }
    print("# Direct local Python path (recommended, fastest startup):")
    print(json.dumps(snippet, indent=2))
    print("\n# Alternative via npx:")
    print(json.dumps(alt_snippet, indent=2))


def main():
    if "--print-config" in sys.argv[1:]:
        print_config()
        return

    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            msg = json.loads(raw)
        except json.JSONDecodeError as exc:
            _send_error(None, -32700, f"Parse error: {exc.msg}")
            continue
        _handle_request(msg)


if __name__ == "__main__":
    main()
