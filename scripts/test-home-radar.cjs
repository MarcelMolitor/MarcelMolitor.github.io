const vm = require('node:vm');
const fs = require('node:fs');
const assert = require('node:assert/strict');
async function test(lang) {
  const nodes = new Map();
  class Element {
    constructor(tag) {this.tag=tag;this.children=[];this.style={};this.dataset={};this.handlers={};this.value='';this.defaultValue='';this.selectedOptions=[{textContent:'All'}];this.options=[{defaultSelected:true}];}
    append(...items){this.children.push(...items)}
    replaceChildren(...items){this.children=items}
    get childElementCount(){return this.children.length}
    setAttribute(k,v){this[k]=v}
    removeAttribute(k){delete this[k]}
    addEventListener(k,f){this.handlers[k]=f}
    querySelectorAll(){return []}
    closest(s){return s==='section'?section:null}
    click(){this.clicked=true}
  }
  const section=new Element('section');
  const document={getElementById(id){if(!nodes.has(id))nodes.set(id,new Element(id));return nodes.get(id)},createElement(tag){return new Element(tag)},createDocumentFragment(){return new Element('fragment')}};
  for(const [id,val] of Object.entries({'radar-topic':'0','radar-period':'0','radar-limit':'12'}))document.getElementById(id).value=val;
  let calls=0,observed,download;
  class FakeURL extends URL {static createObjectURL(blob){download=blob;return 'blob:fake'} static revokeObjectURL(){}}
  const context={document,location:{hash:'#ecs-news'},window:{addEventListener(){},IntersectionObserver:true},IntersectionObserver:class{constructor(f){observed=f} observe(){} disconnect(){}},localStorage:{getItem(){return null},setItem(){}},fetch:async url=>{calls++;assert.match(url,/europepmc/);return {ok:true,json:async()=>({hitCount:42,resultList:{result:[{id:'12345',title:'=9+9',pubYear:'2026',journalTitle:'Test',isOpenAccess:'Y',abstractText:'<p>Abstract</p>'}]}})}},URL:FakeURL,URLSearchParams,Blob,AbortController,setTimeout:(fn,ms)=>ms===1000?0:setTimeout(fn,ms),clearTimeout,console,Date};
  const file=require('node:path').join(__dirname,'..','assets','molitor-home-radar-'+lang+'.js');
  vm.runInNewContext(fs.readFileSync(file,'utf8'),context,{filename:file});
  await new Promise(r=>setImmediate(r));await new Promise(r=>setImmediate(r));
  assert.equal(calls,1);assert.equal(String(document.getElementById('radar-metric-0').textContent),'42');assert.equal(document.getElementById('radar-metric-1').textContent,1);assert.equal(document.getElementById('radar-export').disabled,false);
  assert.equal(document.getElementById('ecs-papers').children[0].children.length,1);
  document.getElementById('radar-export').handlers.click();let csv=await download.text();assert.ok(csv.includes("'=9+9"));console.log(lang+': search, rendered publication, metrics and safe CSV export passed');
}
(async()=>{await test('de');await test('en')})().catch(e=>{console.error(e);process.exitCode=1});
