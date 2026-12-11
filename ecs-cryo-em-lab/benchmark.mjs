import {parsePdb,distance,measure} from './measurement-core.mjs';
import {selfTest} from './measurement-test.mjs';
function atom(serial,name,aa,chain,res,xyz,alt=' '){return 'ATOM  '+String(serial).padStart(5)+' '+name.padStart(4)+alt+aa+' '+chain+String(res).padStart(4)+'    '+xyz.map(x=>x.toFixed(3).padStart(8)).join('')+'  1.00 20.00';}
export function benchmark(){
 const row=atom(1,'CA','MET','A',274,[1,2,3]);
 const cases=[
 ['first model only',()=>parsePdb('MODEL        1\n'+row+'\nENDMDL\nMODEL        2\n'+atom(2,'CA','PHE','A',239,[4,5,6]),'A').size===1],
 ['insertion excluded',()=>parsePdb(row.slice(0,26)+'B'+row.slice(27),'A').size===0],
 ['invalid coordinate excluded',()=>parsePdb(row.slice(0,30)+'     NaN'+row.slice(38),'A').size===0],
 ['blank coordinate excluded',()=>parsePdb(row.slice(0,30)+'        '+row.slice(38),'A').size===0],
 ['wrong residue identity rejected',()=>measure(parsePdb([atom(1,'CA','ALA','A',274,[0,0,0]),atom(2,'CA','PHE','A',239,[3,4,0])].join('\n'),'A'))[0].value===null],
 ['negative coordinates',()=>distance([-1,-2,-3],[2,2,-3])===5],
 ['symmetry',()=>distance([1,2,3],[4,6,3])===distance([4,6,3],[1,2,3])],
 ['zero distance',()=>distance([1,2,3],[1,2,3])===0],
 ['altloc B excluded',()=>parsePdb(atom(1,'CA','MET','A',274,[1,2,3],'B'),'A').size===0],
 ['all three pairs',()=>{const a=parsePdb([atom(1,'CA','MET','A',274,[0,0,0]),atom(2,'CA','PHE','A',239,[3,4,0]),atom(3,'SD','MET','A',274,[0,0,0]),atom(4,'CZ','PHE','A',239,[0,0,2]),atom(5,'CA','ARG','A',119,[0,0,0]),atom(6,'CA','TYR','A',288,[0,0,3])].join('\n'),'A');return measure(a).map(x=>x.value).join(',')==='5,2,3';}]
 ];let baseline=0;try{baseline=selfTest();}catch{}const additional=cases.map(([name,fn])=>{try{return {name,pass:!!fn()};}catch{return {name,pass:false};}});return {baseline,additional,passed:baseline+additional.filter(x=>x.pass).length,total:16};
}
if(typeof document!=='undefined'){
 const button=document.getElementById('benchmark-run'),out=document.getElementById('benchmark-output');
 button?.addEventListener('click',()=>{const b=benchmark();out.textContent=b.passed+'/'+b.total+' synthetic checks passed\n'+b.additional.map(x=>(x.pass?'PASS ':'FAIL ')+x.name).join('\n');});
}
