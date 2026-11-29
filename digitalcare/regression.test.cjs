'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const src = fs.readFileSync(path.join(__dirname,'app.js'),'utf8');
const lines = src.split('\n');
const names = ['checkHeader','reportSummary','backupCoverage','validateBaseline','csvReport','compareInventories'];
const code = lines.find(l=>l.startsWith('const signatures='))+'\n'+names.map(n=>{const line=lines.find(l=>l.startsWith('function '+n+'('));if(!line)throw Error('Missing function '+n);return line}).join('\n');
const api = vm.runInNewContext(code+'\n;({'+names.join(',')+'})');
const h='a'.repeat(64), k='b'.repeat(64);
const f=(name,size=4,hash=h,status='match')=>({name,size,hash,status});
const tests=[
['empty file',()=>assert.equal(api.checkHeader('a.pdf',[],0),'empty')],
['PDF signature',()=>assert.equal(api.checkHeader('a.PDF',[37,80,68,70,45],5),'match')],
['wrong PDF signature',()=>assert.equal(api.checkHeader('a.pdf',[1,2],2),'mismatch')],
['folder extension ignored',()=>assert.equal(api.checkHeader('folder.pdf/file',[1],1),'unknown')],
['duplicate bytes',()=>assert.equal(api.reportSummary([f('a'),f('b'),f('c',4,k)]).duplicateBytes,4)],
['renamed backup',()=>assert.equal(api.backupCoverage([f('a')],[f('b')])[0].state,'matched')],
['unknown target hash',()=>assert.equal(api.backupCoverage([f('a')],[f('b',4,null)])[0].state,'inconclusive')],
['partial scan',()=>assert.equal(api.backupCoverage([f('a')],[],false)[0].state,'inconclusive')],
['changed content',()=>assert.equal(api.compareInventories([f('a')],[f('a',4,k)],true)[0].state,'changed')],
['ambiguous names',()=>assert.equal(api.compareInventories([f('a'),f('a')],[f('a')],true)[0].state,'ambiguous')],
['invalid hash rejected',()=>assert.throws(()=>api.validateBaseline({schema:'digitalcare-v1',files:[f('a',4,'bad')]}))],
['demo report rejected',()=>assert.throws(()=>api.validateBaseline({schema:'digitalcare-v1',demo:true,files:[]}))],
['CSV formula escaped',()=>assert.ok(api.csvReport([f('=1+1')],false,true).includes("\"'=1+1\""))]
];
for(const [name,run] of tests){run();console.log('PASS '+name)}
console.log(tests.length+' regression checks passed');
