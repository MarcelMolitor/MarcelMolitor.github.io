(()=>{const btn=document.getElementById("molitor-mobile-menu"),links=document.getElementById("molitor-main-navlinks");if(!btn||!links||!window.matchMedia)return;const mobile=matchMedia("(max-width:700px)");let open=false;function render(){btn.hidden=!mobile.matches;btn.setAttribute("aria-expanded",String(mobile.matches&&open));links.dataset.collapsed=String(mobile.matches&&!open)}btn.addEventListener("click",()=>{open=!open;render()});document.addEventListener("click", event => {
  const link = event.target.closest("#molitor-main-navlinks a, .molitor-intro-paths a");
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
