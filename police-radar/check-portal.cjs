// Static regression checks. Run: node police-radar/check-portal.cjs
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
const errors = [];
const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
const idSet = new Set(ids);
const links = [...html.matchAll(/href="#([^"]+)"/g)].map(m => m[1]);
const refs = [...html.matchAll(/(?:getElementById|\$)\(['"]([a-z][a-z0-9-]+)['"]\)/g)].map(m => m[1]);
for (const id of idSet) if (ids.filter(x => x === id).length > 1) errors.push('Duplicate ID: ' + id);
for (const id of new Set(links)) if (!idSet.has(id)) errors.push('Missing internal link target: ' + id);
for (const id of new Set(refs)) if (!idSet.has(id)) errors.push('Missing literal JavaScript DOM reference: ' + id);
const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)].filter(m => !/\btype=["']application\/ld\+json["']/i.test(m[1]));
scripts.forEach((m, i) => {try {new vm.Script(m[2], {filename:'inline-script-'+(i+1)+'.js'});} catch(e) {errors.push(e.message);}});
for (const number of ['110','112']) if (!html.includes('href="tel:'+number+'"')) errors.push('Missing emergency link: '+number);
for (const id of ['quick-help','weather-radar','command-search','tool-hub','cyber-academy','integrity-lab','privacy-cleaner','safety-mobile-nav']) if (!idSet.has(id)) errors.push('Missing essential module: '+id);
if (!scripts.length) errors.push('No inline scripts found');
console.log(JSON.stringify({ids:ids.length,internalLinks:links.length,literalDomReferences:refs.length,inlineScripts:scripts.length,errors},null,2));
if (errors.length) process.exitCode = 1;
// These checks do not execute the browser UI, verify external links, or establish security.
