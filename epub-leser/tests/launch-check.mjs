import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { Script } from 'node:vm';
const read = name => readFileSync(new URL('../' + name, import.meta.url), 'utf8');
const html = read('index.html');
const english = read('english.html');
const app = read('app.js');
const sw = read('sw.js');
for (const [name, code] of [['app.js',app],['sw.js',sw]]) new Script(code,{filename:name});
for (const [name, page] of [['index.html',html],['english.html',english]]) {
  for (const match of page.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)) {
    if (/\bsrc\s*=|application\/ld\+json/i.test(match[1])) continue;
    new Script(match[2],{filename:name+' inline script'});
  }
}
const markup = html.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi,'').replace(/<!--[^]*?-->/g,'');
const ids = [...markup.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
assert.equal(new Set(ids).size, ids.length, 'Duplicate HTML ids');
for (const id of ['file-input','dropzone','reader','viewer','reader-language','reader-launch-demo','reader-engine-health','btn-close','btn-prev','btn-next']) assert.ok(ids.includes(id),'Missing '+id);
const version = html.match(/src="(app\.js\?v=[^"]+)"/)?.[1];
assert.ok(version && sw.includes(version),'Service worker and HTML script versions differ');
assert.ok(english.includes('#reader-launch-demo'),'English sample link missing');
for (const id of ['reader-footer-home','reader-footer-books','reader-footer-developer','reader-developer-credit','molitor-related-tools']) assert.ok(ids.includes(id),'Missing '+id);
for (const match of markup.matchAll(/href="#([^"]+)"/g)) assert.ok(ids.includes(match[1]),'Missing local anchor '+match[1]);
const related=markup.match(/<aside id="molitor-related-tools"[\s\S]*?<\/aside>/)?.[0] || '';
for (const path of ['/fotolimit/browser.html','/qr-bruecke/browser.html','/displayfit/browser.html','/sprachwerk-uebersetzer/','/tetherlume/web/']) assert.ok(related.includes(path),'Missing related app '+path);
console.log('Reader static launch checks passed. Browser behavior requires separate testing.');
