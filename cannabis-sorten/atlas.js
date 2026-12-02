'use strict';
const el = id => document.getElementById(id);
const labels = {'Indica Dominant':'Indica-dominant','Sativa Dominant':'Sativa-dominant','Balanced Hybrid':'Ausgewogener Hybrid','':'Ohne Typangabe'};
const normalize = value => value.normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase();
const format = n => n.toLocaleString('de-DE');
const collator = new Intl.Collator('de',{numeric:true,sensitivity:'base'});
const size = 25;
let catalog = [], matches = [], page = 0, timer;
function node(tag,text) {
  const e = document.createElement(tag);
  e.textContent = text;
  return e;
}
const savedKey = 'molitor-sortenatlas-merkliste-v1';
function readSaved() {
  try {
    const values = JSON.parse(localStorage.getItem(savedKey));
    return new Set(Array.isArray(values) ? values.filter(v => typeof v === 'string') : []);
  } catch { return new Set(); }
}
let saved = readSaved();
function showSavedCount() {
  el('saved-count').textContent = '(' + format(saved.size) + ')';
}
showSavedCount();
function savedButton(name) {
  const button = node('button', '');
  const key = name.toLowerCase();
  function refresh() {
    button.setAttribute('aria-pressed', String(saved.has(key)));
    button.textContent = saved.has(key) ? 'Gemerkt ✓' : 'Sorte merken';
  }
  refresh();
  button.onclick = () => {
    if (saved.has(key)) saved.delete(key);
    else saved.add(key);
    let persisted = true;
    try { localStorage.setItem(savedKey, JSON.stringify([...saved])); }
    catch { persisted = false; }
    refresh();
    showSavedCount();
    syncComparison();
    if (el('saved-only').checked) {
      search();
      el('saved-only').focus();
    }
    if (!persisted) el('status').textContent += ' Die Merkliste gilt nur für diese Sitzung.';
  };
  return button;
}
window.addEventListener('storage', event => {
  if (event.key !== savedKey && event.key !== null) return;
  saved = readSaved();
  showSavedCount();
  syncComparison();
  if (el('saved-only').checked) search();
  else for (const button of el('results').querySelectorAll('.sortenaktionen button')) {
    button.replaceWith(savedButton(button.closest('details').dataset.name));
  }
});
const sortennamen = new Map();
function sortenlink(name, text) {
  const url = new URL(location.pathname, location.origin);
  url.searchParams.set('sorte', name);
  url.hash = 'register';
  const link = node('a', text);
  link.href = url.href;
  return link;
}
function parentLabel(value) {
  return /(?:Ã.|Â.){3}/u.test(value) ? 'Elternname in der Quelle unleserlich' : value;
}
function sourceClass(row){
  const breeder=String(row[2]||'').trim().toLowerCase();
  const catalog=String(row[6]||'').trim().toLowerCase();
  const hasLink=typeof row[10]==='string' && /^https:\/\/[^\s]+$/i.test(row[10]);
  return hasLink ? (breeder && breeder===catalog ? 'matching' : 'catalog') : 'dataset';
}
function datenquelle(row) {
  const panel=node('section','');panel.className='source-evidence';
  panel.append(node('h4','Quellenstatus'));
  const kind=sourceClass(row);
  const title={matching:'Züchter- und Katalogname stimmen überein',catalog:'Katalogverweis vorhanden',dataset:'Nur Quelldatensatz verfügbar'}[kind];
  panel.append(node('strong',title));
  const link=node('a',kind==='dataset'?'Quelldatensatz ansehen':'Gespeicherten Katalogverweis ansehen');
  link.href=kind==='dataset'?'https://github.com/Shannon-Goddard/ci-strains-pro/blob/80fbe5d40fac8dda5120f50b946f069c4961f253/raw-data.csv':row[10];
  panel.append(node('p','Die Einordnung beruht ausschließlich auf den gespeicherten Metadaten. Übereinstimmende Namen belegen keine Urheberschaft. Externe Links wurden nicht einzeln geprüft.'));
  panel.append(node('p','Evidenz: Katalogangaben. Kein unabhängiger chargenbezogener Laborbefund im Datensatz nachgewiesen.'),link);
  const fields=[[7,'Terpennennungen'],[8,'THC-Katalogangabe'],[9,'CBD-Katalogangabe'],[4,'Elternlinie 1'],[5,'Elternlinie 2']];
  const details=node('details','');details.append(node('summary','Dokumentationsstatus der fünf Felder'));
  const list=node('ul','');for(const [index,label] of fields)list.append(node('li',label+': '+(hasField(row,index)?'Formatprüfung bestanden':'Fehlt oder ungültig')));
  details.append(list,node('p','Die Formatprüfung ist keine Prüfung der wissenschaftlichen Richtigkeit.'));
  const method=node('a','Methodik der Evidenzeinordnung');method.href='#evidenzpfad';details.append(method);panel.append(details);
  return panel;
}
function elternlinien(first, second) {
  const line = node('p', 'Elternlinien: ');
  const parents = [first, second].filter(Boolean);
  if (!parents.length) line.append('Keine Angabe');
  parents.forEach((parent, i) => {
    if (i) line.append(' × ');
    const label = parentLabel(parent);
    const name = label === parent && sortennamen.get(parent.toLowerCase());
    line.append(name ? sortenlink(name, parent) : label);
  });
  return line;
}
function lineageDiagram(name,first,second){
  const figure=document.createElement('figure');
  figure.className='lineage-diagram';
  figure.append(node('figcaption','Dokumentierte Elternlinien · Anbieterangaben'));
  const parents=node('div','');parents.className='lineage-parents';
  for(const [index,parent] of [first,second].entries()){
    const item=node('div','');item.append(node('small','Elternlinie '+(index+1)));
    const label=parent?parentLabel(parent):'Keine Angabe';
    const match=parent&&label===parent&&sortennamen.get(parent.toLowerCase());
    item.append(match?sortenlink(match,label):node('strong',label));
    parents.append(item);
  }
  const connector=node('div','');connector.className='lineage-connector';connector.setAttribute('aria-hidden','true');
  const child=node('div','');child.className='lineage-child';
  child.append(node('small','Katalogvariante'),node('strong',name));
  figure.append(parents,connector,child,node('p','Keine genetische Bestätigung. Fehlende Angaben werden nicht ergänzt; gleichlautende Namen können unterschiedliche Linien bezeichnen.'));
  return figure;
}
let comparisonGroups = new Map();
const sides = ['a', 'b'];
function syncComparison() {
  const keys = [...saved].filter(key => comparisonGroups.has(key));
  const ready = keys.length >= 2;
  el('vergleich-hilfe').hidden = ready;
  el('vergleich-inhalt').hidden = !ready;
  if (!ready) return;
  const selected = sides.map(side => el('sorte-' + side).value);
  sides.forEach((side, i) => {
    if (!keys.includes(selected[i]) || selected[0] === selected[1]) {
      selected[i] = keys.find(key => key !== selected[1-i]);
    }
    const select = el('sorte-' + side);
    select.replaceChildren(...keys.map(key => new Option(comparisonGroups.get(key)[0], key)));
    select.value = selected[i];
  });
  refreshComparison();
}
function refreshComparison() {
  for (const [i, side] of sides.entries()) {
    const select = el('sorte-' + side);
    const other = el('sorte-' + sides[1-i]).value;
    for (const option of select.options) option.disabled = option.value === other;
    const variants = el('eintrag-' + side);
    if (variants.dataset.group === select.value) continue;
    const items = comparisonGroups.get(select.value)[1];
    variants.replaceChildren(...items.map(({row}, index) =>
      new Option(row[1] + ' · ' + row[2] + ' · ' + row[6] + ' (' + (index+1) + ')', String(index))));
    variants.dataset.group = select.value;
  }
  drawComparison();
}
const percent = new Intl.NumberFormat('de-DE', {maximumFractionDigits: 4});
// The catalog stores numeric values as arrays, optionally with an average marker.
function validContent(value) {
  if(!Array.isArray(value))return false;
  const validNumber=n=>typeof n==='number' && Number.isFinite(n) && n>=0 && n<=40;
  if(value[0]==='avg')return value.length===2 && validNumber(value[1]);
  return (value.length===1 || value.length===2) && value.every(validNumber) &&
    (value.length===1 || value[0]<=value[1]);
}
function terpeneNames(row){
  return [...new Set((typeof row[7]==='string'?row[7]:'').split(',').map(t=>t.trim()).filter(Boolean))];
}
function hasField(row,index){
  if(index===7)return terpeneNames(row).length>0;
  if(index===8||index===9)return validContent(row[index]);
  return typeof row[index]==='string' && row[index].trim().length>0;
}
function gehalt(value) {
  if (!validContent(value)) return 'Keine belegte Angabe';
  if (value[0] === 'avg') return percent.format(value[1]) + ' % (Katalogmittel)';
  return value.map(n => percent.format(n)).join('–') + ' %';
}
function cbdAngabe(row) {
  const datenfassung = gehalt(row[9]);
  if (row[10] === 'https://herbiesheadshop.com/cannabis-seeds/blue-dream-growers-choice') {
    return 'ca. 1 % laut Herbies Seeds (Anbieterangabe, geprüft am 26.11.2026). Verwendete Datenfassung: ' + datenfassung + '.';
  }
  return datenfassung;
}
function drawComparison() {
  const rows = sides.map(side => {
    const group = comparisonGroups.get(el('sorte-' + side).value);
    return group[1][el('eintrag-' + side).selectedIndex].row;
  });
  const table = el('vergleich-tabelle');
  const head = document.createElement('tr');
  for (const title of ['Merkmal', ...rows.map(row => row[0])]) {
    const th = node('th', title);
    th.scope = 'col';
    head.append(th);
  }
  table.tHead.replaceChildren(head);
  const chart=el('terpene-compare');if(chart){chart.replaceChildren(node('h3','Terpenvergleich · dokumentierte Nennungen'));const sets=rows.map(r=>new Set(terpeneNames(r)));for(const t of [...new Set([...sets[0],...sets[1]])].sort(collator.compare)){const line=node('p',t+' · '+rows.map((r,i)=>r[0]+': '+(sets[i].has(t)?'genannt':'nicht genannt')).join(' | '));chart.append(line)}chart.append(node('small','Nicht genannt bedeutet nicht nachweislich abwesend. Keine Konzentrationsmessung.'));}
  const body = table.tBodies[0];
  body.replaceChildren();
  for (const [label, value] of [
    ['Variante', row => row[1]], ['Züchter', row => row[2]],
    ['Katalogtyp', row => labels[row[3]] || row[3]],
    ['Elternlinien', row => row.slice(4,6).filter(Boolean).map(parentLabel).join(' × ')],
    ['THC laut Katalog', row => gehalt(row[8])], ['CBD laut Katalog', cbdAngabe],
    ['Terpene laut Katalog', row => row[7] || 'Keine belegte Angabe'], ['Katalog', row => row[6]], ['Datenquelle', datenquelle]
  ]) {
    const tr = body.insertRow();
    const th = node('th', label);
    th.scope = 'row';
    tr.append(th);
    for (const row of rows) tr.insertCell().append(value(row) || 'Keine Angabe');
  }
}
for (const side of sides) {
  el('sorte-' + side).onchange = refreshComparison;
  el('eintrag-' + side).onchange = drawComparison;
}
// A photo documents one breeder's cultivar. Match the original listing and catalog too.
const cultivarPhotos = [
  {name: 'Blueberry', original: 'Blueberry', breeder: 'Dutch Passion', catalog: 'Dutch Passion',
    file: 'blueberry-dutch-passion', source: 'Blueberry_(Dutch_Passion)_02.jpg'},
  {name: 'White Widow', original: 'White Widow', breeder: 'Dutch Passion', catalog: 'Dutch Passion',
    file: 'white-widow-dutch-passion', source: 'White_Widow_(Dutch_Passion),_29_day_of_bloom,_v._2.jpg'},
  {name: 'White Widow', original: 'Green House Seeds White Widow', breeder: 'Green House Seed Co.', catalog: 'The Attitude Seedbank',
    file: 'white-widow-green-house', source: 'White_Widow_(Green_House_Seeds)_01.jpg'}
];
function listingPhoto(row) {
  return cultivarPhotos.find(photo => photo.name === row[0] && photo.original === row[1] &&
    photo.breeder === row[2] && photo.catalog === row[6]);
}
function photoFigure(photo) {
  const figure = document.createElement('figure');
  figure.className = 'sortenfoto';
  const image = document.createElement('img');
  image.width = 800;
  image.height = 600;
  image.loading = 'lazy';
  image.decoding = 'async';
  image.alt = 'Blühende Pflanze der Sorte ' + photo.name + ' von ' + photo.breeder;
  image.src = 'bilder/' + photo.file + '.webp';
  const source = node('a', 'Originalfoto');
  source.href = 'https://commons.wikimedia.org/wiki/File:' + encodeURIComponent(photo.source);
  const license = node('a', 'CC BY-SA 3.0');
  license.href = 'https://creativecommons.org/licenses/by-sa/3.0/';
  const caption = node('figcaption', photo.name + ' · ' + photo.breeder + ' · Foto von Yuri Che. ');
  caption.append(source, ' · ', license, ' · Verkleinert und als WebP gespeichert.');
  figure.append(image, caption);
  return figure;
}
function draw() {
  const results = el('results');
  results.replaceChildren();
  for (const [name, items] of matches.slice(page*size,(page+1)*size)) {
    const detail = document.createElement('details');
    const title = node('summary',name);
    title.append(node('span',items.length===1?'1 Eintrag':format(items.length)+' Einträge'));
    detail.dataset.name = name;
    detail.append(title);
    detail.addEventListener('toggle',() => {
      if (!detail.open || detail.children.length>1) return;
      const linkRow = node('p', '');
      linkRow.className = 'sortenaktionen';
      linkRow.append(savedButton(name), sortenlink(name, 'Direktlink zu dieser Sorte'),shareButton(name));
      detail.append(linkRow,ratingPanel(name));
      const coverage = [
        ['THC', 8], ['CBD', 9], ['Terpene', 7]
      ].map(([label, index]) => {
        const count = items.filter(({row}) => hasField(row,index)).length;
        return label + ': ' + format(count) + ' von ' + format(items.length);
      });
      detail.append(node('p', 'Katalogeinträge mit Angabe · ' + coverage.join(' · ')));const info=node('div','');info.className='coverage-grid';for(const [label,index] of [['THC',8],['CBD',9],['Terpene',7]]){const box=node('div','');box.append(node('small',label+' · Datenabdeckung'),node('strong',Math.round(items.filter(x=>hasField(x.row,index)).length/items.length*100)+' %'));info.append(box)}detail.append(info);
      const cards = items.map(({row}) => ({row, photo: listingPhoto(row)}));
      cards.sort((a, b) => Number(Boolean(b.photo)) - Number(Boolean(a.photo)));
      for (const {row, photo} of cards) {
        const [,original,breeder,type,p1,p2,bank,terpenes,thc] = row;
        const card = document.createElement('article');
        card.append(node('h3',original),node('p',breeder+' · '+(labels[type]||type)),lineageDiagram(original,p1,p2),node('p','THC laut Katalog: '+gehalt(thc)),node('p','CBD laut Katalog: '+cbdAngabe(row)),node('p','Terpene laut Katalog: '+(terpenes || 'Keine belegte Angabe')),node('p','Katalog: '+bank), datenquelle(row));
        if (photo) card.insertBefore(photoFigure(photo), card.children[2]);
        detail.append(card);
      }
    });
    results.append(detail);
  }
  el('prev').disabled=page===0;
  el('next').disabled=(page+1)*size>=matches.length;
  el('page').textContent=matches.length?'Seite '+(page+1)+' von '+format(Math.ceil(matches.length/size)):'';
}
function daily(groups){const target=el('daily-strain');if(!target)return;const candidates=[...groups.values()].filter(g=>g[1].some(x=>[7,8,9].every(i=>hasField(x.row,i)))).sort((a,b)=>collator.compare(a[0],b[0]));if(!candidates.length){target.textContent='Keine vollständig dokumentierte Sorte verfügbar.';return}const [name,items]=candidates[Math.floor(Date.now()/86400000)%candidates.length];const row=items.find(x=>[7,8,9].every(i=>hasField(x.row,i))).row;target.replaceChildren(node('h3',name),node('p',row[2]+' · '+row[6]),node('p','THC: '+gehalt(row[8])+' · CBD: '+gehalt(row[9])),node('p','Terpene: '+row[7]),sortenlink(name,'Alle Varianten und Quellen ansehen →'),shareButton(name));}
function ratingPanel(name){const panel=node('section','');panel.className='rating-panel';panel.append(node('h3','Wie hilfreich ist dieses Sortenprofil?'),node('p','Bewerte die Informationsqualität, nicht die Wirkung der Pflanze. Deine Bewertung bleibt auf diesem Gerät.'));const key='molitor-profile-rating:'+name.toLowerCase();let value=0;try{value=Number(localStorage.getItem(key))||0}catch{}const buttons=node('div','');buttons.className='rating-buttons';const status=node('p','');status.setAttribute('aria-live','polite');const refresh=()=>{for(const b of buttons.children)b.setAttribute('aria-pressed',String(Number(b.dataset.value)===value));status.textContent=value?'Deine Bewertung: '+value+' von 5':'Noch nicht bewertet'};for(let i=1;i<=5;i++){const b=node('button','★ '+i);b.type='button';b.dataset.value=String(i);b.setAttribute('aria-label',i+' von 5 Punkten');b.onclick=()=>{value=i;try{localStorage.setItem(key,String(i))}catch{}refresh()};buttons.append(b)}panel.append(buttons,status);refresh();return panel}
function shareButton(name){const b=node('button','Sortenprofil teilen');b.type='button';b.onclick=async()=>{const url=sortenlink(name,'').href;try{if(navigator.share)await navigator.share({title:name+' · MOLITOR Sortenatlas',url});else if(navigator.clipboard){await navigator.clipboard.writeText(url);b.textContent='Link kopiert ✓'}else window.prompt('Profil-Link',url)}catch(e){if(e.name!=='AbortError')window.prompt('Profil-Link',url)}};return b}
function featured(groups){
 const target=el('featured-strains');if(!target)return;target.replaceChildren();
 const selected=['Blue Dream','White Widow','Northern Lights','Jack Herer','Blueberry','Skunk #1','OG Kush','Sour Diesel','Amnesia Haze','Gelato'];const key='molitor-botanical-collection-v1';let collected=new Set();try{const stored=JSON.parse(localStorage.getItem(key));if(Array.isArray(stored))collected=new Set(stored.filter(n=>selected.includes(n)))}catch{}let only=false;const count=el('collection-count'),progress=el('collection-progress'),toggle=el('collection-only'),status=el('collection-status'),cards=[];function refresh(){const n=cards.filter(x=>collected.has(x.name)).length;count.textContent=n+' / '+cards.length;progress.max=cards.length||1;progress.value=n;for(const x of cards){const on=collected.has(x.name);x.card.dataset.collected=String(on);x.button.setAttribute('aria-pressed',String(on));x.button.textContent=on?'In Sammlung ✓':'Profil zur Sammlung';x.card.hidden=only&&!on}toggle.setAttribute('aria-pressed',String(only));toggle.textContent=only?'Alle Profile':'Meine Sammlung';status.textContent=only&&!n?'Deine Sammlung ist noch leer. Zeige alle Profile, um ein Profil hinzuzufügen.':''}toggle.onclick=()=>{only=!only;refresh()};
 for(const [i,name] of selected.entries()){
  const group=groups.get(name.toLowerCase());if(!group)continue;
  const items=group[1];
  const row=items.map(x=>x.row).sort((a,b)=>[7,8,9,4,5].filter(k=>hasField(b,k)).length-[7,8,9,4,5].filter(k=>hasField(a,k)).length||collator.compare(a[2],b[2]))[0];
  const card=node('article','');card.className='botanical-card';
  const head=node('div','');head.className='botanical-head';head.append(node('small','MOLITOR · BOTANIK'),node('small','B-'+String(i+1).padStart(3,'0')));
  const art=node('div','');art.className='botanical-art';
  const photo=listingPhoto(row);
  if(photo){art.append(photoFigure(photo));}else{const img=document.createElement('img');img.src='botanical-illustration.svg';img.alt='Schematische Cannabis-Pflanzenillustration, keine Sortenfotografie';img.loading='lazy';art.append(img,node('small','Allgemeine botanische Illustration'));}
  const title=node('h3',group[0]);const data=node('dl','');data.className='botanical-data';
  for(const [label,value] of [['THC · Katalog',gehalt(row[8])],['CBD · Katalog',cbdAngabe(row)],['Terpene',hasField(row,7)?row[7]:'Nicht dokumentiert'],['Elternlinien',row.slice(4,6).filter(Boolean).map(parentLabel).join(' × ')||'Nicht dokumentiert'],['Katalogtyp',labels[row[3]]||row[3]||'Nicht dokumentiert'],['Variante',row[1]],['Züchter / Katalog',row[2]+' / '+row[6]]]){data.append(node('dt',label),node('dd',value));}
  const actions=node('div','');actions.className='botanical-actions';actions.append(sortenlink(group[0],'Alle Varianten ansehen'),datenquelle(row));
  const button=node('button','Profil zur Sammlung');button.type='button';button.className='collection-action';button.onclick=()=>{if(collected.has(name))collected.delete(name);else collected.add(name);let ok=true;try{localStorage.setItem(key,JSON.stringify([...collected]))}catch{ok=false}refresh();if(!ok)status.textContent='Sammlung nur für diese Sitzung gespeichert.'};actions.prepend(button);card.append(head,title,art,data,actions);target.append(card);cards.push({name,card,button});
 }
 refresh();const quiz=el('collection-quiz'),panel=el('collection-question');const questions=[{q:'Sind Sortennamen eindeutige genetische Identifikatoren?',a:['Ja','Nein'],correct:1,why:'Gleiche Sortennamen können für unterschiedliche genetische Varianten verwendet werden.'},{q:'Was belegt ein THC-Wert aus einem Sortenkatalog?',a:['Eine Anbieterangabe','Eine aktuelle Laboranalyse jeder Charge'],correct:0,why:'Katalogwerte sind keine chargenbezogenen Laborbefunde.'},{q:'Beweist die Nennung eines Terpens eine klinische Wirkung?',a:['Ja','Nein'],correct:1,why:'Eine Nennung belegt weder Konzentration noch klinische Wirkung.'},{q:'Wie werden fehlende Angaben behandelt?',a:['Als null','Als unbekannt'],correct:1,why:'Fehlende Angaben sind unbekannt, nicht null.'}];let qi=-1;quiz.onclick=()=>{qi=(qi+1)%questions.length;const q=questions[qi];panel.hidden=false;panel.replaceChildren(node('h3',q.q));const answer=node('p','');answer.setAttribute('role','status');q.a.forEach((v,i)=>{const b=node('button',v);b.type='button';b.onclick=()=>{answer.textContent=(i===q.correct?'Richtig. ':'Nicht ganz. ')+q.why;panel.querySelectorAll('button').forEach(x=>x.disabled=true)};panel.append(b)});panel.append(answer)};if(!target.children.length)target.append(node('p','Keine ausgewählten Profile im Katalog gefunden.'));
}
function coverageMatch(row){const v=el('coverage').value;const thc=hasField(row,8),cbd=hasField(row,9),terpene=hasField(row,7);return !v||({thc,cbd,both:thc&&cbd,all:thc&&cbd&&terpene,missing:!thc||!cbd||!terpene})[v]}
function coverageSummary(rows) {
  const counts={total:rows.length,complete:0,partial:0,none:0,parents:0,source:0};
  for(const row of rows){
    const fields=[7,8,9].filter(i=>hasField(row,i)).length;
    if(fields===3)counts.complete++;
    else if(fields===0)counts.none++;
    else counts.partial++;
    if(hasField(row,4) && hasField(row,5))counts.parents++;
    if(sourceClass(row)!=='dataset')counts.source++;
  }
  return counts;
}
function appendQualitySummary(grid,rows){
  const c=coverageSummary(rows);
  const card=node('div','');card.style.gridColumn='1 / -1';
  card.append(node('h3','Dokumentationsqualität der aktuellen Auswahl'),
    node('p','Bezugsgröße: '+format(c.total)+' Katalogeinträge, nicht eindeutige Sortennamen oder unabhängige Laborproben.'));
  for(const [label,n] of [['THC, CBD und Terpene vorhanden',c.complete],['Teilweise chemische Angaben',c.partial],['Keine chemischen Angaben',c.none],['Zwei Elternlinien genannt',c.parents],['HTTPS-Quellverweis vorhanden',c.source]]){
    const line=node('p',label+' · '+format(n)+' / '+format(c.total)+(c.total?' ('+Math.round(n/c.total*100)+' %)':''));
    const p=document.createElement('progress');p.max=c.total||1;p.value=n;p.setAttribute('aria-label',label);
    card.append(line,p);
  }
  card.append(node('small','Vollständigkeit ist kein Nachweis wissenschaftlicher Validität. Katalogangaben sind keine chargenbezogenen Laborbefunde; Quellverweise wurden hier nicht einzeln auf Erreichbarkeit geprüft.'));
  grid.append(card);
}
function dashboard(rows){const grid=el('coverage-grid');grid.hidden=false;grid.replaceChildren();for(const [label,index] of [['THC',8],['CBD',9],['Terpene',7]]){const n=rows.filter(r=>hasField(r,index)).length;const card=node('div','');card.append(node('small',label+' · Katalogabdeckung'),node('strong',rows.length?Math.round(n/rows.length*100)+' %':'–'));const p=document.createElement('progress');p.max=rows.length||1;p.value=n;p.setAttribute('aria-label',label+' Datenabdeckung');card.append(p,node('small',format(n)+' / '+format(rows.length)));grid.append(card)}const counts=new Map();for(const r of rows)for(const t of terpeneNames(r))counts.set(t,(counts.get(t)||0)+1);const card=node('div','');card.style.gridColumn='1 / -1';card.append(node('h3','Terpenprofil · häufigste Katalognennungen'),node('p','Anteil aller aktuell ausgewählten Katalogeinträge mit der jeweiligen Terpennennung. Mehrfachnennungen sind möglich; die Anteile summieren sich nicht zwingend zu 100 %. Keine Konzentration oder Wirkstärke.'));for(const [t,n] of [...counts].sort((a,b)=>b[1]-a[1]).slice(0,8)){const line=node('div','');line.style.border='0';line.style.padding='5px';line.append(node('small',t+' · '+format(n)+' / '+format(rows.length)+' ('+Math.round(n/rows.length*100)+' %)'));const p=document.createElement('progress');p.max=rows.length||1;p.value=n;p.setAttribute('aria-label',t+' · Anteil aller ausgewählten Katalogeinträge');line.append(p);card.append(line)}if(!counts.size)card.append(node('p','Keine Terpennennungen in der aktuellen Auswahl.'));grid.append(card);const types=new Map();for(const r of rows){const t=labels[r[3]]||r[3]||'Ohne Typangabe';types.set(t,(types.get(t)||0)+1)}const typeCard=node('div','');typeCard.style.gridColumn='1 / -1';typeCard.append(node('h3','Verteilung der Katalogtypen'));for(const [t,n] of [...types].sort((a,b)=>b[1]-a[1])){typeCard.append(node('p',t+' · '+format(n)+' ('+Math.round(n/rows.length*100)+' %)'));const p=document.createElement('progress');p.max=rows.length||1;p.value=n;p.setAttribute('aria-label',t);typeCard.append(p)}grid.append(typeCard);appendQualitySummary(grid,rows);el('export').disabled=!rows.length}
el('coverage').onchange=search;
el('export').onclick=()=>{const rows=matches.flatMap(g=>g[1].map(x=>x.row));const cell=v=>'"'+String(v??'').replace(/^[\s]*[=+@-]/,m=>"'"+m).replace(/"/g,'""')+'"';const csv=[['Sorte','Variante','Züchter','Typ','Elternlinie 1','Elternlinie 2','Katalog','Terpene','THC Katalog','CBD Katalog','Quelle'],...rows.map(r=>r.map((v,i)=>i===8||i===9?gehalt(v):v))].map(r=>r.map(cell).join(';')).join('\r\n');const u=URL.createObjectURL(new Blob(['\ufeff',csv],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=u;a.download='molitor-sortenatlas.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};
function search() {
  const url = new URL(location.href);
  if (url.searchParams.has('sorte')) {
    url.searchParams.delete('sorte');
    history.replaceState(null, '', url);
  }
  const query=normalize(el('q').value).trim();
  const words=query.split(/\s+/);
  const breeder=el('breeder').value, type=el('type').value;
  const terpene = el('terpene').value;
  const ranked=[[],[],[],[]];
  for (const [name,items] of catalog) {
    if (el('saved-only').checked && !saved.has(name.toLowerCase())) continue;
    const hits=items.filter(({row,terms})=>coverageMatch(row)&&(!breeder||row[2]===breeder)&&(!type||(row[3]||'unknown')===type)&&(!terpene || (hasField(row,7) && (terpene==='*' || terpeneNames(row).includes(terpene))))&&words.every(w=>terms.includes(w)));
    if (!hits.length) continue;
    const normalizedName=normalize(name);
    let rank=3;
    if (!query || normalizedName===query) rank=0;
    else if (normalizedName.startsWith(query)) rank=1;
    else if (words.every(word=>normalizedName.includes(word))) rank=2;
    ranked[rank].push([name,hits]);
  }
  matches=ranked.flat();
  dashboard(matches.flatMap(g=>g[1].map(x=>x.row)));
  page=0;
  el('status').textContent=matches.length?format(matches.length)+' Sortennamen gefunden':'Keine Treffer. Ändere den Suchbegriff oder setze die Filter zurück.';
  if (el('saved-only').checked && !saved.size) el('status').textContent = 'Deine Merkliste ist leer. Öffne eine Sorte im Register und wähle „Sorte merken“.';
  draw();
}
el('saved-only').onchange=search;
async function start() {
  const response=await fetch('katalog.json.gz');
  if(!response.ok) throw Error(response.status);
  const payload = await response.blob();
  const signature = new Uint8Array(await payload.slice(0,2).arrayBuffer());
  const json = signature[0]===31 && signature[1]===139
    ? new Response(payload.stream().pipeThrough(new DecompressionStream('gzip')))
    : new Response(payload);
  const rows=await json.json(), groups=new Map(), breeders=new Set(), types=new Set(), terpenes=new Set();
  for(const row of rows) {
    const [name,,breeder,type]=row, key=name.toLowerCase();
    if(!groups.has(key)) groups.set(key,[name,[]]);
    groups.get(key)[1].push({row,terms:normalize(row.slice(0,8).join(' '))});
    for (const name of terpeneNames(row)) terpenes.add(name);
    breeders.add(breeder); types.add(type);
  }
  catalog=[...groups.values()].sort((a,b)=>collator.compare(a[0],b[0]));
  for(const b of [...breeders].sort(collator.compare)) el('breeder').add(new Option(b,b));
  for (const name of [...terpenes].sort(collator.compare)) el('terpene').add(new Option(name,name));
  for(const t of [...types].sort()) el('type').add(new Option(labels[t]||t,t||'unknown'));
  el('total').textContent=format(rows.length)+' Katalogeinträge';
  for (const [key, [name]] of groups) sortennamen.set(key, name);
  comparisonGroups = groups;
  featured(groups);
  daily(groups);
  syncComparison();
  const requested = new URL(location.href).searchParams.get('sorte');
  if (requested) {
    const group = groups.get(requested.toLowerCase());
    el('q').value = group ? group[0] : requested;
    if (group) {
      matches = [group];
      dashboard(group[1].map(x=>x.row));
      el('status').textContent = group[0] + ' · ' + format(group[1].length) + (group[1].length===1?' Katalogeintrag':' Katalogeinträge');
      draw();
      el('results').firstElementChild.open = true;
      return;
    }
  }
  search();
}
el('q').oninput=()=>{clearTimeout(timer);timer=setTimeout(search,120)};
el('breeder').onchange=el('type').onchange=el('terpene').onchange=search;
el('filters').onreset=()=>setTimeout(search);
el('filters').onsubmit=e=>{e.preventDefault();search()};

for(const [id,step] of [['prev',-1],['next',1]]) el(id).onclick=()=>{page+=step;draw();el('register').scrollIntoView()};
start().catch(error=>{console.error(error);el('status').textContent='Der Katalog konnte nicht geladen werden: '+error.message;const grid=el('coverage-grid');grid.hidden=false;grid.replaceChildren(node('p','Auswertung nicht verfügbar. Bitte Seite neu laden.'));});
