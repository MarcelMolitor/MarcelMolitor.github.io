// Offline rendering test: no network or browser; exercise the actual bilingual renderer.
const {test}=require("node:test");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const vm=require("node:vm");
const code=fs.readFileSync(require("node:path").join(__dirname,"publication-metrics.js"),"utf8");
class Node{
  constructor(tag){this.tag=tag;this.textContent="";this.children=[];}
  append(...nodes){this.children.push(...nodes)}
  replaceChildren(...nodes){this.children=nodes}
  text(){return this.textContent+this.children.map(n=>n.text()).join("\n")}
}
async function render(lang,status){
  const panel=new Node("div");
  const document={documentElement:{lang},getElementById:()=>panel,createElement:t=>new Node(t),createDocumentFragment:()=>new Node("fragment")};
  const data={schema_version:1,checked_at:"2026-12-20T12:00:00Z",orcid_api_status:"ok",records:[{
    doi:"10.5281/zenodo.123",label_en:"Example",label_de:"Beispiel",stats:{views:98765,downloads:12345},stats_checked_at:"2026-12-19T12:00:00Z",zenodo_status:status,orcid_status:"unavailable"}]};
  vm.runInNewContext(code,{document,fetch:()=>Promise.resolve({ok:true,json:()=>Promise.resolve(data)})});
  await new Promise(resolve=>setImmediate(resolve));
  return panel.text();
}
test("association conflicts suppress supplied counters in both languages",async()=>{
  for(const [lang,expected] of [["en","Archive association requires review"],["de","Archivzuordnung muss geprüft werden"]]){
    const result=await render(lang,"association_review");
    assert.ok(result.includes(expected));
    assert.doesNotMatch(result,/98[.,]?765|12[.,]?345/);
  }
});
test("invalid or unavailable stats do not render old numeric values",async()=>{
  for(const status of ["invalid_stats","unavailable"]){
    const result=await render("en",status);
    assert.doesNotMatch(result,/98[.,]?765|12[.,]?345/);
  }
});
test("fresh and cached counters remain visible with explicit source status",async()=>{
  const fresh=await render("en","ok");
  assert.match(fresh,/98,765/);assert.match(fresh,/Zenodo checked/);
  const stale=await render("de","stale");
  assert.match(stale,/98\.765/);assert.match(stale,/Zwischengespeicherte Zähler/);
});
