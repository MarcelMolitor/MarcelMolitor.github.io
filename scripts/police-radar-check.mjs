#!/usr/bin/env node
// Static checks for MOLITOR Safety. No network access or dependencies.
import { readFileSync } from 'node:fs';
import { Script } from 'node:vm';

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
if (errors.length) {
  console.error(errors.map(e => 'FAIL: ' + e).join('\n'));
  process.exitCode = 1;
} else {
  console.log('PASS: ' + ids.length + ' unique IDs, ' + scripts.length + ' scripts, 16 states, ' + toolLinks.length + ' categorized tools; internal links and ARIA targets valid.');
}
