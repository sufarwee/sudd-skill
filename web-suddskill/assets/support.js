/* Buy Me a Coffee: nav, hero and footer buttons plus the PromptPay dialog, shared by every page.
   Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com */
(() => {
  const URL_PAY = "https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E";
  const th = document.documentElement.lang === "th";
  const t = th
    ? { btn: "เลี้ยงกาแฟ", title: "สนับสนุนผู้พัฒนา sudd", text: "ถ้า sudd ช่วยประหยัด token ให้คุณได้ เลี้ยงกาแฟสักแก้วจะดีใจมาก ขอบคุณครับ", pay: "โอนผ่าน TrueMoney", close: "ปิด", alt: "QR พร้อมเพย์ของ Sufarwee Dunyamat" }
    : { btn: "Buy me a coffee", title: "Support the sudd developer", text: "If sudd saves you tokens, a coffee is greatly appreciated. Thank you for your support.", pay: "Donate via TrueMoney", close: "Close", alt: "PromptPay QR code of Sufarwee Dunyamat" };
  const qr = new URL("promptpay-qr.svg", document.currentScript.src).href;
  const cup = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM17 11h1a3 3 0 0 1 0 6h-1.5M8 3v3M13 3v3"/></svg>';

  document.head.insertAdjacentHTML("beforeend", `<style>
.bmc{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:40px;padding:0 16px;border:0;border-radius:999px;background:#ff9d2e;color:#0b0b0c;font:700 14.5px/1.2 inherit;font-family:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}
.bmc:hover,.bmc-pay:hover{background:#ffb257}
.bmc:focus-visible,.bmc-dlg :focus-visible{outline:2px solid #ffc61a;outline-offset:3px}
.bmc svg{flex:none;width:20px;height:20px;margin:0}
.bmc span{display:inline;margin:0;white-space:nowrap;font:inherit;color:inherit}
nav .bmc{margin:-8px 0}
.hero .bmc{margin-top:16px;min-height:44px}
footer .bmc{display:flex;width:fit-content;margin:0 0 14px;min-height:44px}
@media(max-width:900px){nav .bmc span{display:none}nav .bmc{width:40px;padding:0}}
@media(max-width:700px){nav.wrap>div .bmc{order:1;width:36px;min-height:36px;margin:0}}
.bmc-dlg{position:fixed;inset:0;margin:auto;height:fit-content;box-sizing:border-box;width:min(380px,calc(100vw - 32px));max-height:calc(100dvh - 32px);overflow:auto;padding:22px;border:1px solid #2a2a2e;border-radius:18px;background:#141416;color:#f3f2ec;text-align:center}
.bmc-dlg::backdrop{background:rgba(0,0,0,.72)}
.bmc-dlg h2{margin:0 0 8px;font-size:19px;line-height:1.35;letter-spacing:0}
.bmc-dlg p{margin:0 0 14px;color:#a4a29a;font-size:14.5px;line-height:1.6}
.bmc-dlg img{display:block;width:min(280px,100%,40dvh);height:auto;margin:0 auto 6px}
.bmc-pay,.bmc-close{box-sizing:border-box;display:flex;align-items:center;justify-content:center;width:100%;min-height:46px;margin-top:8px;border:0;border-radius:12px;font:700 15px/1.2 inherit;font-family:inherit;text-decoration:none;cursor:pointer}
.bmc-pay{background:#ff9d2e;color:#0b0b0c}
.bmc-close{background:#2a2a2e;color:#f3f2ec}
</style>`);

  document.body.insertAdjacentHTML("beforeend", `<dialog class="bmc-dlg" aria-labelledby="bmc-title">
<h2 id="bmc-title">${t.title}</h2><p>${t.text}</p>
<img src="${qr}" width="480" height="560" alt="${t.alt}" loading="lazy">
<a class="bmc-pay" href="${URL_PAY}" target="_blank" rel="noopener noreferrer">${t.pay} ↗</a>
<form method="dialog"><button class="bmc-close">${t.close}</button></form></dialog>`);
  const dlg = document.querySelector(".bmc-dlg");
  dlg.addEventListener("click", e => { // backdrop click
    const r = dlg.getBoundingClientRect();
    if (e.target === dlg && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) dlg.close();
  });

  const button = () => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "bmc";
    b.innerHTML = `${cup}<span>${t.btn}</span>`;
    b.setAttribute("aria-label", t.btn);
    b.setAttribute("aria-haspopup", "dialog");
    b.onclick = () => dlg.showModal();
    return b;
  };
  const nav = document.querySelector("nav.wrap > div");
  if (nav) nav.insertBefore(button(), nav.querySelector(".lang"));
  const hero = [...document.querySelectorAll(".hero .howto")].pop();
  if (hero) hero.after(button());
  const foot = document.querySelector("footer .wrap");
  if (foot) foot.querySelector(".sign") ? foot.querySelector(".sign").after(button()) : foot.prepend(button());
})();
