(() => {
'use strict';
const $=id=>document.getElementById(id);
const select=$('render-protein'), style=$('render-style'), load=$('render-load'), spin=$('render-spin'), save=$('render-save'), stage=$('render-stage'), status=$('render-status');
if(!select||!stage)return;
const de=document.documentElement.lang==='de', ids=new Set(['9TC7','5TGZ','5ZTY','8GFA','3PPM','3HJU']);
let library,viewer,model,rotating=false,revision=0,flight=0,loadedId=null;
const palette=$('render-palette'),speed=$('render-speed'),tour=$('render-tour'),reset=$('render-reset');
const mapFile=$('render-map-file'),mapLoad=$('render-map-load'),mapClear=$('render-map-clear'),mapLevel=$('render-map-level'),mapOpacity=$('render-map-opacity'),mapStatus=$('render-map-status');
let volume=null,shape=null,mapRevision=0;
function mapMessage(d,e){if(mapStatus)mapStatus.textContent=de?d:e;}
function clearMap(){mapRevision++;if(shape&&viewer)viewer.removeShape(shape);shape=null;volume=null;if(mapClear)mapClear.disabled=true;if(viewer)viewer.render();}
function drawMap(){
 if(!volume||!viewer)return;
 const level=Number(mapLevel.value),opacity=Number(mapOpacity.value);
 if(!Number.isFinite(level)||level<0.1||level>10||!Number.isFinite(opacity)||opacity<0.05||opacity>1)throw Error('Invalid contour or opacity');
 if(shape)viewer.removeShape(shape);shape=null;
 shape=viewer.addIsosurface(volume,{isoval:level,color:'#79dce8',opacity,smoothness:1});
 viewer.render();
}
mapLoad?.addEventListener('click',async()=>{
 if(!viewer||!model)return;
 const file=mapFile.files[0];if(!file)return mapMessage('Bitte eine Karte auswählen.','Select a map file.');
 clearMap();const token=mapRevision;mapLoad.disabled=true;
 try{
 if(!/\.(map|mrc|ccp4)$/i.test(file.name)||file.size<1024||file.size>40*1024*1024)throw Error('Uncompressed MRC/CCP4 only, max 40 MiB');
 const buffer=await file.arrayBuffer();if(token!==mapRevision)return;
 const h=new DataView(buffer);
 if(String.fromCharCode(...new Uint8Array(buffer,208,4))!=='MAP ')throw Error('Missing MRC signature');
 const dims=[0,4,8].map(i=>h.getInt32(i,true)),mode=h.getInt32(12,true),ext=h.getInt32(92,true);
 const count=dims.reduce((a,b)=>a*b,1);
 if(dims.some(v=>v<1||v>512)||count>8000000||mode!==2||ext<0||1024+ext+count*4>buffer.byteLength)throw Error('Requires little-endian float32 map, max 8 million voxels');
 const values=new DataView(buffer,1024+ext,count*4);let min=Infinity,max=-Infinity;
 for(let i=0;i<count;i++){const v=values.getFloat32(i*4,true);if(!Number.isFinite(v))throw Error('Non-finite density');min=Math.min(min,v);max=Math.max(max,v);}
 if(!(max>min))throw Error('Constant map');
 volume=new window.$3Dmol.VolumeData(buffer,'ccp4',{normalize:true});
 drawMap();mapClear.disabled=false;
 mapMessage('Karte geladen: '+dims.join(' × ')+' Voxel. Kontur in Standardabweichungen; Registrierung ungeprüft.','Map loaded: '+dims.join(' × ')+' voxels. Contour in standard deviations; registration unverified.');
 }catch(e){if(token===mapRevision){clearMap();mapMessage('Karte fehlgeschlagen: '+e.message,'Map failed: '+e.message);}}
 finally{mapLoad.disabled=!model;}
});
mapClear?.addEventListener('click',()=>{clearMap();mapMessage('Karte entfernt.','Map removed.');});
$('render-map-apply')?.addEventListener('click',()=>{try{drawMap();}catch(e){mapMessage('Kontur fehlgeschlagen: '+e.message,'Contour failed: '+e.message);}});
const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
function stopMotion(){flight++;if(viewer)viewer.spin(false);rotating=false;spin.textContent=de?'Rotation starten':'Start rotation';}
function controls(enabled){for(const b of [spin,save,tour,reset])if(b)b.disabled=!enabled;if(mapLoad)mapLoad.disabled=!enabled;}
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
 load.disabled=true;controls(false);loadedId=null;stopMotion();clearMap();mapMessage('','');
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