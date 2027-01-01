/* Buy Me a Coffee: nav, hero and footer buttons plus the PromptPay dialog, shared by every page.
   Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com */
(() => {
  const URL_PAY = "https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E";
  const th = document.documentElement.lang === "th";
  const t = th
    ? { btn: "เลี้ยงกาแฟ", short: "กาแฟ", title: "สนับสนุนผู้พัฒนา sudd", text: "ถ้า sudd ช่วยประหยัด token ให้คุณได้ เลี้ยงกาแฟสักแก้วจะดีใจมาก ขอบคุณครับ", pay: "โอนผ่าน TrueMoney", close: "ปิด", alt: "QR พร้อมเพย์ของ Sufarwee Dunyamat" }
    : { btn: "Buy me a coffee", short: "Coffee", title: "Support the sudd developer", text: "If sudd saves you tokens, a coffee is greatly appreciated. Thank you for your support.", pay: "Donate via TrueMoney", close: "Close", alt: "PromptPay QR code of Sufarwee Dunyamat" };
  const qr = new URL("promptpay-qr.svg", document.currentScript.src).href;
  const cup = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM17 11h1a3 3 0 0 1 0 6h-1.5M8 3v3M13 3v3"/></svg>';

  const gh = '<svg class="gh" viewBox="0 0 16 16" width="24" height="24" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>';

  document.head.insertAdjacentHTML("beforeend", `<style>
.bmc{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:40px;padding:0 16px;border:0;border-radius:999px;background:#ff9d2e;color:#0b0b0c;font:700 14.5px/1.2 inherit;font-family:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}
.bmc:hover,.bmc-pay:hover{background:#ffb257}
.bmc:focus-visible,.bmc-dlg :focus-visible{outline:2px solid #ffc61a;outline-offset:3px}
.bmc svg{flex:none;width:20px;height:20px;margin:0}
.bmc span{display:inline;margin:0;white-space:nowrap;font:inherit;color:inherit}
nav .bmc{margin:-8px 0}
.hero .bmc{margin-top:16px;min-height:44px}
footer .bmc{flex:none;min-height:36px;padding:0 14px}
footer .bmc svg{width:18px;height:18px}
.foot-row{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px}
footer .foot-row p{margin:0!important;max-width:none;font-size:15px;line-height:1.6;color:#f3f2ec}
footer .foot-row p{display:flex;align-items:center;gap:6px;white-space:nowrap}
footer .foot-row p a{display:inline-flex;align-items:center}
footer .foot-row .gh{display:inline-block;vertical-align:-2px;margin-right:6px}
footer .foot-links{display:flex;flex-wrap:wrap;gap:4px 20px;margin:12px 0 0!important;max-width:none;font-size:15px;line-height:1.6;color:#f3f2ec}
footer .short{display:none}
@media(max-width:700px){footer .foot-row{flex-wrap:nowrap;gap:12px}footer .long{display:none}footer .short{display:inline}}
@media(max-width:360px){footer .foot-row{gap:8px}footer .foot-row p{font-size:13px}footer .bmc{padding:0 10px}}
footer .foot-row .gh{width:16px;height:16px}
footer .wrap>.foot-end{margin:24px 0 0!important;padding-top:16px;border-top:1px solid #2a2a2e;max-width:none;font-size:13px;line-height:1.6;color:#f3f2ec}
/* phones only: nothing under 13px, and 44px to tap without making the buttons look bigger */
@media(max-width:860px),(pointer:coarse){
code,article code,article code.k{font-size:max(13px,.88em)}
.copy,.code button,.term pre,.tag{font-size:13px!important}
nav.wrap>div a:not(.lang):not(.ghlink){font-size:13px;min-height:44px}
nav.wrap>a:has(>b),footer .foot-row a,footer .foot-links a,.jumps a,aside a,main p>a[href]:only-child{display:inline-flex;align-items:center;min-height:44px}
nav .bmc,nav .lang,nav .ghlink,footer .bmc,.btn,.line button,.levels button,.copy,.code button{position:relative}
.copy,.code button{position:absolute}
nav .bmc::after,nav .lang::after,nav .ghlink::after,footer .bmc::after,.btn::after,.line button::after,.levels button::after,.copy::after,.code button::after{content:"";position:absolute;left:50%;top:50%;width:max(100%,44px);height:max(100%,44px);transform:translate(-50%,-50%)}
summary{padding-block:10px;min-height:44px}
.docs aside{gap:0 20px}
}
footer:has(.foot-row){padding-bottom:max(16px,env(safe-area-inset-bottom))}
@media(max-width:900px){nav .bmc span{display:none}nav .bmc{width:40px;padding:0}}
@media(max-width:700px){
nav.wrap>div a.lang,nav.wrap>div a.ghlink{order:0}
nav.wrap>div .bmc{order:1;width:36px;height:36px;min-height:0;margin:0}
nav.wrap>div a.ghlink{border-color:#2a2a2e;background:#141416}
nav.wrap>div a.ghlink svg{width:20px;height:20px}
}
.bmc-dlg{position:fixed;inset:0;margin:auto;height:fit-content;box-sizing:border-box;width:min(380px,calc(100vw - 32px));max-height:calc(100dvh - 32px);overflow:auto;padding:22px;border:1px solid #2a2a2e;border-radius:18px;background:#141416;color:#f3f2ec;text-align:center}
.bmc-dlg::backdrop{background:rgba(0,0,0,.72)}
.bmc-dlg h2{margin:0 0 8px;font-size:19px;line-height:1.35;letter-spacing:0}
.bmc-dlg p{margin:0 0 14px;color:#dddbd3;font-size:14.5px;line-height:1.6}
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
  const links = foot && foot.querySelector("p:not(.sign)"); // coffee, then the links; the credit stays last
  if (links) {
    const row = document.createElement("div");
    row.className = "foot-row";
    links.before(row);
    const end = document.createElement("p"); // some pages keep the credit as bare text after the links
    end.className = "foot-end";
    while (links.nextSibling) {
      const n = links.nextSibling;
      n.remove();
      end.append(...(n.nodeName === "P" ? n.childNodes : [n]));
    }
    foot.append(end);
    const repo = document.createElement("p"); // the same line on every page
    repo.innerHTML = `<a href="https://github.com/sufarwee/sudd-skill">${gh}<span class="long">github.com/sufarwee/</span>sudd-skill</a> · <a href="https://www.npmjs.com/package/sudd-skill">npm</a> · <a href="https://pypi.org/project/sudd-skill/">PyPI</a>`;
    const coffee = button();
    coffee.querySelector("span").innerHTML = `<span class="long">${t.btn}</span><span class="short">${t.short}</span>`;
    const pages = [...links.querySelectorAll("a")].filter(a => !/github\.com\/sufarwee\/sudd-skill$|npmjs|pypi/.test(a.href));
    row.append(coffee, repo);
    links.replaceChildren(...pages);
    links.className = "foot-links";
    pages.length ? row.after(links) : links.remove();
  }
})();
