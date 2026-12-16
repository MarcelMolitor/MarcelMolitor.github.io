"""Live Chromium reader smoke test for all 14 current editions at two widths.

Tests real book opening, visible iframe content, pagination by EPUB CFI,
table-of-contents navigation, viewport containment and catalogue return.
Screenshots are evidence for subsequent visual inspection, not proof of
typographic perfection. No user account, uploads or personal data are used.
"""
import asyncio
import json
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from playwright.async_api import async_playwright
from audit_books_live import BASE, DE, EN

OUT = Path("books-reader-quality")
DEVICES = {"desktop": {"width": 1440, "height": 900},
           "mobile": {"width": 390, "height": 844}}
CFI = """() => {
  const keys=Object.keys(localStorage).filter(k=>k.startsWith('epubleser:pos:'));
  for(const k of keys) {
    try {const p=JSON.parse(localStorage.getItem(k));if(p && p.cfi) return p.cfi;} catch(e) {}
  }
  return null;
}"""
RENDERED = """() => {
  const v=document.querySelector('#viewer');
  if(!v || !v.getBoundingClientRect().width) return false;
  const r=v.getBoundingClientRect();
  return [...v.querySelectorAll('iframe')].some(f=>{
    const a=f.getBoundingClientRect();
    const d=f.contentDocument;
    return a.width>0 && a.height>0 && a.right>r.left && a.left<r.right
      && a.bottom>r.top && a.top<r.bottom && d && d.body
      && ((d.body.innerText||'').trim().length>=20
          || [...d.images].some(i=>i.complete&&i.naturalWidth>0)
          || !!d.querySelector('svg'));
  });
}"""
LAYOUT = """() => {
  const v=document.querySelector('#viewer').getBoundingClientRect();
  const width=document.documentElement.clientWidth;
  const height=document.documentElement.clientHeight;
  const check=id=>{
    const el=document.querySelector(id);if(!el) return false;
    const r=el.getBoundingClientRect(),s=getComputedStyle(el);
    return s.display!=='none' && s.visibility!=='hidden' && r.width>0 && r.height>0
      && r.left>=-3 && r.top>=-3 && r.right<=width+3 && r.bottom<=height+3;
  };
  return {width,height,scrollWidth:document.documentElement.scrollWidth,
    viewerWidth:Math.round(v.width),viewerHeight:Math.round(v.height),
    contained:v.left>=-3 && v.right<=width+3 && v.top>=-3 && v.bottom<=height+3,
    close:check('#btn-close'),toc:check('#btn-toc'),
    forward:check('#btn-next')||check('#btn-next-side')};
}"""
async def cfi(page):
    await page.wait_for_function(CFI, timeout=30000)
    return await page.evaluate(CFI)
async def changed(page, previous):
    await page.wait_for_function(
        "(old) => {const f="+CFI+";const p=f();return !!p&&p!==old;}",
        arg=previous, timeout=18000)
    await page.wait_for_function(RENDERED, timeout=18000)
    return await page.evaluate(CFI)
