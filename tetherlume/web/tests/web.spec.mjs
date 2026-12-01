import {test, expect} from '@playwright/test';
import {readFileSync} from 'node:fs';
const html=readFileSync(new URL('../index.html',import.meta.url),'utf8');
const app=readFileSync(new URL('../app.js',import.meta.url),'utf8');
test.beforeEach(async({page})=>{
  await page.addInitScript(()=>{Object.defineProperty(navigator,'usb',{value:undefined,configurable:true});});
  await page.route('**/*',route=>{
    const url=new URL(route.request().url());
    if(url.hostname==='tetherlume.test' && url.pathname==='/') return route.fulfill({contentType:'text/html; charset=utf-8',body:html});
    if(url.hostname==='tetherlume.test' && url.pathname==='/app.js') return route.fulfill({contentType:'text/javascript; charset=utf-8',body:app});
    return route.abort();
  });
  await page.goto('https://tetherlume.test/');
});
test('unsupported USB gracefully disables connection and recording',async({page})=>{
  await expect(page.locator('#connection-state')).toHaveText('Browser nicht unterstützt');
  await expect(page.locator('#connect')).toBeDisabled();
  await expect(page.locator('#btn-record')).toBeDisabled();
  await page.locator('#usb-refresh').click();
  await expect(page.locator('#usb-known')).toHaveText('USB-Geräteerkennung nicht verfügbar.');
});
test('diagnostic snapshot without connected hardware',async({page})=>{
  await page.locator('#diag-panel summary').click();
  await page.locator('#diag-refresh').click();
  await expect(page.locator('#diag-rows dt')).toHaveCount(9);
  await expect(page.locator('#diag-rows')).toContainText('Nicht verbunden');
});
for(const input of ['http://example.org:8080/?k=test','http://192.168.1.2:8080/?k=a&k=b','http://192.168.1.2:8080/?k=a&extra=b','https://192.168.1.2:8080/?k=a']){
  test('Reject invalid pairing address '+input,async({page})=>{
    await page.locator('#wifi-url').fill(input);
    await page.locator('#wifi-form button[type=submit]').click();
    await expect(page.locator('#wifi-status')).toContainText('Bitte den vollständigen lokalen Tetherlume-Link');
    await expect(page.locator('#wifi-status a')).toHaveCount(0);
  });
}
test('valid local pairing creates a private retry link',async({page})=>{
  // Intercept navigation to keep the test entirely local and avoid contacting a device.
  await page.evaluate(()=>document.addEventListener('click',e=>{if(e.target.closest('#wifi-status a'))e.preventDefault();},true));
  await page.locator('#wifi-url').fill('http://192.168.1.2:8080/?k=synthetic-test');
  await page.locator('#wifi-form button[type=submit]').click();
  const link=page.locator('#wifi-status a');
  await expect(link).toHaveAttribute('href','http://192.168.1.2:8080/?k=synthetic-test');
  await expect(link).toHaveAttribute('rel','noopener noreferrer');
  await expect(page.locator('#wifi-url')).toHaveValue('');
});
