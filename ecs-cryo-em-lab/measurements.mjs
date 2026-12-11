import {parsePdb,measure} from './measurement-core.mjs';
import {selfTest} from './measurement-test.mjs';
const button=document.getElementById('measure-run'),download=document.getElementById('measure-csv'),status=document.getElementById('measure-status'),body=document.getElementById('measure-results');
const de=document.documentElement.lang==='de';let result=[];
const models=[['9TC7','A'],['9TC9','R']];
function msg(a,b){status.textContent=de?a:b;}
button.addEventListener('click',async()=>{
 button.disabled=true;download.disabled=true;result=[];body.replaceChildren();
 try{
 const n=selfTest();msg(n+' synthetische Tests bestanden; Koordinaten werden geladen.',n+' synthetic tests passed; fetching coordinates.');
 for(const [id,chain] of models){
 const url='https://files.rcsb.org/download/'+id+'.pdb';
 try{
 const response=await fetch(url,{signal:AbortSignal.timeout(30000)});
 if(!response.ok)throw Error('HTTP '+response.status);
 const atoms=parsePdb(await response.text(),chain);
 if(!atoms.size)throw Error('No matching atoms');
 for(const m of measure(atoms))result.push({id,chain,...m,url});
 }catch(e){result.push({id,chain,a:'—',b:'—',value:null,url});}
 }
 for(const m of result){const tr=document.createElement('tr');for(const v of [m.id,m.chain,m.a,m.b,m.value===null?'—':m.value.toFixed(3)]){const td=document.createElement('td');td.textContent=v;tr.append(td);}body.append(tr);}
 const valid=result.filter(m=>m.value!==null).length;
 msg(valid+'/6 '+(de?'Messwerte verfügbar. Fehlende Werte werden nicht geschätzt.':'measurements available. Missing values are not estimated.'),valid+'/6 measurements available. Missing values are not estimated.');
 download.disabled=!valid;
 }catch(e){msg('Berechnung fehlgeschlagen: '+e.message,'Calculation failed: '+e.message);}
 finally{button.disabled=false;}
});
download.addEventListener('click',()=>{
 const csv=['pdb,author_chain,atom_a,atom_b,distance_angstrom,source',...result.map(m=>[m.id,m.chain,m.a,m.b,m.value===null?'':m.value.toFixed(6),m.url].join(','))].join('\n');
 const u=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=u;a.download='gpr55-distances.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);
});
