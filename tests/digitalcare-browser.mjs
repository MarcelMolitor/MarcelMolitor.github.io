import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {chromium} from 'playwright';
const routes={'/digitalcare/':['index.html','text/html'],'/digitalcare/app.js':['app.js','text/javascript'],'/digitalcare/offline.js':['offline.js','text/javascript'],'/digitalcare/sw.js':['sw.js','text/javascript'],'/digitalcare/icon.svg':['icon.svg','image/svg+xml'],'/digitalcare/manifest.webmanifest':['manifest.webmanifest','application/manifest+json']};
const server=createServer(async(req,res)=>{const route=routes[new URL(req.url,'http://localhost').pathname];if(!route){res.writeHead(404).end();return}try{const data=await readFile(new URL('../digitalcare/'+route[0],import.meta.url));res.writeHead(200,{'Content-Type':route[1],'Cache-Control':'no-store'}).end(data)}catch{res.writeHead(500).end()}});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
let browser;
try{
browser=await chromium.launch();
const context=await browser.newContext({acceptDownloads:true});
const page=await context.newPage();
const errors=[];page.on('pageerror',e=>errors.push(e.message));
const url='http://127.0.0.1:'+server.address().port+'/digitalcare/?lang=de';
await page.goto(url);
await page.locator('#demo').click();
await page.waitForFunction(()=>document.querySelector('#count').textContent==='4'&&!document.querySelector('#export').disabled);
assert.equal(await page.locator('#warnings').textContent(),'2');
assert.equal(await page.locator('#duplicates').textContent(),'1');
assert.equal(await page.locator('#hash-coverage').textContent(),'4 / 4');
const downloadPromise=page.waitForEvent('download');
await page.locator('#export').click();
const download=await downloadPromise;
const report=JSON.parse(await readFile(await download.path(),'utf8'));
assert.equal(report.demo,true);assert.equal(report.files.length,4);
const csvPromise=page.waitForEvent('download');await page.locator('#csv-export').click();
const csv=await csvPromise;assert.match(await readFile(await csv.path(),'utf8'),/sample-note\.txt/);
await page.locator('#clear').click();
await page.locator('#files').setInputFiles({name:'hello.txt',mimeType:'text/plain',buffer:Buffer.from('hello')});
await page.waitForFunction(()=>document.querySelector('#count').textContent==='1'&&!document.querySelector('#export').disabled);
const baseline={schema:'digitalcare-v1',complete:true,files:[{name:'original.txt',size:5,hash:'2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824'}]};
await page.locator('#baseline').setInputFiles({name:'report.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(baseline))});
await page.waitForFunction(()=>!document.querySelector('#comparison-export').disabled);
assert.match(await page.locator('#comparison-results').textContent(),/1 \/ 1/);
await page.evaluate(()=>navigator.serviceWorker.ready);
await page.reload();
await page.waitForFunction(()=>!!navigator.serviceWorker.controller);
await context.setOffline(true);await page.reload();
await page.locator('#demo').click();
await page.waitForFunction(()=>document.querySelector('#count').textContent==='4'&&!document.querySelector('#export').disabled);
for(const width of [320,390,768,1280]){
  await page.setViewportSize({width,height:800});
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1),'Horizontal page overflow at '+width);
  for(const id of ['scan','report','preservation','care','compare']){
    const link=page.locator('.section-nav a[href="#'+id+'"]');
    assert.equal(await link.count(),1);
    await link.click();
    assert.equal(new URL(page.url()).hash,'#'+id);
  }
  await page.locator('#demo').focus();
  assert.equal(await page.evaluate(()=>document.activeElement.id),'demo');
  const box=await page.locator('#demo').boundingBox();
  assert.ok(box&&box.height>=44,'Demo touch target too small');
}
console.log('Responsive layout, mobile viewport checks and keyboard focus passed.');
assert.deepEqual(errors,[]);
console.log('Chromium demo, downloads, archive comparison and offline reload passed.');
}finally{try{await browser?.close()}finally{server.close()}}
