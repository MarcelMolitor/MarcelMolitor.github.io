// Read-only queue derived from existing registers; no duplicate persistent task store.
import {readFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {resolve} from "node:path";
function derive(registry,scoring,opts={}){
 const groups={"MOL-FAAH-001":"FAAH rs324420","MOL-GPR55-STRUCT":"GPR55 structural biology","MOL-GPR55-HDX":"GPR55 structural biology","MOL-GPR55-GLYCO":"GPR55 structural biology","MOL-AGE-001":"MOL-AGE-001"};
 const preference=["MOL-FAAH-001","MOL-GPR55-HDX","MOL-GPR55-GLYCO","MOL-AGE-001","MOL-GPR55-STRUCT"];
 const {occupied=[],completed=[],blocked=[]}=opts;
 function rows(t,h){const i=t.indexOf(h);if(i<0)throw Error("Missing "+h);return t.slice(i).split("\n## ")[0].split("\n").filter(l=>l.startsWith("|")).map(l=>l.trim().replace(/^\||\|$/g,"").split("|").map(c=>c.trim()));}
 const scores=new Map();
 for(const a of rows(scoring,"## Scores")){if(a.length!==7||!/^\*\*\d+(?:\.\d+)?\*\*$/.test(a[6]))continue;const n=Number(a[6].replace(/\*/g,"")),v=a.slice(1,6).map(Number);if(scores.has(a[0])||v.some(x=>!Number.isInteger(x)||x<0||x>4)||Math.abs(v.reduce((sum,x,i)=>sum+x*[.3,.25,.2,.15,.1][i],0)-n)>1e-8)throw Error("Invalid score");scores.set(a[0],n);}
 if(Object.values(groups).some(g=>!scores.has(g)))throw Error("Missing portfolio score");
 const projects=[],seen=new Set();
 for(const a of rows(registry,"## Active project register")){if(!a[0].startsWith("MOL-"))continue;if(a.length!==5||a.some(c=>!c)||seen.has(a[0]))throw Error("Invalid project row");const [id,area,evidence,next_action,source]=a;seen.add(id);const group=groups[id]??null,score=scores.get(group)??null;let state="review";
 if(/\b(concluded|closed|completed)\b/i.test(evidence)&&/\breopen only\b/i.test(next_action))state="concluded";
 else if(completed.includes(id))state="session-completed";else if(occupied.includes(id))state="occupied";else if(blocked.includes(id))state="blocked";
 else if(/NO-GO|\bblocked\b/i.test(evidence))state=id==="MOL-AGE-001"&&/animal\/pool mapping/i.test(next_action)&&/matrix scale/i.test(next_action)?"provenance-only":"blocked";
 else if(score!==null)state="candidate";
 projects.push({id,area,evidence,next_action,source,group,score,state});}
 if(Object.keys(groups).some(id=>!seen.has(id)))throw Error("Missing project");
 for(const id of [...occupied,...completed,...blocked])if(!seen.has(id))throw Error("Unknown work item "+id);
 const used=new Set(occupied.map(id=>groups[id]??id)),capacity=Math.max(0,3-used.size),selected=[];
 for(const p of projects.slice().sort((a,b)=>(b.score??-1)-(a.score??-1)||preference.indexOf(a.id)-preference.indexOf(b.id))){if(selected.length>=capacity)break;if(!["candidate","provenance-only"].includes(p.state)||!p.group||used.has(p.group))continue;selected.push(p.id);used.add(p.group);}
 return {selected,projects,limits:["Advisory queue; not a distributed lock or task assignment.","Review current protocols and verified agent handoffs before work.","Historical group scores, not discovery probabilities.","Provenance-only excludes inference; no release permission."]};
}
function selfTest(reg,scoring){let n=0;function check(x,m){if(!x)throw Error(m);n++;}const a=derive(reg,scoring);check(a.selected.join(",")==="MOL-FAAH-001,MOL-GPR55-HDX,MOL-AGE-001","priority ordering: "+a.selected);check(a.projects.find(p=>p.id==="MOL-GPR55-STRUCT").state==="concluded","closed");check(a.projects.find(p=>p.id==="MOL-AGE-001").state==="provenance-only","gate");check(!derive(reg,scoring,{occupied:["MOL-GPR55-GLYCO"]}).selected.some(id=>id.startsWith("MOL-GPR55")),"occupied");check(!derive(reg,scoring,{completed:["MOL-FAAH-001"]}).selected.includes("MOL-FAAH-001"),"completed");check(derive(reg,scoring,{blocked:["MOL-GPR55-HDX"]}).selected.includes("MOL-GPR55-GLYCO"),"pivot");check(a.selected.length<=3,"capacity");check(a.projects.filter(p=>p.score===null).every(p=>!a.selected.includes(p.id)),"unscored");check(!derive(reg.replace("Resolve animal/pool mapping, matrix scale","Perform expression modeling"),scoring).selected.includes("MOL-AGE-001"),"unsafe gate");for(const fn of [()=>derive(reg,scoring,{occupied:["UNKNOWN"]}),()=>derive(reg.replace("## Active project register","## Missing"),scoring),()=>derive(reg,scoring.replace("**3.65**","**3.66**"))]){let rejected=false;try{fn()}catch{rejected=true}check(rejected,"fail closed");}return n;}
// Structured private handoff assessment; no persistent store or inferred scientific evidence.
// This checks the shape of reported receipts only, not their existence on a remote service.
const nonemptyText=x=>typeof x==="string"&&x.trim().length>0;
function completionProof(r){
 const p=r.proof;
 if(!p||p.readback!==true||!nonemptyText(p.checks))return false;
 if(p.kind==="git")return nonemptyText(p.repository)&&typeof p.commit==="string"&&/^[0-9a-f]{40}$/i.test(p.commit)&&nonemptyText(p.path);
 if(p.kind==="provider")return nonemptyText(p.provider)&&nonemptyText(p.postId)&&["scheduled","sent","published"].includes(p.deliveryStatus);
 return false;
}
function assessRun(r){
 if(!r||!["completed","failed","in_progress","no_update"].includes(r.status))throw Error("Invalid run status");
 if(r.status==="in_progress")return "running";
 if(r.status==="failed")return "technical-failure";
 if(r.status==="no_update")return "no-update";
 if(!["blocked","partial","completed","coordination","no-update"].includes(r.outcome))return "unverified";
 if(r.outcome==="blocked")return nonemptyText(r.blocker)&&nonemptyText(r.reopenTrigger)?"blocked":"unverified";
 if(r.outcome==="no-update")return "no-update";
 if(!nonemptyText(r.evidence)||r.verified!==true||!nonemptyText(r.limitations))return "unverified";
 if(r.outcome==="completed"&&!completionProof(r))return "unverified";
 return r.outcome;
}
function recovery(r){
 if(r.gate==="closed")return "pause";
 const state=assessRun(r);
 if(state==="running")return "wait";
 if(state==="blocked"||state==="technical-failure"){
  if(r.newEvidence===true)return "review-reopen";
  if(state==="technical-failure"&&r.transient===true&&r.retryCount===0)return "retry-once";
  return "pivot";
 }
 return state==="completed"?"reuse":state==="partial"?"continue":"review";
}
function reliabilityTests(){
 let n=0;const check=(x)=>{if(!x)throw Error("Reliability regression "+n);n++};
 const good={status:"completed",outcome:"completed",evidence:"test fixture",verified:true,limitations:"synthetic",proof:{kind:"git",repository:"fixture/repo",commit:"a".repeat(40),path:"report.md",readback:true,checks:"fixture checks"}};
 check(assessRun(good)==="completed");
 check(assessRun({...good,proof:undefined})==="unverified");
 check(assessRun({...good,proof:{...good.proof,readback:false}})==="unverified");
 check(assessRun({...good,proof:{...good.proof,commit:"draft"}})==="unverified");
 check(assessRun({...good,proof:{...good.proof,commit:["a".repeat(40)]}})==="unverified");
 check(assessRun({...good,proof:{...good.proof,path:" "}})==="unverified");
 check(assessRun({...good,proof:{...good.proof,checks:""}})==="unverified");
 const provider={kind:"provider",provider:"fixture",postId:"123",deliveryStatus:"scheduled",readback:true,checks:"queue and status checked"};
 check(assessRun({...good,proof:provider})==="completed");
 check(assessRun({...good,proof:{...provider,deliveryStatus:"draft"}})==="unverified");
 check(assessRun({...good,proof:{...provider,postId:""}})==="unverified");
 check(assessRun({...good,proof:{...provider,readback:false}})==="unverified");
 check(assessRun({...good,proof:{...provider,deliveryStatus:"published"}})==="completed");
 check(assessRun({...good,outcome:"partial",proof:undefined})==="partial");
 check(recovery({...good,proof:undefined})==="review");
 check(assessRun({...good,verified:false})==="unverified");
 check(assessRun({...good,evidence:""})==="unverified");
 check(assessRun({status:"completed"})==="unverified");
 check(assessRun({status:"completed",outcome:"blocked",blocker:"DNS",reopenTrigger:"network available"})==="blocked");
 check(assessRun({status:"completed",outcome:"blocked"})==="unverified");
 check(recovery({status:"failed",transient:true,retryCount:0})==="retry-once");
 check(recovery({status:"failed",transient:true,retryCount:1})==="pivot");
 check(recovery({status:"failed",newEvidence:true})==="review-reopen");
 check(recovery({status:"failed",newEvidence:true,gate:"closed"})==="pause");
 check(recovery({status:"in_progress"})==="wait");
 check(recovery(good)==="reuse");
 check(recovery({...good,outcome:"partial"})==="continue");
 check(assessRun({status:"no_update"})==="no-update");
 return n;
}
// Discovery triage: source-screening and explicit unknowns, not proof of novelty.
function discovery(c){
 const nonempty=x=>typeof x==="string"&&x.trim().length>0;
 if(!c||!nonempty(c.project)||!nonempty(c.question)||!nonempty(c.falsifier))throw Error("Missing scoped research question");
 const fields=["speciesMatch","cellMatch","exposureMatch","assayMatch","independentAnimals","independentStudy","provenance","matrixScale","panelCoverage"];
 for(const k of fields)if(![true,false,null].includes(c[k]))throw Error("Explicit true/false/null required: "+k);
 const missing=fields.filter(k=>c[k]===null);
 const incompatible=fields.filter(k=>c[k]===false);
 const sameSource=c.sameSource===true;
 const eligible=!sameSource&&fields.every(k=>c[k]===true)&&c.protocolGate==="open";
 const searches=Array.isArray(c.searches)?c.searches:[];
 const validSearch=s=>nonempty(s.database)&&nonempty(s.query)&&nonempty(s.date)&&nonempty(s.source)&&s.executed===true;
 const searched=searches.filter(validSearch);
 const reviewed=Array.isArray(c.priorWork)?c.priorWork.filter(p=>nonempty(p.source)&&p.primaryReviewed===true&&nonempty(p.scope)):[];
 const novelty=reviewed.some(p=>p.sameClaim===true)?"prior-claim-found":searched.length>=2&&reviewed.length>0&&c.counterevidenceReviewed===true?"bounded-review-only":"insufficient-review";
 return {project:c.project,missing,incompatible,validation:sameSource?"not-independent":eligible?"eligible-for-protocol-review":incompatible.length?"comparator-only-or-ineligible":"provenance-audit-only",novelty,searchesDocumented:searched.length,priorWorkReviewed:reviewed.length,next:missing.length?"resolve "+missing[0]:eligible?"review frozen protocol":"inspect compatibility and gates",release:false,limits:"Supplied source assessments only; no automatic novelty, inference, or replication claim."};
}
function discoveryTests(){
 let n=0;const check=x=>{if(!x)throw Error("Discovery regression "+n);n++};
 const base={project:"TEST",question:"Scoped test",falsifier:"Opposite direction",speciesMatch:true,cellMatch:true,exposureMatch:true,assayMatch:true,independentAnimals:true,independentStudy:true,provenance:true,matrixScale:true,panelCoverage:true,protocolGate:"open"};
 check(discovery(base).validation==="eligible-for-protocol-review");
 check(discovery({...base,sameSource:true}).validation==="not-independent");
 check(discovery({...base,independentStudy:false}).validation==="comparator-only-or-ineligible");
 check(discovery({...base,independentAnimals:null}).validation==="provenance-audit-only");
 check(discovery({...base,protocolGate:"closed"}).validation==="provenance-audit-only");
 check(discovery({...base,panelCoverage:null}).missing.includes("panelCoverage"));
 check(discovery({...base,exposureMatch:false}).incompatible.includes("exposureMatch"));
 check(discovery(base).novelty==="insufficient-review");
 check(discovery({...base,priorWork:[{source:"fixture",primaryReviewed:true,scope:"fixture",sameClaim:true}]}).novelty==="prior-claim-found");
 const s={database:"fixture",query:"fixture",date:"2026-12-12",source:"fixture",executed:true};
 const reviewed={source:"fixture",primaryReviewed:true,scope:"fixture",sameClaim:false};
 check(discovery({...base,searches:[s,{...s,database:"fixture2"}],priorWork:[reviewed],counterevidenceReviewed:true}).novelty==="bounded-review-only");
 check(discovery({...base,searches:[s,{...s,executed:false}],priorWork:[reviewed],counterevidenceReviewed:true}).novelty==="insufficient-review");
 check(discovery(base).release===false);
 let rejected=false;try{discovery({...base,provenance:undefined})}catch{rejected=true}check(rejected);
 return n;
}
const root=fileURLToPath(new URL("../",import.meta.url));
const registry=readFileSync(resolve(root,"research/knowledge-registry/README.md"),"utf8");
const scoring=readFileSync(resolve(root,"research/operations/v7.1-priority-scoring-2026-12-12.md"),"utf8");
const args=process.argv.slice(2),opts={occupied:[],completed:[],blocked:[]};
if(args.length===1&&args[0]==="--self-test"){console.log((selfTest(registry,scoring)+reliabilityTests()+discoveryTests())+" checks passed");}else if(args.length===2&&args[0]==="--discovery"){console.log(JSON.stringify(discovery(JSON.parse(readFileSync(args[1],"utf8"))),null,2));}else if(args.length===2&&args[0]==="--assess-run"){const r=JSON.parse(readFileSync(args[1],"utf8"));const assessment=assessRun(r);console.log(JSON.stringify({assessment,decision:recovery(r),completionReceipt:assessment==="completed"?r.proof.kind:null,reportedDeliveryStatus:assessment==="completed"&&r.proof.kind==="provider"?r.proof.deliveryStatus:null,limitations:"Advisory classification of supplied receipt fields; not independent GitHub/provider verification, biological validation, live publication proof or release authorization. Completed outreach may be scheduled, not sent."},null,2));}else{for(let i=0;i<args.length;i+=2){const key=args[i].slice(2);if(!args[i].startsWith("--")||!Object.hasOwn(opts,key)||!args[i+1])throw Error("Expected --occupied/--completed/--blocked PROJECT-ID");opts[key].push(args[i+1]);}console.log(JSON.stringify(derive(registry,scoring,opts),null,2));}
