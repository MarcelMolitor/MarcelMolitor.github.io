(()=>{const btn=document.getElementById("molitor-mobile-menu"),links=document.getElementById("molitor-main-navlinks");if(!btn||!links||!window.matchMedia)return;const mobile=matchMedia("(max-width:700px)");let open=false;function render(){btn.hidden=!mobile.matches;btn.setAttribute("aria-expanded",String(mobile.matches&&open));links.dataset.collapsed=String(mobile.matches&&!open)}btn.addEventListener("click",()=>{open=!open;render()});document.addEventListener("click", event => {
  const link = event.target instanceof Element ? event.target.closest("#molitor-main-navlinks a, .molitor-intro-paths a") : null;
  if (!link || event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;

  const fromMenu = links.contains(link) && mobile.matches;
  if (fromMenu) {
    open = false;
    render();
  }

  const href = link.getAttribute("href") || "";
  if (!href.startsWith("#")) return;
  const target = document.getElementById(href.slice(1));
  if (target) {
    if (!target.hasAttribute("tabindex")) target.setAttribute("tabindex", "-1");
    target.focus({preventScroll: true});
  } else if (fromMenu) {
    btn.focus();
  }
});document.addEventListener("keydown",e=>{if(e.key==="Escape"&&mobile.matches&&open){open=false;render();btn.focus()}});const change=()=>{open=false;render()};if(mobile.addEventListener)mobile.addEventListener("change",change);else if(mobile.addListener)mobile.addListener(change);render()})();

/* Preserve shared homepage section when switching language. No automatic redirect. */
(()=>{
  const shared=new Set(["ueber","aging-clock-feature","future-research-concepts","latest-research-update","molitor-quick-access","projekte","android-apps","windows-apps","research-projects","ecs-focus-title","ecs-program-directions","research-publications","ecs-research-frontier","microglia-research","research-project-catalog","digital-tools","editorial-title","bibliothek","ecs-news","unterstuetzen","molitor-safety-spotlight","molitor-dual"]);
  function sync(){
    const hash=location.hash.slice(1);
    const target=hash==="project-finder"?"research-projects":shared.has(hash)?hash:"";
    document.querySelectorAll(".molitor-lang a[hreflang],a[data-language-fallback]").forEach(a=>{
      const lang=a.hreflang;
      if(lang!=="de"&&lang!=="en")return;
      const alternate=document.querySelector('link[rel="alternate"][hreflang="'+lang+'"]');
      if(!alternate)return;
      const url=new URL(alternate.href);
      url.hash=target;
      a.href=url.href;
    });
  }
  // Redirect legacy finder links to the research overview.
  const current=new URL(location.href);
  if(current.hash==="#project-finder"){
    current.hash="research-projects";
    current.searchParams.delete("project-search");
    current.searchParams.delete("project-category");
    history.replaceState(history.state,"",current);
    document.getElementById("research-projects")?.scrollIntoView();
  }
  window.addEventListener("hashchange",sync);
  window.addEventListener("popstate",sync);
  window.addEventListener("pageshow",sync);
  sync();
})();
