// Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
// Background service worker: routes the composer text to the local sudd bridge over
// 127.0.0.1, so the content script never has to deal with the page's CORS policy.

const BRIDGE = "http://127.0.0.1:8765";

async function fetchDistill(text) {
  const res = await fetch(`${BRIDGE}/distill`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || `bridge HTTP ${res.status}`);
  return data;
}

function ping(tabId) {
  return new Promise((resolve) => {
    chrome.tabs.sendMessage(tabId, { type: "sudd-distill" }, () => {
      resolve(chrome.runtime.lastError === undefined);
    });
  });
}

async function trigger(tabId) {
  let ok = await ping(tabId);
  if (!ok) {
    // Page not one of our matches, or content script not injected yet — inject manually.
    try {
      await chrome.scripting.executeScript({ target: { tabId }, files: ["content.js"] });
      ok = await ping(tabId);
    } catch (e) {
      /* unsupported page */
    }
  }
}

chrome.action.onClicked.addListener(async (tab) => {
  if (tab && tab.id) await trigger(tab.id);
});

chrome.commands.onCommand.addListener(async (command) => {
  if (command !== "distill") return;
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (tab && tab.id) await trigger(tab.id);
});

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  if (msg && msg.type === "sudd-fetch") {
    fetchDistill(msg.text)
      .then((data) => sendResponse({ ok: true, data }))
      .catch((err) => sendResponse({ ok: false, error: err.message }));
    return true; // keep the channel open for the async reply
  }
});