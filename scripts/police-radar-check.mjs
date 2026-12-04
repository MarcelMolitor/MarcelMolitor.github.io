#!/usr/bin/env node
// Static checks for MOLITOR Safety. No network access or dependencies.
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { Script, runInNewContext } from 'node:vm';
import { webcrypto, createHash } from 'node:crypto';
import assert from 'node:assert/strict';

const file = process.argv[2] ?? 'police-radar/index.html';
const html = readFileSync(file, 'utf8');
const errors = [];
const check = (condition, message) => { if (!condition) errors.push(message); };
const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)];
const markup = html.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '')
  .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, '');
const ids = [...markup.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]);
const idSet = new Set(ids);
check(ids.length > 0, 'No HTML IDs detected');
const seen = new Set();
for (const id of ids) {
  check(!seen.has(id), 'Duplicate HTML ID: ' + id);
  seen.add(id);
}
for (const [, target] of markup.matchAll(/href="#([^"]+)"/g)) {
  check(idSet.has(target), 'Broken internal link: #' + target);
}
for (const [, refs] of markup.matchAll(/\b(?:for|aria-labelledby|aria-describedby|aria-controls)="([^"]+)"/g)) {
  for (const ref of refs.split(/\s+/)) {
    check(idSet.has(ref), 'Missing label or ARIA target: ' + ref);
  }
}
check(scripts.length > 0, 'No inline scripts detected');
for (const [i, script] of scripts.entries()) {
  try { new Script(script[1], { filename: file + ':inline-script-' + (i + 1) }); }
  catch (error) { errors.push(error.message); }
}
const directory = /<div class="grid" id="sources">([\s\S]*?)<\/div>/.exec(markup)?.[1] ?? '';
const regions = new Set([...directory.matchAll(/<small>([^<]+)<\/small>/g)]
  .map(m => m[1]).filter(name => name !== 'Bund'));
check(regions.size === 16, 'Expected 16 federal states in the directory, got ' + regions.size);
for (const attribute of ['data-state', 'data-cover']) {
  const values = [...markup.matchAll(new RegExp(attribute + '="([^"]+)"', 'g'))].map(m => m[1]);
  check(values.length === 16 && new Set(values).size === 16, 'Expected 16 distinct map tiles: ' + attribute);
  for (const region of values) check(regions.has(region), 'Map state missing from directory: ' + region);
}
const tools = /<div id="tool-links"[\s\S]*?<\/div>/.exec(markup)?.[0] ?? '';
const toolLinks = [...tools.matchAll(/<a\b[^>]*>/g)];
check(toolLinks.length > 0, 'No toolkit links detected');
for (const [tag] of toolLinks) {
  check(/data-coverage-group="(?:cyber|accounts|devices|emergency)"/.test(tag), 'Missing toolkit category: ' + tag);
}

