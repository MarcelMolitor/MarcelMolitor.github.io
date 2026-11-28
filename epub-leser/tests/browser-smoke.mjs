import { chromium } from 'playwright';
import assert from 'node:assert/strict';
import { mkdir, writeFile } from 'node:fs/promises';
const browser = await chromium.launch({headless:true});
try {
  for (const viewport of [{width:1280,height:800},{width:390,height:844}]) {
    const page = await browser.newPage({viewport});
    const errors=[];
    page.on('pageerror', e=>errors.push(e.message));
    try {
    await page.goto('http://127.0.0.1:8765/epub-leser/?lang=en',{waitUntil:'load',timeout:60000});
    await page.locator('#reader-sample').waitFor({state:'visible'});
    assert.equal(await page.locator('html').getAttribute('lang'),'en');
    // Verify that related apps and developer navigation preserve the selected locale.
    for (const lang of ['en','de','en']) {
      await page.locator('#reader-language').selectOption(lang);
      await page.waitForFunction(lang=>document.documentElement.lang===lang,lang);
      const expected=lang==='en'?'/ueber-mich/en.html':'/ueber-mich/';
      await page.waitForFunction(expected=>document.getElementById('reader-footer-developer').getAttribute('href')===expected,expected);
      for(const path of ['/fotolimit/browser.html','/qr-bruecke/browser.html','/displayfit/browser.html','/sprachwerk-uebersetzer/']){
        const href=await page.locator('#molitor-related-tools a[href^="'+path+'"]').getAttribute('href');
        assert.equal(new URL(href,'http://127.0.0.1:8765').searchParams.get('lang'),lang,'Incorrect related app locale: '+path);
      }
    }
    await page.locator('#reader-sample-choice').selectOption('0');
    await page.locator('#reader-sample').click();
    await page.locator('#reader').waitFor({state:'visible',timeout:30000});
    await page.locator('#r-loading').waitFor({state:'hidden',timeout:60000});
    assert.match(await page.locator('#r-book-title').innerText(),/Beyond the Blue Horizon/i);
    await page.locator('#viewer iframe').first().waitFor({state:'attached'});
    await page.locator('#btn-next').click();
    await page.locator('#btn-close').click();
    await page.locator('#home').waitFor({state:'visible'});
    // Library persistence: wait for asynchronous IndexedDB writes before reloading.
    await page.waitForFunction(()=>Object.keys(localStorage).some(k=>k.startsWith('epubleser:pos:')),null,{timeout:15000});
    await page.waitForFunction(()=>new Promise(resolve=>{
      const req=indexedDB.open('molitor-epub-leser',1);
      req.onerror=()=>resolve(false);
      req.onsuccess=()=>{
        const db=req.result;
        if(!db.objectStoreNames.contains('files')){db.close();resolve(false);return;}
        const tx=db.transaction(['meta','files'],'readonly');
        const meta=tx.objectStore('meta').getAll();
        const files=tx.objectStore('files').count();
        tx.oncomplete=()=>{db.close();resolve(meta.result.some(m=>m.title==='Beyond the Blue Horizon')&&files.result>0);};
        tx.onerror=()=>{db.close();resolve(false);};
        tx.onabort=()=>{db.close();resolve(false);};
      };
    }),null,{timeout:20000});
    await page.reload({waitUntil:'load',timeout:60000});
    const savedBook=page.locator('#recent-list .book-card').filter({hasText:'Beyond the Blue Horizon'});
    await savedBook.waitFor({state:'visible',timeout:20000});
    await savedBook.locator('button.open').click();
    await page.locator('#reader').waitFor({state:'visible',timeout:30000});
    await page.locator('#r-loading').waitFor({state:'hidden',timeout:60000});
    assert.match(await page.locator('#r-book-title').innerText(),/Beyond the Blue Horizon/i);
    await page.locator('#viewer iframe').first().waitFor({state:'attached'});
    await page.locator('#btn-close').click();
    await page.locator('#home').waitFor({state:'visible'});
    // After an online visit, verify the cached shell and saved book work offline.
    await page.waitForFunction(async()=>Boolean(await navigator.serviceWorker.getRegistration()),null,{timeout:20000});
    await page.waitForFunction(async()=>Boolean((await navigator.serviceWorker.getRegistration())?.active),null,{timeout:30000});
    await page.waitForFunction(()=>Boolean(navigator.serviceWorker.controller),null,{timeout:20000});
    await page.locator('#reader-offline-status').filter({hasText:'Reader files cached for offline use.'}).waitFor({state:'visible',timeout:20000});
    const context=page.context();
    await context.setOffline(true);
    try {
      await page.reload({waitUntil:'load',timeout:30000});
      assert.equal(await page.locator('html').getAttribute('lang'),'en');
      await page.locator('#reader-offline-status').filter({hasText:'Offline · Reader files available.'}).waitFor({state:'visible',timeout:20000});
      const offlineBook=page.locator('#recent-list .book-card').filter({hasText:'Beyond the Blue Horizon'});
      await offlineBook.waitFor({state:'visible',timeout:20000});
      await offlineBook.locator('button.open').click();
      await page.locator('#reader').waitFor({state:'visible',timeout:30000});
      await page.locator('#r-loading').waitFor({state:'hidden',timeout:30000});
      assert.match(await page.locator('#r-book-title').innerText(),/Beyond the Blue Horizon/i);
      await page.locator('#viewer iframe').first().waitFor({state:'attached'});
      await page.locator('#btn-close').click();
      await page.locator('#home').waitFor({state:'visible'});
    } finally { await context.setOffline(false); }
    await page.locator('#reader-offline-status').filter({hasText:'Reader files cached for offline use.'}).waitFor({state:'visible',timeout:20000});
    // Invalid EPUB must be rejected without leaving the reader stuck.
    await page.locator('#file-input').setInputFiles({name:'invalid.epub',mimeType:'application/epub+zip',buffer:Buffer.from('not an EPUB')});
    await page.locator('#home-msg').filter({hasText:/could not read|valid EPUB|damaged/i}).waitFor({state:'visible',timeout:15000});
    await page.locator('#home').waitFor({state:'visible'});
    assert.deepEqual(errors,[],'Unhandled page errors at '+viewport.width+'px');
    } catch (error) {
      const folder='epub-leser/test-results';
      await mkdir(folder,{recursive:true});
      await page.screenshot({path:folder+'/failure-'+viewport.width+'.png',fullPage:true,timeout:10000}).catch(()=>{});
      await writeFile(folder+'/failure-'+viewport.width+'.txt',String(error.stack||error)+'\nPage errors:\n'+errors.join('\n')+'\nURL: '+page.url());
      throw error;
    } finally { await page.close(); }
  }
  console.log('Desktop and mobile viewport reader smoke tests passed.');
} finally { await browser.close(); }
