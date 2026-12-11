(() => {
'use strict';
const $=id=>document.getElementById(id);
const select=$('render-protein'), style=$('render-style'), load=$('render-load'), spin=$('render-spin'), save=$('render-save'), stage=$('render-stage'), status=$('render-status');
if(!select||!stage)return;
const de=document.documentElement.lang==='de', ids=new Set(['9TC7','5TGZ','5ZTY','8GFA','3PPM','3HJU']);
let library,viewer,model,rotating=false,revision=0,flight=0,loadedId=null;
const palette=$('render-palette'),speed=$('render-speed'),tour=$('render-tour'),reset=$('render-reset');
const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
function stopMotion(){flight++;if(viewer)viewer.spin(false);rotating=false;spin.textContent=de?'Rotation starten':'Start rotation';}
function controls(enabled){for(const b of [spin,save,tour,reset])if(b)b.disabled=!enabled;}
const message=(d,e)=>status.textContent=de?d:e;
function lib(){
 if(window.$3Dmol)return Promise.resolve();
 if(library)return library;
 library=new Promise((resolve,reject)=>{
 const script=document.createElement('script');script.src='https://cdn.jsdelivr.net/npm/3dmol@2.5.3/build/3Dmol-min.js';
 const timer=setTimeout(()=>{script.remove();reject(Error('timeout'));},25000);
 script.onload=()=>{clearTimeout(timer);window.$3Dmol?resolve():reject(Error('library unavailable'));};
 script.onerror=()=>{clearTimeout(timer);script.remove();reject(Error('library unavailable'));};
 document.head.append(script);
 }).catch(e=>{library=null;throw e;});return library;
}
function apply(){
 if(!viewer||!model)return;
 viewer.setStyle({},{});
 const mode=style.value;
 const colors={ocean:['#50d5d0','#82aaff','#b5a2ff','#ffbf69'],ember:['#ff9b63','#f6d365','#e77cae','#9bb9e7'],ice:['#b8e4ff','#6ea8fe','#e0e7ff','#70c1b3']};
 const scheme=colors[palette?.value]||colors.ocean;
 viewer.setBackgroundColor('#101d2d');
 if(mode==='spectrum')viewer.setStyle({},{cartoon:{color:'spectrum'}});
 else if(mode==='sticks')viewer.setStyle({},{stick:{radius:0.16,colorscheme:'Jmol'}});
 else if(mode==='cinematic'){
 const chains=[...new Set(model.selectedAtoms({}).filter(a=>!a.hetflag).map(a=>a.chain))].sort();
 chains.forEach((chain,i)=>viewer.setStyle({chain,hetflag:false},{cartoon:{color:scheme[i%scheme.length],style:'oval'}}));
 }else viewer.setStyle({},{cartoon:{colorscheme:'chain'}});
 if(mode!=='sticks')viewer.addStyle({hetflag:true,not:{resn:'HOH'}},{stick:{radius:0.18,colorscheme:'Jmol'}});
 viewer.render();
}
style.addEventListener('change',apply);
palette?.addEventListener('change',apply);
speed?.addEventListener('change',()=>{if(rotating&&viewer)viewer.spin('y',Number(speed.value));});
load.addEventListener('click',async()=>{
 const id=select.value;if(!ids.has(id))return;const token=++revision;
 load.disabled=true;controls(false);loadedId=null;stopMotion();
 if(viewer){viewer.spin(false);rotating=false;spin.textContent=de?'Rotation starten':'Start rotation';}
 message('Lade experimentelle Koordinaten …','Loading experimental coordinates …');
 try{
 await lib();
 const response=await fetch('https://files.rcsb.org/download/'+id+'.cif',{signal:AbortSignal.timeout(30000)});
 if(!response.ok)throw Error('HTTP '+response.status);
 const cif=await response.text();if(!cif.startsWith('data_'))throw Error('Invalid mmCIF');
 if(token!==revision)return;
 if(!viewer){stage.hidden=false;viewer=window.$3Dmol.createViewer(stage,{backgroundColor:'#101d2d',antialias:true});}
 viewer.removeAllModels();model=viewer.addModel(cif,'cif');
 if(!model||!model.selectedAtoms({}).length)throw Error('No atoms');
 apply();viewer.zoomTo();viewer.render();loadedId=id;controls(true);
 message('Modell '+id+' geladen · '+model.selectedAtoms({}).length+' Atome.','Model '+id+' loaded · '+model.selectedAtoms({}).length+' atoms.');
 }catch(e){if(token===revision){if(viewer){viewer.removeAllModels();viewer.render();}model=null;message('Darstellung fehlgeschlagen: '+e.message,'Rendering failed: '+e.message);}}
 finally{if(token===revision)load.disabled=false;}
});
spin.addEventListener('click',()=>{if(!viewer||!model)return;const next=!rotating;stopMotion();rotating=next;viewer.spin(rotating?'y':false,Number(speed?.value||0.5));spin.textContent=rotating?(de?'Rotation stoppen':'Stop rotation'):(de?'Rotation starten':'Start rotation');});
save.addEventListener('click',()=>{if(!viewer||!model)return;try{const a=document.createElement('a');a.href=viewer.pngURI();a.download='ecs-'+(loadedId||'protein')+'-'+style.value+'.png';a.click();}catch(e){message('PNG-Export fehlgeschlagen.','PNG export failed.');}});
reset?.addEventListener('click',()=>{if(!viewer||!model)return;stopMotion();viewer.zoomTo();viewer.render();});
tour?.addEventListener('click',()=>{
 if(!viewer||!model)return;stopMotion();
 if(reduced.matches){message('Reduzierte Bewegung ist aktiviert. Nutze die manuelle Ansicht.','Reduced motion is enabled. Use manual viewing.');return;}
 const token=flight;viewer.zoomTo();viewer.render();
 const start=performance.now(),duration=10000;let previous=0;
 function frame(now){
 if(token!==flight||!model)return;
 const t=Math.min(1,(now-start)/duration);
 const eased=t*t*(3-2*t),angle=360*eased;
 viewer.rotate(angle-previous,'y',0);previous=angle;viewer.render();
 if(t<1)requestAnimationFrame(frame);else message('Kamerafahrt beendet.','Camera orbit complete.');
 }
 requestAnimationFrame(frame);
});
document.addEventListener('visibilitychange',()=>{if(document.hidden)stopMotion();});
window.addEventListener('resize',()=>{if(viewer){viewer.resize();viewer.render();}});
})();