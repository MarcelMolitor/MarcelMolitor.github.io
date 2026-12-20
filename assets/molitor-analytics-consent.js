/* MOLITOR Research: optional, shared analytics consent. */
(() => {
  'use strict';
  if (window.molitorAnalyticsReady) return;
  window.molitorAnalyticsReady = true;
  const key = 'molitor-analytics-choice-v1', id = 'G-5GZ6WD99E1';
  let choice = null, loaded = false, scriptState = 'pending';
  try { choice = localStorage.getItem(key); } catch {}
  if (choice !== 'yes' && choice !== 'no') choice = null;
  const de = () => document.documentElement.lang.toLowerCase().startsWith('de');
  const t = (g,e) => de() ? g : e;
  const panel = document.createElement('section');
  panel.id = 'molitor-analytics-settings';
  panel.setAttribute('aria-label', 'Analytics / Datenschutz');
  const panelBase = 'box-sizing:border-box;max-width:680px;width:calc(100% - 24px);margin:8px auto;font:14px/1.45 system-ui;overflow-wrap:anywhere';
  panel.style.cssText = panelBase;
  const heading = document.createElement('strong');
  const description = document.createElement('p');
  description.style.margin = '6px 0';
  heading.style.cssText = 'display:block;font-size:15px;line-height:1.35';
  const policy = document.createElement('a');
  policy.href = '/datenschutz.html';
  policy.style.color = '#17588b';
  const actions = document.createElement('div');
  actions.style.cssText = 'display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 4px';
  const makeButton = id => {
    const b = document.createElement('button'); b.type = 'button'; b.id = id;
    b.style.cssText = 'font:inherit;color:#0755a4;background:#f5f8fc;border:1px solid #8da7c0;border-radius:8px;min-height:44px;padding:6px 12px;font-weight:600;cursor:pointer;white-space:normal;flex:1 1 140px;text-align:center';
    return b;
  };
  const yes = makeButton('analytics-yes'), no = makeButton('analytics-no'), toggle = makeButton('analytics-toggle');
  const status = document.createElement('p'); status.id = 'analytics-state'; status.setAttribute('role','status');
  status.style.cssText = 'margin:4px 0;font-size:12px;color:#455b73';
  actions.append(yes,no); description.append(document.createTextNode(''),policy);
  panel.append(heading,description,actions,status,toggle);
  function render() {
    heading.textContent = t('Optionale Reichweitenmessung','Optional audience measurement');
    description.firstChild.nodeValue = t('Mit deiner Zustimmung verwenden wir Google Analytics und Tag Manager. Nutzungsdaten können an Google übermittelt werden. Die Website funktioniert auch ohne Zustimmung. ','With your consent we use Google Analytics and Tag Manager. Usage data may be sent to Google. The website works without consent. ');
    policy.textContent = t('Datenschutzerklärung','Privacy policy');
    yes.textContent = t('Analytics erlauben','Allow analytics');
    no.textContent = choice === 'yes' ? t('Widerrufen','Withdraw consent') : t('Ablehnen','Decline');
    status.textContent = choice === 'yes' ? t('Analytics erlaubt','Analytics allowed') : choice === 'no' ? t('Analytics abgelehnt','Analytics declined') : t('Analytics deaktiviert bis zur Zustimmung','Analytics disabled until consent');
    if (choice === 'yes') {
      status.textContent += ' · ' + (scriptState === 'error'
        ? t('Tag Manager konnte nicht geladen werden. Mögliche Ursache ist ein Inhaltsblocker oder ein Netzwerkfehler.', 'Tag Manager failed to load. A content blocker or network error may be responsible.')
        : scriptState === 'loaded'
          ? t('Tag-Manager-Skript geladen. Datenempfang unbestätigt.', 'Tag Manager script loaded. Data receipt unconfirmed.')
          : t('Tag Manager wird geladen …', 'Loading Tag Manager …'));
    }
    toggle.textContent = toggle.getAttribute('aria-expanded') === 'true' ? t('Einstellungen schließen','Close settings') : t('Datenschutzeinstellungen','Privacy settings');
  }
  function expand(open) {
    heading.hidden = description.hidden = actions.hidden = status.hidden = !open;
    heading.style.display = description.style.display = status.style.display = open ? '' : 'none';
    actions.style.display = open ? 'flex' : 'none';
    panel.style.cssText = panelBase + (open ? ';padding:12px 14px;border:1px solid #ccd9e8;border-radius:12px;background:#fff;color:#172b43;text-align:left' : ';padding:0 0 8px;border:0;background:transparent;text-align:center;color:inherit');
    toggle.style.cssText = 'font:inherit;min-height:44px;padding:2px 6px;border:0;background:transparent;color:inherit;cursor:pointer;text-decoration:underline;text-underline-offset:3px';
    if (open && choice === null) panel.style.cssText += ';position:fixed;bottom:12px;bottom:max(12px,env(safe-area-inset-bottom));left:50%;transform:translateX(-50%);z-index:10000;margin:0;max-height:calc(100vh - 24px);overflow:auto;box-shadow:0 6px 24px #142c4626';
    toggle.hidden = false; toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? t('Einstellungen schließen','Close settings') : t('Datenschutzeinstellungen','Privacy settings');
  }
  function save(v) {
    choice = v;
    try { localStorage.setItem(key,v); } catch {}
  }
  function start() {
    if (choice !== 'yes' || loaded) return;
    loaded = true; window['ga-disable-'+id] = false;
    window.dataLayer = window.dataLayer || [];
    function gtag(){ window.dataLayer.push(arguments); }
    gtag('consent','default',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    window.dataLayer.push({'gtm.start':Date.now(),event:'gtm.js'});
    window.dataLayer.push({event:'molitor_analytics_consent'});
    const script = document.createElement('script'); script.async = true;
    script.onload = () => { scriptState = 'loaded'; render(); };
    script.onerror = () => { scriptState = 'error'; render(); };
    script.src = 'https://www.googletagmanager.com/gtm.js?id=GTM-WCZN4MMV';
    document.head.appendChild(script);
  }
  function clearCookies() {
    for (const item of document.cookie.split(';')) {
      const name = item.split('=')[0].trim();
      if (/^_ga(?:_|$)/.test(name)) {
        document.cookie = name+'=; Max-Age=0; path=/';
        document.cookie = name+'=; Max-Age=0; path=/; domain='+location.hostname;
      }
    }
  }
  yes.addEventListener('click',()=>{save('yes'); start(); render(); expand(false); toggle.focus({preventScroll:true});});
  no.addEventListener('click',()=>{
    save('no'); window['ga-disable-'+id] = true;
    clearCookies();
    if (loaded) { location.reload(); return; }
    render(); expand(false); toggle.focus({preventScroll:true});
  });
  toggle.addEventListener('click',()=>{const open = toggle.getAttribute('aria-expanded') !== 'true'; expand(open); if(open) yes.focus();});
  function openFromHash() {
    if (['#molitor-analytics-settings','#analytics-yes','#analytics-no'].includes(location.hash)) { expand(true); panel.scrollIntoView({block:'nearest'}); }
  }
  document.addEventListener('click',event=>{
    if(choice !== 'yes' || !loaded || window['ga-disable-'+id]) return;
    const link=event.target.closest?.('a[href]'); if(!link)return;
    let url;try{url=new URL(link.href,location.href)}catch{return}
    if(url.origin!==location.origin)return;
    const projectMap={'epub-leser':'epub_reader','tetherlume':'tetherlume','digitalcare':'digitalcare','fotolimit':'fotolimit','research-notes':'research_notes','ecs-hypothesen':'ecs_hypotheses','ecs-evidenzatlas':'ecs_evidence','ecs-food-atlas':'ecs_food_atlas','ecs-wissensatlas':'ecs_knowledge_atlas','downloads':'downloads'};
    const project=projectMap[url.pathname.split('/')[1]];
    if(project)window.dataLayer.push({event:'molitor_project_click',molitor_project:project,molitor_language:de()?'de':'en'});
  });
  document.body.append(panel);
  render(); expand(choice === null);
  window.addEventListener('hashchange',openFromHash);
  new MutationObserver(render).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
  if(choice==='yes')start(); else window['ga-disable-'+id]=true;
  openFromHash();
})();
