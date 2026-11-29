'use strict';
(function(){
const el=document.getElementById('offline-status');
const say=(en,de)=>{if(el)el.textContent=document.documentElement.lang==='de'?de:en};
if(!('serviceWorker' in navigator)||!window.isSecureContext){say('Offline mode unavailable in this browser.','Offline-Modus in diesem Browser nicht verfügbar.');return}
say('Preparing offline components…','Offline-Komponenten werden vorbereitet…');
navigator.serviceWorker.register('./sw.js',{scope:'./',updateViaCache:'none'}).then(reg=>{
const show=()=>{if(reg.waiting){say('Update ready. Close all DigitalCare tabs, then reopen.','Update bereit. Alle DigitalCare-Tabs schließen und erneut öffnen.')}else if(navigator.serviceWorker.controller){say('Offline app active.','Offline-App aktiv.')}else if(reg.active){say('Offline components prepared. Reopen this page.','Offline-Komponenten vorbereitet. Seite erneut öffnen.')}};
show();navigator.serviceWorker.addEventListener('controllerchange',show);reg.addEventListener('updatefound',()=>{const worker=reg.installing;if(worker)worker.addEventListener('statechange',()=>{if(worker.state==='redundant'&&!reg.active)say('Offline preparation failed.','Offline-Vorbereitung fehlgeschlagen.');else show()})});navigator.serviceWorker.ready.then(show);
}).catch(()=>say('Offline mode unavailable.','Offline-Modus nicht verfügbar.'));
})();
