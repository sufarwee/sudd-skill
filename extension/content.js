// Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
// Content script for claude.ai / chatgpt.com / gemini.google.com.
// On the popup button or the keyboard shortcut it reads the message box, gets the short English
// version through background.js, writes it back and copies it as a backup.

(function () {
  if (window.__suddInjected) return;
  window.__suddInjected = true;

  function isEditable(el) {
    if (!el) return false;
    const tag = (el.tagName || "").toLowerCase();
    if (tag === "textarea" || tag === "input" || tag === "select") return true;
    if (tag === "rich-textarea") return true;
    return el.isContentEditable === true;
  }

  function getComposer() {
    const active = document.activeElement;
    if (active && isEditable(active)) return active;
    const selectors = [
      'div.ProseMirror',
      '[contenteditable="true"]',
      'div[contenteditable]',
      'div[role="textbox"]',
      'rich-textarea',
      'textarea',
    ];
    for (const s of selectors) {
      const node = document.querySelector(s);
      if (node && node.isConnected) return node;
    }
    return null;
  }

  function readComposer(el) {
    if (!el) return "";
    const tag = (el.tagName || "").toLowerCase();
    if (tag === "textarea" || tag === "input" || tag === "select") return el.value;
    return el.innerText || el.textContent || "";
  }

  function setComposer(el, text) {
    if (!el) return false;
    el.focus();
    const tag = (el.tagName || "").toLowerCase();
    if (tag === "textarea" || tag === "input" || tag === "select") {
      el.value = text;
      el.dispatchEvent(new Event("input", { bubbles: true }));
      return true;
    }
    // contenteditable / ProseMirror: select everything, then replace with the new text so
    // the framework records the change. Fall back to textContent if execCommand is gone.
    try {
      const range = document.createRange();
      range.selectNodeContents(el);
      const sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
      const replaced = document.execCommand("insertText", false, text);
      if (!replaced) el.textContent = text;
      el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
      return true;
    } catch (e) {
      el.textContent = text;
      el.dispatchEvent(new InputEvent("input", { bubbles: true, data: text }));
      return false;
    }
  }

  function toast(msg) {
    let el = document.getElementById("__sudd_toast");
    if (!el) {
      el = document.createElement("div");
      el.id = "__sudd_toast";
      el.setAttribute("role", "status");
      el.style.cssText =
        "position:fixed;bottom:24px;right:24px;z-index:2147483647;background:#0b0b0c;color:#fff;border:1px solid #ffc61a;" +
        "padding:12px 16px;border-radius:10px;font:15px/1.5 system-ui,sans-serif;max-width:min(360px,80vw);";
      document.body.appendChild(el);
    }
    el.textContent = msg;
    clearTimeout(window.__suddToastTimer);
    window.__suddToastTimer = setTimeout(() => el.remove(), 6000);
  }

  let last = null; // { el, original } of the newest change, for "Bring back my text"
  let busy = false;

  async function distillFlow(settings) {
    const host = location.hostname.replace("chat.openai.com", "chatgpt.com");
    if (settings.sitesOff.includes(host)) return { ok: false, code: "siteOff" };
    const composer = getComposer();
    const text = readComposer(composer).trim();
    if (!text) return { ok: false, code: "noText" };
    if (!/[^\x00-\x7F]/.test(text.replace(/[^\p{L}]/gu, ""))) return { ok: false, code: "english" };

    toast(suddSay(settings.lang, "busy"));
    const reply = await chrome.runtime.sendMessage({ type: "sudd-fetch", text, level: settings.level });
    if (!reply.ok) return reply;
    const distilled = reply.data.distilled || "";
    if (!distilled) return { ok: false, code: "failed", error: "empty result" };

    let copied = false;
    if (settings.copy) {
      try {
        await navigator.clipboard.writeText(distilled);
        copied = true;
      } catch (e) {
        /* the popup has the focus: it copies the text itself */
      }
    }
    // the user kept typing or already sent the message: never overwrite that
    if (!composer.isConnected || readComposer(composer).trim() !== text) return { ok: false, code: "changed", text: distilled, copied };
    setComposer(composer, distilled);
    last = { el: composer, original: text };
    const pct = /(\d+)% shorter/.exec(reply.data.savings || "");
    return { ok: true, pct: pct ? Number(pct[1]) : 0, text: distilled, copied };
  }

  chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
    if (msg.type === "sudd-distill") {
      if (busy) return;
      busy = true;
      chrome.storage.local.get(SUDD_DEFAULTS).then(async (settings) => {
        let r;
        try {
          r = await distillFlow(settings);
        } catch (e) {
          r = { ok: false, code: "failed", error: e.message };
        }
        busy = false;
        toast(suddMessage(settings.lang, r));
        sendResponse(r);
      });
      return true;
    }
    if (msg.type === "sudd-undo") {
      const ok = Boolean(last && last.el.isConnected && setComposer(last.el, last.original));
      if (ok) last = null;
      sendResponse({ ok });
    }
    if (msg.type === "sudd-state") sendResponse({ canUndo: Boolean(last && last.el.isConnected) });
  });
})();
