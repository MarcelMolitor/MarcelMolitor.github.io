// Isolated functional tests of actual inline portal code.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const {webcrypto}=require('node:crypto');
const {URL}=require('node:url');
const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
let passed=0;
function test(name,fn){fn();passed++;console.log('PASS '+name)}
function section(start,end){const a=html.indexOf(start),b=html.indexOf(end,a);assert(a>=0&&b>a,'Missing code anchor: '+start);return html.slice(a,b)}
const nodes=Object.fromEntries(['pc-input','pc-output','pc-status','pc-run'].map(id=>[id,{value:'',textContent:''}]));
const ctx=vm.createContext({$:id=>nodes[id],URL,crypto:webcrypto});
vm.runInContext(section("const known=new Set(['fbclid'","$('pc-copy').onclick"),ctx);
function clean(value){nodes['pc-input'].value=value;nodes['pc-run'].onclick();return nodes['pc-output'].value}
for(const [input,expected] of [
['https://example.com/?utm_source=test&id=123#part','https://example.com/?id=123#part'],
['https://example.com/?FBCLID=x','https://example.com/'],
['https://example.com/?x=1&x=2&utm_campaign=y','https://example.com/?x=1&x=2'],
['https://example.com/?q=a%20b','https://example.com/?q=a%20b'],
['https://example.com/?%75tm_source=x','https://example.com/'],
['https://example.com/?utm_source=x&X-Amz-Signature=y',''],
['https://example.com/?token=x&utm_source=y',''],
['https://example.com/?code=x&utm_source=y',''],
['javascript:alert(1)',''],
['https://user:pass@example.com/',''],
['not a URL','']
]) test('Cleaner '+input,()=>assert.equal(clean(input),expected));
vm.runInContext(section("const alphabet=","function passwordState"),ctx);
const alphabet=vm.runInContext('alphabet',ctx);
for(const n of [16,24,64]) test('Generator length and alphabet '+n,()=>{for(let i=0;i<30;i++){const p=vm.runInContext('generate('+n+')',ctx);assert.equal(p.length,n);assert([...p].every(c=>alphabet.includes(c)))}});
for(const n of [0,15,65,16.5]) test('Reject invalid length '+n,()=>assert.throws(()=>vm.runInContext('generate('+n+')',ctx)));
console.log(passed+' functional checks passed. Browser integration and security audit not covered.');