// Pure function regression cases. Only evaluate the bounded function definitions;
// the complete website is never executed and no external request is made.
function extract(start, end) {
  const a = html.indexOf(start);
  const b = a < 0 ? -1 : html.indexOf(end, a);
  if (a < 0 || b < 0) throw new Error('Function boundaries changed: ' + start);
  return html.slice(a, b);
}
let functionTests = 0;
function test(name, fn) {
  try { fn(); functionTests++; }
  catch (error) { errors.push(name + ': ' + error.message); }
}
try {
  const inspect = runInNewContext(extract('function inspect(raw)', 'const urlInput=') + ';inspect', { URL });
  test('Link inspector: host', () => assert.equal(inspect('https://example.org/').host, 'example.org'));
  test('Link inspector: custom port', () => assert.equal(inspect('https://example.org:8443/').port, '8443'));
  test('Link inspector: unsupported protocol', () => assert.throws(() => inspect('javascript:alert(1)')));
  test('Link inspector: credentials flag', () => assert.ok(inspect('https://user@example.org/').flags.length));
  test('Link inspector: edge whitespace', () => assert.ok(inspect(' https://example.org/ ').flags.length));
} catch (error) { errors.push('URL inspector setup: ' + error.message); }
try {
  const clean = runInNewContext(extract("const known=new Set(['fbclid'", 'let revision=') + ';cleanAddress', { URL });
  test('Privacy cleaner: keep query and fragment', () => assert.equal(clean('https://example.org/?utm_source=x&id=2#part').address, 'https://example.org/?id=2#part'));
  test('Privacy cleaner: preserve original encoding', () => assert.equal(clean('https://EXAMPLE.org:443/p%2f?q=a%20b&utm_source=x#x').address, 'https://EXAMPLE.org:443/p%2f?q=a%20b#x'));
  test('Privacy cleaner: encoded protected key', () => assert.equal(clean('https://example.org/?%74oken=x&utm_source=x').blocked, true));
  test('Privacy cleaner: malformed parameter', () => assert.equal(clean('https://example.org/?%ZZ=x&utm_source=x').blocked, true));
  test('Privacy cleaner: fragment unchanged', () => assert.equal(clean('https://example.org/#utm_source=x').address, 'https://example.org/#utm_source=x'));
  test('Privacy cleaner: all tracking removed', () => assert.equal(clean('https://example.org/?utm_source=x&gclid=y').address, 'https://example.org/'));
  test('Privacy cleaner: preserve empty query pieces', () => assert.equal(clean('https://example.org/?a=1&&utm_source=x&b=2').address, 'https://example.org/?a=1&&b=2'));
  test('Privacy cleaner: credentials rejected', () => assert.throws(() => clean('https://user:pass@example.org/')));
} catch (error) { errors.push('Privacy cleaner setup: ' + error.message); }
try {
  const generate = runInNewContext(extract('const alphabet=', 'let passwordRevision=') + ';generate', { crypto: webcrypto });
  for (const n of [16, 24, 32, 64]) {
    test('Password generator: length ' + n, () => {
      const value = generate(n);
      assert.equal(value.length, n);
      assert.match(value, /^[A-Za-z0-9!@#$%&*+\-_=?]+$/);
    });
  }
  test('Password generator: lower bound', () => assert.throws(() => generate(15)));
  test('Password generator: upper bound', () => assert.throws(() => generate(65)));
} catch (error) { errors.push('Password generator setup: ' + error.message); }


// Minimal DOM doubles for interaction-state tests (not a browser/layout test).
function fakeNode() {
  return {
    children: [], hidden: false, disabled: false, checked: false,
    textContent: '', style: {}, attributes: {}, events: {},
    append(...items) { this.children.push(...items); },
    replaceChildren(...items) { this.children = items; },
    querySelectorAll() { return this.children; },
    setAttribute(key, value) { this.attributes[key] = value; },
    addEventListener(key, fn) { this.events[key] = fn; },
    focus() {}
  };
}
function fakePage() {
  const nodes = new Map();
  const $ = id => {
    if (!nodes.has(id)) nodes.set(id, fakeNode());
    return nodes.get(id);
  };
  return { $, document: { getElementById: $, createElement: fakeNode, createTextNode: value => value } };
}
try {
  const { $, document } = fakePage();
  runInNewContext(extract('const quiz=', '})();'), { $, document });
  const e = id => $('ca-' + id);
  test('Cyber Academy: initial progress', () => {
    assert.equal(e('progress').max, 10);
    assert.ok(e('next').disabled);
  });
  const solutions = [1, 0, 1, 0, 0, 1, 0, 1, 0, 1];
  for (let i = 0; i < solutions.length; i++) {
    const option = e('options').children[i === 0 || i === 4 ? 1 - solutions[i] : solutions[i]];
    option.onclick();
    option.onclick(); // double activation must not count twice
    e('next').onclick();
  }
  test('Cyber Academy: correct final score', () => assert.equal(e('question').textContent, 'Ergebnis: 8 von 10'));
  test('Cyber Academy: review mistakes only', () => assert.equal(e('review').children[1].children.length, 2));
  e('retry').onclick();
  test('Cyber Academy: targeted repeat', () => {
    assert.equal(e('progress').max, 2);
    assert.equal(e('progress').value, 0);
  });
  e('options').children[1].onclick(); e('next').onclick();
  e('options').children[0].onclick(); e('next').onclick();
  test('Cyber Academy: completed repeat', () => {
    assert.equal(e('question').textContent, 'Ergebnis: 2 von 2');
    assert.ok(e('retry').hidden);
  });
  e('restart').onclick();
  test('Cyber Academy: restart all', () => {
    assert.equal(e('progress').max, 10);
    assert.equal(e('progress').value, 0);
  });
} catch (error) { errors.push('Cyber Academy setup: ' + error.message); }
try {
  const { $, document } = fakePage();
  runInNewContext(extract('const qs=', '})();'), { $, document });
  const e = id => $('cy-' + id);
  test('Phishing Academy: initial progress', () => assert.ok(e('next').disabled));
  e('risk').onclick(); e('risk').onclick();
  test('Phishing Academy: duplicate answer ignored', () => assert.equal(e('progress').value, 1));
  e('next').onclick(); e('risk').onclick(); e('next').onclick();
  e('risk').onclick(); e('next').onclick(); e('risk').onclick(); e('next').onclick();
  test('Phishing Academy: final score', () => assert.equal(e('question').textContent, 'Dein Ergebnis: 3 von 4'));
  test('Phishing Academy: one mistake in review', () => assert.equal(e('review').children[1].children.length, 1));
  e('restart').onclick();
  test('Phishing Academy: restart', () => assert.equal(e('progress').value, 0));
} catch (error) { errors.push('Phishing Academy setup: ' + error.message); }
try {
  const { $, document } = fakePage();
  const choices = Array.from({ length: 6 }, () => fakeNode());
  $('incident-console').children = choices;
  for (const id of ['guide-phone', 'guide-fraud', 'guide-power']) {
    const article = new RegExp('<article id="' + id + '"[\\s\\S]*?<\\/article>').exec(markup)?.[0] ?? '';
    $('' + id).children = [...article.matchAll(/<li>([\s\S]*?)<\/li>/g)]
      .map(m => ({ textContent: m[1] }));
  }
  const source = extract("const root=document.getElementById('incident-console')", '})();');
  runInNewContext('(()=>{' + source + '})()', { document });
  const e = id => $('ic-' + id);
  test('Incident Console: initial steps', () => assert.equal(e('steps').children.length, 3));
  const mark = () => {
    const box = e('steps').children[0].children[0];
    box.checked = true;
    box.events.change();
  };
  mark();
  test('Incident Console: progress updated', () => assert.equal(e('count').textContent, '1 von 3 Schritten markiert'));
  choices[3].events.click();
  test('Incident Console: five guide steps', () => assert.equal(e('steps').children.length, 5));
  mark(); choices[0].events.click();
  test('Incident Console: separate state', () => assert.equal(e('count').textContent, '1 von 3 Schritten markiert'));
  e('reset').events.click(); choices[3].events.click();
  test('Incident Console: reset affects only selected scenario', () => assert.equal(e('count').textContent, '1 von 5 Schritten markiert'));
  e('reset').events.click();
  test('Incident Console: reset completed', () => assert.ok(e('reset').disabled));
} catch (error) { errors.push('Incident Console setup: ' + error.message); }


// Deterministic timer and image doubles: no real DWD connection.
try {
  const { $, document } = fakePage();
  let now = 1000000, sequence = 0;
  const timers = new Map(), images = [], handlers = {};
  const setTimer = (fn, delay) => {
    timers.set(++sequence, { fn, at: now + delay });
    return sequence;
  };
  const clearTimer = id => timers.delete(id);
  function advance(ms) {
    const end = now + ms;
    for (let i = 0; i < 1000; i++) {
      const entry = [...timers].sort((a, b) => a[1].at - b[1].at)[0];
      if (!entry || entry[1].at > end) { now = end; return; }
      now = entry[1].at;
      timers.delete(entry[0]);
      entry[1].fn();
    }
    throw new Error('Unexpected timer loop');
  }
  class FakeDate extends Date { static now() { return now; } }
  document.hidden = false;
  document.addEventListener = (name, fn) => { handlers[name] = fn; };
  document.createElement = () => {
    const image = fakeNode();
    image.removeAttribute = key => { delete image[key]; };
    images.push(image);
    return image;
  };
  const e = id => $('weather-' + id);
  e('image-slot').hidden = true;
  runInNewContext(extract("const slot=document.getElementById('weather-image-slot')", '})();'), {
    document, Date: FakeDate, setTimeout: setTimer, clearTimeout: clearTimer
  });
  test('Weather radar: no initial request', () => assert.equal(images.length, 0));
  advance(600000);
  test('Weather radar: no idle polling', () => assert.equal(images.length, 0));
  e('load').onclick();
  test('Weather radar: load state', () => assert.ok(e('load').disabled));
  images[0].onload();
  test('Weather radar: successful response', () => {
    assert.equal(e('image-slot').hidden, false);
    assert.equal(e('load').disabled, false);
  });
  e('auto').checked = true;
  e('auto').onchange();
  document.hidden = true; handlers.visibilitychange();
  advance(200000);
  document.hidden = false; handlers.visibilitychange();
  test('Weather radar: no early refresh on return', () => assert.equal(images.length, 1));
  advance(100000);
  test('Weather radar: scheduled refresh', () => assert.equal(images.length, 2));
  advance(15000);
  test('Weather radar: timeout', () => {
    assert.equal(e('load').disabled, false);
    assert.equal(e('image-slot').hidden, true);
    assert.match(e('status').textContent, /Zeitüberschreitung/);
  });
  e('stop').onclick(); advance(600000);
  test('Weather radar: stop cancels timer', () => assert.equal(images.length, 2));
  e('load').onclick(); images[2].onload(); advance(360000);
  test('Weather radar: stale image removed', () => {
    assert.equal(e('image-slot').hidden, true);
    assert.equal(e('image-slot').children.length, 0);
  });
  e('load').onclick(); const late = images[3].onload; e('stop').onclick(); late();
  test('Weather radar: stale callback ignored after stop', () => {
    assert.equal(e('image-slot').hidden, true);
    assert.match(e('status').textContent, /geschlossen/);
  });
  e('load').onclick(); images[4].onerror();
  test('Weather radar: network error', () => {
    assert.equal(e('load').disabled, false);
    assert.equal(e('image-slot').hidden, true);
    assert.match(e('status').textContent, /fehlgeschlagen/);
  });
} catch (error) { errors.push('Weather radar setup: ' + error.message); }


// Search filtering tests using the actual rendered directory and link entries.
function searchLink(href, text, group) {
  return Object.assign(fakeNode(), {
    href, textContent: text, dataset: { coverageGroup: group },
    getAttribute(name) { return name === 'href' ? href : null; },
    click() { this.clicked = true; }
  });
}
try {
  const { $, document } = fakePage();
  const entries = [...directory.matchAll(/<article><small>([^<]+)<\/small><h3>([^<]+)<\/h3><a href="([^"]+)"/g)];
  const cards = entries.map(([, region, name, href]) => Object.assign(fakeNode(), {
    region, name, querySelector(selector) {
      return selector === 'small' ? { textContent: region } :
        selector === 'h3' ? { textContent: name } : { href };
    }
  }));
  document.querySelectorAll = () => cards;
  $('q').value = ''; $('region').value = '';
  runInNewContext(extract("const q=document.getElementById('q')", ';(()=>{const data='), { document });
  const search = value => { $('q').value = value; $('q').events.input(); };
  const found = () => cards.filter(card => !card.hidden);
  test('Directory: initial sources', () => assert.equal(found().length, 18));
  for (const [query, region] of [['RLP','Rheinland-Pfalz'], ['NRW','Nordrhein-Westfalen'], ['BW','Baden-Württemberg'], ['MV','Mecklenburg-Vorpommern'], ['Thueringen','Thüringen'], ['Baden Wuerttemberg','Baden-Württemberg']]) {
    test('Directory: ' + query, () => {
      search(query);
      assert.equal(found().length, 1);
      assert.equal(found()[0].region, region);
    });
  }
  test('Directory: federal agency acronym', () => {
    search('BKA'); assert.equal(found().length, 1); assert.equal(found()[0].name, 'Bundeskriminalamt');
  });
  test('Directory: combined region constraint', () => {
    $('region').value = 'Bayern'; $('region').events.change();
    assert.equal(found().length, 0); assert.equal($('empty').hidden, false);
  });
  test('Directory: reset', () => {
    $('reset').events.click();
    assert.equal(found().length, 18); assert.equal($('region').value, '');
  });
} catch (error) { errors.push('Directory setup: ' + error.message); }
try {
  const { $, document } = fakePage();
  const links = [...tools.matchAll(/<a href="([^"]+)" data-coverage-group="([^"]+)">([^<]+)/g)]
    .map(([, href, group, label]) => searchLink(href, label, group));
  $('tool-links').children = links;
  $('tool-filter').value = ''; $('tool-category').value = '';
  runInNewContext(extract("const $=id=>document.getElementById(id),links=[...$('tool-links')", "$('offline-save').onclick"), { document });
  const search = value => { $('tool-filter').value = value; $('tool-filter').events.input(); };
  const found = () => links.filter(link => !link.hidden);
  test('Toolkit: initial entries', () => assert.equal(found().length, 15));
  test('Toolkit: category filter', () => {
    $('tool-category').value = 'devices'; $('tool-category').events.change();
    assert.equal(found().length, 3);
  });
  test('Toolkit: combined category and synonym', () => {
    search('Backup'); assert.equal(found().length, 1); assert.equal(found()[0].href, '#backup-guardian');
  });
  test('Toolkit: empty result', () => { search('SHA 256'); assert.equal(found().length, 0); assert.equal($('tool-empty').hidden, false); });
  test('Toolkit: reset and hash search', () => {
    $('tool-reset').events.click(); search('SHA 256');
    assert.equal(found().length, 1); assert.equal(found()[0].href, '#integrity-lab');
  });
  test('Toolkit: enter opens single result', () => {
    $('tool-filter').events.keydown({ key:'Enter', preventDefault(){} });
    assert.ok(found()[0].clicked);
  });
} catch (error) { errors.push('Toolkit setup: ' + error.message); }
try {
  const { $, document } = fakePage();
  const command = /<div id="cmd-results"[\s\S]*?<\/div>/.exec(markup)?.[0] ?? '';
  const links = [...command.matchAll(/<a href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/g)]
    .map(([, href, label]) => searchLink(href, label.replace(/<[^>]+>/g, ' ')));
  $('cmd-results').children = links;
  $('cmd-query').value = '';
  document.addEventListener = () => {};
  runInNewContext(extract("const $=id=>document.getElementById(id),input=$('cmd-query')", '})();'), { document });
  const found = () => links.filter(link => !link.hidden);
  const search = value => { $('cmd-query').value = value; $('cmd-query').events.input(); };
  test('Command search: initial six', () => assert.equal(found().length, 6));
  test('Command search: expand', () => { $('cmd-more').onclick(); assert.equal(found().length, 25); });
  test('Command search: singular label', () => {
    search('Polizeipresse'); assert.equal(found().length, 1); assert.equal($('cmd-status').textContent, '1 passender Schnellzugriff');
  });
  test('Command search: aliases', () => { search('Polizeimeldungen'); assert.equal(found()[0].href, '#news'); });
  test('Command search: empty result', () => { search('xyz123'); assert.equal(found().length, 0); assert.equal($('cmd-empty').hidden, false); });
  test('Command search: clear', () => { $('cmd-clear').events.click(); assert.equal(found().length, 25); });
} catch (error) { errors.push('Command search setup: ' + error.message); }


try {
  const source = extract("const $=id=>document.getElementById(id),items=[...document.querySelectorAll('[data-sd]')]", 'const quiz=');
  const key = 'molitor-safety-dashboard-v1';
  function dashboard(seed = null, failWrite = false, failErase = false) {
    const { $, document } = fakePage();
    const data = new Map(seed === null ? [] : [[key, seed]]);
    let writes = 0;
    const items = [...markup.matchAll(/data-sd="([^"]+)"/g)].map(([, id]) =>
      Object.assign(fakeNode(), { dataset: { sd: id } }));
    document.querySelectorAll = () => items;
    const localStorage = {
      getItem(k) { return data.get(k) ?? null; },
      setItem(k, v) {
        if (failWrite) throw new Error('Blocked');
        writes++;
        data.set(k, v);
      },
      removeItem(k) {
        if (failErase) throw new Error('Blocked');
        data.delete(k);
      }
    };
    runInNewContext(source, { document, localStorage });
    return { $, items, data, writes: () => writes };
  }
  const d = dashboard();
  const e = id => d.$('sd-' + id);
  test('Safety dashboard: six initial tasks', () => {
    assert.equal(e('progress').max, 6);
    assert.equal(e('progress').value, 0);
    assert.equal(e('next-links').children.length, 6);
  });
  d.items[0].checked = true; d.items[0].events.change();
  test('Safety dashboard: progress and suggestions update', () => {
    assert.equal(e('progress').value, 1);
    assert.equal(e('next-links').children.length, 5);
  });
  test('Safety dashboard: no storage without consent', () => {
    assert.equal(d.writes(), 0);
    assert.equal(d.data.has(key), false);
  });
  e('remember').checked = true; e('remember').onchange();
  test('Safety dashboard: opt-in stores task IDs only', () => {
    assert.deepEqual(JSON.parse(d.data.get(key)), ['updates']);
  });
  d.items[1].checked = true; d.items[1].events.change();
  test('Safety dashboard: opted-in changes stored', () => {
    assert.deepEqual(JSON.parse(d.data.get(key)), ['updates', 'password']);
  });
  const restored = dashboard(d.data.get(key));
  test('Safety dashboard: persisted state restored', () => {
    assert.equal(restored.$('sd-progress').value, 2);
    assert.equal(restored.$('sd-remember').checked, true);
  });
  e('remember').checked = false; e('remember').onchange();
  test('Safety dashboard: opt-out erases persisted data', () => {
    assert.equal(d.data.has(key), false);
    assert.equal(e('progress').value, 2);
  });
  e('reset').onclick();
  test('Safety dashboard: reset clears progress', () => {
    assert.equal(e('progress').value, 0);
    assert.equal(e('next-links').children.length, 6);
    assert.equal(e('remember').checked, false);
  });
  const blocked = dashboard(null, true);
  blocked.$('sd-remember').checked = true; blocked.$('sd-remember').onchange();
  test('Safety dashboard: write failure disables persistence', () => {
    assert.equal(blocked.$('sd-remember').checked, false);
    assert.match(blocked.$('sd-status').textContent, /nicht verfügbar/);
  });
  const unavailable = dashboard('["updates"]', false, true);
  unavailable.$('sd-reset').onclick();
  test('Safety dashboard: erase failure disclosed', () => {
    assert.match(unavailable.$('sd-status').textContent, /Lokale Kopie möglicherweise vorhanden/);
    assert.equal(unavailable.$('sd-progress').value, 0);
  });
  const invalid = dashboard('{invalid');
  test('Safety dashboard: invalid stored state ignored', () => {
    assert.equal(invalid.$('sd-progress').value, 0);
    assert.equal(invalid.$('sd-remember').checked, false);
  });
} catch (error) { errors.push('Safety dashboard setup: ' + error.message); }


try {
  const source = extract("let fingerprint='',generation=0;", "$('pi-check').onclick");
  const { $ } = fakePage();
  const file = $('fp-file'), expected = $('fp-expected');
  file.files = []; expected.value = '';
  let resolveCopy, copied;
  const navigator = { clipboard: { writeText(value) {
    copied = value;
    return new Promise(resolve => { resolveCopy = resolve; });
  } } };
  runInNewContext(source, { $, crypto: webcrypto, navigator });
  const e = id => $('fp-' + id);
  test('File fingerprint: no file', () => assert.ok(e('calc').disabled));
  file.files = [{ name: 'too-large.bin', size: 65 * 1024 * 1024 }];
  file.onchange();
  test('File fingerprint: oversized file rejected', () => assert.ok(e('calc').disabled));
  const abc = 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad';
  file.files = [{ name: 'abc.txt', size: 3, arrayBuffer: async () => Uint8Array.of(97, 98, 99).buffer }];
  file.onchange();
  await e('calc').onclick();
  test('File fingerprint: known SHA-256 vector', () => assert.equal(e('output').value, abc));
  test('File fingerprint: absent reference', () => assert.ok(e('compare').disabled));
  expected.value = 'invalid'; expected.events.input();
  test('File fingerprint: invalid reference', () => {
    assert.ok(e('compare').disabled);
    assert.equal(expected.attributes['aria-invalid'], 'true');
  });
  expected.value = abc.toUpperCase(); expected.events.input(); e('compare').onclick();
  test('File fingerprint: uppercase reference matches', () => assert.match(e('status').textContent, /^Prüfsummen stimmen überein/));
  expected.value = '0'.repeat(64); expected.events.input(); e('compare').onclick();
  test('File fingerprint: mismatch', () => assert.match(e('status').textContent, /stimmen nicht überein/));
  const pendingCopy = e('copy').onclick();
  file.files = []; file.onchange(); resolveCopy(); await pendingCopy;
  test('File fingerprint: stale clipboard completion ignored', () => {
    assert.equal(copied, abc);
    assert.equal(e('status').textContent, '');
    assert.equal(e('output').value, '');
  });
  let releaseRead;
  file.files = [{ name: 'delayed.txt', size: 3, arrayBuffer: () => new Promise(resolve => { releaseRead = resolve; }) }];
  file.onchange();
  const delayedHash = e('calc').onclick();
  file.files = []; file.onchange();
  releaseRead(Uint8Array.of(97, 98, 99).buffer); await delayedHash;
  test('File fingerprint: stale file read ignored', () => {
    assert.equal(e('output').value, '');
    assert.ok(e('copy').disabled);
  });
  file.files = [{ name: 'empty.txt', size: 0, arrayBuffer: async () => new ArrayBuffer(0) }];
  file.onchange(); await e('calc').onclick();
  test('File fingerprint: empty file SHA-256', () =>
    assert.equal(e('output').value, 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'));
  file.files = [{ name: 'unreadable.txt', size: 3, arrayBuffer: async () => { throw new Error('Read failed'); } }];
  file.onchange(); await e('calc').onclick();
  test('File fingerprint: file read failure', () => {
    assert.match(e('status').textContent, /fehlgeschlagen/);
    assert.equal(e('output').value, '');
    assert.equal(e('calc').disabled, false);
  });
} catch (error) { errors.push('File fingerprint setup: ' + error.message); }


try {
  const { document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statRecords, statCSV, statChange } = runInNewContext(source + ';({statRecords,statCSV,statChange})', { document });
  test('Regional statistics: all 85 records', () => assert.equal(statRecords('', 2025, true).length, 85));
  test('Regional statistics: 17 records by year', () => {
    const rows = statRecords('', 2025);
    assert.equal(rows.length, 17);
    assert.ok(rows.every(r => r[1] === 2025));
  });
  test('Regional statistics: five years by region', () => {
    const rows = statRecords('Rheinland-Pfalz', 2025);
    assert.equal(rows.length, 5);
    assert.equal(rows[4][2], 5427);
  });
  test('Regional statistics: national rate change', () => {
    const result = statChange('', 2025);
    assert.equal(result.delta, -404);
    assert.equal(result.previousYear, 2024);
  });
  test('Regional statistics: no earlier year', () => assert.equal(statChange('', 2000), null));
  test('Regional statistics: regional rate change', () => assert.equal(statChange('Rheinland-Pfalz', 2025).delta, -376));
  test('Regional statistics: export contains provenance', () => {
    const csv = statCSV(statRecords('Rheinland-Pfalz', 2025));
    assert.equal(csv.charCodeAt(0), 0xFEFF);
    assert.equal(csv.trim().split('\r\n').length, 6);
    assert.equal(csv.includes('"Rheinland-Pfalz";"2025";"5427"'), true);
    assert.match(csv, /statistikportal\.de/);
    assert.match(csv, /2026-12-04/);
  });
} catch (error) { errors.push('Regional statistics setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  document.createElementNS = (_, tag) => Object.assign(fakeNode(), { tag });
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statRecords, statTrendPoints, renderTrend } = runInNewContext(source + ';({statRecords,statTrendPoints,renderTrend})', { document });
  const records = statRecords('Rheinland-Pfalz', 2025);
  const points = statTrendPoints(records);
  test('Regional trend: all five points', () => assert.equal(points.length, 5));
  test('Regional trend: proportional time spacing', () => {
    assert.equal(points[0].x, 64);
    assert.equal(points[4].x, 582);
    assert.ok(Math.abs((points[1].x - points[0].x) / (points[4].x - points[3].x) - 15) < 1e-9);
  });
  test('Regional trend: zero-based ordinate', () => {
    const endpoints = statTrendPoints([['X', 2000, 0], ['X', 2025, 18000]]);
    assert.equal(endpoints[0].y, 182);
    assert.equal(endpoints[1].y, 28);
  });
  renderTrend('Rheinland-Pfalz', records);
  test('Regional trend: graphic rendered', () => {
    const svg = $('stat-trend-svg');
    assert.equal($('stat-trend').hidden, false);
    assert.equal(svg.children.filter(node => node.tag === 'circle').length, 5);
    assert.equal(svg.children.filter(node => node.tag === 'polyline').length, 1);
  });
  renderTrend('', []);
  test('Regional trend: hidden for all-state view', () => {
    assert.equal($('stat-trend').hidden, true);
    assert.equal($('stat-trend-svg').children.length, 0);
  });
} catch (error) { errors.push('Regional trend setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  document.createElementNS = (_, tag) => Object.assign(fakeNode(), { tag });
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statRecords, statCompareRecords, renderTrend } = runInNewContext(source + ';({statRecords,statCompareRecords,renderTrend})', { document });
  test('Regional comparison: both series exported', () => {
    const rows = statCompareRecords('Rheinland-Pfalz', 2025, true);
    assert.equal(rows.length, 10);
    assert.equal(rows.filter(r => r[0] === 'Deutschland').length, 5);
  });
  test('Regional comparison: no duplicate national series', () => assert.equal(statCompareRecords('Deutschland', 2025, true).length, 5));
  test('Regional comparison: disabled comparison exports selection', () => assert.equal(statCompareRecords('Rheinland-Pfalz', 2025, false).length, 5));
  renderTrend('Rheinland-Pfalz', statRecords('Rheinland-Pfalz', 2025), true);
  test('Regional comparison: two lines and ten points', () => {
    const svg = $('stat-trend-svg');
    assert.equal(svg.children.filter(node => node.tag === 'polyline').length, 2);
    assert.equal(svg.children.filter(node => node.tag === 'circle').length, 10);
    assert.equal($('stat-trend-legend').children.length, 2);
    assert.match($('stat-trend-national').textContent, /2025: 6\.591/);
  });
  renderTrend('Deutschland', statRecords('Deutschland', 2025), true);
  test('Regional comparison: benchmark omitted for Germany', () => {
    assert.equal($('stat-trend-svg').children.filter(node => node.tag === 'polyline').length, 1);
    assert.equal($('stat-trend-national').hidden, true);
  });
} catch (error) { errors.push('Regional comparison setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  document.createElementNS = (_, tag) => Object.assign(fakeNode(), { tag });
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statRecords, statComparisonRegion, statCompareRecords, renderTrend } = runInNewContext(source + ';({statRecords,statComparisonRegion,statCompareRecords,renderTrend})', { document });
  test('Regional comparison: arbitrary state pair', () => {
    const rows = statCompareRecords('Rheinland-Pfalz', 2025, 'Bayern');
    assert.equal(rows.length, 10);
    assert.equal(rows.filter(r => r[0] === 'Bayern').length, 5);
  });
  test('Regional comparison: Germany can be primary', () => assert.equal(statCompareRecords('Deutschland', 2025, 'Berlin').length, 10));
  test('Regional comparison: same or unknown target rejected', () => {
    assert.equal(statComparisonRegion('Bayern', 'Bayern'), '');
    assert.equal(statComparisonRegion('Bayern', 'Unknown'), '');
    assert.equal(statComparisonRegion('', 'Bayern'), '');
  });
  renderTrend('Rheinland-Pfalz', statRecords('Rheinland-Pfalz', 2025), 'Bayern');
  test('Regional comparison: secondary region plotted', () => {
    assert.equal($('stat-trend-svg').children.filter(node => node.tag === 'polyline').length, 2);
    assert.match($('stat-trend-title').textContent, /Rheinland-Pfalz \/ Bayern/);
    assert.match($('stat-trend-national').textContent, /2025: 4\.371/);
  });
} catch (error) { errors.push('Regional pair comparison setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statPairRows, renderPairTable } = runInNewContext(source + ';({statPairRows,renderPairTable})', { document });
  const rows = statPairRows('Rheinland-Pfalz', 'Bayern');
  test('Regional comparison table: five years', () => assert.equal(rows.length, 5));
  test('Regional comparison table: exact 2025 difference', () => {
    assert.equal(rows[4].primary, 5427);
    assert.equal(rows[4].secondary, 4371);
    assert.equal(rows[4].difference, 1056);
  });
  test('Regional comparison table: reverse difference', () => assert.equal(statPairRows('Bayern', 'Rheinland-Pfalz')[4].difference, -1056));
  renderPairTable('Rheinland-Pfalz', 'Bayern');
  test('Regional comparison table: accessible rows and headers', () => {
    assert.equal($('stat-pair-primary').textContent, 'Rheinland-Pfalz');
    assert.equal($('stat-pair-secondary').textContent, 'Bayern');
    const body = $('stat-pair-rows');
    assert.equal(body.children.length, 5);
    assert.equal(body.children[4].children[0].attributes.scope, 'row');
    assert.equal(body.children[4].children[3].textContent, '+1.056');
  });
  renderPairTable('Bayern', 'Bayern');
  test('Regional comparison table: clears duplicate selection', () => {
    assert.equal($('stat-pair-table').hidden, true);
    assert.equal($('stat-pair-rows').children.length, 0);
  });
} catch (error) { errors.push('Regional comparison table setup: ' + error.message); }


try {
  const { document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statPairCSV } = runInNewContext(source + ';({statPairCSV})', { document });
  const csv = statPairCSV('Rheinland-Pfalz', 'Bayern');
  test('Regional pair export: UTF-8 BOM and five records', () => {
    assert.equal(csv.charCodeAt(0), 0xFEFF);
    assert.equal(csv.trim().split('\r\n').length, 6);
  });
  test('Regional pair export: exact difference and ordering', () =>
    assert.match(csv, /"2025";"Rheinland-Pfalz";"5427";"Bayern";"4371";"1056"/));
  test('Regional pair export: reversed difference', () =>
    assert.match(statPairCSV('Bayern', 'Rheinland-Pfalz'), /"2025";"Bayern";"4371";"Rheinland-Pfalz";"5427";"-1056"/));
  test('Regional pair export: source provenance', () => {
    assert.match(csv, /statistikportal\.de/);
    assert.match(csv, /2026-12-04/);
  });
  test('Regional pair export: invalid comparison rejected', () => {
    assert.equal(statPairCSV('Bayern', 'Bayern'), '');
    assert.equal(statPairCSV('Bayern', ''), '');
  });
} catch (error) { errors.push('Regional pair export setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  const definitions = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const handler = extract("document.getElementById('stat-preview-pair').onclick=", ';render()})();');
  $('stat-land').value = 'Rheinland-Pfalz';
  $('stat-compare-germany').checked = true;
  $('stat-compare-region').value = 'Bayern';
  $('stat-pair-preview').hidden = true;
  runInNewContext(definitions + ';' + handler, { document });
  $('stat-preview-pair').onclick();
  test('Regional CSV preview: opens with copyable data', () => {
    assert.equal($('stat-pair-preview').hidden, false);
    assert.equal($('stat-preview-pair').attributes['aria-expanded'], 'true');
    assert.match($('stat-pair-text').value, /"2025";"Rheinland-Pfalz";"5427";"Bayern";"4371";"1056"/);
    assert.notEqual($('stat-pair-text').value.charCodeAt(0), 0xFEFF);
  });
  $('stat-preview-pair').onclick();
  test('Regional CSV preview: clears on collapse', () => {
    assert.equal($('stat-pair-preview').hidden, true);
    assert.equal($('stat-pair-text').value, '');
  });
} catch (error) { errors.push('Regional CSV preview setup: ' + error.message); }


try {
  const { document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statRecords, statCSV } = runInNewContext(source + ';({statRecords,statCSV})', { document });
  const staticCSV = readFileSync(resolve(dirname(file), 'regional-statistik.csv'), 'utf8');
  test('Static regional CSV: identical to verified dynamic dataset', () => assert.equal(staticCSV, statCSV(statRecords('', 2025, true))));
  test('Static regional CSV: direct download link present', () => assert.match(markup, /href="regional-statistik\.csv" download/));
} catch (error) { errors.push('Static regional CSV setup: ' + error.message); }


try {
  const { document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statRecords } = runInNewContext(source + ';({statRecords})', { document });
  const json = JSON.parse(readFileSync(resolve(dirname(file), 'regional-statistik.json'), 'utf8'));
  const expected = statRecords('', 2025, true).map(r => ({ region: r[0], year: r[1], rate_per_100000: r[2] }));
  test('Static regional JSON: exact data parity', () => assert.equal(JSON.stringify(json.records), JSON.stringify(expected)));
  test('Static regional JSON: metadata and source', () => {
    assert.equal(json.schema_version, '1.0');
    assert.equal(json.source.verified_on, '2026-12-04');
    assert.match(json.source.url, /statistikportal\.de/);
    assert.equal(new Set(json.records.map(r => r.region)).size, 17);
  });
  test('Static regional JSON: direct download link', () => assert.match(markup, /href="regional-statistik\.json" download/));
} catch (error) { errors.push('Static regional JSON setup: ' + error.message); }


try {
  const dir = dirname(file);
  const manifest = JSON.parse(readFileSync(resolve(dir, 'regional-statistik-manifest.json'), 'utf8'));
  test('Regional manifest: expected filenames and algorithm', () => {
    assert.equal(manifest.algorithm, 'SHA-256');
    assert.equal(manifest.data_version, '2026-12-04');
    assert.deepEqual(manifest.files.map(entry => entry.file), ['regional-statistik.csv', 'regional-statistik.json']);
  });
  for (const entry of manifest.files) {
    test('Regional manifest: ' + entry.file + ' byte integrity', () => {
      const bytes = readFileSync(resolve(dir, entry.file));
      assert.equal(bytes.length, entry.bytes);
      assert.equal(createHash('sha256').update(bytes).digest('hex'), entry.sha256);
    });
  }
  test('Regional manifest: direct download and integrity lab link', () => {
    assert.match(markup, /href="regional-statistik-manifest\.json" download/);
    assert.match(markup, /class="stat-integrity-note"[\s\S]*?href="#integrity-lab"/);
  });
} catch (error) { errors.push('Regional manifest setup: ' + error.message); }


try {
  const manifest = JSON.parse(readFileSync(resolve(dirname(file), 'regional-statistik-manifest.json'), 'utf8'));
  const references = [...markup.matchAll(/data-stat-ref="([^"]+)" data-stat-hash="([a-f0-9]{64})"/g)];
  test('Dataset reference shortcuts: exact manifest hashes', () => {
    assert.deepEqual(references.map(m => [m[1], m[2]]), manifest.files.map(f => [f.file, f.sha256]));
  });
  const { $, document } = fakePage();
  const input = $('fp-expected');
  let eventType, scrolled = false, focused = false;
  input.dispatchEvent = e => { eventType = e.type; };
  input.focus = () => { focused = true; };
  $('integrity-lab').scrollIntoView = () => { scrolled = true; };
  const useRef = runInNewContext(extract('function statUseReference(button)', "document.querySelectorAll('[data-stat-ref]')") + ';statUseReference', { document, Event });
  useRef({ dataset: { statHash: references[0][2] } });
  test('Dataset reference shortcuts: populate inspector and dispatch input', () => {
    assert.equal(input.value, references[0][2]);
    assert.equal(eventType, 'input');
    assert.equal(scrolled, true);
    assert.equal(focused, true);
  });
} catch (error) { errors.push('Dataset reference shortcut setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statAllChanges, renderAllChanges } = runInNewContext(source + ';({statAllChanges,renderAllChanges})', { document });
  const rows = statAllChanges(2025);
  test('All-region change: 17 entries in source order', () => {
    assert.equal(rows.length, 17);
    assert.equal(rows[0].region, 'Baden-Württemberg');
    assert.equal(rows[16].region, 'Deutschland');
  });
  test('All-region change: exact national and state differences', () => {
    assert.equal(rows[16].difference, -404);
    assert.equal(rows.find(r => r.region === 'Rheinland-Pfalz').difference, -376);
  });
  test('All-region change: uses previous available year', () => {
    assert.equal(statAllChanges(2015)[0].previousYear, 2000);
    assert.equal(statAllChanges(2000).length, 0);
  });
  renderAllChanges('', 2025);
  test('All-region change: table rendering', () => {
    assert.equal($('stat-all-changes').hidden, false);
    assert.equal($('stat-all-change-rows').children.length, 17);
    assert.equal($('stat-all-previous').textContent, '2024');
  });
  renderAllChanges('Bayern', 2025);
  test('All-region change: hides in single-region view', () => {
    assert.equal($('stat-all-changes').hidden, true);
    assert.equal($('stat-all-change-rows').children.length, 0);
  });
} catch (error) { errors.push('All-region change setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statAllChanges, statBaselineYears, syncChangeBaseline, renderAllChanges } = runInNewContext(source + ';({statAllChanges,statBaselineYears,syncChangeBaseline,renderAllChanges})', { document });
  test('Regional baseline: all earlier available years', () =>
    assert.equal(JSON.stringify(statBaselineYears(2025)), JSON.stringify([2000,2015,2020,2024])));
  test('Regional baseline: long-term difference', () => {
    const de = statAllChanges(2025,2000).find(r => r.region === 'Deutschland');
    assert.equal(de.previous, 7625); assert.equal(de.current, 6591); assert.equal(de.difference, -1034);
  });
  test('Regional baseline: invalid or later baseline rejected', () => {
    assert.equal(statAllChanges(2025,2025).length, 0);
    assert.equal(statAllChanges(2024,2025).length, 0);
    assert.equal(statAllChanges(2025,2021).length, 0);
  });
  test('Regional baseline: initial default and retained selection', () => {
    $('stat-all-baseline').value = '';
    assert.equal(syncChangeBaseline('',2025),2024);
    $('stat-all-baseline').value = '2000';
    assert.equal(syncChangeBaseline('',2024),2000);
  });
  renderAllChanges('',2025,2000);
  test('Regional baseline: custom header and rows', () => {
    assert.equal($('stat-all-previous').textContent, '2000');
    assert.equal($('stat-all-change-rows').children.length, 17);
  });
} catch (error) { errors.push('Regional baseline setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statAllChanges, statChangesCSV, renderAllChanges } = runInNewContext(source + ';({statAllChanges,statChangesCSV,renderAllChanges})', { document });
  test('Regional changes: relative values use baseline denominator', () => {
    const de = statAllChanges(2025,2024).find(r => r.region === 'Deutschland');
    assert.ok(Math.abs(de.percent - (-404 / 6995 * 100)) < 1e-9);
  });
  $('stat-all-mode').value = 'relative'; renderAllChanges('',2025,2024);
  test('Regional changes: relative table mode', () => {
    assert.equal($('stat-all-diff-label').textContent, 'Änderung (%)');
    assert.equal($('stat-all-change-rows').children[16].children[3].textContent, '-5,8 %');
  });
  $('stat-all-mode').value = 'absolute'; renderAllChanges('',2025,2024);
  test('Regional changes: absolute table mode', () => {
    assert.equal($('stat-all-diff-label').textContent, 'Differenz');
    assert.equal($('stat-all-change-rows').children[16].children[3].textContent, '-404');
  });
  const csv = statChangesCSV(2025,2024);
  test('Regional changes export: 17 rows and both types of difference', () => {
    assert.equal(csv.trim().split('\r\n').length, 18);
    assert.match(csv, /"Deutschland";"2024";"2025";"6995";"6591";"-404";"-5,78"/);
    assert.match(csv, /statistikportal\.de/);
  });
  test('Regional changes export: invalid comparison rejected', () => assert.equal(statChangesCSV(2025,2025), ''));
} catch (error) { errors.push('Regional changes export setup: ' + error.message); }


try {
  const { $, document } = fakePage();
  const source = extract('const data=[["Baden-Württemberg"', 'function render(){const y=Number(year.value),selected=land.value;');
  const { statShareQuery, statParseShare, restoreStatShare } = runInNewContext(source + ';({statShareQuery,statParseShare,restoreStatShare})', {
    document, URLSearchParams, location: { search: '?statYear=2025&statRegion=Rheinland-Pfalz&statCompare=Bayern' }
  });
  test('Regional sharing: pair comparison round trip', () => {
    const state = statParseShare(statShareQuery({year:2025,region:'Baden-Württemberg',compare:'Bayern'}));
    assert.equal(state.region,'Baden-Württemberg');
    assert.equal(state.compare,'Bayern');
    assert.equal(state.year,2025);
  });
  test('Regional sharing: all-region baseline and mode round trip', () => {
    const state = statParseShare(statShareQuery({year:2025,region:'',baseline:2000,mode:'relative'}));
    assert.equal(state.baseline,2000);
    assert.equal(state.mode,'relative');
    assert.equal(state.region,'');
  });
  test('Regional sharing: invalid values safely ignored', () => {
    const state = statParseShare('?statYear=9999&statRegion=unknown&statCompare=Bayern&statBaseline=2025&statMode=wrong');
    assert.equal(state.year,2025);
    assert.equal(state.region,'');
    assert.equal(state.compare,'');
    assert.equal(state.baseline,null);
    assert.equal(state.mode,'absolute');
  });
  test('Regional sharing: no settings in unrelated query', () => assert.equal(statParseShare('?foo=bar'),null));
  restoreStatShare();
  test('Regional sharing: selected controls restored', () => {
    assert.equal($('stat-year').value,'2025');
    assert.equal($('stat-land').value,'Rheinland-Pfalz');
    assert.equal($('stat-compare-germany').checked,true);
    assert.equal($('stat-compare-region').value,'Bayern');
  });
} catch (error) { errors.push('Regional sharing setup: ' + error.message); }


try {
  const classNames = new Set();
  let printed = false;
  const body = { classList: { add: name => classNames.add(name), remove: name => classNames.delete(name) } };
  const source = extract('function printStatReport()', 'function statShareQuery(state)');
  const printReport = runInNewContext(source + ';printStatReport', {
    document: { body }, window: { print() { assert.ok(classNames.has('print-stat')); printed = true; } }
  });
  printReport();
  test('Regional print: print mode applied and cleared', () => {
    assert.equal(printed, true);
    assert.equal(classNames.has('print-stat'), false);
  });
  const failingPrint = runInNewContext(source + ';printStatReport', {
    document: { body }, window: { print() { throw new Error('Print unavailable'); } }
  });
  test('Regional print: clears print mode on failure', () => {
    assert.throws(() => failingPrint());
    assert.equal(classNames.has('print-stat'), false);
  });
  test('Regional print: dedicated report control', () => assert.match(markup, /id="stat-print" type="button"/));
} catch (error) { errors.push('Regional print setup: ' + error.message); }


try {
  const docs = readFileSync(resolve(dirname(file), 'daten.html'), 'utf8');
  test('Dataset documentation: linked from main page', () => assert.match(markup, /href="daten\.html"/));
  test('Dataset documentation: all static data files linked', () => {
    for (const filename of ['regional-statistik.csv','regional-statistik.json','regional-statistik-manifest.json']) assert.ok(docs.includes('href="' + filename + '"'));
  });
  test('Dataset documentation: no scripts, source and verified date', () => {
    assert.ok(!/<script\b/i.test(docs));
    assert.match(docs, /statistikportal\.de/);
    assert.match(docs, /04\.12\.2026/);
    assert.match(docs, /rate_per_100000/);
  });
  test('Dataset documentation: integrity values match manifest', () => {
    const manifest = JSON.parse(readFileSync(resolve(dirname(file), 'regional-statistik-manifest.json'), 'utf8'));
    for (const entry of manifest.files) assert.ok(docs.includes(entry.sha256));
  });
} catch (error) { errors.push('Dataset documentation setup: ' + error.message); }


try {
  const dir = dirname(file);
  const schema = JSON.parse(readFileSync(resolve(dir,'regional-statistik-schema.json'),'utf8'));
  const json = JSON.parse(readFileSync(resolve(dir,'regional-statistik.json'),'utf8'));
  const docs = readFileSync(resolve(dir,'daten.html'),'utf8');
  test('Dataset schema: required fields and version', () => {
    assert.equal(schema.properties.schema_version.const,json.schema_version);
    for (const key of schema.required) assert.ok(Object.hasOwn(json,key));
    assert.ok(docs.includes('href="regional-statistik-schema.json" download'));
  });
  test('Dataset schema: record types and supported regions', () => {
    const regions = schema.properties.records.items.properties.region.enum;
    assert.equal(regions.length,17);
    for (const row of json.records) {
      assert.ok(regions.includes(row.region));
      assert.ok(json.years.includes(row.year));
      assert.ok(Number.isInteger(row.rate_per_100000) && row.rate_per_100000 >= 0);
    }
  });
  test('Dataset schema: unique complete region-year coverage', () => {
    const keys = new Set(json.records.map(row=>row.region+'|'+row.year));
    assert.equal(keys.size,json.records.length);
    assert.equal(keys.size,17*json.years.length);
  });
} catch (error) { errors.push('Dataset schema setup: ' + error.message); }


test('Authority directory: all source check labels present', () => {
  assert.equal([...directory.matchAll(/class="source-check source-check-(?:unconfirmed|confirmed)"/g)].length,18);
  assert.equal([...directory.matchAll(/class="source-check source-check-confirmed"/g)].length,12);
  assert.equal([...directory.matchAll(/class="source-check source-check-unconfirmed"/g)].length,6);
});
test('Authority directory: confirmed canonical URLs and alternative link', () => {
  for (const url of ['https://bundespolizei.de/','https://www.polizei-nds.de/startseite/','https://www.polizei.sachsen.de/de/']) {
    assert.ok(directory.includes('href="' + url + '"'));
  }
  assert.match(directory,/class="source-fallback" href="https:\/\/www\.schleswig-holstein\.de\//);
});


try {
  const { $, document } = fakePage();
  const entries = [...directory.matchAll(/<article><small>([^<]+)<\/small><h3>([^<]+)<\/h3><a href="([^"]+)"[^>]*>[^<]+<\/a><span class="source-check source-check-(confirmed|unconfirmed)"/g)];
  const cards = entries.map(([, region, name, href, status]) => Object.assign(fakeNode(), {
    region, status, querySelector(selector) {
      if (selector === 'small') return { textContent: region };
      if (selector === 'h3') return { textContent: name };
      if (selector === '.source-check') return { classList: { contains: value => value === 'source-check-' + status } };
      return { href };
    }
  }));
  document.querySelectorAll = () => cards;
  $('q').value='';$('region').value='';$('source-status-filter').value='';
  runInNewContext(extract("const q=document.getElementById('q')", ';(()=>{const data='), { document });
  const found = () => cards.filter(c => !c.hidden);
  test('Authority status filter: initial all sources', () => assert.equal(found().length,18));
  $('source-status-filter').value='confirmed';$('source-status-filter').events.change();
  test('Authority status filter: confirmed sources only', () => assert.equal(found().length,12));
  $('source-status-filter').value='unconfirmed';$('source-status-filter').events.change();
  test('Authority status filter: unconfirmed sources only', () => assert.equal(found().length,6));
  $('region').value='Thüringen';$('region').events.change();
  test('Authority status filter: combined region and status', () => {
    assert.equal(found().length,1);assert.equal(found()[0].region,'Thüringen');
  });
  $('reset').events.click();
  test('Authority status filter: reset clears status and region', () => {
    assert.equal(found().length,18);assert.equal($('source-status-filter').value,'');
  });
} catch (error) { errors.push('Authority status filter setup: ' + error.message); }


try {
  const report = JSON.parse(readFileSync(resolve(dirname(file),'behoerden-quellencheck.json'),'utf8'));
  const actual = [...directory.matchAll(/<article><small>([^<]+)<\/small><h3>([^<]+)<\/h3><a href="([^"]+)"[^>]*>[^<]+<\/a><span class="source-check source-check-(confirmed|unconfirmed)">/g)];
  test('Authority audit report: all directory URLs and status labels match', () => {
    assert.equal(report.entries.length,18);
    for (const [i,m] of actual.entries()) {
      const row=report.entries[i];
      assert.equal(row.region,m[1]);
      assert.equal(row.authority,m[2]);
      assert.equal(row.published_url,m[3]);
      assert.equal(row.status,m[4]==='confirmed'?'directly_retrieved':'direct_retrieval_unconfirmed');
    }
  });
  test('Authority audit report: exact summary counts and date', () => {
    assert.equal(report.audit_date,'2026-12-04');
    assert.equal(report.summary.directly_retrieved,12);
    assert.equal(report.summary.direct_retrieval_unconfirmed,6);
    assert.equal(report.entries.filter(e=>e.confirmed_redirect).length,3);
    assert.equal(report.summary.confirmed_redirects,3);
  });
  test('Authority audit report: direct download link', () => assert.match(markup,/href="behoerden-quellencheck\.json" download/));
} catch (error) { errors.push('Authority audit report setup: ' + error.message); }

if (errors.length) {
  console.error(errors.map(e => 'FAIL: ' + e).join('\n'));
  process.exitCode = 1;
} else {
  console.log('PASS: ' + ids.length + ' unique IDs, ' + scripts.length + ' scripts, 16 states, ' + toolLinks.length + ' categorized tools; internal links and ARIA targets valid; ' + functionTests + ' function tests passed.');
}
