// Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
// The popup: run sudd on the open chat, choose how short, see results, change settings.

const $ = (id) => document.getElementById(id);
const WELCOME = location.hash === "#welcome"; // opened once, after installing
const GUIDE = "https://sufarwee.github.io/sudd-skill/";
let keys = ""; // the keys the browser really gave us: empty when another extension had them first
let settings, tab, site, bridgeUp = false, stats = null, days = "7", shown = null;
const say = (key, vars) => suddSay(settings.lang, key, vars);

function save(change) {
  Object.assign(settings, change);
  return chrome.storage.local.set(change);
}

function showMessage(r) {
  shown = r;
  $("msg").textContent = r ? (r.code === "undone" ? say("undone") : suddMessage(settings.lang, r)) : site ? say("typeIn", { site: SUDD_SITES[site] }) : suddMessage(settings.lang, { code: "openSite" });
  $("msg").dataset.kind = r ? (r.ok || r.code === "undone" ? "good" : "bad") : "";
}

function drawStats() {
  document.querySelectorAll("[data-days]").forEach((b) => {
    if (b.dataset.days !== "1") b.textContent = say("days", { n: b.dataset.days });
    b.setAttribute("aria-pressed", b.dataset.days === days);
  });
  const rows = stats ? Object.entries(stats[days]).filter(([, v]) => v[0] > 0) : [];
  if (stats && !rows.some(([k]) => k === "extension")) rows.push(["extension", [0, 0, 0, 0]]);
  rows.sort((a, b) => (b[0] === "extension") - (a[0] === "extension") || b[1][0] - a[1][0]);
  $("rows").replaceChildren(...rows.map(([name, [n, before, after]]) => {
    const tr = document.createElement("tr");
    const label = ["extension", "hotkey", "bench"].includes(name) ? say(name) : name;
    for (const text of [label, n.toLocaleString("en"), before ? Math.round((1 - after / before) * 100) + "%" : "-"]) {
      tr.appendChild(document.createElement("td")).textContent = text;
    }
    return tr;
  }));
  document.querySelector("#stats table").hidden = !stats;
  $("statsNote").textContent = say(stats ? "statsNote" : bridgeUp ? "statsOld" : "noStats");
}

