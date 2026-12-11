export function parsePdb(text,chain){
 const atoms=new Map();let models=0;
 for(const line of text.split(/\r?\n/)){
 if(line.startsWith('MODEL ')){if(++models>1)break;}
 if(line.startsWith('ENDMDL'))break;
 if(!line.startsWith('ATOM  ')||line[21]!==chain||line[26]!==' ')continue;
 const res=Number(line.slice(22,26)), name=line.slice(12,16).trim(),alt=line[16],aa=line.slice(17,20).trim();
 if(!Number.isInteger(res)||![' ','A'].includes(alt))continue;
 const fields=[30,38,46].map(i=>line.slice(i,i+8).trim());if(fields.some(s=>!s))continue;
 const xyz=fields.map(Number);if(!xyz.every(Number.isFinite))continue;
 const key=res+':'+name;const old=atoms.get(key);
 if(!old||old.alt==='A'&&alt===' ')atoms.set(key,{res,name,aa,xyz,alt});
 }
 return atoms;
}
export function distance(a,b){return Math.hypot(...a.map((v,i)=>v-b[i]));}
export const pairs=[[[274,'CA','MET'],[239,'CA','PHE']],[[274,'SD','MET'],[239,'CZ','PHE']],[[119,'CA','ARG'],[288,'CA','TYR']]];
export function measure(atoms){
 return pairs.map(([a,b])=>{
 const x=atoms.get(a[0]+':'+a[1]),y=atoms.get(b[0]+':'+b[1]);
 return {a:a[2]+a[0]+':'+a[1],b:b[2]+b[0]+':'+b[1],value:x?.aa===a[2]&&y?.aa===b[2]?distance(x.xyz,y.xyz):null};
 });
}
