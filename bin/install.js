#!/usr/bin/env node
/**
 * @author SufarweeDeDev | Growth Engineer • Full-Stack Dev • SEO & SEM Specialist
 * Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
 */
const fs = require("fs");
const path = require("path");
const os = require("os");
const readline = require("readline");
const { execFileSync, spawnSync } = require("child_process");

const home = os.homedir();
const srcSkillDir = path.join(__dirname, "..", "skills", "sudd");
const centralDir = path.join(home, ".sudd");
const legacyCentralDir = path.join(home, ".pdistill");
const centralConfigPath = path.join(centralDir, "config.json");

const START_MARKER = "<!-- SUDD_AUTO_RULE -->";
const END_MARKER = "<!-- /SUDD_AUTO_RULE -->";

const ruleBlock = `${START_MARKER}
## sudd Auto-Distill Rule
- Ordinary prompts: answer directly. Do not load the \`sudd\` skill or run \`distill.py\` for them: the prompt hook already did the work, and doing it here costs more tokens than it saves.
- Run sudd only when the user types \`/sudd ...\`; then follow the \`sudd\` skill.
- Reply in the user's language, concise: no greeting, recap or sign-off. Keep security warnings, exact errors and paths.
- Never switch the session model (\`/model\`) for sudd.
${END_MARKER}`;