function draw() {
  document.documentElement.lang = settings.lang;
  document.querySelectorAll("[data-t]").forEach((el) => (el.textContent = say(el.dataset.t)));
  document.querySelectorAll("[data-lang]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.lang === settings.lang));
  document.querySelectorAll("[data-guide]").forEach((a) => (a.href = GUIDE + (settings.lang === "th" ? "th/" : "") + "web-guide.html#extension"));
  $("qr").alt = say("qrAlt");
  $("status").textContent = say(bridgeUp ? "ready" : "off");
  $("status").dataset.on = bridgeUp;
  $("offline").hidden = bridgeUp;
  $("online").hidden = !bridgeUp || WELCOME;
  $("welcome").hidden = !WELCOME;
  $("how1").textContent = say("how1", { list: Object.values(SUDD_SITES).join(", ") });
  $("how3").textContent = keys ? say("how3", { keys }) : say("how3NoKeys");
  $("make").disabled = !site;
  $("noKeys").hidden = Boolean(keys);
  document.querySelectorAll("kbd").forEach((k) => (k.textContent = keys || say("notSet")));
  $("make").querySelector("kbd").hidden = !keys;
  const level = document.querySelector(`[name=level][value="${settings.level || "L1"}"]`);
  if (level) level.checked = true;
  $("copy").checked = settings.copy;
  document.querySelectorAll("#sites input").forEach((i) => (i.checked = !settings.sitesOff.includes(i.value)));
  showMessage(shown);
  drawStats();
}

async function checkBridge() {
  const r = await chrome.runtime.sendMessage({ type: "sudd-stats" });
  bridgeUp = r.code !== "offline"; // an older bridge answers 404: it can shorten, it just has no results to show
  stats = r.ok ? r.data.days : null;
  if (r.ok && !settings.level) settings.level = r.data.level; // shown only, not saved: sudd's own setting stays in charge
}

function openTab(name) {
  document.querySelectorAll("[role=tab]").forEach((t) => {
    const on = t.id === "tab-" + name;
    t.setAttribute("aria-selected", on);
    t.tabIndex = on ? 0 : -1;
    $(t.getAttribute("aria-controls")).hidden = !on;
  });
}

$("make").onclick = async () => {
  $("make").disabled = true;
  $("make").firstElementChild.textContent = say("busy");
  $("msg").textContent = "";
  $("undo").hidden = true;
  const r = (await chrome.runtime.sendMessage({ type: "sudd-run", tab: { id: tab.id, url: tab.url } })) || { ok: false, code: "reload" };
  if (r.text && settings.copy && !r.copied) {
    try {
      await navigator.clipboard.writeText(r.text);
      r.copied = true;
    } catch (e) {
      /* the text is still in the message box */
    }
  }
  await checkBridge();
  shown = r;
  draw();
  $("undo").hidden = !r.ok;
};

$("undo").onclick = async () => {
  const r = await chrome.tabs.sendMessage(tab.id, { type: "sudd-undo" }).catch(() => null);
  $("undo").hidden = true;
  showMessage(r && r.ok ? { code: "undone" } : { ok: false, code: "reload" });
};

$("again").onclick = async () => {
  await checkBridge();
  draw();
};
$("copyCmd").onclick = async () => {
  await navigator.clipboard.writeText($("cmd").textContent);
  $("copyCmd").textContent = say("copiedBtn");
};
$("levels").onchange = (e) => save({ level: e.target.value });
$("copy").onchange = (e) => save({ copy: e.target.checked });
$("sites").onchange = () => save({ sitesOff: [...document.querySelectorAll("#sites input:not(:checked)")].map((i) => i.value) });
$("coffee").onclick = () => $("pay").showModal();
document.querySelectorAll("[data-keys]").forEach((b) => (b.onclick = () =>
  chrome.commands.openShortcutSettings ? chrome.commands.openShortcutSettings() : chrome.tabs.create({ url: "chrome://extensions/shortcuts" })));
document.querySelectorAll("[data-lang]").forEach((b) => (b.onclick = () => (save({ lang: b.dataset.lang }), draw())));
document.querySelectorAll("[data-days]").forEach((b) => (b.onclick = () => ((days = b.dataset.days), drawStats())));
const tabs = [...document.querySelectorAll("[role=tab]")];
tabs.forEach((t, i) => {
  t.onclick = () => openTab(t.getAttribute("aria-controls"));
  t.onkeydown = (e) => {
    const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (!step) return;
    const next = tabs[(i + step + tabs.length) % tabs.length];
    next.click();
    next.focus();
  };
});

(async () => {
  settings = await chrome.storage.local.get(SUDD_DEFAULTS);
  document.documentElement.classList.toggle("welcome", WELCOME);
  keys = (await chrome.commands.getAll()).find((c) => c.name === "distill")?.shortcut || "";
  $("cmd").textContent = /Win/.test(navigator.platform)
    ? 'python "$HOME\\.claude\\skills\\sudd\\scripts\\sudd_bridge.py" --autostart on'
    : "python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py --autostart on";
  for (const [host, name] of Object.entries(SUDD_SITES)) {
    const label = document.createElement("label");
    label.className = "switch line";
    const input = Object.assign(document.createElement("input"), { type: "checkbox", value: host });
    input.setAttribute("role", "switch");
    label.append(Object.assign(document.createElement("span"), { textContent: name }), input);
    $("sites").append(label);
  }
  [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  site = suddSite(tab.url);
  openTab("home");
  await checkBridge();
  draw();
  const state = site && (await chrome.tabs.sendMessage(tab.id, { type: "sudd-state" }).catch(() => null));
  $("undo").hidden = !(state && state.canUndo);
})();
