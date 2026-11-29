'use strict';
const CACHE='molitor-digitalcare-0.9-r5';
const scope=new URL(self.registration.scope);
const assets=['./','./app.js?v=0.9.1','./manifest.webmanifest','./icon.svg','./offline.js'].map(x=>new URL(x,scope).href);
self.addEventListener('install',event=>event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(assets.map(url=>new Request(url,{cache:'reload'}))))));
self.addEventListener('activate',event=>event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('molitor-digitalcare-')&&k!==CACHE).map(k=>caches.delete(k))))));
self.addEventListener('fetch',event=>{const r=event.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==scope.origin)return;
if(r.mode==='navigate'&&(u.pathname===scope.pathname||u.pathname===scope.pathname+'index.html')){event.respondWith(caches.open(CACHE).then(async c=>await c.match(assets[0])||fetch(r)));return}
if(assets.slice(1).includes(u.href))event.respondWith(caches.open(CACHE).then(async c=>await c.match(r)||fetch(r)));
});
