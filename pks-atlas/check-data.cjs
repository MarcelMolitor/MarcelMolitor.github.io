// Run: node pks-atlas/check-data.cjs
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const context=vm.createContext({});
for(const file of ["data.js","zeitreihe.js","geschlecht.js","nationalities.js","laenderjahre.js"]) vm.runInContext(fs.readFileSync(path.join(__dirname,file),'utf8'),context,{filename:file});
function validate(dataset,jahresdaten,sexCounts,nationalities,countryYears){
const errors=[];let checks=0;const check=(ok,msg)=>{checks++;if(!ok)errors.push(msg)};
const valid=n=>Number.isSafeInteger(n)&&n>=0;
check(new Set(dataset.rows.map(r=>r[0])).size===dataset.rows.length,'Duplicate offense key');
check(new Set(nationalities.names).size===nationalities.names.length,'Duplicate nationality');
check(new Set(countryYears.names).size===countryYears.names.length,'Duplicate yearly nationality');
for(const [key,name,total,foreign] of dataset.rows){
check(valid(total)&&valid(foreign)&&foreign<=total,key+' invalid total');
const annual=jahresdaten[key]||{},sex=sexCounts[key]||{};
for(let y=2020;y<=2025;y++){
const a=annual[y],b=sex[y],c=countryYears.rows[key]?.[y-2020];
check(Array.isArray(a)&&a.length===4&&a.every(valid),key+' '+y+' invalid yearly row');
check(Array.isArray(b)&&b.length===4&&b.every(valid),key+' '+y+' invalid sex row');
if(a&&b){check(b[0]+b[1]===a[0],key+' '+y+' German sex sum');check(b[2]+b[3]===a[1],key+' '+y+' non-German sex sum');}
check(Array.isArray(c)&&c.length===countryYears.names.length&&c.every(n=>n===null||valid(n)),key+' '+y+' invalid nationality row');
}
check(annual[2025]?.[0]+annual[2025]?.[1]===total,key+' 2025 total mismatch');
check(annual[2025]?.[1]===foreign,key+' 2025 foreign mismatch');
const n=nationalities.rows[key];check(Array.isArray(n)&&n.length===nationalities.names.length&&n.every(valid),key+' invalid nationality snapshot');
if(n){const c=countryYears.rows[key]?.[5];for(let i=0;i<n.length;i++){const j=countryYears.names.indexOf(nationalities.names[i]);check(j>=0&&c?.[j]===n[i],key+' snapshot mismatch '+nationalities.names[i]);}}
}
return {checks,errors};
}
const result=validate(...vm.runInContext('[dataset,jahresdaten,sexCounts,nationalities,countryYears]',context));
// Static HTML regression: captions must be meaningful before JavaScript runs.
const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8')
  .replace(/<!--[\s\S]*?-->/g,'')
  .replace(/<script\b[^>]*>[\s\S]*?<\/script\s*>/gi,'')
  .replace(/<style\b[^>]*>[\s\S]*?<\/style\s*>/gi,'');
const tables=[...html.matchAll(/<table\b[^>]*>([\s\S]*?)<\/table\s*>/gi)];
result.checks++;
if(!tables.length) result.errors.push('No static HTML tables found');
for(const [i,table] of tables.entries()){
  const captions=[...table[1].matchAll(/<caption\b[^>]*>([\s\S]*?)<\/caption\s*>/gi)];
  result.checks++;
  if(captions.length!==1||!captions[0][1].replace(/<[^>]*>/g,'').replace(/&nbsp;|&#160;|&#xA0;/gi,' ').trim())
    result.errors.push('HTML table '+(i+1)+' requires one non-empty caption');
}
// Static column-header regression for the atlas's simple, single-row tables.
for(const [i,table] of tables.entries()){
  const heads=[...table[1].matchAll(/<thead\b[^>]*>([\s\S]*?)<\/thead\s*>/gi)];
  const headers=heads.length===1?[...heads[0][1].matchAll(/<th\b([^>]*)>([\s\S]*?)<\/th\s*>/gi)]:[];
  result.checks++;
  if(!headers.length) result.errors.push('HTML table '+(i+1)+' requires column headers');
  for(const [j,header] of headers.entries()){
    result.checks++;
    if(!/\sscope\s*=\s*(?:"col"|'col'|col)(?=\s|$)/i.test(header[1])||!header[2].replace(/<[^>]*>/g,'').replace(/&nbsp;|&#160;|&#xA0;/gi,' ').trim())
      result.errors.push('HTML table '+(i+1)+' column '+(j+1)+' requires a non-empty scoped header');
  }
}
// Static body rows must match the column count in simple atlas tables.
// Empty bodies are populated by JavaScript and are intentionally allowed.
for(const [i,table] of tables.entries()){
  const head=table[1].match(/<thead\b[^>]*>([\s\S]*?)<\/thead\s*>/i);
  const width=head?[...head[1].matchAll(/<th\b[^>]*>/gi)].length:0;
  for(const body of table[1].matchAll(/<tbody\b[^>]*>([\s\S]*?)<\/tbody\s*>/gi)){
    for(const [j,row] of [...body[1].matchAll(/<tr\b[^>]*>([\s\S]*?)<\/tr\s*>/gi)].entries()){
      const cells=[...row[1].matchAll(/<t[dh]\b([^>]*)>/gi)];
      result.checks++;
      if(cells.length!==width||cells.some(cell=>/\s(?:colspan|rowspan)\s*=/i.test(cell[1])))
        result.errors.push('HTML table '+(i+1)+' body row '+(j+1)+' requires '+width+' simple cells');
    }
  }
}
console.log(JSON.stringify(result,null,2));
if(result.errors.length) process.exitCode=1;
