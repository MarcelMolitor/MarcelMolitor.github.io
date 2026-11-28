import { chromium } from 'playwright';
import assert from 'node:assert/strict';
const browser = await chromium.launch({headless:true});
try {
  for (const viewport of [{width:1280,height:800},{width:390,height:844}]) {
    const page = await browser.newPage({viewport});
    const errors=[];
    page.on('pageerror', e=>errors.push(e.message));
    await page.goto('http://127.0.0.1:8765/epub-leser/?lang=en',{waitUntil:'load',timeout:60000});
    await page.locator('#reader-sample').waitFor({state:'visible'});
    assert.equal(await page.locator('html').getAttribute('lang'),'en');
    await page.locator('#reader-sample-choice').selectOption('0');
    await page.locator('#reader-sample').click();
    await page.locator('#reader').waitFor({state:'visible',timeout:30000});
    await page.locator('#r-loading').waitFor({state:'hidden',timeout:60000});
    assert.match(await page.locator('#r-book-title').innerText(),/Beyond the Blue Horizon/i);
    await page.locator('#viewer iframe').first().waitFor({state:'attached'});
    await page.locator('#btn-next').click();
    await page.locator('#btn-close').click();
    await page.locator('#home').waitFor({state:'visible'});
    assert.deepEqual(errors,[],'Unhandled page errors at '+viewport.width+'px');
    await page.close();
  }
  console.log('Desktop and mobile viewport reader smoke tests passed.');
} finally { await browser.close(); }
