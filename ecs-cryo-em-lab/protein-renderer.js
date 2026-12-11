(() => {
'use strict';
const $=id=>document.getElementById(id);
const select=$('render-protein'), style=$('render-style'), load=$('render-load'), spin=$('render-spin'), save=$('render-save'), stage=$('render-stage'), status=$('render-status');
if(!select||!stage)return;
const de=document.documentElement.lang==='de', ids=new Set(['9TC7','5TGZ','5ZTY','8GFA','3PPM','3HJU','THC','CBD']);
const compounds={THC:16078,CBD:644019};
let library,viewer,model,rotating=false,revision=0,flight=0,loadedId=null;
const palette=$('render-palette'),speed=$('render-speed'),tour=$('render-tour'),reset=$('render-reset');
const mapFile=$('render-map-file'),mapLoad=$('render-map-load'),mapClear=$('render-map-clear'),mapLevel=$('render-map-level'),mapOpacity=$('render-map-opacity'),mapStatus=$('render-map-status');
let volume=null,shape=null,mapRevision=0;
const record=$('render-record'),recordStop=$('render-record-stop'),recordDuration=$('render-record-duration'),recordStatus=$('render-record-status');
let recording=null;
const resolution=$('render-resolution'),hdSave=$('render-hd-save');
const dimensions={hd:[1920,1080],uhd:[3840,2160]};
function setExportResolution(){
 if(!viewer||!model||recording)return;
 const target=dimensions[resolution?.value];if(!target)return;
 const canvas=stage.querySelector('canvas');if(!canvas)throw Error('Canvas unavailable');
 const ratio=window.devicePixelRatio||1;
 stage.style.width=(target[0]/ratio)+'px';stage.style.height=(target[1]/ratio)+'px';
 stage.style.maxWidth='none';viewer.resize();viewer.zoomTo();viewer.render();
 if(canvas.width!==target[0]||canvas.height!==target[1])throw Error('Requested '+target.join(' × ')+'; actual '+canvas.width+' × '+canvas.height);
}
function restoreResolution(){
 stage.style.width='';stage.style.height='';stage.style.maxWidth='';
 if(viewer){viewer.resize();viewer.render();}
}
hdSave?.addEventListener('click',async()=>{
 if(!viewer||!model||recording)return;
 stopMotion();hdSave.disabled=true;
 try{
 setExportResolution();
 const canvas=stage.querySelector('canvas'),width=canvas.width,height=canvas.height;
 const uri=viewer.pngURI();
 const img=new Image();img.src=uri;await img.decode();
 if(img.naturalWidth!==width||img.naturalHeight!==height)throw Error('PNG dimensions differ');
 const a=document.createElement('a');a.href=uri;a.download='ecs-'+loadedId+'-'+width+'x'+height+'.png';a.click();
 message('PNG exportiert: '+width+' × '+height,'PNG exported: '+width+' × '+height);
 }catch(e){message('HD-Export fehlgeschlagen: '+e.message,'HD export failed: '+e.message);}
 finally{restoreResolution();hdSave.disabled=false;}
});
function recordingMessage(d,e){if(recordStatus)recordStatus.textContent=de?d:e;}
function stopRecording(discard=false){
 if(!recording)return;recording.discard=recording.discard||discard;
 if(recording.recorder.state!=='inactive')recording.recorder.stop();
}
function lockRecording(on){
 for(const el of [load,select,style,palette,speed,tour,reset,spin,save,mapFile,mapLoad,mapClear,mapLevel,mapOpacity,$('render-map-apply'),recordDuration,record,resolution,hdSave]){
 if(!el)continue;
 if(on){el.dataset.recordWasDisabled=String(el.disabled);el.disabled=true;}
 else if('recordWasDisabled' in el.dataset){el.disabled=el.dataset.recordWasDisabled==='true';delete el.dataset.recordWasDisabled;}
 }
 if(recordStop)recordStop.disabled=!on;
 stage.style.pointerEvents=on?'none':'';
}
record?.addEventListener('click',()=>{
 if(!viewer||!model||recording)return;
 if(reduced.matches){recordingMessage('Reduzierte Bewegung ist aktiviert.','Reduced motion is enabled.');return;}
 const canvas=stage.querySelector('canvas');
 if(!canvas?.captureStream||!window.MediaRecorder){recordingMessage('Videoaufnahme wird von diesem Browser nicht unterstützt.','Video capture is not supported by this browser.');return;}
 let stream;
 try{
 stopMotion();
 if(resolution?.value!=='native')setExportResolution();
 const seconds=Number(recordDuration.value);if(![5,10,15].includes(seconds))throw Error('Invalid duration');
 const mime=['video/webm;codecs=vp9','video/webm;codecs=vp8','video/webm'].find(x=>MediaRecorder.isTypeSupported(x));
 if(!mime)throw Error('WebM unavailable');
 stream=canvas.captureStream(30);
 const recorder=new MediaRecorder(stream,{mimeType:mime,videoBitsPerSecond:canvas.width>=3840?24000000:8000000});
 const job={recorder,stream,chunks:[],discard:false,failed:false};recording=job;
 const filename='ecs-'+loadedId+'-'+canvas.width+'x'+canvas.height+'-'+seconds+'s.webm';
 recorder.ondataavailable=e=>{if(e.data.size)job.chunks.push(e.data);};
 recorder.onerror=()=>{job.failed=true;stopRecording(true);};
 recorder.onstop=()=>{
 job.stream.getTracks().forEach(t=>t.stop());stopMotion();recording=null;restoreResolution();lockRecording(false);
 if(job.discard||job.failed||!job.chunks.length){recordingMessage('Aufnahme verworfen oder fehlgeschlagen.','Recording discarded or failed.');return;}
 const blob=new Blob(job.chunks,{type:'video/webm'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(url),30000);
 recordingMessage('WebM exportiert · '+(blob.size/1048576).toFixed(2)+' MiB.','WebM exported · '+(blob.size/1048576).toFixed(2)+' MiB.');
 };
 lockRecording(true);recorder.start(250);const start=performance.now();let previous=0;
 function frame(now){
 if(recording!==job||recorder.state!=='recording')return;
 const t=Math.min(1,(now-start)/(seconds*1000)),angle=360*t;
 try{viewer.rotate(angle-previous,'y',0);previous=angle;viewer.render();}catch(e){job.failed=true;stopRecording(true);return;}
 recordingMessage('Aufnahme: '+Math.round(t*100)+' % · '+canvas.width+' × '+canvas.height,'Recording: '+Math.round(t*100)+'% · '+canvas.width+' × '+canvas.height);
 if(t<1)requestAnimationFrame(frame);else stopRecording();
 }
 requestAnimationFrame(frame);
 }catch(e){if(stream)stream.getTracks().forEach(t=>t.stop());recording=null;restoreResolution();lockRecording(false);recordingMessage('Aufnahme fehlgeschlagen: '+e.message,'Recording failed: '+e.message);}
});
recordStop?.addEventListener('click',()=>stopRecording(true));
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
 if(!viewer||!model||compounds[loadedId])return;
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
function controls(enabled){for(const b of [spin,save,tour,reset])if(b)b.disabled=!enabled;if(mapLoad)mapLoad.disabled=!enabled||!!compounds[loadedId];if(record)record.disabled=!enabled;if(hdSave)hdSave.disabled=!enabled;}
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
 if(compounds[loadedId]){viewer.setStyle({},mode==='sticks'?{stick:{radius:0.19,colorscheme:'Jmol'}}:{stick:{radius:0.15,colorscheme:'Jmol'},sphere:{scale:0.30,colorscheme:'Jmol'}});viewer.render();return;}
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
 const cid=compounds[id],url=cid?'https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/'+cid+'/SDF?record_type=3d':'https://files.rcsb.org/download/'+id+'.cif';
 const response=await fetch(url,{signal:AbortSignal.timeout(30000)});
 if(!response.ok)throw Error('HTTP '+response.status);
 const cif=await response.text();if(cid?!cif.includes('M  END'):!cif.startsWith('data_'))throw Error('Invalid structure response');
 if(token!==revision)return;
 if(!viewer){stage.hidden=false;viewer=window.$3Dmol.createViewer(stage,{backgroundColor:'#101d2d',antialias:true});}
 viewer.removeAllModels();model=viewer.addModel(cif,cid?'sdf':'cif');
 if(!model||!model.selectedAtoms({}).length)throw Error('No atoms');
 loadedId=id;apply();viewer.zoomTo();viewer.render();controls(true);
 message('Modell '+id+' geladen · '+model.selectedAtoms({}).length+' Atome.'+(cid?' · Berechneter PubChem-3D-Konformer, keine Cryo-EM-Struktur.':''),'Model '+id+' loaded · '+model.selectedAtoms({}).length+' atoms.'+(cid?' · Computed PubChem 3D conformer, not a cryo-EM structure.':''));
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
document.addEventListener('visibilitychange',()=>{if(document.hidden){stopRecording(true);stopMotion();}});
window.addEventListener('resize',()=>{if(recording){stopRecording(true);return;}if(viewer){viewer.resize();viewer.render();}});
})();