const BRACKETED_RULE_RE = /<!-- SUDD_AUTO_RULE -->[\s\S]*?<!-- \/SUDD_AUTO_RULE -->/m;
const LEGACY_BRACKETED_RULE_RE = /<!-- PDISTILL_AUTO_RULE -->[\s\S]*?<!-- \/PDISTILL_AUTO_RULE -->/m;
const LEGACY_RULE_RE = /<!-- PDISTILL_AUTO_RULE -->(?:\r?\n(?!## (?!pdistill)|<!-- )[^\r\n]*)*/m;

function expandPath(rawPath) {
  let p = rawPath.replace(/%APPDATA%/g, process.env.APPDATA || "");
  if (p.startsWith("~/") || p.startsWith("~\\")) {
    p = path.join(home, p.slice(2));
  } else if (p === "~") {
    p = home;
  }
  return path.normalize(p);
}

function whichCli(cmdName) {
  if (!cmdName) return null;
  try {
    const checker = process.platform === "win32" ? "where" : "which";
    const out = execFileSync(checker, [cmdName], { stdio: ["ignore", "pipe", "ignore"] })
      .toString("utf8")
      .trim();
    return out ? out.split(/\r?\n/)[0] : null;
  } catch {
    return null;
  }
}

function loadTargets() {
  const targetsFile = path.join(srcSkillDir, "targets.json");
  const raw = JSON.parse(fs.readFileSync(targetsFile, "utf8"));
  const out = {};
  for (const [key, spec] of Object.entries(raw)) {
    const skillDirs = (spec.skill_dirs || []).map(expandPath);
    const ruleFiles = (spec.rule_files || []).map(expandPath);
    let appDirs = [];
    if (process.platform === "darwin") {
      appDirs = (spec.app_dirs_darwin || []).map(expandPath);
    } else if (process.platform === "win32" && process.env.APPDATA) {
      appDirs = (spec.app_dirs_win32 || []).map(expandPath);
    }
    let detectedApp = false;
    for (const appDir of appDirs) {
      if (fs.existsSync(appDir)) {
        detectedApp = true;
        skillDirs.push(path.join(appDir, "skills", "sudd"));
        ruleFiles.push(path.join(appDir, "AGENTS.md"));
      }
    }
    out[key] = {
      label: spec.label,
      cli: spec.cli || key,
      skillDirs,
      ruleFiles,
      opencodeCmds: (spec.opencode_cmds || []).map(expandPath),
      stalePaths: (spec.stale_paths || []).map(expandPath),
      detectedApp,
    };
  }
  return out;
}

function isTargetDetected(t) {
  if (t.detectedApp) return true;
  if (whichCli(t.cli)) return true;
  for (const d of t.skillDirs) {
    const toolRoot = path.dirname(path.dirname(d));
    if (fs.existsSync(toolRoot)) return true;
  }
  return false;
}

function copyDir(src, dest) {
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    if (
      entry.name === "config.json" ||
      entry.name === "targets.json" ||
      entry.name === ".DS_Store" ||
      entry.name === "__pycache__" ||
      entry.name.endsWith(".pyc")
    ) {
      continue;
    }
    const s = path.join(src, entry.name);
    const d = path.join(dest, entry.name);
    if (entry.isDirectory()) {
      copyDir(s, d);
    } else {
      const tmp = `${d}.tmp.${process.pid}`;
      fs.copyFileSync(s, tmp);
      fs.renameSync(tmp, d);
    }
  }
}

function upsertRule(filePath, block) {
  if (!filePath) return;
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
  const existing = fs.existsSync(filePath) ? fs.readFileSync(filePath, "utf8") : "";
  let updated;
  const legacyMarker = "<!-- PDISTILL_AUTO_RULE -->";
  const legacyEnd = "<!-- /PDISTILL_AUTO_RULE -->";
  if (existing.includes(START_MARKER) && existing.includes(END_MARKER)) {
    updated = existing.replace(BRACKETED_RULE_RE, () => block.trim());
    if (updated.includes(legacyMarker)) {
      updated = updated.includes(legacyEnd)
        ? updated.replace(new RegExp(LEGACY_BRACKETED_RULE_RE.source, "g"), "")
        : updated.replace(new RegExp(LEGACY_RULE_RE.source, "g"), "");
      updated = updated.replace(/\n{3,}/g, "\n\n").trim();
    }
  } else if (existing.includes(legacyMarker) && existing.includes(legacyEnd)) {
    updated = existing.replace(LEGACY_BRACKETED_RULE_RE, () => block.trim());
  } else if (existing.includes(legacyMarker)) {
    updated = existing.replace(LEGACY_RULE_RE, () => block.trim());
  } else {
    const sep = existing.length === 0 ? "" : "\n\n";
    updated = existing.replace(/\s+$/, "") + sep + block.trim() + "\n";
  }
  if (!updated.endsWith("\n")) updated += "\n";
  fs.writeFileSync(filePath, updated, "utf8");
}

function removeRule(filePath) {
  if (!filePath || !fs.existsSync(filePath)) return false;
  const existing = fs.readFileSync(filePath, "utf8");
  const legacyMarker = "<!-- PDISTILL_AUTO_RULE -->";
  const legacyEnd = "<!-- /PDISTILL_AUTO_RULE -->";
  if (!existing.includes(START_MARKER) && !existing.includes(legacyMarker)) return false;
  let cleaned = existing;
  if (cleaned.includes(START_MARKER) && cleaned.includes(END_MARKER)) {
    cleaned = cleaned.replace(new RegExp(BRACKETED_RULE_RE.source, "g"), "");
  }
  if (cleaned.includes(legacyMarker)) {
    cleaned = cleaned.includes(legacyEnd)
      ? cleaned.replace(new RegExp(LEGACY_BRACKETED_RULE_RE.source, "g"), "")
      : cleaned.replace(new RegExp(LEGACY_RULE_RE.source, "g"), "");
  }
  cleaned = cleaned.replace(/\n{3,}/g, "\n\n").trim();
  fs.writeFileSync(filePath, cleaned ? cleaned + "\n" : "", "utf8");
  return true;
}

function migrateLegacyDir() {
  const marker = path.join(centralDir, ".migrated_from_pdistill");
  if (fs.existsSync(marker) || !fs.existsSync(legacyCentralDir)) return false;
  fs.mkdirSync(centralDir, { recursive: true, mode: 0o700 });
  restrictOwnerOnly(centralDir, 0o700);
  let migrated = false;
  for (const name of ["config.json", "stats.json", "stats.json.bak", "history.jsonl"]) {
    const src = path.join(legacyCentralDir, name);
    const dst = path.join(centralDir, name);
    if (fs.existsSync(src) && !fs.existsSync(dst)) {
      fs.copyFileSync(src, dst);
      restrictOwnerOnly(dst, 0o600);
      migrated = true;
    }
  }
  try {
    fs.writeFileSync(marker, "1\n", { encoding: "utf8", mode: 0o600 });
    restrictOwnerOnly(marker, 0o600);
  } catch {}
  return migrated;
}

function removePath(targetPath) {
  if (!fs.existsSync(targetPath)) return false;
  fs.rmSync(targetPath, { recursive: true, force: true });
  return true;
}

function restrictOwnerOnly(targetPath, mode) {
  if (process.platform !== "win32" && fs.existsSync(targetPath)) {
    try {
      fs.chmodSync(targetPath, mode);
    } catch {}
  }
}

// Start the browser extension's helper at login ("on"), restart it after an update ("refresh") or remove it ("off-mine").
function bridgeAutostart(skillDirs, action) {
  const scripts = skillDirs.map((d) => path.join(d, "scripts", "sudd_bridge.py")).filter((s) => fs.existsSync(s));
  const py = whichCli("python3") || whichCli("python");
  if (!scripts.length || !py) {
    if (action === "on") console.log("[WARN] Browser helper not started: Python 3 not found on PATH.");
    return;
  }
  for (const s of action === "on" ? scripts.slice(0, 1) : scripts) spawnSync(py, [s, "--autostart", action], { stdio: "inherit" });
}

// Claude Code only: the /orchestvee skill and its subagents, as [source, installed path] pairs.
function orchestveeFiles(t) {
  const skills = path.dirname(t.skillDirs[0]);
  const agents = path.join(srcSkillDir, "agents");
  return [
    [path.join(path.dirname(srcSkillDir), "orchestvee", "SKILL.md"), path.join(skills, "orchestvee", "SKILL.md")],
    ...fs.readdirSync(agents).filter((f) => f.endsWith(".md")).map((f) => [path.join(agents, f), path.join(path.dirname(skills), "agents", f)]),
  ];
}

function runUninstall(allTargets, selected, purge) {
  console.log("Uninstalling sudd-skill (sudd)...");
  const inUse = new Set();
  for (const [key, t] of Object.entries(allTargets)) {
    if (!selected.includes(key) && (t.detectedApp || whichCli(t.cli))) {
      [...t.skillDirs, ...t.ruleFiles].forEach((p) => inUse.add(p));
    }
  }
  bridgeAutostart(selected.filter((k) => allTargets[k]).flatMap((k) => allTargets[k].skillDirs).filter((d) => !inUse.has(d)), "off-mine");
  const cleanedRules = new Set(inUse);
  for (const key of selected) {
    const t = allTargets[key];
    if (!t) continue;
    let removedAny = false;
    for (const d of [...t.skillDirs, ...t.opencodeCmds, ...t.stalePaths]) {
      if (!inUse.has(d) && removePath(d)) removedAny = true;
    }
    if (key === "claude") {
      for (const [, dest] of orchestveeFiles(t)) {
        if (removePath(path.basename(dest) === "SKILL.md" ? path.dirname(dest) : dest)) removedAny = true;
      }
    }
    for (const rf of t.ruleFiles) {
      if (!cleanedRules.has(rf)) {
        cleanedRules.add(rf);
        if (removeRule(rf)) removedAny = true;
      }
    }
    console.log(`[OK] ${t.label}: ${removedAny ? "removed" : "not installed"}`);
  }
  if (purge && fs.existsSync(centralDir)) {
    fs.rmSync(centralDir, { recursive: true, force: true });
    console.log(`[OK] Purged central config/stats -> ${centralDir}`);
  } else if (fs.existsSync(centralDir)) {
    console.log(`[INFO] Kept ${centralDir} (pass --purge to remove config & stats)`);
  }
}

function runDoctor(allTargets) {
  console.log("sudd doctor");
  console.log("========================================");
  let issues = 0;

  if (!fs.existsSync(centralConfigPath)) {
    console.log(`[WARN] Missing central config: ${centralConfigPath}`);
    issues += 1;
  } else {
    try {
      const cfg = JSON.parse(fs.readFileSync(centralConfigPath, "utf8"));
      if (!cfg || Array.isArray(cfg) || typeof cfg !== "object") {
        throw new Error("config.json is not a JSON object");
      }
      console.log(
        `[OK] Config: ${centralConfigPath} (level=${cfg.level || "L1"}, mode=${cfg.trigger_mode || "auto"}, provider=${cfg.provider || "auto"})`
      );
    } catch (err) {
      console.log(`[FAIL] Invalid config ${centralConfigPath}: ${err.message}`);
      issues += 1;
    }
  }

  if (process.platform !== "win32" && fs.existsSync(centralDir)) {
    const mode = fs.statSync(centralDir).mode & 0o777;
    if (mode !== 0o700) {
      console.log(`[WARN] ${centralDir} permissions are 0o${mode.toString(8)} (expected 0o700)`);
    } else {
      console.log(`[OK] Permissions: ${centralDir} (0o700)`);
    }
  }

  console.log("\nTargets:");
  for (const [key, t] of Object.entries(allTargets)) {
    const cliBin = whichCli(t.cli);
    const cliTag = cliBin ? "CLI found" : t.detectedApp ? "App found" : "CLI not on PATH";
    const skillsOk = t.skillDirs.every((d) => fs.existsSync(path.join(d, "SKILL.md")));
    const staleFound = t.stalePaths.filter((p) => fs.existsSync(p));
    if (staleFound.length > 0) {
      console.log(`  [CONFLICT] ${t.label} (${key}): stale conflict path(s) exist: ${staleFound.join(", ")}`);
      issues += 1;
    } else if (skillsOk) {
      console.log(`  [OK]   ${t.label} (${key}) — ${cliTag}, skill installed`);
    } else if (cliBin || t.detectedApp) {
      console.log(`  [WARN] ${t.label} (${key}) — ${cliTag}, skill missing (run sudd-skill --only=${key})`);
      issues += 1;
    } else {
      console.log(`  [INFO] ${t.label} (${key}) — ${cliTag}, skill not installed`);
    }
  }

  console.log(`\nSummary: ${issues === 0 ? "healthy (0 issues)" : `${issues} issue(s) found`}`);
  return issues > 0 ? 1 : 0;
}

const allTargets = loadTargets();
const validKeys = Object.keys(allTargets);
const args = process.argv.slice(2);

if (args.includes("--help") || args.includes("-h")) {
  console.log(
    `Usage: sudd-skill [--manual] [--output-translate] [--level=L0|L1|L2|L3] [--provider=auto|agy|...] [--word-trigger|--no-word-trigger] [--installed-only] [--uninstall [--purge]] [--doctor] [--mcp] [--mcp-config] [--install-mcp] [--uninstall-mcp] [--browser] [--yes] [--only=${validKeys.join(",")}]`
  );
  process.exit(0);
}

const flags = ["--manual", "--auto", "--output-translate", "--no-output-translate", "--installed-only",
  "--uninstall", "--purge", "--doctor", "--mcp", "--mcp-config", "--install-mcp", "--uninstall-mcp", "--browser", "--yes", "-y", "--word-trigger", "--no-word-trigger"];
const badArgs = args.filter((a) => !flags.includes(a) && !/^--(only|level|provider)=/.test(a));
if (badArgs.length) {
  console.log(`[ERROR] Unknown argument(s): ${badArgs.join(" ")} (use --name=value; see --help)`);
  process.exit(2);
}

function getMcpTargets() {
  const appData = process.env.APPDATA || "";
  const list = [
    { label: "Cursor", path: path.join(home, ".cursor", "mcp.json") },
    { label: "Windsurf", path: path.join(home, ".codeium", "windsurf", "mcp_config.json") },
    { label: "Antigravity (agy)", path: path.join(home, ".gemini", "antigravity-cli", "mcp_config.json") },
    { label: "Freebuff", path: path.join(home, ".agents", "mcp.json") },
  ];
  if (process.platform === "darwin") {
    list.unshift({ label: "Claude Desktop", path: path.join(home, "Library", "Application Support", "Claude", "claude_desktop_config.json") });
    list.push({ label: "DeepSeek Harness", path: path.join(home, "Library", "Application Support", "DeepSeek Harness", "mcp_config.json") });
  } else if (process.platform === "win32") {
    if (appData) {
      list.unshift({ label: "Claude Desktop", path: path.join(appData, "Claude", "claude_desktop_config.json") });
      list.push({ label: "DeepSeek Harness", path: path.join(appData, "DeepSeek Harness", "mcp_config.json") });
    }
  } else {
    list.unshift({ label: "Claude Desktop", path: path.join(home, ".config", "Claude", "claude_desktop_config.json") });
  }
  return list;
}

function resolveMcpScript() {
  const candidates = [
    path.join(home, ".claude", "skills", "sudd", "scripts", "mcp_server.py"),
    path.join(home, ".gemini", "config", "skills", "sudd", "scripts", "mcp_server.py"),
    path.join(home, ".agents", "skills", "sudd", "scripts", "mcp_server.py"),
    path.join(srcSkillDir, "scripts", "mcp_server.py"),
  ];
  return candidates.find((c) => fs.existsSync(c)) || path.join(srcSkillDir, "scripts", "mcp_server.py");
}

function writeJsonAtomic(filePath, data) {
  const tmp = `${filePath}.tmp.${process.pid}`;
  fs.writeFileSync(tmp, JSON.stringify(data, null, 2) + "\n", "utf8");
  fs.renameSync(tmp, filePath);
}

function installMcpConfigs(quiet = false) {
  const mcpScript = resolveMcpScript();
  const cmd = process.platform === "win32" ? "python" : "python3";
  const detected = getMcpTargets().filter((t) => fs.existsSync(path.dirname(t.path)));
  let updated = 0;
  for (const t of detected) {
    let data = {};
    if (fs.existsSync(t.path)) {
      try {
        const parsed = JSON.parse(fs.readFileSync(t.path, "utf8"));
        if (!parsed || Array.isArray(parsed) || typeof parsed !== "object") {
          throw new Error("root is not a JSON object");
        }
        data = parsed;
      } catch (err) {
        console.log(`[SKIP] ${t.label} (${t.path}): invalid JSON (${err.message})`);
        continue;
      }
      fs.copyFileSync(t.path, `${t.path}.bak-sudd`);
    }
    if (!data.mcpServers || Array.isArray(data.mcpServers) || typeof data.mcpServers !== "object") {
      data.mcpServers = {};
    }
    data.mcpServers.sudd = { command: cmd, args: [mcpScript] };
    writeJsonAtomic(t.path, data);
    console.log(`[OK] Registered sudd Local MCP -> ${t.label} (${t.path})`);
    updated += 1;
  }
  if (updated === 0 && !quiet) {
    console.log("No supported Desktop App config folders detected. Paste this into your app's MCP settings:");
    console.log(JSON.stringify({ mcpServers: { sudd: { command: cmd, args: [mcpScript] } } }, null, 2));
  }
}

function uninstallMcpConfigs() {
  let removed = 0;
  for (const t of getMcpTargets()) {
    if (!fs.existsSync(t.path)) continue;
    let data;
    try {
      data = JSON.parse(fs.readFileSync(t.path, "utf8"));
    } catch {
      continue;
    }
    if (data && typeof data === "object" && !Array.isArray(data) && data.mcpServers && typeof data.mcpServers === "object" && "sudd" in data.mcpServers) {
      fs.copyFileSync(t.path, `${t.path}.bak-sudd`);
      delete data.mcpServers.sudd;
      writeJsonAtomic(t.path, data);
      console.log(`[OK] Removed sudd Local MCP <- ${t.label} (${t.path})`);
      removed += 1;
    }
  }
  if (removed === 0) {
    console.log("No sudd Local MCP entries found.");
  }
}

if (args.includes("--install-mcp")) {
  installMcpConfigs();
  process.exit(0);
}

if (args.includes("--uninstall-mcp")) {
  uninstallMcpConfigs();
  process.exit(0);
}

if (args.includes("--mcp") || args.includes("--mcp-config")) {
  const mcpScript = path.join(srcSkillDir, "scripts", "mcp_server.py");
  const mcpArgs = args.includes("--mcp-config") ? [mcpScript, "--print-config"] : [mcpScript];
  const pyBins = process.platform === "win32" ? ["python", "python3"] : ["python3", "python"];
  for (const py of pyBins) {
    const res = spawnSync(py, mcpArgs, { stdio: "inherit" });
    if (res.error && res.error.code === "ENOENT") continue;
    process.exit(res.status === null ? 1 : res.status);
  }
  console.error("[ERROR] Python 3 not found on PATH. Install Python 3 to run sudd-mcp.");
  process.exit(1);
}

if (args.includes("--doctor")) {
  process.exit(runDoctor(allTargets));
}

const onlyArg = args.find((a) => a.startsWith("--only="));
const selected = onlyArg
  ? onlyArg.replace("--only=", "").split(",").map((s) => s.trim().toLowerCase()).filter(Boolean)
  : args.includes("--installed-only")
    ? validKeys.filter((k) => isTargetDetected(allTargets[k]))
    : validKeys;

if (args.includes("--uninstall")) {
  runUninstall(allTargets, selected, args.includes("--purge"));
  process.exit(0);
}

const isManual = args.includes("--manual");
const isAuto = args.includes("--auto");
const enableOut = args.includes("--output-translate");
const disableOut = args.includes("--no-output-translate");
const isYes = args.includes("--yes") || args.includes("-y");
let browser = args.includes("--browser");
let wordTrigger = args.includes("--word-trigger") ? true : args.includes("--no-word-trigger") ? false : null;
const levelArg = args.find((a) => a.startsWith("--level="));
let chosenLevel = levelArg ? levelArg.replace("--level=", "").trim().toUpperCase() : null;
const providerArg = args.find((a) => a.startsWith("--provider="));
let chosenProvider = providerArg ? providerArg.replace("--provider=", "").trim().toLowerCase() : null;

async function askSetupIfFirstInstall(isFirstInstall) {
  if (
    !isFirstInstall ||
    isYes ||
    process.env.CI ||
    !process.stdin.isTTY ||
    !process.stdout.isTTY
  ) {
    return { level: chosenLevel, provider: chosenProvider, wordTrigger };
  }
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  const ask = (q) => new Promise((res) => rl.question(q, res));
  let lvl = chosenLevel;
  let prov = chosenProvider;
  if (!lvl) {
    console.log(
      "\nChoose default compression level (changeable anytime via /sudd set L0|L1|L2|L3):"
    );
    console.log("  1) L1 — Light [Default]  (Crisp EN, cuts filler, keeps all paths & edge cases)");
    console.log("  2) L0 — Translate Only   (Full detail EN translation, zero omission)");
    console.log("  3) L2 — Medium           (3-5 structured bullet points: Goal, Steps, Constraints)");
    console.log("  4) L3 — Ultra Short      (Shortest input; reply length is set by output_level)");
    const ans = (await ask("Select level [1-4] (default 1): ")).trim();
    const map = { 1: "L1", 2: "L0", 3: "L2", 4: "L3" };
    lvl = map[ans] || "L1";
  }
  if (!prov) {
    console.log(
      "\nChoose your lite translation/compression backend (can be changed anytime in ~/.sudd/config.json):"
    );
    console.log("  1) Own CLI's smallest model [Default: auto — e.g. haiku on Claude Code, qwen3.8-flash, etc.]");
    console.log("  2) Cross-provider Gemini 4 Hydrogen via agy CLI (saves Haiku/primary quota)");
    const ans = (await ask("Select backend [1/2] (default 1): ")).trim();
    prov = ans === "2" ? "agy" : "auto";
  }
  let wt = wordTrigger;
  if (wt === null) {
    console.log(
      "\nWord-trigger: your own trigger words send simple file chores to the smallest model and skip your main model, so it costs no main-model tokens."
    );
    console.log('  Examples (default words "in folder", "ในโฟลเดอร์"; edit with /sudd trigger add|rm):');
    console.log('    "find css class btn in folder"   "หาคำว่า ส่งฟอร์ม ในโฟลเดอร์"   "zip src in folder"   "which image has a red hat in folder"');
    console.log("  Needs the hook (/sudd hook on). Find/search/zip/unzip cost zero tokens (plain code); other chores go to Haiku (Claude Code) or gpt-5.6-luna (Codex), read-only.");
    console.log("  1) On  [Default]");
    console.log("  2) Off (never used)");
    wt = (await ask("Select word-trigger [1/2] (default 1): ")).trim() !== "2";
  }
  if (!browser) {
    console.log("\nDo you use the sudd browser extension (Claude, ChatGPT, Gemini in the browser)? It needs a small helper on this computer (127.0.0.1 only).");
    browser = /^y/i.test((await ask("Start the helper now and at every login? [y/N]: ")).trim());
  }
  rl.close();
  return { level: lvl, provider: prov, wordTrigger: wt };
}

(async () => {
  fs.mkdirSync(centralDir, { recursive: true, mode: 0o700 });
  restrictOwnerOnly(centralDir, 0o700);
  if (migrateLegacyDir()) {
    console.log(`[OK] Migrated config & stats from ${legacyCentralDir} -> ${centralDir}`);
  }
  const isFirstInstall = !fs.existsSync(centralConfigPath);
  if (isFirstInstall) {
    fs.copyFileSync(path.join(srcSkillDir, "config.json"), centralConfigPath);
    restrictOwnerOnly(centralConfigPath, 0o600);
  }
  const setup = await askSetupIfFirstInstall(isFirstInstall);
  chosenLevel = setup.level;
  chosenProvider = setup.provider;
  wordTrigger = setup.wordTrigger;
  if (isManual || isAuto || enableOut || disableOut || chosenProvider || chosenLevel || wordTrigger === false) {
    let cfg;
    try {
      cfg = JSON.parse(fs.readFileSync(centralConfigPath, "utf8"));
      if (!cfg || Array.isArray(cfg) || typeof cfg !== "object") throw new Error("not a JSON object");
    } catch (err) {
      console.log(`[ERROR] Invalid ${centralConfigPath}: ${err.message}. Fix or delete it, then retry.`);
      process.exit(1);
    }
    if (isManual || isAuto) cfg.trigger_mode = isManual ? "manual" : "auto";
    if (enableOut || disableOut) cfg.output_translate = enableOut;
    if (chosenProvider) cfg.provider = chosenProvider;
    if (["L0", "L1", "L2", "L3"].includes(chosenLevel)) cfg.level = chosenLevel;
    if (wordTrigger === false) cfg.word_triggers = [];
    else if (wordTrigger && !(cfg.word_triggers || []).length) cfg.word_triggers = ["ในโฟลเดอร์", "in folder"];
    fs.writeFileSync(centralConfigPath, JSON.stringify(cfg, null, 2) + "\n", "utf8");
    restrictOwnerOnly(centralConfigPath, 0o600);
  }

  console.log("Installing sudd-skill (sudd)...");
  const updatedRules = new Set();
  for (const key of selected) {
    const t = allTargets[key];
    if (!t) {
      console.log(`[SKIP] Unknown target: ${key} (valid: ${validKeys.join(", ")})`);
      continue;
    }
    for (const stale of t.stalePaths) {
      if (removePath(stale)) {
        console.log(`[CLEAN] Removed stale conflict path: ${stale}`);
      }
    }
    for (const dir of t.skillDirs) {
      copyDir(srcSkillDir, dir);
    }
    if (key === "claude") {
      for (const [src, dest] of orchestveeFiles(t)) {
        fs.mkdirSync(path.dirname(dest), { recursive: true });
        fs.copyFileSync(src, dest);
      }
    }
    for (const rf of t.ruleFiles) {
      if (!updatedRules.has(rf)) {
        updatedRules.add(rf);
        upsertRule(rf, ruleBlock);
      }
    }
    for (const ocPath of t.opencodeCmds) {
      fs.mkdirSync(path.dirname(ocPath), { recursive: true });
      fs.writeFileSync(
        ocPath,
        "---\n" +
          "description: Distill & translate non-English or verbose prompts into crisp technical EN (reads ~/.sudd/config.json)\n" +
          "---\n\n" +
          "Read `~/.sudd/config.json` and `~/.config/opencode/skills/sudd/SKILL.md`, " +
          "then distill the user's request (`$ARGUMENTS`) before executing.\n",
        "utf8"
      );
    }
    console.log(`[OK] ${t.label} -> ${t.skillDirs.join(", ")}`);
  }
  installMcpConfigs(true);
  bridgeAutostart(selected.filter((k) => allTargets[k]).flatMap((k) => allTargets[k].skillDirs), browser ? "on" : "refresh");
  let final = {};
  try {
    final = JSON.parse(fs.readFileSync(centralConfigPath, "utf8")) || {};
  } catch {}
  const activeMode = final.trigger_mode === "manual" ? "manual (invoke via /sudd)" : "auto (runs automatically)";
  console.log(`[OK] Central config -> ${centralConfigPath}`);
  console.log(`Done! Default level: ${final.level || "L1"} | Mode: ${activeMode}.`);
  console.log("Next: open a new session and type /sudd to see the menu.");
})();
