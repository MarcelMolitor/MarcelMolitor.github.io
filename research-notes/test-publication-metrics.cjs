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
async function render(lang,status,snapshot){
  const panel=new Node("div");
  const document={documentElement:{lang},getElementById:()=>panel,createElement:t=>new Node(t),createDocumentFragment:()=>new Node("fragment")};
  const data=snapshot??{schema_version:1,checked_at:"2026-12-20T12:00:00Z",orcid_api_status:"ok",records:[{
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

function snapshot(rows, apiStatus="ok"){
  return {schema_version:1,checked_at:"2026-12-20T12:00:00Z",orcid_api_status:apiStatus,records:rows.map((row,i)=>({
    doi:"10.5281/zenodo."+String(123+i),label_en:"Example "+i,label_de:"Beispiel "+i,
    zenodo_status:"ok",stats:{views:1,downloads:1},stats_checked_at:"2026-12-20T12:00:00Z",
    ...row
  }))};
}
const mixed=[
  {orcid_status:"present",orcid_match_type:"version"},
  {orcid_status:"present",orcid_match_type:"concept"},
  {orcid_status:"present",orcid_match_type:"concept"},
  {orcid_status:"not_publicly_found",orcid_match_type:null},
  {orcid_status:"present",orcid_match_type:"unknown"},
  {orcid_status:"unavailable",orcid_match_type:null}
];
test("ORCID distinguishes version, concept, absent and unresolved in both languages",async()=>{
  for(const [lang,summary,exact,concept,missing,unclear] of [
    ["en","ORCID: 1 version DOI · 2 concept DOI · 1 not publicly found · 2 unresolved","ORCID version DOI confirmed","ORCID concept DOI confirmed (version not separately confirmed)","DOI not publicly found","ORCID match type unclear"],
    ["de","ORCID: 1 Versions-DOI · 2 Konzept-DOI · 1 öffentlich nicht gefunden · 2 ungeklärt","ORCID-Versions-DOI bestätigt","ORCID-Konzept-DOI bestätigt (Version nicht separat bestätigt)","DOI öffentlich nicht gefunden","ORCID-Treffertyp ungeklärt"]
  ]){
    const t=await render(lang,"ok",snapshot(mixed));
    for(const phrase of [summary,exact,concept,missing,unclear])assert.ok(t.includes(phrase),phrase);
  }
});
test("failed ORCID lookup suppresses even stale positive and negative row statuses",async()=>{
  for(const [lang,unavailable,unchecked] of [
    ["en","ORCID API not yet verified or unavailable","ORCID not checked"],
    ["de","ORCID-API noch nicht bestätigt oder nicht erreichbar","ORCID nicht geprüft"]
  ]){
    const t=await render(lang,"ok",snapshot(mixed,"unavailable"));
    assert.ok(t.includes(unavailable));assert.ok(t.includes(unchecked));
    assert.doesNotMatch(t,/ORCID confirmed|ORCID version DOI confirmed|ORCID concept DOI confirmed|ORCID bestätigt|ORCID-Versions-DOI bestätigt|ORCID-Konzept-DOI bestätigt|DOI not publicly found|DOI öffentlich nicht gefunden/);
  }
});
test("empty record list is explicit instead of 0/0 confirmations",async()=>{
  for(const [lang,expected] of [["en","No publication metrics records available."],["de","Keine Publikationsstatistik-Einträge verfügbar."]]){
    const t=await render(lang,"ok",snapshot([]));
    assert.ok(t.includes(expected));assert.doesNotMatch(t,/0\/0/);
  }
});
test("current checked-out snapshot produces its exact version and concept totals",async()=>{
  const data=JSON.parse(fs.readFileSync(require("node:path").join(__dirname,"publication-metrics.json"),"utf8"));
  if(data.orcid_api_status!=="ok"||!data.records.length)return;
  const n=type=>data.records.filter(r=>r.orcid_status==="present"&&r.orcid_match_type===type).length;
  const t=await render("en","ok",data);
  assert.ok(t.includes("ORCID: "+n("version")+" version DOI · "+n("concept")+" concept DOI"));
});

// A changed renderer must ship a new asset URL in both language pages.
// Use its Git blob fingerprint so the cache key is deterministic.
const crypto=require("node:crypto");
const rendererBytes=fs.readFileSync(require("node:path").join(__dirname,"publication-metrics.js"));
const assetVersion=crypto.createHash("sha1")
  .update("blob "+rendererBytes.length+"\0").update(rendererBytes).digest("hex").slice(0,12);
for(const page of ["publications.html","publications-de.html"]){
  test(page+" includes exactly one metrics script with its current fingerprint",()=>{
    const html=fs.readFileSync(require("node:path").join(__dirname,page),"utf8");
    const refs=Array.from(html.matchAll(/<script\b[^>]*\bsrc=["'](publication-metrics\.js[^"']*)["'][^>]*>/gi),m=>m[1]);
    assert.deepEqual(refs,["publication-metrics.js?v="+assetVersion]);
  });
}
