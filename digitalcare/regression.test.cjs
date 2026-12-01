'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const src = fs.readFileSync(path.join(__dirname,'app.js'),'utf8');
const lines = src.split('\n');
const names = ['checkHeader','reportSummary','backupCoverage','validateBaseline','csvReport','compareInventories','fingerprintStatusSummary','formatSummary'];
const code = lines.find(l=>l.startsWith('const signatures='))+'\n'+names.map(n=>{const line=lines.find(l=>l.startsWith('function '+n+'('));if(!line)throw Error('Missing function '+n);return line}).join('\n');
const api = vm.runInNewContext(code+'\n;({'+names.join(',')+'})',{scanStarted:null,scanFinished:null});
const h='a'.repeat(64), k='b'.repeat(64);
const f=(name,size=4,hash=h,status='match')=>({name,size,hash,status});
const tests=[
['empty file',()=>assert.equal(api.checkHeader('a.pdf',[],0),'empty')],
['PDF signature',()=>assert.equal(api.checkHeader('a.PDF',[37,80,68,70,45],5),'match')],
['wrong PDF signature',()=>assert.equal(api.checkHeader('a.pdf',[1,2],2),'mismatch')],
['folder extension ignored',()=>assert.equal(api.checkHeader('folder.pdf/file',[1],1),'unknown')],
['duplicate bytes',()=>assert.equal(api.reportSummary([f('a'),f('b'),f('c',4,k)]).duplicateBytes,4)],
['renamed backup',()=>assert.equal(api.backupCoverage([f('a')],[f('b')])[0].state,'matched')],
['backup duplicate multiplicity',()=>{const result=api.backupCoverage([f('a'),f('b')],[f('copy')]);assert.equal(result[0].state,'matched');assert.equal(result[1].state,'notMatched')}],
['backup missing source fingerprint',()=>assert.equal(api.backupCoverage([f('a',4,null)],[f('copy')])[0].state,'unverified')],
['backup different-size unknown fingerprint',()=>assert.equal(api.backupCoverage([f('a')],[f('copy',5,null)])[0].state,'notMatched')],
['unknown target hash',()=>assert.equal(api.backupCoverage([f('a')],[f('b',4,null)])[0].state,'inconclusive')],
['partial scan',()=>assert.equal(api.backupCoverage([f('a')],[],false)[0].state,'inconclusive')],
['changed content',()=>assert.equal(api.compareInventories([f('a')],[f('a',4,k)],true)[0].state,'changed')],
['partial target does not imply missing',()=>assert.equal(api.compareInventories([f('a')],[],false)[0].state,'notScanned')],
['partial source does not imply new',()=>assert.equal(api.compareInventories([],[f('a')],true,false)[0].state,'notInPartialSource')],
['size change detected without fingerprints',()=>assert.equal(api.compareInventories([f('a',4,null)],[f('a',5,null)],true)[0].state,'sizeChanged')],
['ambiguous names',()=>assert.equal(api.compareInventories([f('a'),f('a')],[f('a')],true)[0].state,'ambiguous')],
['invalid hash rejected',()=>assert.throws(()=>api.validateBaseline({schema:'digitalcare-v1',files:[f('a',4,'bad')]}))],
['baseline normalizes uppercase SHA-256',()=>assert.equal(api.validateBaseline({schema:'digitalcare-v1',files:[f('a',4,h.toUpperCase())]}).files[0].hash,h)],
['baseline rejects reversed scan chronology',()=>assert.throws(()=>api.validateBaseline({schema:'digitalcare-v1',files:[],scanStarted:'2026-11-30T12:00:00Z',scanFinished:'2026-11-30T11:00:00Z'}))],
['demo report rejected',()=>assert.throws(()=>api.validateBaseline({schema:'digitalcare-v1',demo:true,files:[]}))],
['CSV formula escaped',()=>assert.ok(api.csvReport([f('=1+1')],false,true).includes("\"'=1+1\""))],
['CSV tab-prefixed formula escaped',()=>assert.ok(api.csvReport([f('\t=HYPERLINK("https://example.invalid")')],false,true).includes("\"'\t=HYPERLINK("))],
['fingerprint status accounting',()=>{const c=api.fingerprintStatusSummary([{hash:h},{hashStatus:'size-limit'},{hashStatus:'unavailable'},{hashStatus:'hash-error'},{hashStatus:'not-attempted'},{hashStatus:'unexpected'}]);assert.equal(c.computed,1);assert.equal(c.sizeLimit,1);assert.equal(c.unavailable,1);assert.equal(c.hashError,1);assert.equal(c.notAttempted,1);assert.equal(c.other,1)}],
['format summary groups case-insensitive extensions',()=>{const g=api.formatSummary([f('docs/A.PDF',10,h),f('docs/b.pdf',20,null),f('archive/data.zip',5,k)]);const pdf=g.find(x=>x.ext==='pdf');assert.equal(pdf.count,2);assert.equal(pdf.bytes,30);assert.equal(pdf.hashed,1);assert.equal(pdf.hashedBytes,10)}]
];
for(const [name,run] of tests){run();console.log('PASS '+name)}
console.log(tests.length+' regression checks passed');

