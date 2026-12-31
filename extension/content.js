// Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
// Content script for the chat sites in SUDD_SITES (i18n.js).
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

  const pause = (ms) => new Promise((r) => setTimeout(r, ms));
  const squash = (t) => t.replace(/\s+/g, "");

  // Replace the text the way typing does, so the site's own editor (React, ProseMirror, Lexical, Quill) records it.
  // Setting .value directly would only change the screen: React sites would still send the old text.
  async function setComposer(el, text) {
    el.focus();
    const field = "value" in el;
    if (!field) text = text.replace(/\s*\n/g, " \n"); // Meta AI and Kimi drop line breaks: keep the words apart
    if (el.tagName === "INPUT") text = text.replace(/\s*\n\s*/g, " "); // one-line box
    if (field) el.select();
    else window.getSelection().selectAllChildren(el);
    await pause(60); // editors read the new selection from an event
    if (!document.execCommand("insertText", false, text) && field) {
      const proto = el.tagName === "INPUT" ? HTMLInputElement : HTMLTextAreaElement;
      Object.getOwnPropertyDescriptor(proto.prototype, "value").set.call(el, text);
      el.dispatchEvent(new Event("input", { bubbles: true }));
    }
    await pause(250); // a site that refuses puts its own text back
    return squash(readComposer(el)) === squash(text);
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
    if (settings.sitesOff.includes(suddSite(location.href))) return { ok: false, code: "siteOff" };
    const composer = getComposer();
    const text = readComposer(composer).trim();
    if (!text) return { ok: false, code: "noText" };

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
    const written = await setComposer(composer, distilled);
    last = { el: composer, original: text };
    if (!written) return { ok: false, code: "blocked", text: distilled, copied };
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
      if (!last || !last.el.isConnected) return void sendResponse({ ok: false });
      setComposer(last.el, last.original).then((ok) => {
        if (ok) last = null;
        sendResponse({ ok });
      });
      return true;
    }
    if (msg.type === "sudd-state") sendResponse({ canUndo: Boolean(last && last.el.isConnected) });
  });
})();
