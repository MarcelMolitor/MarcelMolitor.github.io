// Test actual pure export helpers without a browser or external dependencies.
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const root = path.join(__dirname,"..");
const code = fs.readFileSync(path.join(root,"research-fields/data-explorer.js"),"utf8");
const index = JSON.parse(fs.readFileSync(path.join(root,"research-fields/data-index.json"),"utf8"));
const start = code.indexOf("function resolveSelection(");
const end = code.indexOf("async function saveSelection(",start);
assert(start>=0 && end>start);
const helpers = vm.runInNewContext(code.slice(start,end)+";({resolveSelection,serializeSelection})");
const catalogue = index.entries.map(({id,field,type})=>({id,field,type}));
const ids = catalogue.slice(0,2).map(c=>c.id);
const filter = {q:'GPR55,"quoted"',field:"ECS-01",type:"publication"};
const provenance = {source_index_sha256:"a".repeat(64),source_commit:index.source_commit};
const parse = csv => csv.split("\r\n").map(line=>Array.from(line.matchAll(/"((?:[^"]|"")*)"(?:,|$)/g),m=>m[1].replaceAll('""','"')));
const clone = x=>JSON.parse(JSON.stringify(x));

test("current index exact selection",()=>{
    assert.deepEqual(clone(helpers.resolveSelection(index,catalogue,ids)),index.entries.slice(0,2));
});
test("unselected mismatch blocks export",()=>{
    const changed=clone(catalogue);
    changed.at(-1).type="invalid";
    assert.throws(()=>helpers.resolveSelection(index,changed,ids),/differ/);
});
test("duplicate cards and source IDs block export",()=>{
    assert.throws(()=>helpers.resolveSelection(index,[...catalogue,catalogue[0]],ids),/differ/);
    const changed=clone(index);changed.entries.push(changed.entries[0]);
    assert.throws(()=>helpers.resolveSelection(changed,catalogue,ids),/differ/);
});
test("invalid or duplicate selection blocks export",()=>{
    for(const bad of [[ids[0],ids[0]],["UNKNOWN"]])assert.throws(()=>helpers.resolveSelection(index,catalogue,bad),/selection/);
});
test("JSON filter and provenance preserved",()=>{
    const out=JSON.parse(helpers.serializeSelection("json",provenance,filter,index.entries.slice(0,2),catalogue.length));
    assert.deepEqual(out.filters,filter);assert.equal(out.selection_count,2);assert.equal(out.schema_version,2);
    assert.equal(out.catalogue_count,catalogue.length);assert.equal(out.source_index_sha256,provenance.source_index_sha256);
});
test("CSV filter and counts preserved and query encoded as JSON",()=>{
    const cells=parse(helpers.serializeSelection("csv",provenance,filter,index.entries.slice(0,2),catalogue.length));
    assert.equal(cells.length,3);
    for(const values of cells.slice(1)){
        const row=Object.fromEntries(cells[0].map((k,i)=>[k,values[i]]));
        assert.deepEqual(JSON.parse(row.filter_query_json),filter.q);assert.equal(row.filter_type,filter.type);
        assert.equal(row.filter_field,filter.field);assert.equal(row.selection_count,"2");
        assert.equal(row.catalogue_count,String(catalogue.length));assert.equal(row.schema_version,"2");
    }
});
test("formula-like query remains JSON-encoded text in CSV",()=>{
    const q={...filter,q:"=1+1"};
    const [header,row]=parse(helpers.serializeSelection("csv",provenance,q,index.entries.slice(0,1),catalogue.length));
    const query=row[header.indexOf("filter_query_json")];
    assert.equal(query[0],'"');assert.equal(JSON.parse(query),q.q);
});

const matchStart=code.indexOf("function matchesContext(");
const matchEnd=code.indexOf("const update=",matchStart);
assert(matchStart>=0 && matchEnd>matchStart);
const matchesContext=vm.runInNewContext(code.slice(matchStart,matchEnd)+";matchesContext");
test("facet context combines active type with every search term",()=>{
    assert.equal(matchesContext("publication","gpr55 receptor","publication",["gpr55","receptor"]),true);
    assert.equal(matchesContext("data","gpr55 receptor","publication",["gpr55"]),false);
    assert.equal(matchesContext("publication","gpr55 receptor","",["gpr55","microglia"]),false);
    assert.equal(matchesContext("data","gpr55 receptor","",[]),true);
});