async function serviceWorkerChecks(){
  const scope='https://example.invalid/digitalcare/';
  const listeners={}, deleted=[], installed=[], stored=new Map();
  let networkCalls=0;
  const cache={addAll:async requests=>{installed.push(...requests)},match:async request=>stored.get(typeof request==='string'?request:request.url)};
  const caches={open:async()=>cache,keys:async()=>['molitor-digitalcare-old','other-app',cacheName],delete:async key=>{deleted.push(key);return true}};
  class Request {constructor(url,options={}){this.url=url;Object.assign(this,options)}}
  const source=fs.readFileSync(path.join(__dirname,'sw.js'),'utf8');
  const context=vm.createContext({URL,Request,caches,self:{registration:{scope},addEventListener:(name,fn)=>{listeners[name]=fn}},fetch:async()=>{networkCalls++;throw Error('offline')}});
  vm.runInContext(source,context);
  const cacheName=vm.runInContext('CACHE',context);
  let pending;
  listeners.install({waitUntil:p=>{pending=p}});await pending;
  assert.ok(installed.some(r=>r.url===scope));
  assert.ok(installed.every(r=>r.url.startsWith(scope)&&r.cache==='reload'));
  listeners.activate({waitUntil:p=>{pending=p}});await pending;
  assert.deepEqual(deleted,['molitor-digitalcare-old']);
  function dispatch(url,method='GET',mode='navigate'){
    let response;
    listeners.fetch({request:{url,method,mode},respondWith:p=>{response=p}});
    return response;
  }
  stored.set(scope,'cached page');
  assert.equal(await dispatch(scope+'index.html'),'cached page');
  assert.equal(networkCalls,0);
  assert.equal(dispatch('https://other.invalid/digitalcare/'),undefined);
  assert.equal(dispatch(scope,'POST'),undefined);
  assert.equal(dispatch('https://example.invalid/other/'),undefined);
  const script=scope+'app.js?v=0.9.1';
  assert.ok(installed.some(r=>r.url===script));
  stored.set(script,'cached script');
  assert.equal(await dispatch(script,'GET','same-origin'),'cached script');
  assert.equal(dispatch(scope+'app.js?v=unknown','GET','same-origin'),undefined);
  assert.equal(dispatch(scope+'private.txt','GET','same-origin'),undefined);
  assert.equal(networkCalls,0);
  stored.clear();
  await assert.rejects(dispatch(scope),/offline/);
  await assert.rejects(dispatch(script,'GET','same-origin'),/offline/);
  assert.equal(networkCalls,2);
  console.log('PASS service worker install, cache isolation, offline navigation and request boundaries');
}
serviceWorkerChecks().catch(error=>{console.error(error);process.exitCode=1});
