(() => {
'use strict';
const select=document.getElementById('lab-model'), button=document.getElementById('lab-load'), view=document.getElementById('lab-view'), status=document.getElementById('lab-status'), fallback=document.getElementById('lab-fallback');
if(!select||!button||!view||!status||!fallback)return;
const de=document.documentElement.lang==='de', base='https://cdn.jsdelivr.net/npm/pdbe-molstar@3.8.0/build/';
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
 button.disabled=true;select.disabled=true;
 status.textContent=de?'Viewer wird geladen …':'Loading viewer …';
 try{
  if(!window.WebGLRenderingContext)throw new Error('WebGL unavailable');
  await loadLibrary();
  const el=document.createElement('pdbe-molstar');
  el.setAttribute('molecule-id',id);el.setAttribute('bg-color-r','255');el.setAttribute('bg-color-g','255');el.setAttribute('bg-color-b','255');
  view.hidden=false;view.replaceChildren(el);
  status.textContent=de?'Viewer geöffnet: '+id.toUpperCase()+'. Die Struktur wird vom Datenanbieter geladen.':'Viewer opened: '+id.toUpperCase()+'. The structure is loading from the data provider.';
 }catch(e){status.textContent=de?'Viewer konnte nicht geladen werden. Bitte nutze den RCSB-Link.':'Viewer could not be loaded. Please use the RCSB link.';}
 finally{button.disabled=false;select.disabled=false;}
});
})();