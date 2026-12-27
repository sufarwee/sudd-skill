// Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
// Content script for claude.ai / chatgpt.com / gemini.google.com.
// On toolbar click or the keyboard command, it reads the composer, distills it through the
// local bridge, writes the English spec back, and (as a fallback) copies it to the clipboard.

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
      el.style.cssText =
        "position:fixed;bottom:24px;right:24px;z-index:2147483647;background:#111;color:#fff;" +
        "padding:10px 14px;border-radius:10px;font:13px/1.4 system-ui;max-width:70vw;" +
        "box-shadow:0 8px 30px rgba(0,0,0,.35);white-space:pre-wrap;";
      document.body.appendChild(el);
    }
    el.textContent = msg;
    clearTimeout(window.__suddToastTimer);
    window.__suddToastTimer = setTimeout(() => el.remove(), 4000);
  }

  async function distillFlow() {
    const composer = getComposer();
    const text = readComposer(composer).trim();
    if (!text) return toast("sudd: no text in the composer.");
    if (!/[^\x00-\x7F]/.test(text)) return toast("sudd: already English — nothing to distill.");

    toast("sudd: distilling…");
    try {
      const reply = await chrome.runtime.sendMessage({ type: "sudd-fetch", text });
      if (!reply || !reply.ok) throw new Error(reply ? reply.error : "no reply");
      const distilled = reply.data.distilled || "";
      const savings = reply.data.savings || "";
      if (!distilled) throw new Error("empty result");

      // Always copy to the clipboard as a fallback, then try to write the composer in place.
      try {
        await navigator.clipboard.writeText(distilled);
      } catch (e) {
        /* clipboard may be denied */
      }
      setComposer(composer, distilled);
      const pct = /(\d+% shorter)/.exec(savings);
      toast(`${pct ? pct[1] + " — " : ""}distilled into the composer (also copied to clipboard).`);
    } catch (e) {
      toast(
        "sudd: " + e.message +
          ". Is the bridge running? Start it with: python3 sudd_bridge.py",
      );
    }
  }

  chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
    if (msg && msg.type === "sudd-distill") {
      distillFlow();
      sendResponse({ ok: true });
    }
  });
})();