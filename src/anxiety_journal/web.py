"""Trilingual page for ARA 1122 (EN default, PT, ES).

Purple/amber trigger-registry dashboard: weekly intensity chart as the hero,
trigger cloud, perceived-symptom and strategy frequencies, a form to add a
record and analyse it on the page, and a permanent crisis/limits notice.
"""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1122 — Anxiety Diary</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#4c1d95,transparent),radial-gradient(820px 520px at 112% 108%,#78350f,transparent),#140826;color:#f5efff}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#e9d5ff;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#8b5cf6,#f59e0b);color:#1c0b33}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#cdb8ef;max-width:760px;line-height:1.55}
.crisis{margin-top:16px;border:2px solid #f59e0b;background:rgba(245,158,11,.14);border-radius:20px;padding:16px 20px;line-height:1.6;color:#fef3c7}
.grid{display:grid;grid-template-columns:1.35fr 1fr;gap:18px;margin-top:22px}@media(max-width:900px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:30px;display:block;color:#fbbf24}.kpi span{color:#cdb8ef;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.cloud{display:flex;flex-wrap:wrap;gap:10px;align-items:center;line-height:1.2}
.cloud span{background:rgba(139,92,246,.22);border:1px solid rgba(167,139,250,.55);border-radius:999px;padding:6px 14px;color:#ede9fe}
.cloud span.hot{background:rgba(245,158,11,.25);border-color:#f59e0b;color:#fef3c7}
.rows{display:flex;flex-wrap:wrap;gap:8px}.rows span{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:999px;padding:7px 13px;font-size:14px}
.rows b{color:#fbbf24}
form{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px}
label{display:flex;flex-direction:column;gap:6px;font-size:13px;color:#cdb8ef;text-transform:uppercase;letter-spacing:.06em}
input,textarea{width:100%;border-radius:14px;border:1px solid rgba(255,255,255,.22);background:#1d0b38;color:#f5efff;padding:12px;font-size:15px}
input[type=range]{accent-color:#f59e0b;padding:6px 0}
textarea{min-height:110px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#8b5cf6,#f59e0b);color:#1c0b33;cursor:pointer;margin-top:14px}
.note{color:#b7a3dd;font-size:14px;line-height:1.6;margin-top:14px}
.bar-label{fill:#fbbf24;font:700 19px system-ui}.axis{fill:#c9b3ec;font:13px system-ui}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1122</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="crisis" data-i18n="crisis"></div>
<div class="grid">
<section class="card"><h2 data-i18n="weekly"></h2><div id="chart"></div>
<p class="note" data-i18n="weeklyhint"></p>
<h2 data-i18n="triggers"></h2><div class="cloud" id="cloud"></div>
<p class="note" data-i18n="triggershint"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="entries"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="mean"></span><b id="k-mean">–</b></div>
<div class="kpi"><span data-i18n="streak"></span><b id="k-streak">–</b></div>
<div class="kpi"><span data-i18n="trend"></span><b id="k-trend">–</b></div></div>
<p class="note"><span data-i18n="sleepcorr"></span> <b id="k-corr">–</b><br><span data-i18n="sleepnote"></span></p>
<h2 data-i18n="symptoms"></h2><div class="rows" id="symptoms"></div>
<h2 data-i18n="strategies"></h2><div class="rows" id="strategies"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="addtitle"></h2>
<form id="addform">
<label><span data-i18n="fdate"></span><input type="date" id="f-date" value="2026-12-14"></label>
<label><span data-i18n="fintensity"></span><input type="range" id="f-intensity" min="0" max="10" step="1" value="5"><b id="f-intensity-val">5</b></label>
<label><span data-i18n="ftriggers"></span><input id="f-triggers" data-i18n-ph="phtriggers"></label>
<label><span data-i18n="fsymptoms"></span><input id="f-symptoms" data-i18n-ph="phsymptoms"></label>
<label><span data-i18n="fsleep"></span><input type="number" id="f-sleep" min="0" max="24" step="0.5" value="7"></label>
<label><span data-i18n="fstrategies"></span><input id="f-strategies" data-i18n-ph="phstrategies"></label>
<label><span data-i18n="fnote"></span><input id="f-note"></label>
</form>
<button class="btn" id="addbtn" data-i18n="addbtn"></button>
<h2 data-i18n="trytitle"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button>
<p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Anxiety Diary",subtitle:"A private trigger registry: record self-declared intensity, triggers, perceived symptoms, sleep and the strategies you used — and watch your own evolution, week by week, on your machine only.",crisis:"Important: this is a personal self-knowledge journal. It does not diagnose, does not interpret symptoms clinically and does not replace a mental-health professional. Intensity is your subjective self-declaration. In a crisis, or if you might hurt yourself or others, seek professional help, a trusted person and your local emergency service immediately (in Brazil, CVV 188 is free, 24h).",weekly:"Weekly intensity",weeklyhint:"Purple bars: weekly mean of the intensity you declared (0–10). Amber line: each recorded day.",triggers:"Trigger cloud",triggershint:"Bigger and warmer = recorded more often in your journal. A frequency in your notes, not a cause.",indicators:"Your evolution",entries:"Entries",mean:"Mean intensity",streak:"Day streak",trend:"Trend",trendup:"rising",trenddown:"easing",trendstable:"stable",sleepcorr:"Sleep × intensity (Pearson r):",sleepnote:"A personal observation from your own records only — correlation is not causality and this is not a clinical reading.",symptoms:"Perceived symptoms recorded",strategies:"Strategies you used",addtitle:"Add a record",fdate:"Date",fintensity:"Intensity you feel (0–10)",ftriggers:"Triggers (comma separated)",fsymptoms:"Perceived symptoms (comma separated)",fsleep:"Sleep (hours)",fstrategies:"Strategies you used (comma separated)",fnote:"Note",addbtn:"Add and analyse",trytitle:"Analyse a journal (JSON)",tryhint:'Paste JSON like {"entries":[{"date":"2026-12-14","intensity":5,"triggers":["news"],"symptoms":["tension"],"sleep_hours":7,"strategies":["walk"]}]} and analyse locally.',analyze:"Analyse",limits:"Honest limits: a personal journal of what you chose to record. It does not diagnose anxiety or any condition, does not interpret symptoms and must never replace professional care. Demo data is fictional. Everything stays on 127.0.0.1 — nothing leaves this machine.",ok:"Journal updated.",err:"Invalid JSON or entries — check dates and intensity 0–10.",weekof:"week of",phtriggers:"work deadline, news",phsymptoms:"tension, restlessness",phstrategies:"walk, journaling"},
pt:{title:"Diário de Ansiedade",subtitle:"Registro privado de gatilhos: anote a intensidade autodeclarada, gatilhos, sintomas percebidos, sono e as estratégias que você usou — e acompanhe a sua própria evolução, semana a semana, só na sua máquina.",crisis:"Importante: este é um diário pessoal de autoconhecimento. Não diagnostica, não interpreta sintomas clinicamente e não substitui um profissional de saúde mental. A intensidade é a sua autodeclaração subjetiva. Em crise, ou se você puder se machucar ou machucar outros, procure ajuda profissional, uma pessoa de confiança e o serviço de emergência local imediatamente (no Brasil, o CVV 188 é gratuito, 24h).",weekly:"Intensidade semanal",weeklyhint:"Barras roxas: média semanal da intensidade que você declarou (0–10). Linha âmbar: cada dia registrado.",triggers:"Nuvem de gatilhos",triggershint:"Maior e mais quente = registrado mais vezes no seu diário. É uma frequência nas suas anotações, não uma causa.",indicators:"Sua evolução",entries:"Registros",mean:"Intensidade média",streak:"Sequência de dias",trend:"Tendência",trendup:"subindo",trenddown:"aliviando",trendstable:"estável",sleepcorr:"Sono × intensidade (r de Pearson):",sleepnote:"Observação pessoal a partir dos seus próprios registros — correlação não é causalidade e isto não é uma leitura clínica.",symptoms:"Sintomas percebidos registrados",strategies:"Estratégias que você usou",addtitle:"Adicionar um registro",fdate:"Data",fintensity:"Intensidade que você sente (0–10)",ftriggers:"Gatilhos (separados por vírgula)",fsymptoms:"Sintomas percebidos (separados por vírgula)",fsleep:"Sono (horas)",fstrategies:"Estratégias que você usou (separadas por vírgula)",fnote:"Nota",addbtn:"Adicionar e analisar",trytitle:"Analisar um diário (JSON)",tryhint:'Cole JSON como {"entries":[{"date":"2026-12-14","intensity":5,"triggers":["notícias"],"symptoms":["tensão"],"sleep_hours":7,"strategies":["caminhada"]}]} e analise localmente.',analyze:"Analisar",limits:"Limites honestos: diário pessoal do que você escolheu registrar. Não diagnostica ansiedade nem qualquer condição, não interpreta sintomas e nunca deve substituir o cuidado profissional. Os dados da demo são fictícios. Tudo fica em 127.0.0.1 — nada sai desta máquina.",ok:"Diário atualizado.",err:"JSON ou registros inválidos — confira as datas e a intensidade de 0 a 10.",weekof:"semana de",phtriggers:"prazo de trabalho, notícias",phsymptoms:"tensão, inquietação",phstrategies:"caminhada, escrever"},
es:{title:"Diario de Ansiedad",subtitle:"Registro privado de desencadenantes: anota la intensidad autodeclarada, desencadenantes, síntomas percibidos, sueño y las estrategias que usaste — y sigue tu propia evolución, semana a semana, solo en tu máquina.",crisis:"Importante: este es un diario personal de autoconocimiento. No diagnostica, no interpreta síntomas clínicamente y no sustituye a un profesional de salud mental. La intensidad es tu autodeclaración subjetiva. En una crisis, o si pudieras lastimarte o lastimar a otros, busca ayuda profesional, una persona de confianza y tu servicio de emergencia local de inmediato (en Brasil, el CVV 188 es gratuito, 24h).",weekly:"Intensidad semanal",weeklyhint:"Barras moradas: media semanal de la intensidad que declaraste (0–10). Línea ámbar: cada día registrado.",triggers:"Nube de desencadenantes",triggershint:"Más grande y cálido = registrado más veces en tu diario. Es una frecuencia en tus notas, no una causa.",indicators:"Tu evolución",entries:"Registros",mean:"Intensidad media",streak:"Racha de días",trend:"Tendencia",trendup:"subiendo",trenddown:"aliviando",trendstable:"estable",sleepcorr:"Sueño × intensidad (r de Pearson):",sleepnote:"Observación personal a partir de tus propios registros: la correlación no es causalidad y esto no es una lectura clínica.",symptoms:"Síntomas percibidos registrados",strategies:"Estrategias que usaste",addtitle:"Añadir un registro",fdate:"Fecha",fintensity:"Intensidad que sientes (0–10)",ftriggers:"Desencadenantes (separados por comas)",fsymptoms:"Síntomas percibidos (separados por comas)",fsleep:"Sueño (horas)",fstrategies:"Estrategias que usaste (separadas por comas)",fnote:"Nota",addbtn:"Añadir y analizar",trytitle:"Analizar un diario (JSON)",tryhint:'Pega JSON como {"entries":[{"date":"2026-12-14","intensity":5,"triggers":["noticias"],"symptoms":["tensión"],"sleep_hours":7,"strategies":["caminata"]}]} y analiza localmente.',analyze:"Analizar",limits:"Límites honestos: diario personal de lo que elegiste registrar. No diagnostica ansiedad ni ninguna condición, no interpreta síntomas y nunca debe sustituir la atención profesional. Los datos de la demo son ficticios. Todo queda en 127.0.0.1: nada sale de esta máquina.",ok:"Diario actualizado.",err:"JSON o registros no válidos: revisa las fechas y la intensidad de 0 a 10.",weekof:"semana del",phtriggers:"plazo de trabajo, noticias",phsymptoms:"tensión, inquietud",phstrategies:"caminata, escribir"}};
let lang=localStorage.getItem("ara1122-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-i18n-ph]").forEach(e=>e.placeholder=I18N[lang][e.dataset.i18nPh]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-mean").textContent=d.mean_intensity;
 document.getElementById("k-streak").textContent=d.streaks.current_streak_days;
 document.getElementById("k-trend").textContent=t["trend"+d.trend.direction]+" "+(d.trend.delta>0?"+":"")+d.trend.delta;
 document.getElementById("k-corr").textContent=d.sleep_intensity.pearson_r===null?"—":d.sleep_intensity.pearson_r;
 const W=640,H=320,px=46,py=34,pw=560,ph=220,slot=pw/Math.max(d.weekly.length,1),bw=Math.min(slot*0.5,110);
 let svg='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto" role="img">';
 [0,5,10].forEach(l=>{const y=py+ph-l/10*ph;svg+='<line x1="'+px+'" y1="'+y+'" x2="'+(px+pw)+'" y2="'+y+'" stroke="#4c2a72"/><text class="axis" x="'+(px-26)+'" y="'+(y+4)+'">'+l+'</text>';});
 d.weekly.forEach((w,i)=>{const bh=w.mean_intensity/10*ph,x=px+i*slot+(slot-bw)/2,y=py+ph-bh;
  svg+='<rect x="'+x+'" y="'+y+'" width="'+bw+'" height="'+bh+'" rx="12" fill="#8b5cf6"/>';
  svg+='<text class="bar-label" text-anchor="middle" x="'+(x+bw/2)+'" y="'+(y-10)+'">'+w.mean_intensity.toFixed(2)+'</text>';
  svg+='<text class="axis" text-anchor="middle" x="'+(x+bw/2)+'" y="'+(py+ph+24)+'">'+t.weekof+" "+w.week_start+'</text>';});
 const first=new Date(d.entries[0].date),last=new Date(d.entries[d.entries.length-1].date),span=Math.max((last-first)/864e5,1);
 const pts=d.entries.map(e=>[px+(new Date(e.date)-first)/864e5/span*pw,py+ph-e.intensity/10*ph]);
 svg+='<polyline points="'+pts.map(p=>p[0].toFixed(1)+","+p[1].toFixed(1)).join(" ")+'" fill="none" stroke="#fbbf24" stroke-width="3" stroke-linejoin="round"/>';
 pts.forEach(p=>{svg+='<circle cx="'+p[0].toFixed(1)+'" cy="'+p[1].toFixed(1)+'" r="4.5" fill="#f59e0b" stroke="#140826" stroke-width="2"/>';});
 document.getElementById("chart").innerHTML=svg+"</svg>";
 const max=d.triggers.length?d.triggers[0].count:1;
 document.getElementById("cloud").innerHTML=d.triggers.map(x=>'<span class="'+(x.count>=max*0.7?"hot":"")+'" style="font-size:'+(13+13*x.count/max)+'px">'+esc(x.name)+" ×"+x.count+"</span>").join("");
 const rows=a=>a.map(x=>"<span>"+esc(x.name)+" <b>×"+x.count+"</b></span>").join("");
 document.getElementById("symptoms").innerHTML=rows(d.symptoms);
 document.getElementById("strategies").innerHTML=rows(d.strategies);}
async function analyse(entries){const r=await fetch("/api/journal",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({entries:entries})});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].ok;}
function split(v){return v.split(",").map(s=>s.trim()).filter(Boolean);}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1122-lang",lang);apply();});
document.getElementById("f-intensity").oninput=e=>document.getElementById("f-intensity-val").textContent=e.target.value;
document.getElementById("addbtn").onclick=async()=>{try{
 const sleep=document.getElementById("f-sleep").value;
 const entry={date:document.getElementById("f-date").value,intensity:+document.getElementById("f-intensity").value,
  triggers:split(document.getElementById("f-triggers").value),symptoms:split(document.getElementById("f-symptoms").value),
  sleep_hours:sleep===""?null:+sleep,strategies:split(document.getElementById("f-strategies").value),
  note:document.getElementById("f-note").value};
 await analyse((data?data.entries:[]).concat([entry]));}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("run").onclick=async()=>{try{await analyse(JSON.parse(document.getElementById("input").value).entries);}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({entries:[{date:"2026-12-14",intensity:5,triggers:["news"],symptoms:["tension"],sleep_hours:7,strategies:["walk"],note:""}]},null,2);
apply();
</script></body></html>
"""
