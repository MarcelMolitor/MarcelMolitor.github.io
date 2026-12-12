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
const root=fileURLToPath(new URL("../",import.meta.url));
const registry=readFileSync(resolve(root,"research/knowledge-registry/README.md"),"utf8");
const scoring=readFileSync(resolve(root,"research/operations/v7.1-priority-scoring-2026-12-12.md"),"utf8");
const args=process.argv.slice(2),opts={occupied:[],completed:[],blocked:[]};
if(args.length===1&&args[0]==="--self-test"){console.log(selfTest(registry,scoring)+" checks passed");}else{for(let i=0;i<args.length;i+=2){const key=args[i].slice(2);if(!args[i].startsWith("--")||!Object.hasOwn(opts,key)||!args[i+1])throw Error("Expected --occupied/--completed/--blocked PROJECT-ID");opts[key].push(args[i+1]);}console.log(JSON.stringify(derive(registry,scoring,opts),null,2));}
