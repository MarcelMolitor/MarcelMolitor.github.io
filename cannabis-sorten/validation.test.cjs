const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const source=fs.readFileSync(require('node:path').join(__dirname,'atlas.js'),'utf8');
const start=source.indexOf('function validContent(');
const end=source.indexOf('function gehalt(',start);
assert.ok(start>=0 && end>start,'Validation functions must exist');
const ctx=vm.createContext({});
vm.runInContext(source.slice(start,end),ctx);
const {validContent,hasField,terpeneNames}=ctx;
test('accepts zero, ordered ranges and catalog averages',()=>{
  for(const v of [[0],[40],[2,4],['avg',3]]) assert.equal(validContent(v),true);
});
test('rejects malformed or out-of-range values',()=>{
  for(const v of [null,[],[41],[-1],[4,2],['4'],[NaN],[Infinity],['avg',1,2]]) assert.equal(validContent(v),false);
});
test('normalizes and deduplicates terpene mentions',()=>{
  const row=[];row[7]=' Myrcen,Limonen, Myrcen, ,';
  assert.deepEqual(Array.from(terpeneNames(row)),['Myrcen','Limonen']);
  assert.equal(hasField(row,7),true);
  row[7]=' , ';assert.equal(hasField(row,7),false);
  row[7]=null;assert.equal(hasField(row,7),false);
});
test('distinguishes valid zero from missing chemical data',()=>{
  const row=[];row[8]=[0];row[9]=null;
  assert.equal(hasField(row,8),true);assert.equal(hasField(row,9),false);
});