async def one(browser, sem, device, lang, book):
    async with sem:
        context = await browser.new_context(viewport=DEVICES[device],
                    device_scale_factor=1, reduced_motion="reduce",
                    is_mobile=(device=="mobile"), has_touch=(device=="mobile"))
        page = await context.new_page()
        page.set_default_timeout(15000)
        result={"device":device,"language":lang,"book":book,"success":False,
                "steps":{},"page_errors":[]}
        page.on("pageerror", lambda exc: result["page_errors"].append(str(exc)[:500]))
        slug=f"{device}-{book.removesuffix('.epub')}"
        catalog=BASE+("/ecs-lesereihe/" if lang=="de" else "/ecs-lesereihe/en.html")
        try:
            response=await page.goto(catalog, wait_until="domcontentloaded",timeout=45000)
            assert response and response.ok, "Catalogue request failed"
            hrefs=await page.locator("a[href]").evaluate_all("(a)=>a.map(x=>x.href)")
            match=[]
            for h in hrefs:
                u=urlsplit(h)
                q=parse_qs(u.query)
                if (u.netloc=="marcelmolitor.github.io" and u.path=="/epub-leser/"
                    and q.get("lang")==[lang]
                    and q.get("book")==["/ecs-lesereihe/"+book]):
                    match.append(h)
            assert match, "No language-specific reader link in actual catalogue"
            result["steps"]["catalogue_link"]=True
            response=await page.goto(match[0],referer=catalog,
                    wait_until="domcontentloaded",timeout=45000)
            assert response and response.ok, "Reader request failed"
            await page.locator("#reader").wait_for(state="visible",timeout=45000)
            await page.locator("#r-loading").wait_for(state="hidden",timeout=45000)
            await page.wait_for_function(RENDERED,timeout=30000)
            before=await cfi(page)
            result["steps"]["rendered_book"]=True
            result["title"]=(await page.locator("#r-book-title").inner_text()).strip()
            assert result["title"] and result["title"] not in ("Buch","Book"), "No loaded title"
            layout=await page.evaluate(LAYOUT)
            result["layout"]=layout
            await page.screenshot(path=str(OUT/(slug+"-open.png")),animations="disabled")
            assert (layout["contained"] and layout["scrollWidth"]<=layout["width"]+3
                    and layout["close"] and layout["toc"] and layout["forward"]
                    and layout["viewerWidth"]>100 and layout["viewerHeight"]>100), "Reader layout or controls overflow viewport"
            result["steps"]["viewport"]=True
            next_button=page.locator("#btn-next")
            if not await next_button.is_visible():
                next_button=page.locator("#btn-next-side")
            assert await next_button.is_enabled(), "Forward control disabled on opening"
            await next_button.click()
            after=await changed(page,before)
            result["steps"]["page_turn"]=True
            await page.locator("#btn-toc").click()
            links=page.locator("#toc-list a")
            await links.first.wait_for(state="visible",timeout=20000)
            count=await links.count()
            assert count>=2, "Fewer than two table-of-contents entries"
            result["toc_entries"]=count
            target=links.last
            result["toc_target"]=(await target.inner_text()).strip()
            await target.click()
            await page.locator("#drawer").wait_for(state="hidden")
            final=await changed(page,after)
            result["steps"]["toc_navigation"]=True
            result["chapter"]=(await page.locator("#r-chapter").inner_text()).strip()
            result["cfi_changed"]=(before!=after and after!=final)
            await page.screenshot(path=str(OUT/(slug+"-chapter.png")),animations="disabled")
            await page.locator("#btn-close").click()
            await page.wait_for_url(lambda u: urlsplit(u).path==urlsplit(catalog).path,
                                    timeout=20000)
            result["steps"]["return_to_catalogue"]=True
            result["success"]=True
        except Exception as exc:
            result["error"]=str(exc)[:1200]
            try:
                await page.screenshot(path=str(OUT/(slug+"-failure.png")),
                                      animations="disabled",timeout=5000)
            except Exception:
                pass
        finally:
            await context.close()
        print(json.dumps(result,ensure_ascii=False),flush=True)
        return result

async def main():
    OUT.mkdir(exist_ok=True)
    async with async_playwright() as p:
        browser=await p.chromium.launch()
        sem=asyncio.Semaphore(3)
        tasks=[one(browser,sem,device,lang,book)
               for device in DEVICES for lang,books in (("de",DE),("en",EN))
               for book in books]
        results=await asyncio.gather(*tasks)
        await browser.close()
    report={"scope":"Live Chromium smoke test; screenshots require human visual review",
            "expected":28,"passed":sum(r["success"] for r in results),"results":results}
    (OUT/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",
                                   encoding="utf-8")
    print(f"Reader cases passed: {report['passed']}/28",flush=True)
    if report["passed"]!=28:
        raise SystemExit(1)
if __name__=="__main__":
    asyncio.run(main())
