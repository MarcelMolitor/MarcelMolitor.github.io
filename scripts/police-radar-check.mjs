#!/usr/bin/env node
// Static checks for MOLITOR Safety. No network access or dependencies.
import { readFileSync } from 'node:fs';
import { Script, runInNewContext } from 'node:vm';
import { webcrypto } from 'node:crypto';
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

if (errors.length) {
  console.error(errors.map(e => 'FAIL: ' + e).join('\n'));
  process.exitCode = 1;
} else {
  console.log('PASS: ' + ids.length + ' unique IDs, ' + scripts.length + ' scripts, 16 states, ' + toolLinks.length + ' categorized tools; internal links and ARIA targets valid; ' + functionTests + ' function tests passed.');
}
