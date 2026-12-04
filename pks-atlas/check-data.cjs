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

// Exercise the real chart renderer with a minimal SVG/DOM double (no browser dependency).
{
  let focused=null;
  function node(tag) {
    return {tag, attrs:{}, children:[], textContent:'', clientWidth:360,
      setAttribute(k,v){this.attrs[k]=String(v);},
      append(n){this.children.push(n);}, replaceChildren(){this.children=[];},
      listeners:{}, addEventListener(type,fn){this.listeners[type]=fn;}, focus(){focused=this;}, style:{}};
  }
  const elements=Object.fromEntries(['year-chart','chart-legend','year-detail','chart-events'].map(id=>[id,node(id)]));
  const chartContext=vm.createContext({document:{
    getElementById:id=>elements[id], createElement:node, createElementNS:(_,tag)=>node(tag)
  }});
  vm.runInContext(fs.readFileSync(path.join(__dirname,'diagramm.js'),'utf8'),chartContext,{filename:'diagramm.js'});
  const draw=vm.runInContext('drawYearChart',chartContext);
  const check=(ok,msg)=>{result.checks++;if(!ok)result.errors.push(msg);};
  const render=values=>{
    draw(values.map((v,i)=>({year:2020+i,values:[v],details:[]})),['Test'],'count',new Map(),'Testbasis',2020,()=>{});
    return elements['year-chart'].children;
  };
  let nodes=render([10,NaN,20,Infinity,null,0]);
  let curve=nodes.find(n=>n.tag==='path').attrs.d;
  check((curve.match(/M/g)||[]).length===3&&!curve.includes('L'),'Chart must break lines at invalid or missing values');
  check(nodes.filter(n=>n.tag==='circle').length===3,'Chart must retain zero and exclude invalid dots');
  check(nodes.every(n=>Object.values(n.attrs).every(v=>!/(NaN|Infinity)/.test(v))),'Chart must emit finite SVG attributes');
  nodes=render([7]);
  const dot=nodes.find(n=>n.tag==='circle');
  check(dot&&Number(dot.attrs.cx)===(64+338)/2,'Single year must be centered');
  // Keyboard navigation regression: exercise actual registered event handlers.
  const selected=[];
  draw([2020,2021,2022].map(year=>({year,values:[year],details:[]})),['Test'],'count',new Map(),'Testbasis',2021,year=>selected.push(year));
  const hits=elements['year-chart'].children.filter(n=>n.attrs.class==='year-hit');
  const press=(i,key,target)=>{
    let prevented=false;
    hits[i].listeners.keydown({key,preventDefault(){prevented=true;}});
    check(prevented&&selected.at(-1)===2020+target&&hits.every((h,j)=>h.attrs['aria-pressed']===String(j===target)),'Keyboard selection '+key);
  };
  check(hits[1].attrs['aria-pressed']==='true','Requested year must be selected initially');
  press(1,'ArrowLeft',0);
  check(focused===hits[0],'ArrowLeft must move focus');
  press(0,'ArrowLeft',0);
  press(0,'End',2);
  check(focused===hits[2],'End must move focus');
  press(2,'ArrowRight',2);
  press(2,'Home',0);
  press(0,'ArrowRight',1);
  check(focused===hits[1],'ArrowRight must move focus');
  press(1,'Enter',1);
  press(2,' ',2);
  const before=selected.length;
  let prevented=false;
  hits[2].listeners.keydown({key:'Tab',preventDefault(){prevented=true;}});
  check(!prevented&&selected.length===before,'Tab must retain native navigation');
  // Vorjahresvergleich: use the real renderer and inspect the appended comparison.
  const compare=(years,values,metric='share',breaks=new Map())=>{
    draw(years.map((year,i)=>({year,values:[values[i]],details:[]})),['Test'],metric,breaks,'Testbasis',years.at(-1),()=>{});
    return elements['year-detail'].children.at(-1)?.textContent || '';
  };
  // The DOM double must mirror textContent replacing existing child nodes.
  const detail=elements['year-detail'];
  let detailText=detail.textContent;
  Object.defineProperty(detail,'textContent',{get(){return detailText;},set(value){detailText=value;this.children=[];}});
  check(compare([2024,2025],[10,11]).includes('1 Prozentpunkt mehr'),'Share delta must use percentage points');
  check(compare([2024,2025],[11,10],'count').includes('1 Person weniger'),'Count delta must use singular person');
  check(compare([2024,2025],[10,12],'rate').includes('2 je 100.000 mehr'),'Rate delta must retain denominator');
  check(compare([2024,2025],[10,10]).includes('unverändert'),'Equal values must be unchanged');
  check(compare([2024,2025],[null,10]).includes('ohne Vergleichswert'),'Missing prior value must not be zero');
  check(compare([2024,2025],[10,null]).includes('ohne Vergleichswert'),'Missing current value must not be zero');
  check(compare([2023,2025],[10,11])==='','Nonconsecutive years must not be compared');
  check(compare([2024,2025],[10,10.005]).includes('unter 0,01 Prozentpunkte mehr'),'Small nonzero delta must not round to zero');
  check(compare([2024,2025],[10,11],'share',new Map([[2025,['Methodenwechsel']]])).includes('Vergleich eingeschränkt (Methodenwechsel)'),'Methodological break must be disclosed');
  nodes=render([]);
  check(!nodes.some(n=>n.tag==='circle')&&elements['year-detail'].textContent.includes('Keine Jahreswerte'),'Empty chart must show an explicit message');
}

console.log(JSON.stringify(result,null,2));
if(result.errors.length) process.exitCode=1;
