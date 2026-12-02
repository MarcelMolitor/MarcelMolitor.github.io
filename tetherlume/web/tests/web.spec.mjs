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
  await expect(page.locator('#diag-rows dt')).toHaveCount(10);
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

for(const width of [360,390,768]){
  test('Responsive workspace '+width+'px',async({page})=>{
    await page.setViewportSize({width,height:844});
    const result=await page.locator('#workspace .keys').evaluate(el=>({
      width:el.clientWidth,scrollWidth:el.scrollWidth,
      buttons:[...el.querySelectorAll('button')].map(b=>b.getBoundingClientRect().height)
    }));
    expect(result.scrollWidth).toBeLessThanOrEqual(result.width+1);
    expect(result.buttons.every(h=>h>=44)).toBeTruthy();
  });
}
test('Launcher can be opened and closed with keyboard',async({page})=>{
  const button=page.locator('#start-menu');
  await button.focus();
  await page.keyboard.press('Enter');
  await expect(page.locator('#launcher')).toBeVisible();
  await expect(button).toHaveAttribute('aria-expanded','true');
  await page.keyboard.press('Escape');
  await expect(page.locator('#launcher')).toBeHidden();
  await expect(button).toHaveAttribute('aria-expanded','false');
});
test('Reduced-motion preference disables placeholder animation',async({page})=>{
  await page.emulateMedia({reducedMotion:'reduce'});
  await expect(page.locator('#placeholder .phone')).toHaveCSS('animation-name','none');
});

test('English workspace labels and unavailable USB state',async({page})=>{
  await page.goto('https://tetherlume.test/?lang=en');
  await expect(page.locator('#connection-state')).toHaveText('Browser not supported');
  await expect(page.locator('#connect')).toHaveText('USB unavailable');
  await expect(page.locator('#btn-record')).toHaveText('● Start recording');
  await page.locator('#usb-refresh').click();
  await expect(page.locator('#usb-known')).toHaveText('USB device discovery unavailable.');
});
test('English diagnostic rows',async({page})=>{
  await page.goto('https://tetherlume.test/?lang=en');
  await page.locator('#diag-panel summary').click();
  await page.locator('#diag-refresh').click();
  await expect(page.locator('#diag-rows dt')).toHaveCount(10);
  await expect(page.locator('#diag-rows')).toContainText('Secure browser context');
  await expect(page.locator('#diag-rows')).toContainText('Disconnected');
});
test('English pairing validation rejects public destinations',async({page})=>{
  await page.locator('#wifi-url-en').fill('http://example.org:8080/?k=test');
  await page.locator('#wifi-form-en button[type=submit]').click();
  await expect(page.locator('#wifi-status-en')).toHaveText('Enter the complete local Tetherlume link from the Android app.');
  await expect(page.locator('#wifi-status-en a')).toHaveCount(0);
});
test('English pairing retry link is cleared when input changes',async({page})=>{
  await page.evaluate(()=>document.addEventListener('click',e=>{if(e.target.closest('#wifi-status-en a'))e.preventDefault();},true));
  await page.locator('#wifi-url-en').fill('http://192.168.1.2:8080/?k=synthetic-test');
  await page.locator('#wifi-form-en button[type=submit]').click();
  await expect(page.locator('#wifi-status-en a')).toHaveAttribute('rel','noopener noreferrer');
  await page.locator('#wifi-url-en').fill('http://192.168.1.3:8080/?k=test');
  await expect(page.locator('#wifi-status-en')).toBeEmpty();
});
test('Explicit German workspace retains German controls',async({page})=>{
  await page.goto('https://tetherlume.test/?lang=de');
  await expect(page.locator('#connection-state')).toHaveText('Browser nicht unterstützt');
  await expect(page.locator('#btn-record')).toHaveText('● Aufnahme starten');
});

test('Workspace preferences persist and reset',async({page})=>{
  const view=page.locator('#view-size'),quality=page.locator('#quality'),shortcut=page.locator('#nav-shortcuts');
  await view.selectOption('large');
  await expect(page.locator('#stage')).toHaveAttribute('data-view','large');
  await quality.selectOption('800,2000000,30');
  await expect(page.locator('#quality-profile-description')).toContainText('Sparsam');
  await shortcut.check();
  await page.reload();
  await expect(view).toHaveValue('large');
  await expect(quality).toHaveValue('800,2000000,30');
  await expect(shortcut).toBeChecked();
  await page.locator('#settings-reset').click();
  await expect(view).toHaveValue('standard');
  await expect(quality).toHaveValue('1920,8000000,60');
  await expect(shortcut).not.toBeChecked();
  await expect(page.locator('#settings-status')).toHaveText('Standardeinstellungen wiederhergestellt.');
  await page.reload();
  await expect(view).toHaveValue('standard');
  await expect(quality).toHaveValue('1920,8000000,60');
  await expect(shortcut).not.toBeChecked();
});
test('Disconnected dashboard and direct diagnostics access',async({page})=>{
  await expect(page.locator('#dash-connection')).toHaveText('Nicht verbunden');
  await expect(page.locator('#dash-video')).toHaveText('—');
  await expect(page.locator('#dash-fps')).toHaveText('—');
  await expect(page.locator('#dash-record')).toHaveText('Inaktiv');
  await expect(page.locator('#performance-advice')).toContainText('USB-Gerät verbinden');
  await page.locator('#quick-diagnostics').click();
  await expect(page.locator('#diag-panel')).toHaveAttribute('open','');
  await expect(page.locator('#diag-rows dt')).toHaveCount(10);
});
test('English settings and performance advice',async({page})=>{
  await page.goto('https://tetherlume.test/?lang=en');
  await expect(page.locator('#settings-heading')).toHaveText('Workspace settings');
  await expect(page.locator('#performance-title')).toHaveText('Performance advisor');
  await expect(page.locator('#dash-connection')).toHaveText('Disconnected');
  await page.locator('#quality').selectOption('800,2000000,30');
  await expect(page.locator('#quality-profile-description')).toContainText('Economy');
});
