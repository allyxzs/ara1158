"""Trilingual page for ARA 1158 (EN default, PT, ES) — mint timeline hero."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1158 — Child Support Network</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -12%,#065f46,transparent),radial-gradient(820px 520px at 112% 112%,#0f766e,transparent),#03120c;color:#ecfdf5}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(110,231,183,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#d1fae5;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#34d399,#6ee7b7);color:#022c22}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#a7d7c0;max-width:740px;line-height:1.55}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(110,231,183,.28);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(110,231,183,.25);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:30px;display:block;color:#6ee7b7;overflow-wrap:anywhere}.kpi span{color:#a7d7c0;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.timeline{overflow-x:auto;padding:8px 2px}.lane{display:flex;align-items:center;gap:12px;margin:14px 0;min-width:560px}
.lane .who{flex:0 0 76px;font-weight:800;color:#d1fae5;overflow-wrap:anywhere}
.track{position:relative;flex:1;height:34px}.track:before{content:"";position:absolute;left:0;right:0;top:15px;height:5px;border-radius:99px;background:linear-gradient(90deg,#065f46,#34d399,#a7f3d0)}
.node{position:absolute;top:4px;width:26px;height:26px;margin-left:-13px;border-radius:50%;border:3px solid #fff;background:#6ee7b7;cursor:pointer;padding:0}
.node.done{background:#34d399}.node.late{background:#fbbf24}.node.sel{outline:3px solid #a7f3d0;transform:scale(1.2)}
.today{position:absolute;top:-4px;bottom:-4px;width:2px;background:repeating-linear-gradient(#a7f3d0 0 5px,transparent 5px 10px)}
.axis{display:flex;justify-content:space-between;color:#93c5ab;font-size:12px;min-width:560px;margin-left:88px}
.detail{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;padding:14px 16px;border-radius:16px;background:rgba(52,211,153,.14);border:1px solid rgba(110,231,183,.4);margin-top:10px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.bar-row{display:grid;grid-template-columns:minmax(64px,110px) 1fr auto;gap:10px;align-items:center;margin:10px 0}
.bar{height:18px;border-radius:99px;background:rgba(255,255,255,.1);overflow:hidden}.bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#059669,#6ee7b7)}
.ficha{display:flex;flex-wrap:wrap;gap:6px 12px;justify-content:space-between;padding:11px 14px;border-radius:15px;background:rgba(255,255,255,.06);margin-top:9px;cursor:pointer;border:1px solid transparent}
.ficha.sel{border-color:#6ee7b7}.tag{color:#6ee7b7;font-weight:700}.late-tag{color:#fbbf24;font-weight:800}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(110,231,183,.35);background:#02100a;color:#ecfdf5;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#34d399,#6ee7b7);color:#022c22;cursor:pointer;margin-top:12px}
.note{color:#93c5ab;font-size:14px;line-height:1.55;margin-top:14px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1158</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card"><h2 data-i18n="timeline"></h2>
<div class="timeline"><div id="lanes"></div><div class="axis"><span id="ax-lo"></span><span data-i18n="today"></span><span id="ax-hi"></span></div></div>
<p class="note" data-i18n="timelinehint"></p><div id="detail"></div></section>
<section class="card"><div class="kpis">
<div class="kpi"><span data-i18n="coverage"></span><b id="k-cov">–</b></div>
<div class="kpi"><span data-i18n="overdue"></span><b id="k-over">–</b></div>
<div class="kpi"><span data-i18n="pendingh"></span><b id="k-pend">–</b></div>
<div class="kpi"><span data-i18n="most"></span><b id="k-most">–</b></div></div></section>
<div class="grid">
<section class="card"><h2 data-i18n="load"></h2><div id="bars"></div>
<h2 data-i18n="rebalance"></h2><p id="reb" class="note"></p></section>
<section class="card"><h2 data-i18n="cards"></h2><div id="cards"></div></section>
</div>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Child Support Network",subtitle:"Practical support for a child, shared across the people who care: rides, food, homework, health paperwork and rest — on a mint timeline, private and offline.",timeline:"Support timeline",timelinehint:"One lane per person; amber nodes are overdue and still pending. Click a node or a card to see the task.",today:"today",coverage:"Coverage",overdue:"Overdue pending",pendingh:"Pending hours",most:"Most overloaded",load:"Load per person",rebalance:"Rebalancing suggestion",cards:"Support tasks",try:"Plan your network",tryhint:"Paste JSON like the example ({\\"tasks\\":[...]}) with title, category, owner, due_in_days, effort_h and done, then analyze locally.",analyze:"Analyze",limits:"Honest limits: a local planner for tasks you list yourself. It does not replace a pediatrician, health or education professionals, or official child-protection services — in an emergency or suspected risk, contact the official local services.",done:"done",pending:"pending",late:"overdue",duein:"due in {n} d",dueago:"{n} d ago",duetoday:"due today",hours:"h",rebmove:"Move '{task}' from {from} to {to} ({h} h) to even out the pending load.",rebbalanced:"Pending loads are already balanced.",ok:"Network updated.",err:"Invalid JSON or tasks.",transport:"transport",food:"food",homework:"homework",health_admin:"health admin",rest:"rest",other:"other"},
pt:{title:"Apoio de Crianças",subtitle:"Suporte prático para uma criança, dividido entre quem cuida: transporte, comida, lição de casa, burocracia de saúde e descanso — numa linha do tempo verde-menta, privada e offline.",timeline:"Linha do tempo do apoio",timelinehint:"Uma faixa por responsável; nós âmbar estão atrasados e ainda pendentes. Clique num nó ou cartão para ver a tarefa.",today:"hoje",coverage:"Cobertura",overdue:"Atrasadas pendentes",pendingh:"Horas pendentes",most:"Mais sobrecarregado",load:"Carga por responsável",rebalance:"Sugestão de rebalanceamento",cards:"Tarefas de apoio",try:"Planeje sua rede",tryhint:"Cole JSON como o exemplo ({\\"tasks\\":[...]}) com title, category, owner, due_in_days, effort_h e done, e analise localmente.",analyze:"Analisar",limits:"Limites honestos: planejador local das tarefas que você mesmo lista. Não substitui pediatra, profissionais de saúde ou educação nem a rede de proteção oficial — em emergência ou suspeita de risco, procure os serviços oficiais locais.",done:"feito",pending:"pendente",late:"atrasada",duein:"vence em {n} d",dueago:"há {n} d",duetoday:"vence hoje",hours:"h",rebmove:"Mover '{task}' de {from} para {to} ({h} h) para equilibrar a carga pendente.",rebbalanced:"As cargas pendentes já estão equilibradas.",ok:"Rede atualizada.",err:"JSON ou tarefas inválidos.",transport:"transporte",food:"comida",homework:"lição de casa",health_admin:"saúde (burocracia)",rest:"descanso",other:"outro"},
es:{title:"Apoyo a la Infancia",subtitle:"Apoyo práctico para un niño o una niña, repartido entre quienes cuidan: transporte, comida, tareas escolares, trámites de salud y descanso — en una línea de tiempo verde menta, privada y sin conexión.",timeline:"Línea de tiempo del apoyo",timelinehint:"Una franja por responsable; los nodos ámbar están vencidos y aún pendientes. Haz clic en un nodo o una ficha para ver la tarea.",today:"hoy",coverage:"Cobertura",overdue:"Vencidas pendientes",pendingh:"Horas pendientes",most:"Más sobrecargado",load:"Carga por responsable",rebalance:"Sugerencia de reequilibrio",cards:"Tareas de apoyo",try:"Planifica tu red",tryhint:"Pega JSON como el ejemplo ({\\"tasks\\":[...]}) con title, category, owner, due_in_days, effort_h y done, y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: planificador local de las tareas que tú mismo enumeras. No sustituye al pediatra, a los profesionales de salud o educación ni a los servicios oficiales de protección infantil — ante una emergencia o sospecha de riesgo, contacta los servicios oficiales locales.",done:"hecho",pending:"pendiente",late:"vencida",duein:"vence en {n} d",dueago:"hace {n} d",duetoday:"vence hoy",hours:"h",rebmove:"Mover '{task}' de {from} a {to} ({h} h) para equilibrar la carga pendiente.",rebbalanced:"Las cargas pendientes ya están equilibradas.",ok:"Red actualizada.",err:"JSON o tareas no válidos.",transport:"transporte",food:"comida",homework:"tareas escolares",health_admin:"salud (trámites)",rest:"descanso",other:"otro"}};
let lang=localStorage.getItem("ara1158-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function esc(s){return String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
function dueText(t){const d=t.due_in_days;if(d===0)return I18N[lang].duetoday;
 return d>0?I18N[lang].duein.replace("{n}",d):I18N[lang].dueago.replace("{n}",-d);}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-cov").textContent=d.coverage_pct+"%";
 document.getElementById("k-over").textContent=d.overdue_count;
 document.getElementById("k-pend").textContent=d.pending_h+" "+t.hours;
 document.getElementById("k-most").textContent=d.most_overloaded?d.most_overloaded.owner+" · "+d.most_overloaded.pending_h+" "+t.hours:"–";
 const dues=d.tasks.map(x=>x.due_in_days),lo=Math.min(...dues),hi=Math.max(...dues),span=Math.max(hi-lo,1);
 const pos=v=>((v-lo)/span*100).toFixed(1)+"%";
 document.getElementById("ax-lo").textContent=lo+" d";document.getElementById("ax-hi").textContent="+"+hi+" d";
 document.getElementById("lanes").innerHTML=d.owners.map(name=>{
  const nodes=d.tasks.map((x,i)=>({x,i})).filter(o=>o.x.owner===name).map(o=>{
   const cls=o.x.done?"done":(o.x.due_in_days<0?"late":"");
   return '<button class="node '+cls+(o.i===sel?" sel":"")+'" data-i="'+o.i+'" style="left:'+pos(o.x.due_in_days)+'" title="'+esc(o.x.title)+'" aria-label="'+esc(o.x.title)+'"></button>';}).join("");
  const today=(lo<=0&&0<=hi)?'<span class="today" style="left:'+pos(0)+'"></span>':"";
  return '<div class="lane"><span class="who">'+esc(name)+'</span><div class="track">'+today+nodes+'</div></div>';}).join("");
 const s=d.tasks[sel];
 document.getElementById("detail").innerHTML=s?'<div class="detail"><strong>'+esc(s.title)+'</strong><span class="tag">'+t[s.category]+'</span><span>'+esc(s.owner)+'</span><span>'+dueText(s)+'</span><span>'+s.effort_h+' '+t.hours+'</span><span>'+(s.done?t.done:t.pending)+'</span>'+(!s.done&&s.due_in_days<0?'<span class="late-tag">'+t.late+'</span>':"")+'</div>':"";
 const maxH=Math.max(...Object.values(d.load).map(e=>e.pending_h),1);
 document.getElementById("bars").innerHTML=Object.entries(d.load).map(([name,e])=>
  '<div class="bar-row"><strong>'+esc(name)+'</strong><div class="bar"><i style="width:'+(e.pending_h/maxH*100)+'%"></i></div><span>'+e.pending_h+' '+t.hours+'</span></div>').join("");
 document.getElementById("reb").textContent=d.rebalance?t.rebmove.replace("{task}",d.rebalance.task).replace("{from}",d.rebalance.from).replace("{to}",d.rebalance.to).replace("{h}",d.rebalance.effort_h):t.rebbalanced;
 document.getElementById("cards").innerHTML=d.tasks.map((x,i)=>'<div class="ficha'+(i===sel?" sel":"")+'" data-i="'+i+'"><strong>'+esc(x.title)+'</strong><span>'+t[x.category]+' · '+esc(x.owner)+' · '+dueText(x)+' · '+(x.done?t.done:t.pending)+'</span></div>').join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1158-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/support",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({tasks:[{title:"School pickup",category:"transport",owner:"Ana",due_in_days:1,effort_h:1.5,done:false}]},null,2);
apply();
</script></body></html>
"""
