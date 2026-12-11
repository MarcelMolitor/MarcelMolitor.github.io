/* Shared MOLITOR Research header — homepage and participating subpages, bilingual; no tracking. */
(() => {
  'use strict';
  const path = location.pathname;
  if (/^\/ecs-(wissensatlas|tonus-check)(?:\/|$)/i.test(path)) return;
  const onHome=/^\/(?:index\.html|de\.html)?$/.test(path);
  if (document.getElementById('molitor-corporate-header')) return;
  const css = `
#molitor-corporate-header{display:block!important;box-sizing:border-box!important;width:var(--mch-viewport,100%)!important;max-width:none!important;background:#fff!important;color:#142c46!important;border:0!important;border-top:3px solid #0755a4!important;border-bottom:1px solid #d5e0ed!important;border-radius:0!important;margin:0 0 20px!important;padding:12px 0!important;box-shadow:0 3px 15px #142c460a!important;position:relative!important;z-index:10;font:600 14px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif!important;text-align:left!important;direction:ltr!important}
#molitor-corporate-header *,#molitor-corporate-header *::before,#molitor-corporate-header *::after{box-sizing:border-box}
#molitor-corporate-header .mch-wrap{width:min(1280px,calc(100% - 32px));margin:auto;padding:0;display:grid;row-gap:6px}
#molitor-corporate-header .mch-top{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:12px;align-items:center;min-height:54px;padding-block:0}
#molitor-corporate-header a,#molitor-corporate-header button{font:inherit;color:#142c46!important;text-decoration:none!important;border-radius:8px;background:transparent;box-shadow:none;text-transform:none;letter-spacing:normal;min-height:44px;display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:8px 12px;border:1px solid transparent;max-width:100%;white-space:normal;overflow-wrap:anywhere;cursor:pointer}
#molitor-corporate-header a:hover,#molitor-corporate-header button:hover{background:#edf4fc!important;color:#0755a4!important}
#molitor-corporate-header :is(a,button):focus-visible{outline:3px solid #1767bd!important;outline-offset:3px}
#molitor-corporate-header {margin-left:var(--mch-offset,0px)!important}
body.register-evidence:has(>#molitor-corporate-header){margin-top:0!important}
#molitor-corporate-header[data-mch-home="true"]{margin-bottom:0!important}
#molitor-corporate-header .mch-brand{justify-self:start;justify-content:flex-start;min-width:0;padding:0!important;gap:10px;background:transparent!important}
#molitor-corporate-header .mch-brand img{display:block!important;flex:none;width:36px!important;height:36px!important;max-width:none!important;border:0!important;border-radius:8px!important;object-fit:contain!important;margin:0!important;padding:0!important}
#molitor-corporate-header .mch-wordmark{display:grid;gap:3px;line-height:1.1;min-width:0}
#molitor-corporate-header .mch-wordmark strong{font-size:20px!important;letter-spacing:.13em;color:#142c46!important;font-weight:800;white-space:nowrap}
#molitor-corporate-header .mch-wordmark small{font-size:10px!important;letter-spacing:.12em;color:#52647a!important;font-weight:650}
#molitor-corporate-header .mch-language{display:flex;align-items:center;gap:3px;border:1px solid #d5e0ed;background:#f1f4fa;border-radius:12px;padding:4px;min-width:0}
#molitor-corporate-header .mch-language a{padding:6px 9px;font-size:13px;color:#52647a!important;white-space:nowrap}
#molitor-corporate-header .mch-language a[aria-current="true"]{color:#0755a4!important;background:#fff!important;box-shadow:0 1px 5px #142c4614}
#molitor-corporate-header .mch-globe{display:inline-flex;color:#52647a;margin-inline:4px 1px;flex:none}
#molitor-corporate-header .mch-flag{display:inline-block;width:17px;height:12px;flex:none;border-radius:2px;overflow:hidden;box-shadow:0 0 0 1px #142c4614}
#molitor-corporate-header .mch-flag-de{background:linear-gradient(#171717 0 33.333%,#d82735 33.333% 66.666%,#ffce42 66.666%)}
#molitor-corporate-header .mch-flag-en{background:#23477d}
#molitor-corporate-header .mch-flag-en svg{display:block;width:100%;height:100%}
#molitor-corporate-header .mch-language .mch-short{display:none}
#molitor-corporate-header .mch-support{background:#1767bd!important;color:white!important;border:1px solid #1767bd!important;font-weight:750;padding-inline:16px;min-height:48px}
#molitor-corporate-header .mch-support:hover{background:#143e70!important;color:white!important}
#molitor-corporate-header .mch-links{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:center;border-top:1px solid #d5e0ed;padding-block:4px 0}
#molitor-corporate-header .mch-links a{font-size:14px;font-weight:650;min-height:44px;padding:0 clamp(8px,1vw,14px);border:0}
#molitor-corporate-header .mch-links a[aria-current="page"]{background:#eaf2fc!important;color:#0755a4!important}
#molitor-corporate-header .mch-links a:last-child{border:1px solid #d5e0ed;background:#f8fafc;color:#40566e!important}
#molitor-corporate-header .mch-toggle{display:none}
[data-mch-superseded="true"]{display:none!important}
@media(max-width:1060px){
 #molitor-corporate-header{padding:0!important}
 #molitor-corporate-header .mch-wrap{row-gap:0;width:calc(100% - 30px)}
 #molitor-corporate-header .mch-top{grid-template-columns:minmax(0,1fr) auto;gap:6px 8px;padding-block:8px}
 #molitor-corporate-header .mch-brand{grid-column:1;grid-row:1}
 #molitor-corporate-header .mch-language{grid-column:2;grid-row:1;justify-self:end}
 #molitor-corporate-header .mch-toggle{display:inline-flex;grid-column:1;grid-row:2;justify-self:start;border-color:#c6d6e8;background:#fff}
 #molitor-corporate-header .mch-support{grid-column:2;grid-row:2;justify-self:end;min-height:44px;font-size:13px;padding:8px 12px}
 #molitor-corporate-header .mch-links{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px;padding-block:8px}
 #molitor-corporate-header .mch-links[data-open="false"]{display:none!important}
 #molitor-corporate-header .mch-links a{justify-content:flex-start;font-size:13px;background:#f5f8fc;padding:9px}
}
@media(max-width:600px){
 #molitor-corporate-header .mch-language .mch-full{display:none}
 #molitor-corporate-header .mch-language .mch-short{display:inline}
 #molitor-corporate-header .mch-language a{padding-inline:6px}
 #molitor-corporate-header .mch-wordmark strong{font-size:18px!important}
}
@media(max-width:350px){
 #molitor-corporate-header .mch-wrap{width:calc(100% - 16px)}
 #molitor-corporate-header .mch-brand{gap:6px}
 #molitor-corporate-header .mch-brand img{width:30px!important;height:30px!important}
 #molitor-corporate-header .mch-wordmark strong{font-size:15px!important;letter-spacing:.1em}
 #molitor-corporate-header .mch-language{padding:2px;gap:0}
 #molitor-corporate-header .mch-globe{display:none}
 #molitor-corporate-header .mch-language a{font-size:12px;padding-inline:5px}
}
@media print{#molitor-corporate-header{display:none!important}}
`;
  const legacy = Array.from(document.querySelectorAll('.mr-global-header,.molitor-identity,.research-network-brand,.molitor-lang-fallback'));
  const current = () => document.documentElement.lang.toLowerCase().startsWith('de') ? 'de' : 'en';
  const normPath = p => p.replace(/index\.html$/,'').replace(/\/$/,'');
  const samePage = url => {try{return normPath(new URL(url,location.href).pathname)===normPath(path)}catch{return false}};
  const alt = {};
  for (const code of ['de','en']) {
    const tag=document.querySelector('link[rel="alternate"][hreflang="'+code+'"]');
    if(tag)alt[code]=tag.href;
  }
  for(const a of document.querySelectorAll('a[hreflang],a[lang]')){
    const code=(a.hreflang||a.lang).toLowerCase();
    if(!['de','en'].includes(code)||alt[code])continue;
    if(!/^(Deutsch|English|DE|EN)(?:\s*[·–—]\s*(?:Deutsch|English))?$/i.test(a.textContent.trim()))continue;
    if(a.getAttribute('href')?.startsWith('#'))continue;
    try{const u=new URL(a.href,location.href);if(u.origin===location.origin)alt[code]=u.href}catch{}
  }
  // Pages with a genuine in-place language control keep their own logic.
  const localeToggle=document.querySelector('button#lang,button#language-toggle');
  const useToggle=!!localeToggle && /^\/(research-notes|ecs-bioinformatik|qr-bruecke|displayfit|fotolimit)\//.test(path);
  const header=document.createElement('div');header.id='molitor-corporate-header';header.setAttribute('role','banner');if(onHome)header.dataset.mchHome='true';
  const wrap=document.createElement('div');wrap.className='mch-wrap';
  const top=document.createElement('div');top.className='mch-top';
  const brand=document.createElement('a');brand.className='mch-brand';
  const mark=document.createElement('img');mark.src='/molitor-logo.svg';mark.alt='';mark.width=36;mark.height=36;
  const word=document.createElement('span');word.className='mch-wordmark';word.innerHTML='<strong>MOLITOR</strong><small>RESEARCH</small>';
  brand.append(mark,word);
  const languages=document.createElement('div');languages.className='mch-language';languages.setAttribute('role','group');
  const globe=document.createElement('span');globe.className='mch-globe';globe.setAttribute('aria-hidden','true');globe.innerHTML='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></svg>';languages.append(globe);
  const langLinks={};
  for(const code of ['de','en']){
    const a=document.createElement('a');a.lang=code;a.hreflang=code;
    const flag=document.createElement('span');flag.className='mch-flag mch-flag-'+code;flag.setAttribute('aria-hidden','true');
    if(code==='en')flag.innerHTML='<svg viewBox="0 0 60 40" preserveAspectRatio="none"><path stroke="#fff" stroke-width="8" d="M0 0l60 40M60 0L0 40"/><path stroke="#cb253b" stroke-width="3" d="M0 0l60 40M60 0L0 40"/><path stroke="#fff" stroke-width="13" d="M30 0v40M0 20h60"/><path stroke="#cb253b" stroke-width="7" d="M30 0v40M0 20h60"/></svg>';
    const full=document.createElement('span');full.className='mch-full';full.textContent=code==='de'?'Deutsch':'English';
    const short=document.createElement('span');short.className='mch-short';short.textContent=code.toUpperCase();
    a.append(flag,full,short);langLinks[code]=a;languages.append(a);
    if(useToggle)a.addEventListener('click',e=>{if(current()!==code){e.preventDefault();localeToggle.click()}else e.preventDefault()});
  }
  const support=document.createElement('a');support.className='mch-support';
  const menu=document.createElement('button');menu.type='button';menu.className='mch-toggle';menu.setAttribute('aria-controls','mch-links');menu.setAttribute('aria-expanded','false');
  const links=document.createElement('div');links.id='mch-links';links.className='mch-links';links.setAttribute('role','navigation');links.dataset.open='false';
  top.append(brand,languages,support,menu);wrap.append(top,links);header.append(wrap);
  const setOpen=open=>{links.dataset.open=String(open);menu.setAttribute('aria-expanded',String(open));menu.textContent=current()==='de'?(open?'Menü schließen':'Menü ☰'):(open?'Close menu':'Menu ☰')};
  menu.addEventListener('click',()=>setOpen(links.dataset.open!=='true'));
  header.addEventListener('keydown',e=>{if(e.key==='Escape'&&links.dataset.open==='true'){setOpen(false);menu.focus()}});
  links.addEventListener('click',e=>{if(e.target.closest('a'))setOpen(false)});
  function render(){
    const de=current()==='de',home=de?'/de.html':'/',locale=de?'de':'en';
    brand.href=home;brand.setAttribute('aria-label',de?'MOLITOR Research – Startseite':'MOLITOR Research – Home');
    support.href=home+'#unterstuetzen';support.textContent=de?'♡ Unterstützen':'♡ Support';
    languages.setAttribute('aria-label',de?'Sprache auswählen':'Choose language');
    for(const [code,a] of Object.entries(langLinks)){
      const same=code===locale;
      a.href=same?location.href:(alt[code]||(code==='de'?'/de.html':'/'));
      if(same)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');
      const label=code==='de'?'Deutsch':'English';
      a.setAttribute('aria-label',label+(!same&&!alt[code]&&!useToggle?(code==='de'?' – Startseite':' – homepage'):''));
      a.title=a.getAttribute('aria-label');
    }
    const entries=[
      [de?'Forschungsfelder':'Research fields',de?'/research-fields/de.html':'/research-fields/index.html'],
      [de?'Hypothesen':'Hypotheses','/research-notes/?lang='+locale],
      [de?'Wissensatlanten':'Knowledge atlases',home+'#research-project-catalog'],
      [de?'Forschungsdaten':'Research data',de?'/research-fields/data-de.html':'/research-fields/data.html'],
      [de?'Publikationen':'Publications',home+'#research-publications'],
      [de?'Forschungsradar':'Research radar',home+'#ecs-news'],
      [de?'Fachbibliothek':'Science library',home+'#bibliothek'],
      [de?'Über mich':'About',de?'/ueber-mich/':'/ueber-mich/en.html'],
      [de?'Archiv':'Archive',de?'/archiv/de.html':'/archiv/index.html']
    ];
    links.setAttribute('aria-label',de?'Hauptnavigation':'Main navigation');
    links.replaceChildren(...entries.map(([label,href])=>{const a=document.createElement('a');a.href=href;a.textContent=label;if(!href.includes('#')&&samePage(href))a.setAttribute('aria-current','page');return a}));
    setOpen(links.dataset.open==='true');
  }
  const style=document.createElement('style');style.id='molitor-corporate-header-style';style.textContent=css;document.head.append(style);
  render();
  const skip=document.querySelector('body>a.skip,body>a#molitor-skip-link,body>a.skip-link');
  if(skip)skip.after(header);else document.body.prepend(header);
  function fitMasthead(){
    const bodyRect=document.body.getBoundingClientRect();
    const pad=parseFloat(getComputedStyle(document.body).paddingLeft)||0;
    header.style.setProperty('--mch-viewport',document.documentElement.clientWidth+'px');
    header.style.setProperty('--mch-offset',-(bodyRect.left+pad)+'px');
  }
  fitMasthead();window.addEventListener('resize',fitMasthead,{passive:true});
  if('ResizeObserver' in window)new ResizeObserver(fitMasthead).observe(document.body);
  const suppress=el=>{if(el&&!header.contains(el))el.dataset.mchSuperseded='true'};
  legacy.forEach(suppress);
  // Archive and product pages sometimes have a second site-wide header.
  for(const nav of document.querySelectorAll('body>header>nav.nav')){
    if(nav.querySelector('.molitor-brand-lockup')&&!nav.closest('.mr-global-header'))suppress(nav.parentElement);
  }
  // Only suppress generic top-level navigation if all its links are site navigation
  // or language links. Never hide app controls, in-page navigation or content headers.
  const siteWide=a=>{try{const u=new URL(a.href,location.href);return u.origin===location.origin&&(
    /^\/(?:index\.html|de\.html)?$/.test(u.pathname)||/^\/(?:ueber-mich|downloads|hilfe|archiv|social)\/(?:index\.html|de\.html|en\.html)?$|^\/research-fields\/(?:index\.html|de\.html|data(?:-de)?\.html)?$|^\/research-notes\/(?:index\.html|publications(?:-de)?\.html)?$/.test(u.pathname)||/^(de|en)$/.test((a.hreflang||a.lang).toLowerCase())
    )}catch{return false}};
  for(const nav of document.querySelectorAll('body>nav,body>header>nav')){
    if(nav.closest('[data-mch-superseded]')||nav.querySelector('button,input,select,textarea')||nav.id)continue;
    const anchors=[...nav.querySelectorAll('a')];
    if(anchors.length&&anchors.every(siteWide))suppress(nav);
  }
  for(const el of document.querySelectorAll('#product-language-switch,.molitor-lang-fallback'))suppress(el);
  if(/^\/global\//.test(path))suppress(document.querySelector('body>header'));
  if(/^\/ecs-hypothesen\/(?:index\.html)?$/.test(path))suppress(document.querySelector('body>header:has(.header-links)'));
  if(useToggle)suppress(localeToggle);
  if(/^\/sprachwerk-uebersetzer\//.test(path))for(const a of document.querySelectorAll('body>header .topactions a[lang]'))suppress(a);
  new MutationObserver(render).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
})();
