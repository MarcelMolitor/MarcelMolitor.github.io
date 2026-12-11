import {parsePdb,distance} from './measurement-core.mjs';
import {selfTest} from './measurement-test.mjs';
const $=id=>document.getElementById(id), de=document.documentElement.lang==='de';
const file=$('local-file'),chain=$('local-chain'),a=$('local-a'),b=$('local-b'),run=$('local-run'),save=$('local-save'),status=$('local-status');
let data=null,result=null,generation=0;
function message(d,e){status.textContent=de?d:e;}
function clear(){result=null;save.disabled=true;}
function fill(){
 clear();a.replaceChildren();b.replaceChildren();run.disabled=true;
 if(!data)return;
 const atoms=parsePdb(data.text,chain.value);
 const entries=[...atoms.entries()].sort((x,y)=>x[1].res-y[1].res||x[1].name.localeCompare(y[1].name));
 for(const [key,v] of entries){for(const select of [a,b]){const opt=document.createElement('option');opt.value=key;opt.textContent=v.aa+' '+v.res+' · '+v.name;select.append(opt);}}
 if(entries.length>1){b.selectedIndex=1;run.disabled=false;}
 message(entries.length+' auswertbare Atome in dieser Kette.',entries.length+' usable atoms in this chain.');
}
file.addEventListener('change',async()=>{
 const token=++generation;data=null;clear();run.disabled=true;chain.replaceChildren();a.replaceChildren();b.replaceChildren();
 const f=file.files[0];if(!f)return;
 try{
 if(!/\.(pdb|ent)$/i.test(f.name)||f.size>15*1024*1024)throw Error(de?'Nur PDB/ENT bis 15 MiB.':'PDB/ENT only, up to 15 MiB.');
 const text=await f.text();if(token!==generation)return;
 const chains=new Set();let models=0;
 for(const l of text.split(/\r?\n/)){if(l.startsWith('MODEL ')&&++models>1)break;if(l.startsWith('ENDMDL'))break;if(l.startsWith('ATOM  ')&&l.length>=54)chains.add(l[21]);}
 if(!chains.size)throw Error(de?'Keine ATOM-Koordinaten gefunden.':'No ATOM coordinates found.');
 data={name:f.name,text};
 for(const c of chains){const o=document.createElement('option');o.value=c;o.textContent=c===' '?(de?'Ohne Kennung':'Blank chain ID'):c;chain.append(o);}
 fill();
 }catch(e){if(token===generation)message('Import fehlgeschlagen: '+e.message,'Import failed: '+e.message);}
});
chain.addEventListener('change',fill);a.addEventListener('change',clear);b.addEventListener('change',clear);
run.addEventListener('click',()=>{
 clear();try{if(!data)return;const n=selfTest(),atoms=parsePdb(data.text,chain.value),x=atoms.get(a.value),y=atoms.get(b.value);if(!x||!y||a.value===b.value)throw Error(de?'Zwei verschiedene Atome auswählen.':'Select two distinct atoms.');
 const d=distance(x.xyz,y.xyz);if(!Number.isFinite(d))throw Error('Invalid coordinates');
 result={file:data.name,chain:chain.value,a:x,b:y,distance_angstrom:d,method:'Euclidean; first model; ATOM; no insertion codes; altloc blank/A, blank preferred',synthetic_tests:n};
 message('Abstand: '+d.toFixed(3)+' Å · '+n+' synthetische Basistests bestanden.','Distance: '+d.toFixed(3)+' Å · '+n+' synthetic baseline tests passed.');save.disabled=false;
 }catch(e){message('Messung fehlgeschlagen: '+e.message,'Measurement failed: '+e.message);}
});
save.addEventListener('click',()=>{if(!result)return;const url=URL.createObjectURL(new Blob([JSON.stringify(result,null,2)],{type:'application/json'}));const link=document.createElement('a');link.href=url;link.download='ecs-local-measurement.json';link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
