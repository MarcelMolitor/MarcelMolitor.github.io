/* Shared MOLITOR Research header — homepage and participating subpages, bilingual; no tracking. */
(() => {
  'use strict';
  const path = location.pathname;
  if (/^\/ecs-wissensatlas(?:\/|$)/i.test(path)) return;
  const onHome=/^\/(?:index\.html|de\.html)?$/.test(path);
  if (document.getElementById('molitor-corporate-header')) return;
  const css = `
#molitor-corporate-header{display:block!important;box-sizing:border-box!important;width:var(--mch-viewport,100%)!important;max-width:none!important;background:#fff!important;color:#142c46!important;border:0!important;border-top:3px solid #0755a4!important;border-bottom:1px solid #d5e0ed!important;border-radius:0!important;margin:0 0 20px!important;padding:12px 0!important;box-shadow:0 3px 15px #142c460a!important;position:sticky!important;top:0!important;z-index:50;font:600 14px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif!important;text-align:left!important;direction:ltr!important}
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
#molitor-corporate-header .mch-links{display:flex;flex-wrap:nowrap;gap:4px;align-items:center;justify-content:space-between;border-top:1px solid #d5e0ed;padding-block:4px 0;min-width:0}
#molitor-corporate-header .mch-links a{font-size:13px;font-weight:650;min-height:44px;padding:0 clamp(5px,.55vw,8px);border:0;white-space:nowrap;overflow-wrap:normal;flex:none}
#molitor-corporate-header .mch-links a[aria-current="page"]{background:#eaf2fc!important;color:#0755a4!important}
#molitor-corporate-header .mch-links a:last-child{border:1px solid #d5e0ed;background:#f8fafc;color:#40566e!important}
#molitor-corporate-header .mch-toggle{display:none}
html:has(#molitor-corporate-header){scroll-padding-top:var(--mch-header-clearance,160px)}
/* Shared sticky header supplies the anchor offset; avoid adding legacy section offsets again. */
body.mch-home-grid>main#molitor-main-content :is(section[id],.molitor-directory [id]){scroll-margin-top:0!important}
#molitor-corporate-header .mch-links a:last-child{white-space:nowrap;overflow-wrap:normal}
@media(max-width:1200px){#molitor-corporate-header .mch-links[data-open="true"]{max-height:55vh;overflow-y:auto;overscroll-behavior:contain}}
@media(max-height:480px){#molitor-corporate-header{position:relative!important}html:has(#molitor-corporate-header){scroll-padding-top:16px}}
[data-mch-superseded="true"]{display:none!important}
@media(max-width:1200px){
 #molitor-corporate-header{padding:0!important}
 #molitor-corporate-header .mch-wrap{row-gap:0;width:calc(100% - 30px)}
 #molitor-corporate-header .mch-top{grid-template-columns:minmax(0,1fr) auto;gap:6px 8px;padding-block:8px}
 #molitor-corporate-header .mch-brand{grid-column:1;grid-row:1}
 #molitor-corporate-header .mch-language{grid-column:2;grid-row:1;justify-self:end}
 #molitor-corporate-header .mch-toggle{display:inline-flex;grid-column:1;grid-row:2;justify-self:start;border-color:#c6d6e8;background:#fff}
 #molitor-corporate-header .mch-support{grid-column:2;grid-row:2;justify-self:end;min-height:44px;font-size:13px;padding:8px 12px}
 #molitor-corporate-header .mch-links{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px;padding-block:8px}
 #molitor-corporate-header .mch-links[data-open="false"]{display:none!important}
 #molitor-corporate-header .mch-links a{justify-content:flex-start;font-size:13px;background:#f5f8fc;padding:9px;white-space:normal;overflow-wrap:anywhere;flex:initial}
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

/* Corporate editorial system derived from the German homepage. Scientific content
   remains untouched; body classes opt only editorial pages into these rules. */
body.mch-editorial{
 --mch-paper:#f5f8fc;--mch-ink:#142c46;--mch-text:#172b43;--mch-muted:#455b73;
 --mch-line:#d5e0ed;--mch-action:#0755a4;--mch-accent:#176e68;--mch-radius:16px;
 background:var(--mch-paper)!important;color:var(--mch-text)!important;
 font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif!important;
 font-size:16px!important;line-height:1.6!important
}
body.mch-editorial .mch-hero{
 box-sizing:border-box;position:relative;min-width:0;background:linear-gradient(115deg,#fff 18%,#edf4fc 100%)!important;
 border:1px solid #ccd9e8!important;border-radius:16px!important;padding:clamp(18px,3vw,34px)!important;
 color:var(--mch-ink)!important;box-shadow:0 3px 18px #142c460a!important;
 margin-bottom:24px!important;overflow-wrap:anywhere
}
body.mch-editorial .mch-hero h1{
 font-family:system-ui,-apple-system,"Segoe UI",sans-serif!important;
 font-size:clamp(30px,3.8vw,52px)!important;line-height:1.13!important;
 font-weight:760!important;letter-spacing:-.035em!important;color:var(--mch-ink)!important;
 margin:12px 0 10px!important;text-wrap:balance;overflow-wrap:anywhere
}
body.mch-editorial .mch-hero :is(.kicker,.mr-kicker,.mr-bio-kicker,.mr-structure-kicker,.mr-dashboard-kicker,.mr-contact-kicker,.mr-calculator-kicker,.eyebrow),
body.mch-editorial .mch-hero>small{
 color:var(--mch-accent)!important;background:transparent!important;border:0!important;
 padding:0!important;font-size:.75rem!important;letter-spacing:.075em;font-weight:750!important
}
body.mch-editorial .mch-hero>p,body.mch-editorial .mch-hero>div>p{
 color:var(--mch-muted)!important;max-width:76ch;font-size:clamp(1rem,1.4vw,1.125rem);line-height:1.6!important
}
body.mch-editorial .mch-hero h1 em{color:var(--mch-action)!important;font-style:normal}
body.mch-editorial :is(main,section,article).mch-editorial-surface,
body.mch-editorial :is(.panel,.methods,.field,.publication-entry,.mr-report-card,.mr-pub-card,#cards article):not(.mch-hero){
 background:#fff!important;color:var(--mch-text)!important;border:1px solid var(--mch-line)!important;
 border-radius:16px!important;box-shadow:0 3px 15px #142c4608;min-width:0
}
body.mch-editorial :is(h2,h3):not(#molitor-corporate-header *){font-family:system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:-.025em;line-height:1.3;color:var(--mch-ink)}
body.mch-editorial :is(.panel,.methods,.field,#cards article) :is(p,li){line-height:1.65}
body.mch-editorial :is(.panel,.methods,.field,#cards article) :is(p,li) a:not(.button):not(.btn){text-underline-offset:3px}
body.mch-editorial :is(.panel,.methods,.field,#cards article) :is(input:not([type=checkbox]):not([type=radio]):not([type=range]),select){min-height:44px;max-width:100%;min-width:0;border-radius:9px;font:inherit}
body.mch-editorial :is(a,button,input,select,textarea,summary):focus-visible{outline:3px solid #1767bd!important;outline-offset:3px}
@media(max-width:600px){
 body.mch-editorial .mch-hero{padding:18px!important;margin-bottom:16px!important}
 body.mch-editorial .mch-hero h1{font-size:clamp(27px,7.4vw,36px)!important;line-height:1.14!important;text-wrap:pretty}
 body.mch-editorial .mch-hero>p,body.mch-editorial .mch-hero>div>p{font-size:.9375rem}
}
@media print{body.mch-editorial .mch-hero{background:#fff!important;box-shadow:none!important}}
/* One layout grid: the German homepage is the source of truth. */
:root{--mch-layout-max:1280px;--mch-layout-gutter:64px;--mch-layout-width:min(var(--mch-layout-max),calc(100% - var(--mch-layout-gutter)))}
#molitor-corporate-header .mch-wrap{width:var(--mch-layout-width)!important;max-width:var(--mch-layout-max)!important}
body.mch-layout:not(.mch-bounded-body){width:auto!important;max-width:none!important;margin-inline:0!important;padding-inline:0!important}
body.mch-layout.mch-bounded-body{box-sizing:border-box;width:var(--mch-layout-width)!important;max-width:var(--mch-layout-max)!important;margin-inline:auto!important;padding-inline:0!important}
body.mch-layout .mch-content-width{box-sizing:border-box;width:var(--mch-layout-width)!important;max-width:var(--mch-layout-max)!important;margin-inline:auto!important;min-width:0}
body.mch-layout .mch-content-width:not(.mch-hero){padding-inline:0!important}
body.mch-home-grid{width:100%!important;max-width:none!important;margin-inline:0!important;padding-inline:0!important}
body.mch-home-grid>main#molitor-main-content{box-sizing:border-box!important;position:relative!important;left:var(--mch-home-shift,0px)!important;width:var(--mch-layout-width)!important;max-width:var(--mch-layout-max)!important;margin-inline:auto!important;padding-inline:0!important}
body.mch-home-grid #molitor-corporate-header .mch-wrap,body.mch-home-grid #molitor-corporate-footer .mcf-wrap{box-sizing:border-box!important;width:var(--mch-layout-width)!important;max-width:var(--mch-layout-max)!important;margin-inline:auto!important;padding-inline:0!important}
body.mch-layout.mch-bounded-body .mch-content-width{width:100%!important;max-width:none!important}
body.mch-layout .mch-content-width:is(.shell,.wrap)>main{box-sizing:border-box;width:100%!important;max-width:none!important;margin-inline:0!important;padding-inline:0!important;min-width:0}
body.mch-layout>.mch-hero.mch-content-width{margin-inline:auto!important}
body.mch-layout .mch-content-width>.mch-hero{box-sizing:border-box;width:100%!important;max-width:none!important;margin-inline:0!important}
body.mch-layout .mch-content-width:not(.grid)>:is(.panel,.methods,.mr-page-hero){box-sizing:border-box;max-width:none!important;width:100%!important;margin-inline:0!important}
body.mch-layout.mch-bounded-body>section:not([hidden]){box-sizing:border-box;max-width:none!important;width:100%!important;margin-inline:0!important}
@media(max-width:760px){:root{--mch-layout-gutter:30px}}
@media(max-width:600px){:root{--mch-layout-gutter:28px}}
/* Common page ending that matches the homepage's dark-navy footer. */
#molitor-corporate-footer{box-sizing:border-box;display:block;width:var(--mch-viewport,100%)!important;max-width:none!important;margin:48px 0 0 var(--mch-offset,0px)!important;padding:clamp(28px,4vw,44px) 0 20px!important;background:#142c46!important;border:0;border-top:3px solid #176e68;color:#dce7f3!important;font:14px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;text-align:left}
#molitor-corporate-footer *,#molitor-corporate-footer *::before,#molitor-corporate-footer *::after{box-sizing:border-box}
#molitor-corporate-footer .mcf-wrap{width:var(--mch-layout-width);max-width:var(--mch-layout-max);margin:auto}
#molitor-corporate-footer .mcf-columns{display:grid;grid-template-columns:minmax(0,1.25fr) repeat(3,minmax(0,1fr));gap:24px;border-bottom:1px solid #ffffff30;padding-bottom:24px}
#molitor-corporate-footer .mcf-columns> *{min-width:0}
#molitor-corporate-footer .mcf-brand{display:flex;align-items:center;gap:10px;color:white!important;text-decoration:none!important;font-size:21px;font-weight:800;letter-spacing:.13em}
#molitor-corporate-footer .mcf-brand img{width:36px!important;height:36px!important;object-fit:contain;border-radius:8px;flex:none}
#molitor-corporate-footer .mcf-column-title{color:#fff!important;font-size:.95rem;font-weight:750;margin:0 0 8px;letter-spacing:normal}
#molitor-corporate-footer p{color:#dce7f3!important;font-size:.875rem;line-height:1.65;max-width:34ch;margin:8px 0}
#molitor-corporate-footer .mcf-column{display:flex;flex-direction:column;align-items:flex-start;gap:2px}
#molitor-corporate-footer a{display:inline-flex;align-items:center;min-height:44px;color:#e5eef8!important;font-weight:550;line-height:1.45;text-decoration:none!important;overflow-wrap:anywhere;max-width:100%}
#molitor-corporate-footer a:hover{color:#fff!important;text-decoration:underline!important;text-underline-offset:4px}
#molitor-corporate-footer a:focus-visible{outline:3px solid #a8d1ff!important;outline-offset:3px;border-radius:4px}
#molitor-corporate-footer .mcf-legal{display:flex;flex-wrap:wrap;gap:4px 20px;align-items:center;padding-top:10px;font-size:.8125rem}
#molitor-corporate-footer .mcf-legal span{margin-right:auto}
body.mch-layout>footer>.wrap{width:var(--mch-layout-width)!important;max-width:var(--mch-layout-max)!important}
body.mch-layout.mch-bounded-body>footer>.wrap{width:100%!important}
body.mch-layout>footer:not(:has(.wrap)):not(.mch-content-width){box-sizing:border-box;width:var(--mch-layout-width)!important;max-width:var(--mch-layout-max)!important;margin-inline:auto!important}
body.mch-layout.mch-bounded-body>footer:not(:has(.wrap)){width:100%!important}
@media(max-width:850px){#molitor-corporate-footer .mcf-columns{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}}
@media(max-width:600px){#molitor-corporate-footer{margin-top:32px!important}#molitor-corporate-footer .mcf-columns>div:first-child{grid-column:1/-1}#molitor-corporate-footer .mcf-legal span{flex-basis:100%}}
@media(max-width:360px){#molitor-corporate-footer .mcf-columns{grid-template-columns:1fr}}
@media print{#molitor-corporate-footer{display:none!important}}




@media screen{
#molitor-corporate-header{border-top:0!important;background:linear-gradient(90deg,#10345c,#0755a4 44%,#00786e) top/100% 4px no-repeat,#fff!important;padding-top:15px!important;box-shadow:0 3px 16px #132f500d!important}
#molitor-corporate-header .mch-links a{border-radius:9px!important;letter-spacing:.005em}
#molitor-corporate-header .mch-links a:is(:hover,[aria-current="page"],[aria-current="location"]){background:#e5f5f2!important;color:#085e59!important;box-shadow:inset 0 -3px #087970}
#molitor-corporate-header :is(a,button):focus-visible{outline:3px solid #006a62!important;outline-offset:2px!important}
body.mch-editorial .mch-hero{background:linear-gradient(112deg,#fff 28%,#f0f7ff 72%,#e0f6f4)!important;border-color:#c3d6e8!important;box-shadow:0 10px 32px #1235570c!important;border-radius:20px!important}
body.mch-editorial .mch-hero h1{max-width:36ch;hyphens:auto}
body.mch-editorial .mch-hero a:not([class]){color:#0755a4!important;text-underline-offset:.18em}
body.mch-editorial main :is(h2,h3){text-wrap:pretty;overflow-wrap:anywhere}
body.mch-editorial main :is(a,button,summary,input,select):focus-visible{outline:3px solid #006a62!important;outline-offset:3px!important}
body.mch-editorial main :is(section.panel,article.panel,nav.research-toc){border-radius:14px!important}
}
@media(max-width:700px){
body.mch-layout :is(main,.mch-hero) :is(p,li,code,a,h1,h2,h3){overflow-wrap:anywhere}
body.mch-layout main :is(section,article,.panel){min-width:0;box-sizing:border-box}
body.mch-layout main :is(.panel,section)>table{display:block;max-width:100%;overflow-x:auto}
body.mch-layout main :is(th,td){overflow-wrap:anywhere}
body.mch-editorial .mch-hero h1{font-size:clamp(1.48rem,7.35vw,2rem)!important;line-height:1.15!important}
body.mch-layout>footer{flex-wrap:wrap}
body.mch-layout>footer>*{min-width:0;max-width:100%;overflow-wrap:anywhere}
.lab-panel fieldset{min-inline-size:0;max-width:100%;box-sizing:border-box}
body>header nav:has(>.brand)>span{display:flex;flex-wrap:wrap;min-width:0;max-width:100%}
}

/* Search beside the support action, including on mobile. */
#molitor-corporate-header .mch-actions{display:flex;align-items:center;justify-self:end;gap:8px;min-width:0}
#molitor-corporate-header .mch-search{flex:none;width:48px;height:48px;padding:0;border:1px solid #c6d6e8;color:#0755a4!important;background:#fff}
@media(max-width:1200px){
 #molitor-corporate-header .mch-actions{grid-column:2;grid-row:2;gap:6px}
 #molitor-corporate-header .mch-actions .mch-support{padding-inline:10px;min-height:44px}
 #molitor-corporate-header .mch-search{width:44px;height:44px}
}
@media(max-width:350px){#molitor-corporate-header .mch-actions{gap:4px}#molitor-corporate-header .mch-actions .mch-support{padding-inline:6px;font-size:12px}#molitor-corporate-header .mch-toggle{padding-inline:6px;font-size:12px}}
#molitor-site-search{box-sizing:border-box;width:min(680px,calc(100% - 24px));max-width:none;max-height:85dvh;margin:auto;padding:clamp(16px,4vw,28px);border:1px solid #c6d6e8;border-radius:18px;background:#fff;color:#142c46;box-shadow:0 24px 80px #142c4633;font:400 16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;text-align:left;overflow:auto}
#molitor-site-search::backdrop{background:#142c4670}
#molitor-site-search *{box-sizing:border-box}
#molitor-site-search .mss-top{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}
#molitor-site-search h2{margin:0;color:#142c46;font:750 22px/1.25 system-ui,sans-serif}
#molitor-site-search .mss-close{background:#f1f5fa;color:#142c46;border:1px solid #d5e0ed;border-radius:9px;min-width:44px;min-height:44px;font:inherit;cursor:pointer}
#molitor-site-search input{width:100%;min-height:48px;font:inherit;color:#142c46;background:#fff;border:1px solid #aebfd2;border-radius:10px;padding:10px 12px}
#molitor-site-search :is(input,button,a):focus-visible{outline:3px solid #1767bd;outline-offset:3px}
#molitor-site-search .mss-status{color:#52647a;font-size:13px;margin:12px 0}
#molitor-site-search .mss-results{display:grid;gap:8px}
#molitor-site-search .mss-result{display:block;color:#0755a4!important;text-decoration:none!important;padding:12px;border:1px solid #d5e0ed;border-radius:10px;background:#f8fafc;overflow-wrap:anywhere}
#molitor-site-search .mss-result:hover{background:#edf4fc}
#molitor-site-search .mss-result strong{display:block;color:#0755a4;font-weight:700}
#molitor-site-search .mss-result small{display:block;color:#52647a;font-size:13px;line-height:1.45;margin-top:3px}

`;
  const legacy = Array.from(document.querySelectorAll('.mr-global-header,.molitor-identity,.molitor-lang-fallback'));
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

  const actions=document.createElement('div');actions.className='mch-actions';
  const search=document.createElement('button');search.type='button';search.className='mch-search';
  search.setAttribute('aria-haspopup','dialog');search.setAttribute('aria-controls','molitor-site-search');
  search.innerHTML='<svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="10.8" cy="10.8" r="6.8"/><path d="m16 16 4.5 4.5"/></svg>';
  actions.append(support,search);
  const searchDialog=document.createElement('dialog');searchDialog.id='molitor-site-search';
  searchDialog.setAttribute('aria-labelledby','mss-title');
  searchDialog.innerHTML='<div class="mss-top"><h2 id="mss-title"></h2><button class="mss-close" type="button">×</button></div><input type="search" autocomplete="off" maxlength="160" spellcheck="false"><p class="mss-status" role="status" aria-live="polite"></p><div class="mss-results"></div>';
  document.body.append(searchDialog);
  const searchInput=searchDialog.querySelector('input'), searchStatus=searchDialog.querySelector('.mss-status'),searchResults=searchDialog.querySelector('.mss-results'),searchClose=searchDialog.querySelector('.mss-close');
  const searchCache=new Map();
  const normSearch=s=>String(s||'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/ß/g,'ss').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  const pathWords=u=>new URL(u,location.origin).pathname.replace(/(?:index|en|de)\.html$/,'').replace(/\.html$/,'').replace(/[-_/]+/g,' ').trim();
  function searchCore(de){
    const l=de?'de':'en';
    return [
      [de?'/de.html':'/',de?'MOLITOR Research – Startseite':'MOLITOR Research – Home',''],
      ['/research-notes/?lang='+l,de?'Forschungsprojekte und Hypothesen':'Research projects and hypotheses','MOL-ECS-001 MOL-ECS-002 MOL-ECS-003 MOL-AGE-001'],
      [de?'/research-notes/publications-de.html':'/research-notes/publications.html',de?'Publikationen und Forschungsberichte':'Publications and research reports','DOI Zenodo'],
      [de?'/research-fields/data-de.html':'/research-fields/data.html',de?'Forschungsdaten':'Research data','GEO PDB RNA-seq datasets'],
      [de?'/research-fields/radar-de.html':'/research-fields/radar.html',de?'ECS-Forschungsradar':'ECS research radar','Europe PMC'],
      [de?'/ecs-wissensatlas/':'/ecs-wissensatlas/en.html',de?'ECS-Wissensatlas':'ECS knowledge atlas','Endocannabinoid Anandamid 2-AG'],
      [de?'/ecs-lesereihe/':'/ecs-lesereihe/en.html',de?'Bücher zum Endocannabinoid-System':'Books about the endocannabinoid system','EPUB rs324420'],
      [de?'/ecs-evidenzatlas/':'/ecs-evidenzatlas/en.html',de?'ECS-Evidenzatlas':'ECS evidence atlas','Evidence Evidenz'],
      ['/research-notes/ecs-aging-clock.html','MOL-AGE-001 · ECS Aging Clock','Mikroglia microglia aging ageing'],
      [de?'/research-notes/gpr55-publication-de.html':'/research-notes/gpr55-publication.html','GPR55 · M274','Cryo EM structure Struktur']
    ];
  }
  function renderSearch(){
    if(!searchDialog.open)return;
    const de=current()==='de',state=searchCache.get(current());if(!state)return;
    const q=normSearch(searchInput.value),terms=q.split(' ').filter(Boolean);
    const entries=[...state.entries.values()].map(item=>{
      const title=normSearch(item.title+' '+pathWords(item.url)),body=item.normalized;
      let score=0;
      for(const term of terms){if(title.includes(term))score+=10;else if(body.includes(term))score+=2;else return null;}
      if(q&&title.includes(q))score+=12;
      return {...item,score};
    }).filter(Boolean).sort((a,b)=>b.score-a.score);
    const results=q?entries.slice(0,24):entries.slice(0,8);
    searchResults.replaceChildren(...results.map(item=>{
      const a=document.createElement('a');a.className='mss-result';a.href=item.url;
      const title=document.createElement('strong');title.textContent=item.title;
      const detail=document.createElement('small');detail.textContent=item.url;
      a.append(title,detail);return a;
    }));
    searchStatus.textContent=state.loading?(de?'Weitere öffentliche Inhalte werden geladen …':'Loading more public content …'):q?(de?entries.length+' Treffer'+(entries.length>24?' (erste 24)':''):entries.length+' results'+(entries.length>24?' (first 24)':'')):(de?'Häufig gesuchte Bereiche':'Popular sections');
  }
  async function loadSearch(){
    const locale=current(),de=locale==='de';
    if(searchCache.has(locale)){renderSearch();return;}
    const state={loading:true,entries:new Map()};searchCache.set(locale,state);
    const add=(url,title,body='')=>{
      const u=new URL(url,location.origin);if(u.origin!==location.origin)return;
      const key=u.pathname+u.search+u.hash;
      state.entries.set(key,{url:key,title:title||pathWords(key),normalized:normSearch(body.slice(0,120000))});
    };
    const core=searchCore(de);core.forEach(([url,title,body])=>add(url,title,body));
    renderSearch();
    try{
      const response=await fetch('/sitemap.xml',{credentials:'same-origin'});
      if(response.ok){
        const xml=new DOMParser().parseFromString(await response.text(),'application/xml');
        for(const entry of xml.querySelectorAll('url')){
          const loc=entry.querySelector('loc')?.textContent;if(!loc)continue;
          const u=new URL(loc,location.origin);
          if(u.origin!==location.origin||!/^\/(research-notes|research-fields|ecs-[a-z-]+)\//i.test(u.pathname))continue;
          const alts=[...entry.getElementsByTagNameNS('*','link')].filter(x=>['de','en'].includes(x.getAttribute('hreflang')));
          const alt=alts.find(x=>x.getAttribute('hreflang')===locale);
          if(alts.length&&!alt)continue;
          const chosen=new URL(alt?.getAttribute('href')||u.href,location.origin);
          if(chosen.origin!==location.origin)continue;
          const key=chosen.pathname+chosen.search;
          if(!state.entries.has(key)&&!core.some(x=>x[0].split('?')[0]===key))add(key,pathWords(key),'');
        }
      }
    }catch{}
    renderSearch();
    // Read the main public directories only, on demand; never crawl repository files.
    const indexPage=async ([url,title,keywords])=>{
      try{
        const res=await fetch(url,{credentials:'same-origin'});if(!res.ok)return;
        const doc=new DOMParser().parseFromString(await res.text(),'text/html');
        if(doc.querySelector('meta[name="robots"][content*="noindex" i]'))return;
        const main=doc.querySelector('main')||doc.body;
        main.querySelectorAll('script,style,nav,footer,template,noscript,[hidden],[aria-hidden="true"]').forEach(n=>n.remove());
        add(url,title,keywords+' '+main.textContent.replace(/\s+/g,' '));
        for(const h of main.querySelectorAll('h2,h3')){
          const anchor=h.id||h.closest('section[id],article[id]')?.id;
          const label=h.textContent.trim();
          if(!anchor||!label||label.length>160)continue;
          const target=new URL(url,location.origin);target.hash=anchor;
          if(!state.entries.has(target.pathname+target.search+target.hash))add(target.href,label,'');
        }
      }catch{}
    };
    for(let i=0;i<core.length;i+=3){await Promise.all(core.slice(i,i+3).map(indexPage));renderSearch();}
    state.loading=false;renderSearch();
  }
  function localizeSearch(){
    const de=current()==='de',label=de?'Website durchsuchen':'Search website';
    search.title=label;search.setAttribute('aria-label',label);
    searchDialog.querySelector('h2').textContent=label;
    searchInput.placeholder=de?'z. B. GPR55, CB2, rs324420':'e.g. GPR55, CB2, rs324420';
    searchInput.setAttribute('aria-label',label);
    searchClose.setAttribute('aria-label',de?'Suche schließen':'Close search');
  }
  function openSearch(){localizeSearch();if(!searchDialog.open)searchDialog.showModal();searchInput.focus();loadSearch();}
  search.addEventListener('click',openSearch);
  searchClose.addEventListener('click',()=>searchDialog.close());
  searchDialog.addEventListener('close',()=>search.focus());
  searchDialog.addEventListener('click',e=>{if(e.target===searchDialog){const r=searchDialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)searchDialog.close();}});
  searchResults.addEventListener('click',e=>{if(e.target.closest('a'))searchDialog.close()});
  searchInput.addEventListener('input',renderSearch);
  localizeSearch();

  const menu=document.createElement('button');menu.type='button';menu.className='mch-toggle';menu.setAttribute('aria-controls','mch-links');menu.setAttribute('aria-expanded','false');
  const links=document.createElement('div');links.id='mch-links';links.className='mch-links';links.setAttribute('role','navigation');links.dataset.open='false';
  top.append(brand,languages,actions,menu);wrap.append(top,links);header.append(wrap);
  const setOpen=open=>{links.dataset.open=String(open);menu.setAttribute('aria-expanded',String(open));menu.textContent=current()==='de'?(open?'Menü schließen':'Menü ☰'):(open?'Close menu':'Menu ☰')};
  menu.addEventListener('click',()=>setOpen(links.dataset.open!=='true'));
  header.addEventListener('keydown',e=>{if(e.key==='Escape'&&links.dataset.open==='true'){setOpen(false);menu.focus()}});
  links.addEventListener('click',e=>{
    const link=e.target.closest('a');
    if(!link||e.defaultPrevented||e.button!==0||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||link.target==='_blank')return;
    if(links.dataset.open==='true'){setOpen(false);fitMasthead();}
  });
  document.addEventListener('pointerdown',e=>{if(links.dataset.open==='true'&&!header.contains(e.target))setOpen(false)});
  function render(){
    localizeSearch();if(searchDialog.open)loadSearch();
    const de=current()==='de',home=de?'/de.html':'/',locale=de?'de':'en';
    brand.href=home;brand.setAttribute('aria-label',de?'MOLITOR Research – Startseite':'MOLITOR Research – Home');
    support.href=home+'#unterstuetzen';support.textContent=de?'♡ Unterstützen':'♡ Support';
    languages.setAttribute('aria-label',de?'Sprache auswählen':'Choose language');
    for(const [code,a] of Object.entries(langLinks)){
      const same=code===locale;
      if(same){a.href=location.href;}else{
        const target=new URL(alt[code]||(code==='de'?'/de.html':'/'),location.href);
        if(alt[code]){new URLSearchParams(location.search).forEach((value,key)=>{if(key!=='lang')target.searchParams.set(key,value)});if(location.hash)target.hash=location.hash;}
        a.href=target.href;
      }
      if(same)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');
      const label=code==='de'?'Deutsch':'English';
      a.setAttribute('aria-label',label+(!same&&!alt[code]&&!useToggle?(code==='de'?' – Startseite':' – homepage'):''));
      a.title=a.getAttribute('aria-label');
    }
    const entries=[
      [de?'Forschungsprojekte':'Research projects','/research-notes/?lang='+locale],
      [de?'Forschungsdaten':'Research data', de?'/research-fields/data-de.html':'/research-fields/data.html'],
      [de?'Forschungsradar':'Research radar',de?'/research-fields/radar-de.html':'/research-fields/radar.html'],
      [de?'Wissen':'Knowledge',de?'/ecs-wissensatlas/':'/ecs-wissensatlas/en.html'],
      [de?'Publikationen':'Publications',de?'/research-notes/publications-de.html':'/research-notes/publications.html'],
      [de?'Über mich':'About',de?'/ueber-mich/':'/ueber-mich/en.html'],
      [de?'Archiv':'Archive',de?'/archiv/de.html':'/archiv/index.html']
    ];
    links.setAttribute('aria-label',de?'Hauptnavigation':'Main navigation');
    // Reuse existing links on hash/history updates so keyboard focus is not destroyed.
    const existing=Array.from(links.children);
    const unchanged=existing.length===entries.length&&entries.every(([label,href],i)=>existing[i].textContent===label&&existing[i].getAttribute('href')===href);
    if(!unchanged)links.replaceChildren(...entries.map(([label,href])=>{const a=document.createElement('a');a.href=href;a.textContent=label;return a}));
    entries.forEach(([,href],i)=>{const a=links.children[i];if(onHome&&href.endsWith('#ecs-news')&&location.hash==='#ecs-news'&&samePage(href))a.setAttribute('aria-current','location');else if(!href.includes('#')&&(samePage(href)||(href.startsWith('/research-notes/?')&&path==='/research-notes/ecs-aging-clock.html')))a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
    setOpen(links.dataset.open==='true');
  }
  const style=document.createElement('style');style.id='molitor-corporate-header-style';style.textContent=css;document.head.append(style);
  // Research, profile and informational pages share the homepage's editorial design.
  // Readers, interactive applications and their local dark modes retain application styling.
  const editorial = !onHome && (/^\/(?:research-notes|research-fields|ueber-mich|hilfe|social|archiv)\//.test(path) ||
    /^\/ecs-(?:evidenzatlas|hypothesen|signalwege|rezeptorenkarte|lipidnetz|bioinformatik|forschungslabor|food-atlas|tonus-check|cryo-em-lab)\//.test(path) ||
    /^\/ecs-lesereihe\/(?:index\.html|en\.html)?$/.test(path) ||
    /^\/(?:impressum|datenschutz)\.html$/.test(path) ||
    /^\/(?:downloads|global|shop)\//.test(path) ||
    /^\/(?:android-desk|fotolimit|qr-bruecke|displayfit)\/(?:index\.html|de\.html|en\.html)?$/.test(path));
  if(editorial||onHome){
    const body=document.body;
    const main=body.querySelector(':scope>main');
    const shell=main?null:body.querySelector(':scope>.shell:has(main),:scope>.wrap:has(main)');
    const outer=main||shell;
    const computed=getComputedStyle(body);
    const bounded=!outer||body.classList.contains('register-evidence')||
      (computed.maxWidth!=='none'&&computed.maxWidth!=='100%')||
      body.getBoundingClientRect().width<document.documentElement.clientWidth-64;
    body.classList.add('mch-layout');
    if((onHome||path.startsWith('/archiv/'))&&main?.id==='molitor-main-content')body.classList.add('mch-home-grid');
    if(bounded&&!body.classList.contains('mch-home-grid'))body.classList.add('mch-bounded-body');
    if(outer)outer.classList.add('mch-content-width');
    const pageTitle=body.querySelector('h1');
    const topHero=pageTitle?.closest('header,section,.hero');
    if(topHero?.parentElement===body&&!topHero.matches('.mr-global-header,.molitor-identity'))topHero.classList.add('mch-content-width');
  }
  if(editorial){
    // Keep the editorial website light independently of OS preferences.
    document.body.classList.add('mch-editorial');
    const heading=document.querySelector('h1');
    const hero=heading?.closest('.hero,.mr-page-hero,.research-hero,.books-hero,.mr-contact-hero,.mr-calculator-hero,header');
    if(hero&&!hero.matches('.mr-global-header,.molitor-identity')&&!hero.querySelector('table,canvas,form'))hero.classList.add('mch-hero');
  }
  render();
  window.addEventListener('hashchange',render);
  window.addEventListener('popstate',render);
  const skip=document.querySelector('body>a.skip,body>a#molitor-skip-link,body>a.skip-link,body>a.molitor-skip');
  if(skip)skip.after(header);else document.body.prepend(header);
  function fitMasthead(){
    const bodyRect=document.body.getBoundingClientRect();
    const pad=parseFloat(getComputedStyle(document.body).paddingLeft)||0;
    document.documentElement.style.setProperty('--mch-header-clearance',(header.getBoundingClientRect().height+16)+'px');
    header.style.setProperty('--mch-viewport',document.documentElement.clientWidth+'px');
    if(document.body.classList.contains('mch-home-grid'))document.body.style.setProperty('--mch-layout-width','min(var(--mch-layout-max),calc('+document.documentElement.clientWidth+'px - var(--mch-layout-gutter)))');
    header.style.setProperty('--mch-offset',-(bodyRect.left+pad)+'px');
    if(document.body.classList.contains('mch-home-grid')){
      const main=document.querySelector('body>main#molitor-main-content');
      const nav=header.querySelector('.mch-wrap');
      if(main&&nav){
        main.style.setProperty('--mch-home-shift','0px');
        const delta=nav.getBoundingClientRect().left-main.getBoundingClientRect().left;
        main.style.setProperty('--mch-home-shift',delta+'px');
      }
    }
    const pageFooter=document.getElementById('molitor-corporate-footer');
    if(pageFooter){
      pageFooter.style.setProperty('--mch-viewport',document.documentElement.clientWidth+'px');
      pageFooter.style.setProperty('--mch-offset',-(bodyRect.left+pad)+'px');
    }
  }
  // A reserved desktop scrollbar gutter changes the body content origin.
  // Re-measure after all page styles, fonts and load-time layout changes.
  fitMasthead();window.addEventListener('resize',fitMasthead,{passive:true});
  window.addEventListener('load',fitMasthead,{once:true});
  document.fonts?.ready.then(()=>requestAnimationFrame(fitMasthead));
  if(document.body.classList.contains('mch-home-grid')){
    const root=document.documentElement;
    root.style.setProperty('scrollbar-gutter','auto','important');
    requestAnimationFrame(fitMasthead);
  }
  if('ResizeObserver' in window){const observer=new ResizeObserver(fitMasthead);observer.observe(document.body);observer.observe(header);}
  const suppress=el=>{if(el&&!header.contains(el)){el.dataset.mchSuperseded='true';el.style.setProperty('display','none','important');}};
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

  function renderCorporateFooter(){
    if(!editorial||onHome)return;
    let f=document.getElementById('molitor-corporate-footer');
    if(!f){f=document.createElement('div');f.id='molitor-corporate-footer';f.setAttribute('role','contentinfo');document.body.append(f);}
    const de=current()==='de',home=de?'/de.html':'/';
    const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text)n.textContent=text;return n};
    const a=(label,href)=>{const n=el('a','',label);n.href=href;return n};
    const wrap=el('div','mcf-wrap'),cols=el('div','mcf-columns'),brand=el('div','');
    const logo=a('MOLITOR',home);logo.className='mcf-brand';const image=el('img','');image.src='/molitor-logo.svg';image.alt='';logo.prepend(image);
    brand.append(logo,el('p','',de?'Unabhängige Endocannabinoid-Forschung und offenes Wissen aus Deutschland.':'Independent endocannabinoid research and open knowledge from Germany.'),el('p','','Marcel Molitor'));cols.append(brand);
    const sections=[
      [de?'Forschung':'Research',[[de?'Forschungsfelder':'Research fields',de?'/research-fields/de.html':'/research-fields/index.html'],[de?'Hypothesenregister':'Hypothesis register','/research-notes/?lang='+(de?'de':'en')],[de?'Forschungsdaten':'Research data',de?'/research-fields/data-de.html':'/research-fields/data.html'],[de?'Publikationen':'Publications',de?'/research-notes/publications-de.html':'/research-notes/publications.html'],[de?'Forschungsstandards':'Research standards','/research-notes/research-standards.html']]],
      [de?'Wissen':'Knowledge',[[de?'Wissensatlanten':'Knowledge atlases',home+'#research-project-catalog'],[de?'Forschungsradar':'Research radar',de?'/research-fields/radar-de.html':'/research-fields/radar.html'],[de?'Fachbibliothek':'Science library',de?'/ecs-lesereihe/':'/ecs-lesereihe/en.html'],[de?'Projektarchiv':'Project archive',de?'/archiv/de.html':'/archiv/index.html']]],
      ['MOLITOR',[[de?'Über mich':'About',de?'/ueber-mich/':'/ueber-mich/en.html'],[de?'Hilfe':'Help',de?'/hilfe/':'/hilfe/en.html'],['Social Media',de?'/social/de.html':'/social/'],[de?'Unterstützen':'Support',home+'#unterstuetzen']]]
    ];
    for(const [title,list] of sections){const col=el('div','mcf-column');col.setAttribute('role','navigation');col.setAttribute('aria-label',title);col.append(el('div','mcf-column-title',title),...list.map(([label,href])=>a(label,href)));cols.append(col)}
    const legal=el('div','mcf-legal');legal.append(el('span','','© '+new Date().getFullYear()+' Marcel Molitor'),a(de?'Impressum':'Legal notice','/impressum.html'),a(de?'Datenschutz':'Privacy',de?'/datenschutz.html':'/datenschutz.html#english'),a(de?'Zurück nach oben ↑':'Back to top ↑','#'));
    wrap.append(cols,legal);f.replaceChildren(wrap);
    // Replace only the old global footer, never scientific citations or local notes.
    for(const old of document.querySelectorAll('.mr-site-end,.tonus-footer'))suppress(old);
    fitMasthead();
  }
  renderCorporateFooter();
  new MutationObserver(()=>{render();renderCorporateFooter()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
})();

