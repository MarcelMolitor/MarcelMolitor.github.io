/* Accessible responsive disclosure for existing MOLITOR research navigation. */
(() => {
 'use strict';
 const navs = document.querySelectorAll('.mr-global-header .mr-global-nav');
 for (const [index,nav] of Array.from(navs).entries()) {
   if(nav.dataset.mrEnhanced || !nav.querySelector('.mr-brand')) continue;
   const links = Array.from(nav.children).filter(el => el.matches('a:not(.mr-brand)'));
   if (!links.length) continue;
   const menu = document.createElement('button');
   menu.type='button'; menu.className='mr-nav-toggle';
   const group=document.createElement('div');
   group.className='mr-nav-links'; group.id='mr-nav-links-'+index;
   menu.setAttribute('aria-controls',group.id); menu.setAttribute('aria-expanded','false');
   const isGerman=()=>document.documentElement.lang.toLowerCase().startsWith('de');
   const render=()=>{const open=menu.getAttribute('aria-expanded')==='true'; menu.textContent=isGerman()?(open?'Menü schließen':'Menü ☰'):(open?'Close menu':'Menu ☰');};
   const setOpen=open=>{menu.setAttribute('aria-expanded',String(open));render();};
   nav.append(menu,group);
   for(const link of links)group.append(link);
   nav.dataset.mrEnhanced='true'; render();
   menu.addEventListener('click',()=>setOpen(menu.getAttribute('aria-expanded')!=='true'));
   nav.addEventListener('keydown',event=>{if(event.key==='Escape'&&menu.getAttribute('aria-expanded')==='true'){setOpen(false);menu.focus();}});
   group.addEventListener('click',event=>{if(event.target.closest('a'))setOpen(false);});
   new MutationObserver(render).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
 }
})();
