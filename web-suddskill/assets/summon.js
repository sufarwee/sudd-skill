// Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
// Scenes for the summon, compare, whole-session and path sections. Uses P, pts, el, box, wire and grid from the page's own script.
// One rule in every scene: solid yellow = the model you called, yellow outline = your session, dark = not used.
(()=>{
const TH=document.documentElement.lang==="th",tr=(en,th)=>TH?th:en,$=id=>document.getElementById(id),Y="#ffc61a",INK="#f3f2ec";
const say=(svg,x,y,text,{size=20,fill=INK,weight=600,anchor="middle"}={})=>{el("text",{x,y,"text-anchor":anchor,fill,"font-family":"Lexend, Sarabun, sans-serif","font-weight":weight,"font-size":size,stroke:"#0b0b0c","stroke-width":5,"stroke-linejoin":"round","paint-order":"stroke"},svg).textContent=text};
const dash=(svg,a)=>el("polyline",{points:pts(a),stroke:Y,"stroke-width":1.8,"stroke-dasharray":"2 6","stroke-linecap":"round",fill:"none"},svg);
const quiet=(svg,a)=>el("polyline",{points:pts(a),stroke:"#3a3a40","stroke-width":1.5,fill:"none"},svg);

// 1. your session on the left, three helpers on the right
const JOB={
  haiku:{on:["haiku"],cmd:"@agent-suddsummon-haiku ",text:tr("Simple, repetitive work: sort or rename files, pull data into a table.","งานง่ายๆ ซ้ำๆ เช่น จัดไฟล์ เปลี่ยนชื่อไฟล์ ดึงข้อมูลลงตาราง")},
  sonnet:{on:["sonnet"],cmd:"@agent-suddsummon-sonnet ",text:tr("Hands-on work, such as editing many files while you stay in an Opus session.","งานลงมือทำ เช่น แก้หลายไฟล์ โดยที่คุณยังอยู่ในห้อง Opus")},
  opus:{on:["opus"],cmd:"@agent-suddsummon-opus ",text:tr("Checks finished work and fixes what is wrong. Add “do not fix” to get a report only.","ตรวจงานที่เสร็จแล้วและแก้จุดที่ผิด เติม “ไม่ต้องแก้” ถ้าอยากได้แค่รายงาน")},
  orchestvee:{on:["sonnet","opus"],cmd:"/orchestvee ",text:tr("The whole job in one command: Sonnet works, then Opus checks and fixes.","ทำทั้งงานในคำสั่งเดียว: Sonnet ทำ แล้ว Opus ตรวจและแก้")}};
const HELP=[["opus","Opus",-150,70],["sonnet","Sonnet",-40,44],["haiku","Haiku",70,20]];
function summon(k){
  const s=$("sum-scene"),j=JOB[k];s.replaceChildren();grid(s,5,45);
  HELP.forEach(([id,,y])=>{const a=[[-110,-30,6],[10,-30,6],[10,y,6],[115,y,6]];j.on.includes(id)?wire(s,a):quiet(s,a)});
  HELP.forEach(([id,name,y,h])=>box(s,{x:115,y,w:82,h,lit:j.on.includes(id),label:name,size:20}));
  box(s,{x:-110,y:-30,w:96,h:44,accent:true,label:tr("session","ห้องคุณ"),size:20});
  say(s,-104,10,tr("same model","โมเดลเดิม"));say(s,88,-114,tr("brief out","ส่งโจทย์ไป"),{fill:Y});say(s,88,-88,tr("report back","ได้รายงานกลับ"));
  $("sum-text").textContent=j.text;$("sum-cmd").textContent=j.cmd+tr("your task","งานของคุณ");$("sum-copy").dataset.copy=j.cmd;
  document.querySelectorAll("[data-sum]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.sum===k));
}
document.querySelectorAll("[data-sum]").forEach(b=>b.onclick=()=>summon(b.dataset.sum));
summon("opus");

// 2. the same session bar three times; only the place where Opus works changes
const bar=(s,o)=>box(s,{y:45,d:56,h:20,size:19,...o});
let s=$("cmp-advisor");grid(s,4,45);bar(s,{x:0,w:330,accent:true,label:"Sonnet"});
[-95,85].forEach(x=>{dash(s,[[x,45,20],[x,45,96]]);box(s,{x,y:45,z:96,w:66,h:16,lit:true,label:"Opus",size:20})});
s=$("cmp-opusplan");grid(s,4,45);bar(s,{x:-105,w:120,lit:true,label:"Opus"});bar(s,{x:70,w:190,accent:true,label:"Sonnet"});
{dash(s,[[-35,45,0],[-35,45,122]]);const[x,y]=P(-35,45,122);say(s,x+20,y-12,tr("switch: cache restarts","สลับ: cache เริ่มใหม่"),{fill:Y})}
// a session that keeps going while the helper does one job beside it
const beside=(id,main,helper)=>{const s=$(id);grid(s,4,45);wire(s,[[-95,45,8],[-95,-75,8],[-35,-75,8]]);wire(s,[[80,-75,8],[125,-75,8],[125,45,8]]);
  box(s,{x:22,y:-75,w:112,d:70,h:44,lit:true,label:helper,size:22});bar(s,{x:0,w:330,accent:true,label:main});
  let[x,y]=P(-95,-40,8);say(s,x-10,y-14,tr("brief","โจทย์"),{anchor:"end"});[x,y]=P(125,-40,8);say(s,x+8,y+20,tr("report","รายงาน"),{anchor:"start"})};
beside("cmp-summon","Sonnet","Opus");

// 3. the two rooms people really use
beside("room-opus","Opus","Sonnet");
beside("room-sonnet","Sonnet","Opus");

// 4. orchestvee in a Sonnet session (A) and an Opus session (B)
const chain=(id,list)=>{const s=$(id),n=list.length,step=n>2?125:170;grid(s,4,45);
  const X=i=>(i-(n-1)/2)*step;for(let i=0;i<n-1;i++)wire(s,[[X(i),0,8],[X(i+1),0,8]]);
  list.forEach(([label,does,o],i)=>{box(s,{x:X(i),y:0,w:86,h:46,label,size:19,...o});const[x,y]=P(X(i)-43,43,0);say(s,x+(n>2?20:8),y+76,does)})};
const works=tr("works","ทำงาน"),checks=tr("checks, fixes","ตรวจและแก้");
chain("or-a",[["Sonnet",works,{accent:true}],["Opus",checks,{lit:true}]]);
chain("or-b",[["Opus",tr("briefs","เขียนโจทย์"),{accent:true}],["Sonnet",works,{lit:true}],["Opus",checks,{lit:true}]]);

// 5. where the original text goes: CLI (main), then web and desktop apps (extra)
s=$("path-cli");grid(s,5,45);wire(s,[[-150,-50,8],[125,-50,8],[125,0,8]]);wire(s,[[-150,-50,8],[-150,70,8],[125,70,8],[125,0,8]]);
box(s,{x:-150,y:-50,w:112,h:20,accent:true,label:tr("your text","ต้นฉบับ"),size:23});box(s,{x:130,y:8,w:100,h:66,label:tr("model","โมเดล"),size:24});box(s,{x:-40,y:70,w:100,h:20,lit:true,label:tr("English","อังกฤษ"),size:23});
s=$("path-web");grid(s,4,45);wire(s,[[-150,10,8],[130,10,8]]);dash(s,[[48,10,8],[48,78,8]]);
box(s,{x:-150,y:10,w:102,h:20,accent:true,label:tr("your text","ต้นฉบับ"),size:20});box(s,{x:-22,y:10,w:74,h:44,lit:true,label:"sudd",size:22});box(s,{x:130,y:10,w:92,h:62,label:tr("model","โมเดล"),size:22});
{const[x,y]=P(48,78,8);say(s,x+14,y+26,tr("English only","อังกฤษอย่างเดียว"),{fill:Y,anchor:"end"})}
s=$("path-app");grid(s,4,45);wire(s,[[-140,-30,8],[110,-30,8]]);dash(s,[[110,-30,8],[110,95,8],[60,95,8]]);
box(s,{x:-140,y:-30,w:102,h:20,accent:true,label:tr("your text","ต้นฉบับ"),size:20});box(s,{x:110,y:-30,w:92,h:62,label:tr("model","โมเดล"),size:22});box(s,{x:35,y:95,w:74,h:18,lit:true,label:"MCP",size:20});

document.querySelectorAll("[data-copy]").forEach(b=>{const was=b.textContent;b.onclick=async()=>{
  try{await navigator.clipboard.writeText(b.dataset.copy);b.textContent=tr("Copied","คัดลอกแล้ว")}
  catch{getSelection().selectAllChildren(b.previousElementSibling);b.textContent=tr("Press ⌘C","กด ⌘C")}
  setTimeout(()=>b.textContent=was,1600)}});
})();
