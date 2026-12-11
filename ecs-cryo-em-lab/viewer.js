(() => {
'use strict';
const select=document.getElementById('lab-model'), button=document.getElementById('lab-load'), view=document.getElementById('lab-view'), status=document.getElementById('lab-status'), fallback=document.getElementById('lab-fallback');
if(!select||!button||!view||!status||!fallback)return;
const de=document.documentElement.lang==='de', base='https://cdn.jsdelivr.net/npm/pdbe-molstar@3.8.0/build/';
const maps={ '9tc7':'EMD-55776', '9tc9':'EMD-55778' };
const mapToggle=document.getElementById('lab-maps'), mapInfo=document.getElementById('lab-map-info');
function syncMap(){if(mapInfo)mapInfo.textContent=maps[select.value]||'';}
select.addEventListener('change',syncMap);syncMap();
let loadedId=null;
const focusButton=document.getElementById('lab-m274'), resetButton=document.getElementById('lab-reset'), inspectorStatus=document.getElementById('lab-inspector-status');
const receptorChains={'9tc7':'A','9tc9':'R'};
function inspectorMessage(deText,enText){if(inspectorStatus)inspectorStatus.textContent=de?deText:enText;}
function setInspector(enabled){if(focusButton)focusButton.disabled=!enabled;if(resetButton)resetButton.disabled=!enabled;}
setInspector(false);
focusButton?.addEventListener('click',async()=>{
 const v=view.querySelector('pdbe-molstar')?.viewerInstance;
 if(!loadedId||!v?.visual?.select){inspectorMessage('Bitte zuerst die Struktur vollständig laden.','Please load the structure completely first.');return;}
 const chain=receptorChains[loadedId];
 const query={auth_asym_id:chain,auth_seq_id:274,auth_comp_id:'MET'};
 try{
  await v.visual.select({data:[{...query,color:{r:255,g:170,b:0},representation:'ball-and-stick',representationColor:{r:255,g:170,b:0},focus:true}]});
  if(mapToggle?.checked&&v.visual.interactivityFocus)await v.visual.interactivityFocus({data:[query]});
  inspectorMessage('Auswahl angefordert: '+loadedId.toUpperCase()+' / Kette '+chain+' / MET 274. Bitte sichtbare Auswahl prüfen.','Selection requested: '+loadedId.toUpperCase()+' / chain '+chain+' / MET 274. Please verify the visible selection.');
 }catch(e){inspectorMessage('Auswahl fehlgeschlagen. Bitte vollständiges Laden abwarten oder RCSB nutzen.','Selection failed. Please allow the model to finish loading or use RCSB.');}
});
resetButton?.addEventListener('click',async()=>{
 const v=view.querySelector('pdbe-molstar')?.viewerInstance;
 try{if(!v?.visual)throw Error('not ready');await v.visual.clearSelection();if(v.visual.interactivityFocus)await v.visual.interactivityFocus({data:[]});await v.visual.reset({camera:true});inspectorMessage('Ansicht zurückgesetzt.','View reset.');}
 catch(e){inspectorMessage('Viewer noch nicht bereit.','Viewer not ready.');}
});
let library;
function loadLibrary(){
 if(library)return library;
 library=new Promise((resolve,reject)=>{
  const css=document.createElement('link');css.rel='stylesheet';css.href=base+'pdbe-molstar.css';
  const script=document.createElement('script');script.src=base+'pdbe-molstar-component.js';
  const timer=setTimeout(()=>reject(new Error('timeout')),25000);
  script.onerror=()=>{clearTimeout(timer);reject(new Error('script'))};
  css.onerror=()=>{clearTimeout(timer);reject(new Error('css'))};
  script.onload=()=>customElements.whenDefined('pdbe-molstar').then(()=>{clearTimeout(timer);resolve()});
  document.head.append(css,script);
 }).catch(e=>{library=null;throw e});
 return library;
}
select.addEventListener('change',()=>{fallback.href='https://www.rcsb.org/3d-view/'+select.value.toUpperCase();});
button.addEventListener('click',async()=>{
 const id=select.value;if(!['9tc7','9tc9'].includes(id))return;
 const withMaps=!!mapToggle?.checked;
 loadedId=null;setInspector(false);inspectorMessage('','');
 button.disabled=true;select.disabled=true;if(mapToggle)mapToggle.disabled=true;
 status.textContent=de?'Viewer wird geladen …':'Loading viewer …';
 try{
  if(!window.WebGLRenderingContext)throw new Error('WebGL unavailable');
  await loadLibrary();
  const el=document.createElement('pdbe-molstar');
  el.setAttribute('molecule-id',id);if(withMaps)el.setAttribute('load-maps','true');el.setAttribute('bg-color-r','255');el.setAttribute('bg-color-g','255');el.setAttribute('bg-color-b','255');
  view.hidden=false;view.replaceChildren(el);loadedId=id;setInspector(true);
  status.textContent=(de?'Viewer geöffnet: ':'Viewer opened: ')+id.toUpperCase()+(withMaps?' · '+maps[id]+(de?' angefordert (Ladeerfolg noch nicht bestätigt).':' requested (loading not yet confirmed).'):(de?' · Struktur angefordert.':' · Structure requested.'));
 }catch(e){status.textContent=de?'Viewer konnte nicht geladen werden. Bitte nutze den RCSB-Link.':'Viewer could not be loaded. Please use the RCSB link.';}
 finally{button.disabled=false;select.disabled=false;if(mapToggle)mapToggle.disabled=false;}
});
})();