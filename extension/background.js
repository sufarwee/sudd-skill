// Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
// Talks to the local sudd bridge (127.0.0.1), so no web page has to, and handles the keyboard shortcut.

if (globalThis.importScripts) importScripts("i18n.js"); // Firefox loads it from its manifest

const BRIDGE = "http://127.0.0.1:8765";

async function bridge(path, body) {
  let res;
  try {
    // POST for everything: browsers always add the Origin header to it, which is how the bridge knows the caller
    res = await fetch(BRIDGE + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body || {}) });
  } catch (e) {
    return { ok: false, code: "offline" };
  }
  const data = await res.json().catch(() => ({}));
  if (!res.ok) return { ok: false, code: "failed", status: res.status, error: data.error || `HTTP ${res.status}` };
  return { ok: true, data };
}

async function distill(tab) {
  if (!suddSite(tab.url)) return { ok: false, code: "openSite" };
  try {
    return await chrome.tabs.sendMessage(tab.id, { type: "sudd-distill" });
  } catch (e) {
    // the tab was open before the extension was installed or updated: add the script now
    try {
      await chrome.scripting.executeScript({ target: { tabId: tab.id }, files: ["i18n.js", "content.js"] });
      return await chrome.tabs.sendMessage(tab.id, { type: "sudd-distill" });
    } catch (err) {
      return { ok: false, code: "reload" };
    }
  }
}

// first install only, not updates: show what to do next
chrome.runtime.onInstalled.addListener(({ reason }) => {
  if (reason === "install") chrome.tabs.create({ url: chrome.runtime.getURL("popup.html#welcome") });
});

chrome.commands.onCommand.addListener(async (command) => {
  if (command !== "distill") return;
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (tab) distill(tab);
});

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  const job =
    msg.type === "sudd-fetch" ? bridge("/distill", { text: msg.text, level: msg.level || undefined })
    : msg.type === "sudd-stats" ? bridge("/stats")
    : msg.type === "sudd-run" ? distill(msg.tab)
    : null;
  if (!job) return;
  job.then(sendResponse);
  return true; // keep the channel open for the async reply
});
