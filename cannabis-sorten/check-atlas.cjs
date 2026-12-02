'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const source=fs.readFileSync(path.join(__dirname,'atlas.js'),'utf8');
new vm.Script(source);
function extract(name,next){
  const start=source.indexOf('function '+name+'(');
  const end=source.indexOf('function '+next+'(',start+1);
  assert.ok(start>=0&&end>start,'Missing helper '+name);
  return source.slice(start,end);
}
const helpers=extract('validContent','hasField')+extract('hasField','gehalt')+extract('sourceClass','datenquelle')+extract('coverageSummary','appendQualitySummary');
const {validContent,hasField,sourceClass,coverageSummary}=new Function(helpers+'return {validContent,hasField,sourceClass,coverageSummary};')();
let count=0;
function check(name,fn){fn();count++;console.log('PASS '+name);}
for(const [value,expected] of [[[0],true],[[40],true],[[1,2],true],[['avg',3],true],[[],false],[null,false],[[41],false],[[-1],false],[[3,2],false],[[NaN],false],[['avg'],false],[['0'],false],[[1,2,3],false]])check('content '+JSON.stringify(value),()=>assert.equal(validContent(value),expected));
const row=fields=>Object.assign(Array(11).fill(''),fields);
check('zero is documented',()=>assert.equal(hasField(row({8:[0]}),8),true));
check('empty terpene field',()=>assert.equal(hasField(row({7:'  '}),7),false));
check('missing is not zero',()=>assert.equal(hasField(row({9:null}),9),false));
check('matching source metadata',()=>assert.equal(sourceClass(row({2:'A',6:' a ',10:'https://example.test'})),'matching'));
check('missing source',()=>assert.equal(sourceClass(row({10:''})),'dataset'));
check('coverage groups partition entries',()=>assert.deepEqual(coverageSummary([row({7:'x',8:[0],9:[1]}),row({8:[2]}),row({8:[41],9:[],7:' '})]),{total:3,complete:1,partial:1,none:1,parents:0,source:0}));
check('empty selection',()=>assert.deepEqual(coverageSummary([]),{total:0,complete:0,partial:0,none:0,parents:0,source:0}));
console.log(count+' checks passed');
