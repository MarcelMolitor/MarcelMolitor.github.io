(()=>{const list=document.getElementById('ecs-papers'),status=document.getElementById('ecs-status'),topic=document.getElementById('radar-topic'),refresh=document.getElementById('radar-refresh');const base='(TITLE_ABS:endocannabinoid* OR TITLE_ABS:anandamide OR TITLE_ABS:"2-arachidonoylglycerol")';const filters=['',' AND (TITLE_ABS:CB1 OR TITLE_ABS:CB2 OR TITLE_ABS:"cannabinoid receptor")',' AND (TITLE_ABS:immune OR TITLE_ABS:inflammation OR TITLE_ABS:cytokine*)',' AND (TITLE_ABS:brain OR TITLE_ABS:synap* OR TITLE_ABS:behavior)',' AND (TITLE_ABS:FAAH OR TITLE_ABS:MAGL OR TITLE_ABS:DAGL OR TITLE_ABS:lipid*)'];filters.push(' AND (TITLE_ABS:GPR55 OR TITLE_ABS:GPR18 OR TITLE_ABS:GPR119)',' AND (TITLE_ABS:TRPV* OR TITLE_ABS:TRPA1 OR TITLE_ABS:TRPM*)',' AND (TITLE_ABS:PPAR* OR TITLE_ABS:peroxisome)');const period=document.getElementById('radar-period'),pubtype=document.getElementById('radar-publication-type');function typeFilter(){return pubtype.value?' AND PUB_TYPE:"'+pubtype.value+'"':''}function dateFilter(){const days=Number(period.value);if(!days)return '';const d=new Date();d.setUTCDate(d.getUTCDate()-days);return ' AND FIRST_PDATE:['+d.toISOString().slice(0,10)+' TO '+new Date().toISOString().slice(0,10)+']'}const keyword=document.getElementById('radar-keyword'),oaOnly=document.getElementById('radar-oa'),limit=document.getElementById('radar-limit'),exportBtn=document.getElementById('radar-export'),sourceLink=document.getElementById('radar-source-link');const sort=document.getElementById('radar-sort'),queryText=document.getElementById('radar-query-text');function sortFilter(){return sort?.value==='relevance'?'':sort?.value==='cited'?' sort_cited:y':' sort_date:y'}let exportRows=[];exportBtn.disabled=true;function normalizedKeyword() {
  return keyword.value.trim().replace(/[^\p{L}\p{N}\s-]/gu,' ').replace(/\s+/g,' ').trim();
}
function extraFilter(q){return (q?' AND (TITLE_ABS:"'+q+'" OR AUTH:"'+q+'")':'')+(oaOnly.checked?' AND OPEN_ACCESS:Y':'')}exportBtn.addEventListener('click',()=>{if(!exportRows.length)return;const cell=v=>'"'+String(v??'').replace(/^[\s\uFEFF]*[=+@-]/,"'"+"$&").replace(/"/g,'""')+'"';const csv=[['PMID','Titel','Datum','Zeitschrift','DOI','Open Access','Autoren'],...exportRows].map(row=>row.map(cell).join(';')).join('\r\n');const url=URL.createObjectURL(new Blob(['\uFEFF',csv],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='molitor-ecs-forschungsradar.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)});const savedKey='molitor-ecs-radar-saved-v1',savedList=document.getElementById('radar-saved-list'),savedCount=document.getElementById('radar-saved-count'),saveStatus=document.getElementById('radar-save-status');let saved=new Map();try{const stored=JSON.parse(localStorage.getItem(savedKey)||'[]');if(Array.isArray(stored))for(const p of stored.slice(0,200)){if(p&&typeof p.id==='string'&&/^\d+$/.test(p.id)&&typeof p.title==='string')saved.set(p.id,p)}}catch{}function persistSaved(){try{localStorage.setItem(savedKey,JSON.stringify([...saved.values()]));saveStatus.textContent='Merkliste lokal gespeichert.'}catch{saveStatus.textContent='Lokale Speicherung nicht verfügbar. Änderungen gelten nur für diese Sitzung.'}}function updateSaveButtons(){for(const b of list.querySelectorAll('button[data-save-pmid]')){const on=saved.has(b.dataset.savePmid);b.textContent=on?'Gemerkt ✓':'Studie merken';b.setAttribute('aria-pressed',String(on))}}function renderSaved(){savedCount.textContent=String(saved.size);savedList.replaceChildren();if(!saved.size){const li=document.createElement('li');li.textContent='Noch keine Studien gemerkt.';savedList.append(li)}for(const p of saved.values()){const li=document.createElement('li'),a=document.createElement('a'),b=document.createElement('button'),meta=document.createElement('small');a.href='https://pubmed.ncbi.nlm.nih.gov/'+p.id+'/';a.textContent=p.title;b.type='button';b.textContent='Entfernen';b.setAttribute('aria-label','Studie entfernen: '+p.title);b.addEventListener('click',()=>{saved.delete(p.id);persistSaved();renderSaved();updateSaveButtons()});meta.textContent=[p.year,p.journal,'PMID: '+p.id].filter(Boolean).join(' · ');li.append(a,b,meta);savedList.append(li)}}renderSaved();function appendPaperTools(li,p,title){const actions=document.createElement('div'),b=document.createElement('button');actions.className='radar-paper-actions';b.type='button';b.dataset.savePmid=p.id;const on=saved.has(p.id);b.textContent=on?'Gemerkt ✓':'Studie merken';b.setAttribute('aria-pressed',String(on));b.addEventListener('click',()=>{if(saved.has(p.id))saved.delete(p.id);else{if(saved.size>=200){saveStatus.textContent='Merkliste voll (200 Studien). Entferne zuerst eine Studie.';document.getElementById('radar-library').open=true;return}saved.set(p.id,{id:p.id,title,year:p.pubYear||'',journal:p.journalTitle||''})}persistSaved();renderSaved();updateSaveButtons()});actions.append(b);li.append(actions);if(typeof p.abstractText==='string'&&p.abstractText.trim()){const d=document.createElement('details'),summary=document.createElement('summary'),body=document.createElement('p');summary.textContent='Original-Abstract anzeigen';body.className='radar-abstract';body.textContent=p.abstractText.replace(/<\/(?:p|div|h[1-6])>/gi,'\n\n').replace(/<br\s*\/?>/gi,'\n').replace(/<[^>]*>/g,'');const note=document.createElement('small');note.textContent='Originaltext aus Europe PMC; keine redaktionelle Bewertung oder Übersetzung.';d.append(summary,note,body);li.append(d)}}let active;
let hasLoadedResults = false;
const radarCacheKey='molitor-ecs-radar-results-v1';
const radarCacheAge=7*24*60*60*1000;
function validRadarData(data){
  return !!data && Number.isInteger(data.hitCount) && data.hitCount>=0 &&
    (data.hitCount===0 ? (!data.resultList || Array.isArray(data.resultList.result) && data.resultList.result.length===0) :
    Array.isArray(data.resultList?.result) && data.resultList.result.length>0 &&
    data.resultList.result.every(p=>p && typeof p.title==='string' && p.title.trim() && typeof p.id==='string' && /^\d+$/.test(p.id)));
}
function getRadarCache(key){
  try{const entries=JSON.parse(localStorage.getItem(radarCacheKey)||'[]');
    if(!Array.isArray(entries))return null;
    return entries.find(e=>e && e.key===key && Number.isFinite(e.time) && e.time<=Date.now() && Date.now()-e.time<=radarCacheAge && validRadarData(e.data))||null;
  }catch{return null}
}
function saveRadarCache(key,data,mode){
  try{let entries=JSON.parse(localStorage.getItem(radarCacheKey)||'[]');if(!Array.isArray(entries))entries=[];
    const fields=['id','title','firstPublicationDate','pubYear','journalTitle','doi','isOpenAccess','authorString','pmcid','pubTypeList'];
    const result=(data.resultList?.result||[]).map(p=>Object.fromEntries(fields.filter(k=>p[k]!==undefined).map(k=>[k,p[k]])));
    const entry={key,time:Date.now(),mode,data:{hitCount:data.hitCount,resultList:{result}}};
    entries=[entry,...entries.filter(e=>e && e.key!==key && Date.now()-e.time<=radarCacheAge)].slice(0,8);
    localStorage.setItem(radarCacheKey,JSON.stringify(entries));
  }catch{}
}
async function fetchRadarResults(url,signal){
  let lastError;
  for(let attempt=0;attempt<3;attempt++){
    if(signal.aborted)throw new Error('Search canceled');
    const endpoint=new URL(url);
    const mode=attempt===0?'core':'lite';
    endpoint.searchParams.set('resultType',mode);
    const request=new AbortController();
    const cancelRequest=()=>request.abort();
    signal.addEventListener('abort',cancelRequest,{once:true});
    const timer=setTimeout(cancelRequest,attempt===0?10000:8000);
    let retryable=true;
    try{
      const response=await fetch(endpoint.toString(),{signal:request.signal,credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store'});
      if(!response.ok){
        retryable=[408,500,502,503,504].includes(response.status);
        throw new Error('Europe PMC HTTP '+response.status);
      }
      const data=await response.json();
      if(!validRadarData(data))throw new Error('Incomplete Europe PMC response');
      return {data,mode};
    }catch(error){
      lastError=error;
      if(signal.aborted||attempt===2||!retryable)throw error;
    }finally{
      clearTimeout(timer);
      signal.removeEventListener('abort',cancelRequest);
    }
    await new Promise(resolve=>setTimeout(resolve,attempt===0?500:1000));
  }
  throw lastError;
}
async function load(){if(active)active.abort();const ctrl=new AbortController();active=ctrl;exportBtn.disabled=true;status.textContent="Publikationen werden geladen … Bei einer Störung wird automatisch ein Ersatzabruf versucht.";list.setAttribute('aria-busy','true');try{const searchTerm = normalizedKeyword();
const searchContext = [
  topic.selectedOptions[0]?.textContent,
  sort?.selectedOptions[0]?.textContent,
  Number(period.value) ? period.selectedOptions[0]?.textContent : "",
  pubtype.value ? pubtype.selectedOptions[0]?.textContent : "",
  oaOnly.checked ? "Nur Open Access" : "",
  searchTerm ? "Stichwort oder Autor: " + searchTerm : ""
].filter(Boolean).join(" · ");
const query='SRC:MED AND '+base+filters[Number(topic.value)]+dateFilter()+typeFilter()+extraFilter(searchTerm)+sortFilter();if(queryText)queryText.textContent=query;sourceLink.href='https://europepmc.org/search?query='+encodeURIComponent(query);
const params=new URLSearchParams({query,format:'json',resultType:'core',pageSize:limit.value});const cacheKey=JSON.stringify([query,limit.value]);let data,mode,cachedTime=0;
try{const result=await fetchRadarResults('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+params,ctrl.signal);if(active!==ctrl||ctrl.signal.aborted)return;({data,mode}=result);saveRadarCache(cacheKey,data,mode);}
catch(error){if(active!==ctrl||ctrl.signal.aborted)return;const cached=getRadarCache(cacheKey);if(!cached)throw error;data=cached.data;mode=cached.mode;cachedTime=cached.time;}
if(active!==ctrl||ctrl.signal.aborted)return;const fragment=document.createDocumentFragment(),seen=new Set(),years=new Map();let oa=0;const rows=[];for(const p of (data.resultList?.result||[])){if(!p.title||!/^\d+$/.test(p.id)||seen.has(p.id))continue;seen.add(p.id);rows.push([p.id,p.title.replace(/<[^>]+>/g,''),p.firstPublicationDate||p.pubYear,p.journalTitle,p.doi,p.isOpenAccess,p.authorString||'']);if(p.isOpenAccess==='Y')oa++;const year=String(p.pubYear||p.firstPublicationDate||'').slice(0,4);if(/^\d{4}$/.test(year))years.set(year,(years.get(year)||0)+1);const li=document.createElement('li'),a=document.createElement('a'),meta=document.createElement('small'),detail=document.createElement('span');a.href='https://pubmed.ncbi.nlm.nih.gov/'+p.id+'/';a.textContent=p.title.replace(/<\/?(?:i|b|sub|sup)>/gi,'');a.lang='en';meta.textContent=[p.firstPublicationDate||p.pubYear,p.journalTitle].filter(Boolean).join(' · ');detail.className='research-id';detail.textContent='PMID: '+p.id+(p.doi?' · DOI: '+p.doi:'');li.append(meta,a);if(p.authorString){const authors=document.createElement('span');authors.className='radar-authors';authors.textContent=p.authorString;li.append(authors)}li.append(detail);const references=document.createElement('div');references.className='radar-reference-links';if(typeof p.doi==='string'&&/^10\.\d{4,9}\/\S+$/.test(p.doi)){const doi=document.createElement('a');doi.href='https://doi.org/'+p.doi.split('/').map(encodeURIComponent).join('/');doi.textContent='DOI';references.append(doi)}if(p.isOpenAccess==='Y'&&/^PMC\d+$/.test(p.pmcid||'')){const full=document.createElement('a');full.href='https://europepmc.org/articles/'+p.pmcid;full.textContent="Freier Volltext";references.append(full)}if(references.childElementCount)li.append(references);const tags=document.createElement('div');tags.className='radar-tags';const types=Array.isArray(p.pubTypeList?.pubType)?p.pubTypeList.pubType:[];for(const label of [...types.slice(0,3),...(p.isOpenAccess==='Y'?['Open Access']:[])]){const badge=document.createElement('span');badge.textContent=label;tags.append(badge)}if(tags.childElementCount)li.append(tags);appendPaperTools(li,p,a.textContent);fragment.append(li)}if(!seen.size){const empty=document.createElement('li');empty.textContent="Keine passenden Publikationen gefunden. Wähle einen größeren Zeitraum oder ein anderes Thema.";fragment.append(empty)}list.replaceChildren(fragment);exportRows=rows;exportBtn.disabled=!rows.length;
hasLoadedResults=true;
const context=document.getElementById('radar-results-context');
context.textContent="Suche hinter diesen Ergebnissen: "+searchContext;
context.hidden=false;document.getElementById('radar-metric-0').textContent=Number.isFinite(data.hitCount)?data.hitCount.toLocaleString('de-DE'):'—';document.getElementById('radar-metric-1').textContent=seen.size;document.getElementById('radar-metric-2').textContent=oa+' / '+seen.size;const bars=document.getElementById('radar-bars');bars.replaceChildren();const max=Math.max(1,...years.values());for(const [year,n] of [...years].sort((a,b)=>a[0].localeCompare(b[0]))){const row=document.createElement('div'),label=document.createElement('span'),track=document.createElement('div'),bar=document.createElement('div'),value=document.createElement('strong');row.className='radar-bar-row';label.textContent=year;track.className='radar-track';bar.style.width=(100*n/max)+'%';track.append(bar);value.textContent=n;row.append(label,track,value);bars.append(row)}if(!years.size)bars.textContent="Keine Jahresangaben verfügbar.";const stamp=new Date(cachedTime||Date.now()).toLocaleString("de-DE",{dateStyle:'medium',timeStyle:'short'});status.textContent=cachedTime?"Live-Abruf fehlgeschlagen · Gespeicherte Treffer vom "+stamp+" · Keine Live-Daten; Abstracts nicht zwischengespeichert.":seen.size+" Publikationen angezeigt · Europe PMC · "+stamp+(mode==='lite'?" · Ersatzabruf: bibliografische Angaben, ggf. ohne Abstract.":'');}catch {
  if (active === ctrl && !ctrl.signal.aborted) {
    if(!hasLoadedResults){const message=document.createElement('li');message.textContent="Momentan sind keine gespeicherten Treffer für diese Suche verfügbar. Nutze den Europe-PMC-Link oder klicke erneut auf Aktualisieren.";list.replaceChildren(message);}
    status.textContent = hasLoadedResults
      ? "Aktualisierung fehlgeschlagen. Die sichtbaren Ergebnisse stammen aus der vorherigen Suche. Die aktuelle Suche kannst du direkt bei Europe PMC öffnen."
      : "Publikationen konnten nicht geladen werden. Öffne die aktuelle Suche direkt bei Europe PMC oder versuche es erneut.";
  }
} finally{if(active===ctrl)list.removeAttribute('aria-busy')}}let pendingFilter;function scheduleLoad(){if(active)active.abort();exportBtn.disabled=true;clearTimeout(pendingFilter);pendingFilter=setTimeout(()=>{pendingFilter=null;load()},400)}keyword.addEventListener('input',e=>{if(!e.isComposing)scheduleLoad()});keyword.addEventListener('compositionend',scheduleLoad);sort?.addEventListener('change',scheduleLoad);oaOnly.addEventListener('change',scheduleLoad);limit.addEventListener('change',scheduleLoad);topic.addEventListener('change',scheduleLoad);period.addEventListener('change',scheduleLoad);pubtype.addEventListener('change',scheduleLoad);function loadNow() {
  clearTimeout(pendingFilter);
  pendingFilter = null;
  load();
}
refresh.addEventListener('click', loadNow);
document.getElementById('radar-reset').addEventListener('click', () => {
  for (const select of [topic, period, pubtype, limit, sort].filter(Boolean)) {
    const defaultIndex = Array.from(select.options).findIndex(option => option.defaultSelected);
    select.selectedIndex = Math.max(0, defaultIndex);
  }
  keyword.value = keyword.defaultValue;
  oaOnly.checked = oaOnly.defaultChecked;
  loadNow();
});
keyword.addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.isComposing) {
    event.preventDefault();
    loadNow();
  }
});const radarSection=list.closest('section')||list;
function ensureRadarLoaded(){if(!active&&!pendingFilter)load()}
function checkRadarHash(){if(location.hash==='#ecs-news'||location.hash==='#ecs-news-heading')ensureRadarLoaded()}
window.addEventListener('hashchange',checkRadarHash);
const radarDirectory=radarSection.closest('details');
if(radarDirectory)radarDirectory.addEventListener('toggle',()=>{if(radarDirectory.open)ensureRadarLoaded()});
if('IntersectionObserver' in window){const observer=new IntersectionObserver(entries=>{if(entries.some(entry=>entry.isIntersecting)){observer.disconnect();ensureRadarLoaded()}},{rootMargin:'200px'});observer.observe(radarSection)}else{ensureRadarLoaded()}
checkRadarHash();if(document.body.classList.contains('radar-page'))ensureRadarLoaded();})();