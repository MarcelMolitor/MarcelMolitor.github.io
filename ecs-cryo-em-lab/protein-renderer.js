(() => {
'use strict';
const $=id=>document.getElementById(id);
const select=$('render-protein'), style=$('render-style'), load=$('render-load'), spin=$('render-spin'), save=$('render-save'), stage=$('render-stage'), status=$('render-status');
if(!select||!stage)return;
const de=document.documentElement.lang==='de', ids=new Set(['9TC7','5TGZ','5ZTY','8GFA','3PPM','3HJU']);
let library,viewer,model,rotating=false,revision=0;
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
 if(mode==='spectrum')viewer.setStyle({},{cartoon:{color:'spectrum'}});
 else if(mode==='sticks')viewer.setStyle({},{stick:{radius:0.16,colorscheme:'Jmol'}});
 else viewer.setStyle({},{cartoon:{colorscheme:'chain'}});
 if(mode!=='sticks')viewer.addStyle({hetflag:true,not:{resn:'HOH'}},{stick:{radius:0.18,colorscheme:'Jmol'}});
 viewer.render();
}
style.addEventListener('change',apply);
load.addEventListener('click',async()=>{
 const id=select.value;if(!ids.has(id))return;const token=++revision;
 load.disabled=true;spin.disabled=save.disabled=true;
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
 apply();viewer.zoomTo();viewer.render();spin.disabled=save.disabled=false;
 message('Modell '+id+' geladen · '+model.selectedAtoms({}).length+' Atome.','Model '+id+' loaded · '+model.selectedAtoms({}).length+' atoms.');
 }catch(e){if(token===revision){if(viewer){viewer.removeAllModels();viewer.render();}model=null;message('Darstellung fehlgeschlagen: '+e.message,'Rendering failed: '+e.message);}}
 finally{if(token===revision)load.disabled=false;}
});
spin.addEventListener('click',()=>{if(!viewer||!model)return;rotating=!rotating;viewer.spin(rotating?'y':false,0.5);spin.textContent=rotating?(de?'Rotation stoppen':'Stop rotation'):(de?'Rotation starten':'Start rotation');});
save.addEventListener('click',()=>{if(!viewer||!model)return;try{const a=document.createElement('a');a.href=viewer.pngURI();a.download='ecs-protein-render.png';a.click();}catch(e){message('PNG-Export fehlgeschlagen.','PNG export failed.');}});
window.addEventListener('resize',()=>{if(viewer){viewer.resize();viewer.render();}});
})();