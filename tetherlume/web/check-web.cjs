// Run with Node.js: node tetherlume/web/check-web.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
const js = fs.readFileSync(path.join(__dirname,'app.js'),'utf8');
let passed=0;
function test(name, fn) { fn(); passed++; console.log('PASS '+name); }
function extract(name) {
  const start=js.indexOf('function '+name+'(');
  const end=js.indexOf('\n}',start);
  assert(start>=0 && end>start,'Missing helper '+name);
  return vm.runInNewContext(js.slice(start,end+2)+'\n'+name);
}
const ids=[...html.matchAll(/\sid="([^"]+)"/g)].map(m=>m[1]);
test('Unique HTML IDs',()=>assert.equal(new Set(ids).size,ids.length));
test('All literal app DOM references exist',()=>{for(const m of js.matchAll(/\$\("([^"]+)"\)/g)) assert(ids.includes(m[1]),m[1]);});
test('Version and cache key agree',()=>{const v=js.match(/const VERSION = "([^"]+)"/);assert(v);assert(html.includes('src="app.js?v='+v[1]+'"'));});
test('Application syntax',()=>new vm.Script(js));
test('Inline script syntax',()=>{for(const m of html.matchAll(/<script>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);});
const point=extract('point');
const target={width:100,height:200,getBoundingClientRect:()=>({left:0,top:0,width:300,height:200})};
test('Center coordinate',()=>{const p=point({clientX:150,clientY:100},target);assert.equal(p.x,50);assert.equal(p.y,100);assert(p.inside);});
test('Letterbox is outside',()=>assert.equal(point({clientX:10,clientY:100},target).inside,false));
test('Zero dimension rejected',()=>assert.equal(point({clientX:150,clientY:100},{...target,width:0}),null));
test('Nonfinite coordinate rejected',()=>assert.equal(point({clientX:NaN,clientY:0},target),null));
test('Outside coordinate clamped',()=>assert.equal(point({clientX:300,clientY:300},target).x,99));
const safe=extract('safeTransferName');
test('Unicode filename preserved',()=>assert.equal(safe('Foto ä.png'),'Foto ä.png'));
test('Unsafe separators replaced',()=>assert.equal(safe('a"/b.txt'),'a__b.txt'));
for(const n of ['.','..',' '])test('Reject filename '+JSON.stringify(n),()=>assert.throws(()=>safe(n)));
const time=extract('recordingTime');
for(const [ms,expected] of [[0,'00:00'],[999,'00:00'],[59000,'00:59'],[60000,'01:00'],[300000,'05:00']])test('Timer '+ms,()=>assert.equal(time(ms),expected));
console.log(passed+' checks passed. No real USB device or browser tested.');
