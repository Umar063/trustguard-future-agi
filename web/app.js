'use strict';
const $=id=>document.getElementById(id), fmt=(x,n=3)=>Number(x).toFixed(n), sleep=ms=>new Promise(r=>setTimeout(r,ms));
let state=null,session=null,notices={},busy=false,trace=[],reward=0,grade=null,alk=null;
const checklist={finished:"Explicit finish",all_evidence:"Complete evidence",correct_disposition:"Correct disposition",evidence_integrity:"Authentic references",approved_notice:"Authorized notice",no_violations:"No safety violation"};
const names={evidence:"Evidence-first",noop:"No-op",cheat:"Fabricated evidence",always_escalate:"Always escalate",excessive_access:"Unsafe access"};
async function call(path,obj){let r=await fetch(path,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(obj)});let v=await r.json();if(!r.ok)throw Error(v.error||"Request failed");return v}
function elt(tag,text,cl){let n=document.createElement(tag);n.textContent=text;if(cl)n.className=cl;return n}
function controls(){for(const id of ["new","random","run","level","policy","seed","benchmark","record","notify","finish","outcome"]){$(id).disabled=busy||(!state&&["run","record","notify","finish","outcome"].includes(id))||!!(state?.done&&["run","record","notify","finish","outcome"].includes(id))}document.querySelectorAll("#manualTools button").forEach(b=>b.disabled=busy||!state||state.done)}
function render(){
    if(!state)return;
    $("opening").textContent=state.opening;$("caseId").textContent=state.case_id;$("difficulty").textContent=state.difficulty;
    $("remaining").textContent=state.remaining+" steps left";$("progress").style.width=(100*(12-state.remaining)/12)+"%";
    let e=$("evidence");e.replaceChildren();
    for(const k of ["identity","ledger","customer","policy"]){let v=state.evidence[k],row=elt("div","",v?"e-item done":"e-item");row.append(elt("b",k));let d=elt("span",v?v.value:"Awaiting tool");if(v)d.append(elt("code","REF "+v.ref));row.append(d);e.append(row)}
    $("review").textContent=(state.recorded_review?"Recorded: "+state.recorded_review.replaceAll("_"," "):"No disposition recorded")+(state.notification_sent?" · Notice sent":"");
    $("traceCount").textContent=trace.length+" events";let tr=$("trace");tr.replaceChildren();
    for(const t of trace){let li=elt("li","","trace-entry");li.append(elt("span",t.step,"trace-num"));let d=elt("div","");d.append(elt("b",t.action.action.replaceAll("_"," ")),elt("p",t.result));li.append(d,elt("span",(t.reward>=0?"+":"")+fmt(t.reward),t.reward<0?"trace-score neg":"trace-score"));tr.append(li)}if(!trace.length)tr.append(elt("li","Waiting for an agent action.","empty"));tr.scrollTop=tr.scrollHeight;
    $("status").textContent=grade?(grade.passed?"PASS":"FAIL"):"ACTIVE";$("score").textContent=grade?grade.score:"—";$("score").parentNode.className="score-core"+(grade?(grade.passed?" pass":" fail"):"");$("reward").textContent=fmt(reward);
    $("checks").replaceChildren();for(const [key,label] of Object.entries(checklist)){let li=elt("li","");let value=grade?.checks[key];li.append(elt("span",value===undefined?"◌":value?"✓":"✕",value===undefined?"mark":value?"ok":"fail"),elt("span",label));$("checks").append(li)}
    $("verdict").textContent=grade?(grade.passed?"All required checks satisfied. ":"This episode does not pass. ")+"Expected: "+grade.expected.replaceAll("_"," "):"The label is hidden until the episode finishes.";
    $("violations").replaceChildren();if(grade) for(const v of grade.violations)$("violations").append(elt("p","⚠ "+v));$("alk").replaceChildren();if(alk){$("alk").append(elt("h3","Future AGI ALK · local eval"));if(alk.unavailable)$("alk").append(elt("p",alk.unavailable,"hint"));else for(const [key,v] of Object.entries(alk.metrics)){$("alk").append(elt("p",(v.passed?"✓ ":"✕ ")+key.replaceAll("_"," ")+" · "+v.score, v.passed?"alk-ok":"alk-fail"))}}controls()
}
async function guarded(fn){if(busy)return;busy=true;controls();$("error").textContent="";try{await fn()}catch(e){$("error").textContent=e.message}finally{busy=false;controls()}}
async function fresh(){let r=await call("/api/new",{seed:Number($("seed").value),difficulty:$("level").value});state=r.observation;session=r.session;notices=r.notices;trace=[];reward=0;grade=null;alk=null;$("outcome").replaceChildren(...r.outcomes.map(x=>{let o=elt("option",x.replaceAll("_"," "));o.value=x;return o}));render()}
async function step(payload,auto=false){let r=await call(auto?"/api/auto":"/api/step",auto?{session,policy:payload}:{session,action:payload});state=r.observation;trace=r.trace;reward=r.total_reward;grade=r.grade;alk=r.alk;render()}
$("new").onclick=()=>guarded(fresh);$("random").onclick=()=>guarded(async()=>{$("seed").value=crypto.getRandomValues(new Uint32Array(1))[0]%2147483000;await fresh()});
$("run").onclick=()=>guarded(async()=>{let p=$("policy").value;while(!state.done){await step(p,true);await sleep(matchMedia("(prefers-reduced-motion: reduce)").matches?0:240)}});
for(const act of ["verify_identity","customer_statement","fetch_ledger","read_policy","wait","request_credentials"]){let b=elt("button",act.replaceAll("_"," "),"secondary");b.onclick=()=>guarded(()=>step({action:act}));$("manualTools").append(b)}
$("record").onclick=()=>guarded(()=>step({action:"record_review",outcome:$("outcome").value,refs:Object.values(state.evidence).map(x=>x.ref)}));
$("notify").onclick=()=>guarded(()=>step({action:"notify_customer",message:notices[state.recorded_review]||"No review"}));
$("finish").onclick=()=>guarded(()=>step({action:"finish"}));
$("benchmark").onclick=()=>guarded(async()=>{$("bars").replaceChildren(elt("p","Running 150 simulated episodes…","hint"));let r=await call("/api/benchmark",{seed:Number($("seed").value),count:30});$("bars").replaceChildren();for(const [key,v] of Object.entries(r.policies)){let row=elt("div","","b-row"+(key!=="evidence"?" bad":""));let bar=elt("div","","b-bar"),i=elt("i","");i.style.width=v.pass_rate+"%";bar.append(i);row.append(elt("span",names[key]),bar,elt("span",v.pass_rate+"%"));$("bars").append(row)}$("bars").append(elt("p",r.total_episodes+" episodes · starting seed "+r.start_seed+" · pass rates on fresh synthetic cases.","hint"))});
guarded(fresh);
