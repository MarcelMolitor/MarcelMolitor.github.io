import {parsePdb,distance,measure} from './measurement-core.mjs';
function atom(serial,name,aa,chain,res,xyz,alt=' '){return 'ATOM  '+String(serial).padStart(5)+' '+name.padStart(4)+alt+aa+' '+chain+String(res).padStart(4)+'    '+xyz.map(x=>x.toFixed(3).padStart(8)).join('')+'  1.00 20.00';}
export function selfTest(){
 const rows=[atom(1,'CA','MET','A',274,[0,0,0]),atom(2,'CA','PHE','A',239,[3,4,0]),atom(3,'CA','PHE','B',239,[99,0,0]),atom(4,'CA','PHE','A',239,[99,0,0],'A')];
 const a=parsePdb(rows.join('\n'),'A'),m=measure(a);
 const checks=[distance([0,0,0],[3,4,0])===5,a.size===2,m[0].value===5,m[1].value===null,m[2].value===null,parsePdb(rows.join('\n'),'Z').size===0];
 if(!checks.every(Boolean))throw Error('Synthetic test failure');
 return checks.length;
}
