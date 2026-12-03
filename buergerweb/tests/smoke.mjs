// BürgerWeb regression suite (dependency-free). Run: node buergerweb/tests/smoke.mjs
// DOM doubles test application logic, not layout, live HTTP availability or WCAG compliance.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const html=readFileSync(new URL('../index.html',import.meta.url),'utf8');
const checks=[];
function check(name,fn){fn();checks.push(name);console.log('PASS '+name)}
const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
const script=html.match(/<script>([\s\S]*?)<\/script>/)?.[1];
const places=JSON.parse(script.match(/const places=(\{[\s\S]*?\n\});/)[1]);
const topics=JSON.parse(script.match(/const topics=(\[[\s\S]*?\n\]);/)[1]);
check('unique element IDs',()=>assert.equal(new Set(ids).size,ids.length));
check('internal anchor targets',()=>{for(const m of html.matchAll(/href="#([^"]+)"/g))assert.ok(ids.includes(m[1]),m[1])});
check('JavaScript element references',()=>{for(const m of script.matchAll(/byId\('([^']+)'\)/g))assert.ok(ids.includes(m[1]),m[1])});
check('JavaScript syntax',()=>assert.doesNotThrow(()=>new Function(script)));
check('catalog metadata',()=>{for(const [key,p] of Object.entries(places)){assert.equal(key,p.name.toLocaleLowerCase('de'));assert.equal(new URL(p.url).protocol,'https:');assert.match(p.checkedOn,/^\d{4}-\d{2}-\d{2}$/);assert.equal(typeof p.capital,'boolean')}});
check('all state capitals present',()=>{assert.equal(new Set(Object.values(places).map(p=>p.state)).size,16);assert.equal(Object.values(places).filter(p=>p.capital).length,16);assert.equal(new Set(Object.values(places).filter(p=>p.capital).map(p=>p.state)).size,16)});
check('unique service names',()=>assert.equal(new Set(topics.map(t=>t[0])).size,topics.length));
check('service topic completeness',()=>assert.ok(topics.every(t=>t.length===4&&t.every(Boolean))));
class E {
  constructor(){this.value='';this.children=[];this.dataset={};this.events={};this.attrs={}}
  append(...v){this.children.push(...v)}
  replaceChildren(){this.children=[]}
  addEventListener(k,f){this.events[k]=f}
  setAttribute(k,v){this.attrs[k]=v}
  removeAttribute(k){delete this[k]}
  focus(){}
  scrollIntoView(){}
  querySelector(){return null}
  querySelectorAll(){return this.children.flatMap(c=>c.children.flatMap(x=>x.children.filter(y=>y.dataset.favorite)))}
  select(){this.selected=true}
  click(){}
}
const elements=Object.fromEntries(ids.map(id=>[id,new E()]));
const mem={'bw-city':'Mainz','bw-tasks':'["Bestehende Aufgabe"]','bw-display':'{"size":"large","contrast":true}'};
const classes=new Set(), navLink=new E(), events={};
const doc={getElementById:id=>elements[id],createElement:()=>new E(),querySelectorAll:()=>[],querySelector:()=>navLink,body:{classList:{add(...v){v.forEach(x=>classes.add(x))},remove(...v){v.forEach(x=>classes.delete(x))}}}};
const storage={getItem:k=>mem[k],setItem:(k,v)=>mem[k]=v};
const location=new URL('https://marcelmolitor.github.io/buergerweb/?ort=Köln');
const history={replaceState(_a,_b,v){location.href=v}};
const navigator={clipboard:{writeText:async()=>{}}};
let prints=0, exported='';
const window={print(){prints++},addEventListener(k,f){events[k]=f}};
class TestBlob{constructor(parts){exported=parts.join('')}}
class TestURL extends URL{static createObjectURL(){return 'blob:test'}static revokeObjectURL(){}}
new Function('document','localStorage','location','history','navigator','window','Blob','URL','setTimeout',script)(doc,storage,location,history,navigator,window,TestBlob,TestURL,()=>{});
const el=id=>elements[id], submit=()=>({preventDefault(){}});
check('deep link overrides stored city',()=>assert.equal(el('place').textContent,'Köln'));
check('overview counts',()=>{assert.equal(el('overviewportals').textContent,Object.keys(places).length);assert.equal(el('overviewservices').textContent,topics.length)});
check('catalog and sources in sync',()=>{assert.equal(el('catalogcities').children.length,Object.keys(places).length);assert.equal(el('sourcelist').children.length,Object.keys(places).length)});
check('capital filter',()=>{el('capitalonly').checked=true;el('capitalonly').events.change();assert.equal(el('catalogcities').children.length,16);el('catalogreset').onclick()});
check('service search',()=>{el('servicefilter').value='Ausweis';el('servicefilter').events.input();assert.ok(el('servicecards').children.length>0);assert.ok(el('servicecards').children.length<topics.length);el('resetfilter').onclick()});
check('favorite persistence',()=>{const star=el('servicecards').children[0].children[0].children[1];star.onclick();assert.ok(JSON.parse(mem['bw-favorites']).includes(topics[0][0]));el('favoriteonly').checked=true;el('favoriteonly').events.change();assert.equal(el('servicecards').children.length,1);el('resetfilter').onclick()});
check('old task format preserved',()=>assert.equal(el('tasks').children.length,1));
check('task completion and progress',()=>{const c=el('tasks').children[0].children[0].children[0];c.checked=true;c.onchange();assert.equal(el('taskprogress').value,100)});
check('checklist import avoids duplicates',()=>{el('guideadd').onclick();const count=JSON.parse(mem['bw-tasks']).length;el('guideadd').onclick();assert.equal(JSON.parse(mem['bw-tasks']).length,count);assert.ok(count>1)});
check('text export includes completed items',()=>{el('taskexport').onclick();assert.ok(exported.includes('[x] Bestehende Aufgabe'))});
check('printing and cleanup',()=>{el('taskprint').onclick();assert.equal(prints,1);assert.ok(classes.has('print-tasks'));events.afterprint();assert.ok(!classes.has('print-tasks'));assert.equal(el('printtasks').children.length,0)});
check('public CSV excludes private tasks',()=>{el('sourceexport').onclick();assert.equal(exported.split('\r\n').length,Object.keys(places).length+1);assert.ok(!exported.includes('Bestehende Aufgabe'))});
check('display preference restoration',()=>{assert.ok(classes.has('text-large'));assert.ok(classes.has('high-contrast'));el('accessreset').onclick();assert.ok(!classes.has('high-contrast'))});
check('citizen draft is local and not persisted',()=>{el('issue').value='Testanliegen';el('issue').events.input();assert.ok(el('issuepreview').value.includes('Testanliegen'));assert.ok(!Object.values(mem).some(v=>v.includes('Testanliegen')))});
check('unknown city does not get verified link',()=>{el('city').value='Unbekannter Ort';el('cityform').onsubmit(submit());assert.equal(el('officialportal').hidden,true);assert.equal(el('sharepanel').hidden,true)});
check('reset preserves private tasks',()=>{const n=el('tasks').children.length;el('clearcity').onclick();assert.equal(el('place').textContent,'Deutschland');assert.equal(el('tasks').children.length,n)});
console.log('\n'+checks.length+' checks passed.');
