import {selfTest} from './measurement-test.mjs';
const $=id=>document.getElementById(id),de=document.documentElement.lang==='de',input=$('report-input'),out=$('report-output'),status=$('report-status'),save=$('report-save');
let report='';
const t=(d,e)=>de?d:e;
function clean(){report='';out.value='';save.disabled=true;}
input.addEventListener('input',clean);
$('report-build').addEventListener('click',async()=>{
 clean();
 try{
 const raw=input.value.trim();if(!raw||raw.length>100000)throw Error(t('Messdaten fehlen oder sind zu groß.','Missing or oversized measurement data.'));
 const rows=[];let source;
 if(raw.startsWith('{')){
 const x=JSON.parse(raw);
 if(![x.a?.xyz,x.b?.xyz].every(v=>Array.isArray(v)&&v.length===3&&v.every(Number.isFinite)))throw Error('Invalid atom coordinates');
 const d=Math.hypot(...x.a.xyz.map((v,i)=>v-x.b.xyz[i]));
 if(!Number.isFinite(x.distance_angstrom)||Math.abs(d-x.distance_angstrom)>1e-6)throw Error('Distance mismatch');
 const atom=v=>{if(!Number.isInteger(v.res)||! /^[A-Z0-9]{1,4}$/.test(v.name)||! /^[A-Z0-9]{3}$/.test(v.aa))throw Error('Invalid atom identifier');return v.aa+v.res+':'+v.name;};
 if(typeof x.chain!=='string'||! /^[A-Za-z0-9 ]$/.test(x.chain))throw Error('Invalid chain');
 rows.push(['Local PDB',x.chain,atom(x.a),atom(x.b),d.toFixed(6)]);
 source=t('Lokale Datei; Koordinatenabstand neu berechnet. Originaldatei separat archivieren.','Local file; distance recalculated from coordinates. Archive original file separately.');
 }else{
 const lines=raw.split(/\r?\n/);if(lines.shift()!=='pdb,author_chain,atom_a,atom_b,distance_angstrom,source')throw Error('Invalid CSV header');
 const seen=new Set(),pairs=new Set(['MET274:CA/PHE239:CA','MET274:SD/PHE239:CZ','ARG119:CA/TYR288:CA','—/—']);
 for(const line of lines.filter(Boolean)){const p=line.split(',');if(p.length!==6||!['9TC7','9TC9'].includes(p[0])||p[1]!==({9TC7:'A',9TC9:'R'})[p[0]]||!pairs.has(p[2]+'/'+p[3])||p[5]!=='https://files.rcsb.org/download/'+p[0]+'.pdb')throw Error('Invalid CSV row');const k=p.slice(0,4).join(',');if(seen.has(k))throw Error('Duplicate row');seen.add(k);const d=p[4]===''?null:Number(p[4]);if(d!==null&&(!Number.isFinite(d)||d<0||p[2]==='—'))throw Error('Invalid distance');rows.push([...p.slice(0,4),d===null?'NA':d.toFixed(6)]);}
 source=t('Importierte CSV-Messwerte, nicht unabhängig nachgerechnet. Quellen: https://files.rcsb.org/download/9TC7.pdb und https://files.rcsb.org/download/9TC9.pdb','Imported CSV values, not independently recalculated. Sources: https://files.rcsb.org/download/9TC7.pdb and https://files.rcsb.org/download/9TC9.pdb');
 }
 if(!rows.length||!rows.some(r=>r[4]!=='NA'))throw Error('No usable measurements');
 const n=selfTest(),hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(raw))),b=>b.toString(16).padStart(2,'0')).join('');
 if(input.value.trim()!==raw)return;
 report=['# ECS Cryo-EM Lab — '+t('Explorativer Forschungsbericht','Exploratory research report'),'','**'+t('ENTWURF · Nicht begutachtet · Keine automatische Veröffentlichung','DRAFT · Not peer reviewed · No automatic publication')+'**','','- MOLITOR Research · Lab v0.8 Alpha','- UTC: '+new Date().toISOString(),'- SHA-256 ('+t('normalisierte Eingabe','trimmed input')+'): '+hash,'- '+t('Synthetische Basistests bestanden: ','Synthetic baseline tests passed: ')+n,'','## '+t('Datenquellen','Data sources'),source,'','## '+t('Methoden','Methods'),t('Euklidische Abstände innerhalb eines Modells. Importmethode: erstes Modell, ATOM-Datensätze, Autorenkette, keine Insertionscodes, alternative Position leer/A, leer bevorzugt.','Euclidean intramodel distances. Import method: first model, ATOM records, author chain, no insertion codes, blank/A alternate location, blank preferred.'),'','## '+t('Ergebnisse','Results'),'| Model | Chain | Atom A | Atom B | Distance (Å) |','|---|---|---|---|---:|',...rows.map(r=>'| '+r.join(' | ')+' |'),'','## '+t('Aussagegrenzen','Limitations'),t('Keine Dichtevalidierung, keine Überlagerung, keine unabhängige biologische Bestätigung. Unterschiede in Mutation und Kopplungszustand können GPR55-Vergleiche konfundieren. NA bedeutet fehlend. Keine Neuheits- oder Kausalitätsbehauptung.','No density validation, superposition or independent biological confirmation. Mutation and coupling state can confound GPR55 comparisons. NA means missing. No novelty or causality claim.'),'','## '+t('Reproduzierbarkeit und Freigabe','Reproducibility and release'),t('Originaldateien und Messdaten archivieren; Atomidentität, unabhängige Nachrechnung, Kartenqualität, Literatur und Nutzungsrechte prüfen; Autorenschaft und Lizenz vor Zenodo-Upload festlegen.','Archive original files and measurement data; check atom identity, independent recalculation, map quality, literature and usage rights; establish authorship and license before Zenodo upload.'),'https://github.com/MarcelMolitor/marcelmolitor.github.io/tree/main/ecs-cryo-em-lab'].join('\n');
 out.value=report;save.disabled=false;status.textContent=t('Berichtsentwurf erstellt. Wissenschaftliche Prüfung erforderlich.','Draft generated. Scientific review required.');
 }catch(e){status.textContent=t('Fehler: ','Error: ')+e.message;}
});
save.addEventListener('click',()=>{if(!report)return;const u=URL.createObjectURL(new Blob([report],{type:'text/markdown;charset=utf-8'}));const a=document.createElement('a');a.href=u;a.download='ecs-cryo-em-report.md';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);});
