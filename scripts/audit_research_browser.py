"""Browser smoke test of the checked-out ECS portal, not the live deployment."""
import asyncio
import csv
import hashlib
import json
from pathlib import Path
from playwright.async_api import async_playwright

PAGES = ["/", "/de.html", "/research-fields/de.html",
         "/research-notes/?lang=de", "/research-notes/publications-de.html",
         "/ecs-rezeptorenkarte/", "/ecs-lipidnetz/", "/ecs-signalwege/",
         "/ecs-forschungslabor/", "/ecs-lesereihe/", "/archiv/de.html",
         "/ecs-forschungslabor/en.html", "/ecs-bioinformatik/", "/ecs-bioinformatik/en.html",
         "/ecs-bioinformatik/expression.html", "/ecs-bioinformatik/variants.html",
         "/research-notes/microglia-research.html", "/research-notes/microglia-research-de.html",
         "/research-notes/rs324420.html", "/research-notes/cb2-endosomal-tlr-lysosome-axis.html",
         "/research-notes/gpr55-transcript-report.html", "/research-notes/gpr55-publication.html",
         "/research-notes/gpr55-publication-de.html", "/research-notes/research-standards.html",
         "/research-notes/tools.html", "/ecs-rezeptorenkarte/en.html", "/ecs-lipidnetz/en.html",
         "/ecs-signalwege/en.html", "/ecs-lesereihe/en.html", "/archiv/index.html"]
BOOK_PAGES = [f"/ecs-lesereihe/{name}{suffix}.html"
              for name in ("ecs-grundlagen", "ecs-darm", "ecs-rezeptoren")
              for suffix in ("", "-en")]
PAGES += BOOK_PAGES
CALCULATOR = "/research-notes/mol-ecs-004-sample-calculator.html"
PAGES.append(CALCULATOR)
GPR55_DASHBOARD = "/research-notes/gpr55-quality-dashboard.html"
PAGES.append(GPR55_DASHBOARD)
RECEPTOR_COMPARISON = "/research-notes/bio-003.html"
PAGES.append(RECEPTOR_COMPARISON)
STRUCTURE_LIBRARY = "/research-notes/bio-008.html"
PAGES.append(STRUCTURE_LIBRARY)
CONTACT_REPORT = "/ecs-bioinformatik/gpr55-contact-comparison.html"
PAGES.append(CONTACT_REPORT)
PROFILE_PAGES = ["/ueber-mich/", "/ueber-mich/en.html"]
PAGES += PROFILE_PAGES
PUBLICATION_PAGES = ["/research-notes/publications-de.html", "/research-notes/publications.html"]
PAGES.append(PUBLICATION_PAGES[1])
DATA_PAGES = ["/research-fields/data-de.html", "/research-fields/data.html"]
PAGES += DATA_PAGES
FIELD_PAGES = ["/research-fields/de.html", "/research-fields/index.html"]
PAGES.append(FIELD_PAGES[1])
FIELD_DETAIL_NAMES = ["receptor-biology","neuroimmunology","lipid-metabolism","genetics","systems-biology","nutrition"]
FIELD_DETAIL_PAGES = [f"/research-fields/{name}{suffix}.html" for name in FIELD_DETAIL_NAMES for suffix in ("","-de")]
PAGES += FIELD_DETAIL_PAGES
PAGES.append("/research-notes/?lang=en")
MOL_ECS_002_REPORT = "/research-notes/mol-ecs-002-abschlussbericht.html"
MOL_ECS_002_REPORT_PAGES = [MOL_ECS_002_REPORT+"?lang="+lang+"#"+lang
                            for lang in ("de", "en")]
PAGES += MOL_ECS_002_REPORT_PAGES
NAPEPLD_FAAH_REPORT_PAGES = {
    "de": "/research-notes/napepld-faah-abschlussbericht-de.html",
    "en": "/research-notes/napepld-faah-abschlussbericht.html",
}
PAGES += list(NAPEPLD_FAAH_REPORT_PAGES.values())
VIEWPORTS = {"desktop": {"width": 1440, "height": 900},
             "mobile": {"width": 390, "height": 844},
             "compact": {"width": 320, "height": 720}}
OUT = Path("browser-quality")
BASE = "http://127.0.0.1:8000"

# Regression: editorial text must remain readable regardless of OS theme.
CONTRAST_REPORTS = ["/research-notes/gpr55-v23-c/index.html",
                    "/research-notes/gpr55-v23-c/index-de.html",
                    "/research-notes/cnr2-transcript-detection-report.html"]
REPORT_CONTRAST_JS = r"""() => {
    const rgb = s => s.match(/[\d.]+/g)?.map(Number) || [];
    const luminance = a => a.slice(0,3).map(v => {
        v /= 255; return v <= .04045 ? v/12.92 : ((v+.055)/1.055)**2.4;
    }).reduce((a,v,i) => a+v*[.2126,.7152,.0722][i],0);
    function background(e) {
        for (let n=e;n;n=n.parentElement) {
            const s=getComputedStyle(n), a=rgb(s.backgroundColor);
            if(s.backgroundImage!=="none") return null;
            if(a.length===3 || a[3]===1) return a;
            if(a.length===4 && a[3]>0) return null;
        }
        return [255,255,255];
    }
    let checked=0, failures=[];
    for (const e of document.querySelectorAll('main h1,main h2,main h3,main p,main th,main td,main a,main li,main small,main code')) {
        const s=getComputedStyle(e);
        if(!e.getClientRects().length || e.closest('nav,footer,[hidden]') || !e.textContent.trim() || s.visibility!=="visible") continue;
        const fg=rgb(s.color), bg=background(e);
        if(!bg || fg.length<3 || (fg.length===4 && fg[3]<1)) continue;
        const a=luminance(fg), b=luminance(bg), ratio=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);
        checked++;
        if(ratio<4.5) failures.push({text:e.textContent.trim().slice(0,80),ratio});
    }
    return {checked, failures};
}"""

async def audit_report_contrast(browser, results):
    for scheme in ("light", "dark"):
        for device in ("desktop", "mobile"):
            context = await browser.new_context(viewport=VIEWPORTS[device], color_scheme=scheme, reduced_motion="reduce")
            async def local_only(route):
                if route.request.url.startswith(BASE + "/"):
                    await route.continue_()
                else:
                    await route.abort()
            await context.route("**/*", local_only)
            for path in CONTRAST_REPORTS:
                page = await context.new_page()
                errors = []
                try:
                    response = await page.goto(BASE + path, wait_until="domcontentloaded", timeout=20000)
                    if not response or response.status >= 400:
                        raise RuntimeError("Contrast test navigation failed")
                    await page.locator("#molitor-corporate-header").wait_for(state="visible", timeout=5000)
                    await page.locator("main h1:visible").first.wait_for(state="visible", timeout=5000)
                    data = await page.evaluate(REPORT_CONTRAST_JS)
                    if data["checked"] < 10:
                        errors.append("Insufficient readable text samples")
                    for item in data["failures"]:
                        errors.append(f"Text contrast below 4.5:1 ({item['ratio']:.2f}): {item['text']}")
                except Exception as exc:
                    errors.append(str(exc))
                finally:
                    results.append({"path": path, "device": device + "-contrast-" + scheme, "errors": errors, "warnings": []})
                    await page.close()
            await context.close()

async def audit_analytics_consent(browser, results):
    """Test actual consent script in an isolated long page; never send analytics."""
    script_path = "/assets/molitor-analytics-consent.js"
    fixture_path = "/__consent-regression-test__"
    gtm_url = "https://www.googletagmanager.com/gtm.js?id=GTM-WCZN4MMV"
    for device, viewport in VIEWPORTS.items():
        for lang in ("de", "en"):
            for action, fail_load in (("allow", False), ("allow", True), ("decline", False)):
                context = await browser.new_context(viewport=viewport, reduced_motion="reduce")
                errors, gtm_requests = [], []
                case = f"analytics-consent/{lang}/{action}" + ("-blocked" if fail_load else "")
                async def local_fixture(route):
                    url = route.request.url
                    if url == BASE + fixture_path:
                        await route.fulfill(content_type="text/html", body=(
                            f'<!doctype html><html lang="{lang}"><head><meta name="viewport" '
                            'content="width=device-width, initial-scale=1"></head>'
                            '<body><main style="height:6000px">Consent regression fixture</main>'
                            f'<script src="{script_path}"></script></body></html>'))
                    elif url == BASE + script_path:
                        await route.fulfill(content_type="application/javascript",
                                            body=Path(script_path.lstrip("/")).read_text(encoding="utf-8"))
                    elif (url.startswith("https://www.googletagmanager.com/gtm.js?")
                          and "GTM-WCZN4MMV" in url):
                        # Match the GTM resource by host/path and container ID rather
                        # than full URL equality: browsers or GTM may append query
                        # parameters without changing which resource is being mocked.
                        gtm_requests.append(url)
                        if fail_load:
                            await route.abort()
                        else:
                            await route.fulfill(content_type="application/javascript",
                                                body="window.__molitorMockGtmLoaded = true;")
                    else:
                        await route.abort()
                await context.route("**/*", local_fixture)
                page = await context.new_page()
                page.on("pageerror", lambda error: errors.append(str(error)))
                try:
                    page.set_default_timeout(5000)
                    await page.goto(BASE + fixture_path)
                    await page.locator("#analytics-yes").wait_for(state="visible")
                    assert not gtm_requests, "GTM loaded before consent"
                    assert await page.evaluate("window['ga-disable-G-5GZ6WD99E1'] === true")
                    await page.evaluate("window.scrollTo(0, 900)")
                    before = await page.evaluate("window.scrollY")
                    assert before >= 800, "Fixture must be scrolled away from footer"
                    await page.locator("#analytics-yes" if action == "allow" else "#analytics-no").click()
                    await page.locator("#analytics-yes").wait_for(state="hidden")
                    after = await page.evaluate("window.scrollY")
                    assert abs(after - before) <= 2, f"Consent moved scroll position: {before} -> {after}"
                    assert await page.evaluate("localStorage.getItem('molitor-analytics-choice-v1')") == (
                        "yes" if action == "allow" else "no")
                    if action == "allow":
                        if not fail_load:
                            # Confirm that the intercepted mock script executed. Include
                            # route and page diagnostics if it did not, so the next run
                            # identifies the failing boundary rather than a generic timeout.
                            try:
                                await page.wait_for_function(
                                    "window.__molitorMockGtmLoaded === true", timeout=5000)
                            except Exception as exc:
                                diagnostic = await page.evaluate("""() => ({
                                    scripts: [...document.scripts].map(s => s.src),
                                    status: document.getElementById('analytics-state')?.textContent,
                                    readyState: document.readyState,
                                    dataLayerEvents: (window.dataLayer || []).map(x => x.event || x[0])
                                })""")
                                raise AssertionError(
                                    f"Mock GTM did not execute; requests={gtm_requests}; "
                                    f"diagnostic={diagnostic}; cause={exc}") from exc
                        try:
                            await page.wait_for_function("""(blocked) => {
                                const status = document.getElementById('analytics-state').textContent;
                                return blocked ? /Inhaltsblocker|content blocker/.test(status)
                                               : /unbestätigt|unconfirmed/.test(status);
                            }""", arg=fail_load, timeout=5000)
                        except Exception as exc:
                            diagnostic = await page.locator("#analytics-state").inner_text()
                            raise AssertionError(
                                f"Consent status did not reach expected state; "
                                f"blocked={fail_load}; status={diagnostic!r}; "
                                f"requests={gtm_requests}; cause={exc}") from exc
                        assert len(gtm_requests) == 1, "Expected exactly one mocked GTM request"
                        assert await page.evaluate("""() => {
                            const d = window.dataLayer;
                            return d[0][0] === 'consent' && d[0][1] === 'default' &&
                                d[0][2].analytics_storage === 'granted' &&
                                d[0][2].ad_storage === 'denied' &&
                                d[0][2].ad_user_data === 'denied' &&
                                d[0][2].ad_personalization === 'denied' &&
                                d.filter(x => x.event === 'molitor_analytics_consent').length === 1;
                        }"""), "Unexpected consent state or duplicate event"
                        await page.reload(wait_until="load")
                        assert len(gtm_requests) == 2, "Persisted consent must load GTM once per page"
                        await page.wait_for_function("document.querySelectorAll('script[src*=\"gtm.js\"]').length === 1")
                        await page.locator("#analytics-toggle").click()
                        async with page.expect_navigation(wait_until="load"):
                            await page.locator("#analytics-no").click()
                        assert await page.evaluate("localStorage.getItem('molitor-analytics-choice-v1')") == "no"
                        assert not await page.locator('script[src*="gtm.js"]').count(), "GTM loaded after withdrawal"
                        assert len(gtm_requests) == 2, "Unexpected GTM request after withdrawal"
                    else:
                        assert not gtm_requests, "GTM loaded despite decline"
                        await page.reload()
                        assert not await page.locator('script[src*="gtm.js"]').count(), "GTM loaded after persisted decline"
                        assert not gtm_requests, "Unexpected GTM request after persisted decline"
                except Exception as exc:
                    errors.append(str(exc) or type(exc).__name__)
                finally:
                    results.append({"path": case, "device": device, "errors": errors, "warnings": []})
                    await context.close()


async def main():
    OUT.mkdir(exist_ok=True)
    results = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for device, viewport in VIEWPORTS.items():
            context = await browser.new_context(viewport=viewport, reduced_motion="reduce")
            # Avoid analytics and other third-party requests in this local test.
            async def local_only(route):
                if route.request.url.startswith(BASE + "/"):
                    await route.continue_()
                else:
                    await route.abort()
            await context.route("**/*", local_only)
            for i, path in enumerate(PAGES):
                page = await context.new_page()
                errors = []
                warnings = []
                navigation_timing = None
                page.on("pageerror", lambda error: errors.append(str(error)))
                try:
                    book_navigations = []
                    def capture_book_request(request):
                        if request.is_navigation_request() and request.frame == page.main_frame:
                            book_navigations.append(request.url)
                    if path in BOOK_PAGES:
                        page.on("request", capture_book_request)
                    response = await page.goto(BASE + path, wait_until="domcontentloaded", timeout=20000)
                    if not response or response.status >= 400:
                        errors.append("HTTP navigation failed")
                    # Capture local navigation timing before functional interactions.
                    # Diagnostic only: this is not Lighthouse or real-user field data.
                    if response and response.status < 400:
                        try:
                            navigation_timing = await page.evaluate("""() => {
                              const n = performance.getEntriesByType('navigation')[0];
                              if (!n) return null;
                              const resources = performance.getEntriesByType('resource');
                              return {
                                dom_content_loaded_ms: Math.round(n.domContentLoadedEventEnd || n.domContentLoadedEventStart),
                                response_end_ms: Math.round(n.responseEnd),
                                resource_count_at_dom_ready: resources.length,
                                stylesheet_count: document.querySelectorAll('link[rel="stylesheet"]').length,
                                inline_style_count: document.querySelectorAll('style').length
                              };
                            }""")
                        except Exception:
                            # Diagnostic failure must not mask functional test results.
                            navigation_timing = None

                    if path in BOOK_PAGES:
                        # These legacy URLs now intentionally redirect to the shared EPUB app.
                        # Check the redirect and edition, not retired HTML reader controls.
                        from urllib.parse import urlparse, parse_qs
                        await page.wait_for_url("**/epub-leser/**", timeout=10000)
                        page.remove_listener("request", capture_book_request)
                        destinations = [urlparse(url) for url in book_navigations if urlparse(url).path == "/epub-leser/"]
                        if not destinations:
                            errors.append("No actual EPUB navigation request captured")
                        destination = destinations[0] if destinations else urlparse(page.url)
                        params = parse_qs(destination.query)
                        english = path.endswith("-en.html")
                        edition = path.rsplit("/", 1)[1].removesuffix(".html").removesuffix("-en")
                        if destination.path != "/epub-leser/" or params.get("lang") != ["en" if english else "de"]:
                            errors.append("Book redirect language or reader route mismatch")
                        if english:
                            if params.get("edition") != [edition]:
                                errors.append("Book redirect edition mismatch")
                        elif params.get("book") != ["/ecs-lesereihe/" + edition + ".epub"]:
                            errors.append("Book redirect EPUB path mismatch")
                        if not await page.locator("#reader").count():
                            errors.append("Shared EPUB reader shell missing")
                        # External EPUB engines are intentionally blocked in this offline audit.
                        # Actual book rendering and reader controls require a separate online test.
                        await page.screenshot(path=str(OUT / f"{device}-{i:02d}-epub-route.png"), timeout=10000, animations="disabled")
                        continue
                    await page.locator("h1:visible").first.wait_for(state="visible", timeout=5000)
                    await page.evaluate("document.fonts.ready")
                    # Corporate navigation must be the same single visible header on all portal pages.
                    masthead = page.locator("#molitor-corporate-header")
                    await masthead.wait_for(state="visible", timeout=5000)
                    if await masthead.count() != 1:
                        errors.append("Corporate header missing or duplicated")
                    legacy_visible = await page.locator(".mr-global-header:visible, .molitor-identity:visible, .research-network-brand:visible, body>header:has(.molitor-brand-lockup):visible").count()
                    if legacy_visible:
                        errors.append("Superseded global navigation is visible")
                    nav_links = masthead.locator(".mch-links > a")
                    if await nav_links.count() != 7:
                        errors.append("Corporate navigation must contain seven links")
                    elif any(not label.strip() for label in await nav_links.all_text_contents()):
                        errors.append("Corporate navigation contains an empty link label")
                    geometry = await masthead.evaluate("""e => ({x:e.getBoundingClientRect().left, w:e.getBoundingClientRect().width, vw:document.documentElement.clientWidth})""")
                    if abs(geometry["x"]) > 2 or abs(geometry["w"]-geometry["vw"]) > 2:
                        errors.append("Corporate header does not span the viewport")
                    theme = await page.evaluate("""() => {
                        if(!document.body.classList.contains('mch-editorial')) return null;
                        const h=document.querySelector('.mch-hero h1');
                        return {paper:getComputedStyle(document.body).backgroundColor,
                                heading:h?getComputedStyle(h).color:null};
                    }""")
                    if theme and (theme["paper"] != "rgb(245, 248, 252)" or
                                  theme["heading"] not in (None, "rgb(20, 44, 70)")):
                        errors.append("Homepage corporate color tokens diverge")

                    layout = await page.evaluate("""() => {
                        const body=document.body;
                        if(!body.classList.contains('mch-layout'))return null;
                        const root=body.querySelector(':scope>.mch-content-width:not(.mch-hero)')||body;
                        const nav=document.querySelector('#molitor-corporate-header .mch-wrap');
                        const a=root.getBoundingClientRect(),b=nav.getBoundingClientRect();
                        return {contentLeft:a.left,contentRight:a.right,headerLeft:b.left,headerRight:b.right};
                    }""")
                    if layout and (abs(layout["contentLeft"]-layout["headerLeft"])>2 or
                                   abs(layout["contentRight"]-layout["headerRight"])>2):
                        errors.append("Content grid does not align with homepage/header grid: " + str(layout))
                    if layout and path not in ("/", "/de.html"):
                        footer = page.locator("#molitor-corporate-footer")
                        if await footer.count() != 1 or not await footer.is_visible():
                            errors.append("Corporate footer missing or duplicated")
                        elif await footer.locator(".mcf-wrap").count() == 1:
                            footer_geometry = await footer.locator(".mcf-wrap").evaluate("""e => ({left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right})""")
                            if abs(footer_geometry["left"]-layout["headerLeft"])>2 or abs(footer_geometry["right"]-layout["headerRight"])>2:
                                errors.append("Footer grid differs from homepage/header grid")
                        if await page.locator(".mr-site-end:visible").count():
                            errors.append("Superseded global footer is visible")
                    if device != "desktop":
                        toggle = masthead.locator(".mch-toggle")
                        await toggle.click()
                        if not await masthead.locator(".mch-links").is_visible() or await toggle.get_attribute("aria-expanded") != "true":
                            errors.append("Corporate mobile navigation did not open")
                        await toggle.click()
                        if await masthead.locator(".mch-links").is_visible() or await toggle.get_attribute("aria-expanded") != "false":
                            errors.append("Corporate mobile navigation did not close")

                    missing_css = await page.evaluate("""() => [...document.querySelectorAll('link[rel=stylesheet]')]
                        .filter(l => new URL(l.href).origin === location.origin && !l.sheet).map(l => l.href)""")
                    errors.extend("Local stylesheet not loaded: " + url for url in missing_css)
                    if path == "/ecs-bioinformatik/variants.html":
                        await page.locator("#results article").first.wait_for(state="visible", timeout=10000)
                    if path.startswith("/ecs-forschungslabor/"):
                        slider = page.locator("#half")
                        previous = await page.locator("#curve").get_attribute("d")
                        await slider.fill("5")
                        if await page.locator("#curve").get_attribute("d") == previous:
                            errors.append("Signal model did not respond to half-life change")
                    if path in FIELD_DETAIL_PAGES:
                        await page.locator(".mr-field-detail-summary").wait_for(state="visible",timeout=5000)
                        field = await page.locator("[data-live-field]").get_attribute("data-live-field")
                        expected_field = f"ECS-{FIELD_DETAIL_NAMES.index(path.split('/')[-1].removesuffix('.html').removesuffix('-de'))+1:02}"
                        if field != expected_field:
                            errors.append("Field detail identifier mismatch")
                        suffix = "-de" if path.endswith("-de.html") else ""
                        data_url = "/research-fields/data"+suffix+".html?field="+expected_field
                        if await page.locator(".mr-field-data-route").get_attribute("href") != data_url:
                            errors.append("Field detail data route mismatch")
                        entries = json.loads(Path("research-fields/data-index.json").read_text(encoding="utf-8"))["entries"]
                        for value in ("hypothesis", "publication", "data"):
                            link = page.locator(f'.mr-field-detail-summary a[data-type="{value}"]')
                            expected_count = sum(e["field"]==expected_field and e["type"]==value for e in entries)
                            if await link.locator("strong").inner_text() != str(expected_count) or await link.get_attribute("href") != data_url+"&type="+value:
                                errors.append("Field detail metric or link mismatch")
                        nav = page.locator(".mr-field-section-nav a")
                        targets = await nav.evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))")
                        if targets != ["#objective","#next-steps","#publication-status","#analyses","#live-hypotheses","#hypotheses"]:
                            errors.append("Field detail section navigation mismatch")
                        crumbs = page.locator(".mr-field-breadcrumb")
                        expected_crumbs = ["/de.html" if suffix else "/", "/research-fields/de.html" if suffix else "/research-fields/index.html"]
                        if await crumbs.locator("a").evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))") != expected_crumbs or await crumbs.locator('[aria-current="page"]').inner_text() != await page.locator("h1").first.inner_text():
                            errors.append("Field breadcrumb navigation mismatch")
                        related = page.locator(".mr-related-fields a")
                        if await related.evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))") != [f"/research-fields/{name}{suffix}.html" for name in FIELD_DETAIL_NAMES]:
                            errors.append("Related research field navigation mismatch")
                        current = page.locator('.mr-related-fields a[aria-current="page"]')
                        if await current.count() != 1 or await current.get_attribute("href") != path:
                            errors.append("Current related field indicator mismatch")
                        for target in targets:
                            if await page.locator(target+' > .mr-field-back[href="#field-contents"]').count() != 1:
                                errors.append("Missing return-to-contents link: "+target)
                        await page.locator('#objective > .mr-field-back').click()
                        if not await page.evaluate("()=>location.hash==='#field-contents' && document.activeElement.id==='field-contents'"):
                            errors.append("Return-to-contents keyboard focus mismatch")
                        await page.locator('.mr-field-section-nav a[href="#live-hypotheses"]').click()
                        await page.locator('.mr-field-section-nav a[aria-current="location"][href="#live-hypotheses"]').wait_for(state="visible",timeout=5000)
                        await page.evaluate("()=>history.replaceState(null,'',location.pathname)")
                        import re
                        register_html = Path("research-notes/index.html").read_text(encoding="utf-8")
                        field_map = json.loads(re.search(r"const fieldMap=(\{[^;]*\});", register_html).group(1))
                        reports = json.loads(re.search(r"const reviews=(\{[^;]*\});", register_html).group(1))
                        hypotheses = json.loads(Path("research-notes/dataset.json").read_text(encoding="utf-8"))["hypotheses"]
                        assigned = [h for h in hypotheses if field_map.get(h["id"]) == expected_field]
                        await page.locator(".mr-live-hypotheses-grid").wait_for(state="visible",timeout=10000)
                        live_cards = page.locator(".mr-live-hypothesis")
                        visible_cards = page.locator(".mr-live-hypothesis:visible")
                        actual_ids = await live_cards.evaluate_all("(nodes)=>nodes.map(n=>n.dataset.hypothesisId)")
                        if actual_ids != [h["id"] for h in assigned]:
                            errors.append("Live hypothesis assignments differ from central register")
                        lang = "de" if suffix else "en"
                        for h in assigned:
                            card = page.locator(f'.mr-live-hypothesis[data-hypothesis-id="{h["id"]}"]')
                            if await card.locator("h3 a").text_content() != h[lang]:
                                errors.append("Live hypothesis title mismatch")
                            expected_reports = ["/research-notes/"+name for name in reports.get(h["id"],[]) if re.fullmatch(r"[A-Za-z0-9._/-]+",name) and ".." not in name]
                            actual_reports = await card.locator(".mr-live-reports a").evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))")
                            if actual_reports != expected_reports or any(not Path(url.lstrip("/")).is_file() for url in actual_reports):
                                errors.append("Live hypothesis report links mismatch: "+h["id"])
                        if assigned:
                            controls = page.locator(".mr-live-filter")
                            await controls.wait_for(state="visible",timeout=5000)
                            for mode in ("","with","without"):
                                await controls.locator("select").first.select_option(mode)
                                expected_ids = [h["id"] for h in assigned if not mode or (mode=="with")==bool([n for n in reports.get(h["id"],[]) if re.fullmatch(r"[A-Za-z0-9._/-]+",n) and ".." not in n])]
                                if await visible_cards.evaluate_all("(nodes)=>nodes.map(n=>n.dataset.hypothesisId)") != expected_ids:
                                    errors.append("Live hypothesis report filter mismatch")
                            await controls.locator("select").first.select_option("")
                            await controls.locator("input[type=search]").fill(assigned[0]["id"])
                            if assigned[0]["id"] not in await visible_cards.evaluate_all("(nodes)=>nodes.map(n=>n.dataset.hypothesisId)"):
                                errors.append("Live hypothesis identifier search mismatch")
                            await controls.locator("input[type=search]").fill("zz_no_matching_hypothesis_zz")
                            if await visible_cards.count() or not await page.locator(".mr-live-empty").is_visible():
                                errors.append("Live hypothesis empty state mismatch")
                            await controls.locator("button").first.click()
                            await controls.locator("#live-hypothesis-sort").select_option("reports")
                            expected_sorted = sorted(assigned,key=lambda h:len([n for n in reports.get(h["id"],[]) if re.fullmatch(r"[A-Za-z0-9._/-]+",n) and ".." not in n]),reverse=True)
                            if await live_cards.evaluate_all("(nodes)=>nodes.map(n=>n.dataset.hypothesisId)") != [h["id"] for h in expected_sorted]:
                                errors.append("Live hypothesis report sorting mismatch")
                            await controls.locator("button").first.click()
                            if await live_cards.evaluate_all("(nodes)=>nodes.map(n=>n.dataset.hypothesisId)") != [h["id"] for h in assigned]:
                                errors.append("Live hypothesis default order reset mismatch")
                            if await visible_cards.count() != len(assigned):
                                errors.append("Live hypothesis reset mismatch")
                            await controls.locator("input[type=search]").fill(assigned[0]["id"])
                            await controls.locator("select").first.select_option("with")
                            await controls.locator("#live-hypothesis-sort").select_option("reports")
                            params = {"hq":assigned[0]["id"],"reports":"with","hsort":"reports"}
                            if await page.evaluate("()=>Object.fromEntries(new URL(location.href).searchParams)") != params:
                                errors.append("Live hypothesis URL parameters mismatch")
                            saved_ids = await visible_cards.evaluate_all("(nodes)=>nodes.map(n=>n.dataset.hypothesisId)")
                            await page.reload(wait_until="domcontentloaded")
                            await controls.wait_for(state="visible",timeout=10000)
                            if await visible_cards.evaluate_all("(nodes)=>nodes.map(n=>n.dataset.hypothesisId)") != saved_ids or await controls.locator("input[type=search]").input_value() != assigned[0]["id"] or await controls.locator("select").first.input_value() != "with" or await controls.locator("#live-hypothesis-sort").input_value() != "reports":
                                errors.append("Live hypothesis shared filters not restored")
                            await page.evaluate("()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async()=>{throw new Error('test denial')}}})")
                            await controls.locator(".mr-live-share").click()
                            await controls.locator(".mr-live-share-url").wait_for(state="visible",timeout=5000)
                            if await controls.locator(".mr-live-share-url").input_value() != page.url.split("#")[0]+"#live-hypotheses":
                                errors.append("Live hypothesis share fallback URL mismatch")
                            await controls.locator("button").first.click()
                            if await page.evaluate("()=>['hq','reports','hsort'].some(k=>new URL(location.href).searchParams.has(k))"):
                                errors.append("Live hypothesis reset left URL parameters")
                            for card in await live_cards.all():
                                local = card.locator(".mr-report-search input")
                                if not await local.count():
                                    continue
                                await card.locator(".mr-live-reports summary").click()
                                report_links = card.locator(".mr-live-reports li a")
                                filename = await report_links.first.text_content()
                                await local.fill(filename)
                                if await card.locator(".mr-live-reports li:visible").count() != 1:
                                    errors.append("Local report filename search mismatch")
                                await local.fill("zz_no_matching_report_zz")
                                if await card.locator(".mr-live-reports li:visible").count():
                                    errors.append("Local report empty filter mismatch")
                                await card.locator(".mr-report-reset").click()
                                if await card.locator(".mr-live-reports li:visible").count() != await report_links.count():
                                    errors.append("Local report reset mismatch")
                                await local.fill("zz_no_matching_report_zz")
                                await controls.locator("button").first.click()
                                if await local.input_value() or await card.locator(".mr-live-reports li:visible").count() != await report_links.count():
                                    errors.append("Global hypothesis reset did not clear local report search")
                                await card.locator(".mr-live-reports summary").click()
                        elif await page.locator(".mr-live-filter").count():
                            errors.append("Unexpected filters for empty field")
                    if path in FIELD_PAGES:
                        await page.locator(".mr-field-summary").wait_for(state="visible",timeout=5000)
                        index = json.loads(Path("research-fields/data-index.json").read_text(encoding="utf-8"))
                        entries = index["entries"]
                        cards = page.locator(".mr-field-directory .field")
                        if await cards.count() != 6:
                            errors.append("Research field directory count mismatch")
                        suffix = "-de" if path.endswith("/de.html") else ""
                        language = "de" if suffix else "en"
                        for value in ("", "hypothesis", "publication", "data"):
                            link = page.locator(f'.mr-field-summary a[data-type="{value}"]')
                            expected_count = sum(not value or e["type"]==value for e in entries)
                            expected_url = "/research-fields/data"+suffix+".html?type="+(value or "all")
                            if await link.locator("strong").inner_text() != str(expected_count) or await link.get_attribute("href") != expected_url:
                                errors.append("Field directory summary mismatch")
                            if not value:
                                target = await context.new_page()
                                try:
                                    await target.goto(await link.evaluate("(a)=>a.href"),wait_until="domcontentloaded")
                                    await target.locator("#filters").wait_for(state="visible",timeout=5000)
                                    if await target.locator("#type").input_value() != "" or await target.locator(".data-entry:visible").count() != len(entries):
                                        errors.append("Catalogue total link does not open all records")
                                finally:
                                    await target.close()
                        for i in range(1,7):
                            field = f"ECS-{i:02}"
                            card = cards.nth(i-1)
                            if await card.locator(".kicker").inner_text() != field:
                                errors.append("Field directory identifier mismatch")
                            for value in ("hypothesis", "publication", "data"):
                                expected_count = sum(e["field"]==field and e["type"]==value for e in entries)
                                if await card.locator(f'.mr-field-counts [data-type="{value}"] dd').inner_text() != str(expected_count):
                                    errors.append("Field directory metric mismatch: "+field)
                            links = await card.locator(".mr-field-actions a").evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))")
                            if links != [f"/research-notes/?lang={language}&field={field}#hypothesis-search",f"/research-fields/data{suffix}.html?field={field}"]:
                                errors.append("Field directory research links mismatch")
                    if path in DATA_PAGES:
                        await page.locator("#filters").wait_for(state="visible",timeout=5000)
                        records = await page.locator(".data-entry").evaluate_all("(nodes)=>nodes.map(n=>({type:n.dataset.type,field:n.dataset.field,text:n.textContent.toLowerCase(),key:n.querySelector('.kicker').textContent}))")
                        visible = page.locator(".data-entry:visible")
                        for value in ("", "hypothesis", "publication", "data"):
                            button = page.locator(f'.mr-data-overview button[data-type="{value}"]')
                            expected = [r["key"] for r in records if not value or r["type"] == value]
                            if await button.locator("strong").inner_text() != str(len(expected)):
                                errors.append("Data dashboard total mismatch")
                            await button.click()
                            if await visible.locator(".kicker").all_text_contents() != expected or await button.get_attribute("aria-pressed") != "true":
                                errors.append("Data dashboard type filter mismatch")
                        await page.locator("#data-reset").click()
                        for value in await page.locator("#field option").evaluate_all("(nodes)=>nodes.map(n=>n.value)"):
                            button = page.locator(f'.mr-data-field-buttons button[data-field="{value}"]')
                            expected_keys = [r["key"] for r in records if r["type"] == "data" and (not value or r["field"] == value)]
                            if await button.locator("strong").inner_text() != str(len(expected_keys)):
                                errors.append("Research field shortcut count mismatch")
                            await button.click()
                            if await visible.locator(".kicker").all_text_contents() != expected_keys or await button.get_attribute("aria-pressed") != "true":
                                errors.append("Research field shortcut selection mismatch")
                        await page.locator("#data-reset").click()
                        await page.locator("#query").fill("GPR55")
                        await page.locator("#field").select_option("ECS-02")
                        await page.locator("#type").select_option("publication")
                        expected = [r["key"] for r in records if r["field"]=="ECS-02" and r["type"]=="publication" and "gpr55" in r["text"]]
                        if await visible.locator(".kicker").all_text_contents() != expected:
                            errors.append("Data combined filter mismatch")
                        for value in ("", "hypothesis", "publication", "data"):
                            shortcut = page.locator(f'.mr-data-overview button[data-type="{value}"] strong')
                            total = sum(r["field"] == "ECS-02" and "gpr55" in r["text"] and (not value or r["type"] == value) for r in records)
                            if await shortcut.inner_text() != str(total):
                                errors.append("Type count ignores search or field: "+value)
                        for button in await page.locator(".mr-data-field-buttons button").all():
                            field = await button.get_attribute("data-field")
                            total = sum(r["type"] == "publication" and "gpr55" in r["text"] and (not field or r["field"] == field) for r in records)
                            if await button.locator("strong").inner_text() != str(total):
                                errors.append("Research field shortcut count does not reflect active search and type")
                        if await page.evaluate("()=>Object.fromEntries(new URL(location.href).searchParams)") != {"q":"GPR55","field":"ECS-02","type":"publication"}:
                            errors.append("Data filter URL mismatch")
                        await page.reload(wait_until="domcontentloaded")
                        await page.locator("#filters").wait_for(state="visible",timeout=5000)
                        if await visible.locator(".kicker").all_text_contents() != expected:
                            errors.append("Data shared filter restore mismatch")
                        index = json.loads(Path("research-fields/data-index.json").read_text(encoding="utf-8"))
                        source_by_id = {entry["id"]: entry for entry in index["entries"]}
                        expected_entries = [source_by_id[key.split(" · ")[0]] for key in expected]
                        async with page.expect_download() as info:
                            await page.locator("#data-export-json").click()
                        download = await info.value
                        payload = json.loads(Path(await download.path()).read_text(encoding="utf-8"))
                        if payload.get("entries") != expected_entries or payload.get("filters") != {"q":"GPR55","field":"ECS-02","type":"publication"} or payload.get("source_commit") != index["source_commit"] or payload.get("scope") != index["scope"]:
                            errors.append("Filtered data JSON export differs from source index")
                        index_sha = hashlib.sha256(Path("research-fields/data-index.json").read_bytes()).hexdigest()
                        if payload.get("schema_version") != 2 or payload.get("selection_count") != len(expected_entries) or payload.get("catalogue_count") != len(index["entries"]) or payload.get("source_index_sha256") != index_sha:
                            errors.append("Filtered data JSON provenance/counts differ")
                        async with page.expect_download() as info:
                            await page.locator("#data-export-csv").click()
                        download = await info.value
                        with Path(await download.path()).open(encoding="utf-8",newline="") as stream:
                            exported = list(csv.DictReader(stream))
                        if len(exported) != len(expected_entries) or any(any(row.get(k) != str(entry.get(k) or "") for k in ("id","field","type","de","en","detail","url","status")) or row.get("source_commit") != index["source_commit"] or row.get("scope") != index["scope"] or row.get("source_url") != payload.get("source_url") for row,entry in zip(exported,expected_entries)):
                            errors.append("Filtered data CSV export differs from source index")
                        if any(row.get("schema_version") != "2" or row.get("selection_count") != str(len(expected_entries)) or row.get("catalogue_count") != str(len(index["entries"])) or row.get("filter_query_json") != json.dumps("GPR55") or row.get("filter_field") != "ECS-02" or row.get("filter_type") != "publication" or row.get("source_index_sha256") != index_sha for row in exported):
                            errors.append("Filtered data CSV provenance/filter metadata differ")
                        await page.evaluate("()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async()=>{throw new Error('test denial')}}})")
                        await page.locator("#data-share").click()
                        await page.locator("#data-filter-link").wait_for(state="visible",timeout=5000)
                        if await page.locator("#data-filter-link").input_value() != page.url:
                            errors.append("Data share fallback URL mismatch")
                        await page.locator("#query").fill("zz_no_matching_record_zz")
                        if await visible.count() or not await page.locator("#data-empty").is_visible():
                            errors.append("Data empty state mismatch")
                        if not await page.locator("#data-export-csv").is_disabled() or not await page.locator("#data-export-json").is_disabled():
                            errors.append("Empty data selection export not disabled")
                        await page.locator("#data-reset").click()
                        if await visible.locator(".kicker").all_text_contents() != [r["key"] for r in records if r["type"] == "data"] or await page.evaluate("()=>Object.fromEntries(new URL(location.href).searchParams)") != {"type":"data"}:
                            errors.append("Data reset mismatch")
                        sections = {"gpr55": 9, "enzymes": 4, "cb2": 20}
                        if await page.locator(".mr-data-result-nav a").evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))") != ["#"+key for key in sections]:
                            errors.append("Result table navigation mismatch")
                        for section_id, expected_count in sections.items():
                            section = page.locator("#"+section_id)
                            rows = await section.locator("table tr").evaluate_all("(nodes)=>nodes.map(row=>Array.from(row.cells,cell=>cell.textContent.trim()))")
                            source_url = await section.locator('.mr-data-result-links a[href$=".json"]').evaluate("(a)=>a.href")
                            method_note = (await section.locator(".mr-data-method-note").inner_text()).strip()
                            caption = await section.locator("table caption").inner_text()
                            if len(rows)-1 != expected_count or str(expected_count) not in caption or not method_note:
                                errors.append("Scientific table row count or context mismatch: "+section_id)
                            if await section.locator(".table-scroll").get_attribute("aria-label") != caption:
                                errors.append("Scientific table accessible caption mismatch: "+section_id)
                            async with page.expect_download() as info:
                                await section.locator(".mr-result-csv").click()
                            download = await info.value
                            with Path(await download.path()).open(encoding="utf-8",newline="") as stream:
                                exported_rows = list(csv.reader(stream))
                            expected_rows = [rows[0]+["source_url","method_note"]]+[row+[source_url,method_note] for row in rows[1:]]
                            if exported_rows != expected_rows:
                                errors.append("Scientific table CSV differs from displayed values or provenance: "+section_id)
                            language = "de" if path.endswith("-de.html") else "en"
                            if download.suggested_filename != f"molitor-{section_id}-{language}.csv":
                                errors.append("Scientific table download filename mismatch: "+section_id)
                    if path in PUBLICATION_PAGES:
                        await page.locator("#publication-filters").wait_for(state="visible", timeout=5000)
                        pub_cards = page.locator(".mr-publication-grid article")
                        visible_pubs = page.locator(".mr-publication-grid article:visible")
                        publications = await pub_cards.evaluate_all("(nodes) => nodes.map(n => ({id:n.id,status:n.dataset.publicationStatus,text:n.textContent.toLowerCase()}))")
                        if not publications or any(p["status"] not in ("archived", "preliminary") for p in publications):
                            errors.append("Publication status data missing or invalid")
                        overview = page.locator(".mr-publication-overview button")
                        if await overview.count() != 3:
                            errors.append("Publication overview card count mismatch")
                        for value in ("", "archived", "preliminary"):
                            button = page.locator(f'.mr-publication-overview button[data-status="{value}"]')
                            expected_ids = [p["id"] for p in publications if not value or p["status"] == value]
                            if await button.locator("strong").inner_text() != str(len(expected_ids)):
                                errors.append("Publication overview total mismatch")
                            await button.click()
                            if await page.locator("#publication-status").input_value() != value or await visible_pubs.evaluate_all("(nodes) => nodes.map(n => n.id)") != expected_ids or await button.get_attribute("aria-pressed") != "true" or await page.locator('.mr-publication-overview button[aria-pressed="true"]').count() != 1:
                                errors.append("Publication overview selection mismatch")
                        await page.locator("#publication-reset").click()
                        sort_records = await pub_cards.evaluate_all("(nodes) => nodes.map(n => ({id:n.id,title:n.querySelector('h2').textContent,date:n.querySelector('.mr-pub-meta').textContent.match(/[0-9]{4}-[0-9]{2}-[0-9]{2}/)?.[0]||''}))")
                        dated = [p for p in sort_records if p["date"]]
                        undated = [p["id"] for p in sort_records if not p["date"]]
                        expected_orders = {
                            "newest": [p["id"] for p in sorted(dated,key=lambda p:p["date"],reverse=True)] + undated,
                            "oldest": [p["id"] for p in sorted(dated,key=lambda p:p["date"])] + undated,
                            "title": await page.evaluate("(records) => records.slice().sort((a,b)=>a.title.localeCompare(b.title,document.documentElement.lang,{sensitivity:'base',numeric:true})).map(p=>p.id)", sort_records),
                            "": [p["id"] for p in sort_records],
                        }
                        for order, expected_ids in expected_orders.items():
                            await page.locator("#publication-sort").select_option(order)
                            if await pub_cards.evaluate_all("(nodes) => nodes.map(n => n.id)") != expected_ids:
                                errors.append("Publication sorting mismatch: "+order)
                        await page.locator("#publication-reset").click()
                        for status in ("", "archived", "preliminary"):
                            await page.locator("#publication-status").select_option(status)
                            for term in ("", "GPR55", "zz_no_matching_publication_zz"):
                                await page.locator("#publication-search").fill(term)
                                expected = [p["id"] for p in publications if (not status or p["status"] == status) and term.lower() in p["text"]]
                                actual = await visible_pubs.evaluate_all("(nodes) => nodes.map(n => n.id)")
                                if actual != expected:
                                    errors.append("Publication search and status filter mismatch")
                                if await page.locator("#publication-count").inner_text() != f"{len(expected)} / {len(publications)}":
                                    errors.append("Publication filter count mismatch")
                                if await page.locator("#publication-empty").is_visible() != (not expected):
                                    errors.append("Publication filter empty state mismatch")
                        await page.locator("#publication-reset").click()
                        if await visible_pubs.count() != len(publications) or await page.locator("#publication-search").input_value() or await page.locator("#publication-status").input_value():
                            errors.append("Publication filters did not reset")
                        await page.locator("#publication-search").fill("zz_no_matching_publication_zz")
                        target = publications[0]["id"]
                        await page.evaluate("(id) => {location.hash=id}", target)
                        await page.locator("#"+target).wait_for(state="visible", timeout=5000)
                        if await visible_pubs.count() != len(publications):
                            errors.append("Publication deep link did not restore hidden target")
                        await page.evaluate("() => history.replaceState(null,'',location.pathname+location.search)")
                        await page.locator("#publication-search").fill("GPR55")
                        await page.locator("#publication-status").select_option("archived")
                        await page.locator("#publication-sort").select_option("newest")
                        params = {"q": "GPR55", "status": "archived", "sort": "newest"}
                        if await page.evaluate("() => Object.fromEntries(new URL(location.href).searchParams)") != params:
                            errors.append("Publication URL filter parameters mismatch")
                        saved_ids = await visible_pubs.evaluate_all("(nodes) => nodes.map(n => n.id)")
                        await page.reload(wait_until="domcontentloaded")
                        await page.locator("#publication-filters").wait_for(state="visible", timeout=5000)
                        if await page.locator("#publication-search").input_value() != "GPR55" or await page.locator("#publication-status").input_value() != "archived" or await page.locator("#publication-sort").input_value() != "newest" or await visible_pubs.evaluate_all("(nodes) => nodes.map(n => n.id)") != saved_ids:
                            errors.append("Publication URL reload did not restore filters")
                        await page.evaluate("() => Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async()=>{throw new Error('test denial')}}})")
                        await page.locator("#publication-share").click()
                        await page.locator("#publication-filter-link").wait_for(state="visible", timeout=5000)
                        if await page.locator("#publication-filter-link").input_value() != page.url:
                            errors.append("Publication share fallback differs from current URL")
                        await page.locator("#publication-reset").click()
                        if await page.evaluate("() => ['q','status','sort'].some(k=>new URL(location.href).searchParams.has(k))") or await visible_pubs.count() != len(publications):
                            errors.append("Publication reset did not clear URL filters")
                        await page.goto(BASE+path+"?status=invalid&sort=invalid",wait_until="domcontentloaded")
                        await page.locator("#publication-filters").wait_for(state="visible",timeout=5000)
                        if await page.locator("#publication-status").input_value() or await page.locator("#publication-sort").input_value() or await visible_pubs.count() != len(publications):
                            errors.append("Invalid publication status was not ignored")
                        await page.goto(BASE+path+"?q=zz_no_matching_publication_zz#"+target,wait_until="domcontentloaded")
                        await page.locator("#"+target).wait_for(state="visible",timeout=5000)
                        if await visible_pubs.count() != len(publications):
                            errors.append("Direct publication link did not override conflicting filter")
                        await page.locator("#publication-reset").click()
                        await page.evaluate("() => history.replaceState(null,'',location.pathname)")
                    if path in PROFILE_PAGES:
                        fields = page.locator(".mr-profile-fields a")
                        methods = page.locator(".mr-profile-methods a")
                        if await fields.count() != 6 or await methods.count() != 4:
                            errors.append("Research profile field or method count mismatch")
                        suffix = "-de" if path == "/ueber-mich/" else ""
                        expected_fields = [f"/research-fields/{name}{suffix}.html" for name in ("receptor-biology","neuroimmunology","lipid-metabolism","genetics","systems-biology","nutrition")]
                        if await fields.evaluate_all("(nodes) => nodes.map(n => n.getAttribute('href'))") != expected_fields:
                            errors.append("Research profile field links mismatch")
                        expected_methods = ["/research-notes/?lang="+("de" if suffix else "en"), "/research-notes/research-standards.html", "/research-fields/data"+suffix+".html", "/research-notes/publications"+suffix+".html"]
                        if await methods.evaluate_all("(nodes) => nodes.map(n => n.getAttribute('href'))") != expected_methods:
                            errors.append("Research profile method links mismatch")
                        portrait = page.locator(".portrait img")
                        await portrait.wait_for(state="visible", timeout=5000)
                        await portrait.evaluate("(img) => img.decode()")
                        if not await portrait.evaluate("(img) => img.naturalWidth > 0"):
                            errors.append("Research profile portrait failed to load")
                        if await page.locator(".mr-profile-links a").count() != 3:
                            errors.append("Research profile resource links missing")
                        publication_path = "/research-notes/publications"+suffix+".html"
                        registry = await context.new_page()
                        try:
                            await registry.goto(BASE+publication_path, wait_until="domcontentloaded")
                            archived = await registry.locator('article[data-publication-status="archived"]').evaluate_all("(nodes) => nodes.map(n => ({id:n.id,title:n.querySelector('h2').textContent,doi:n.querySelector('a[href^=\\\"https://doi.org/\\\"]').getAttribute('href')}))")
                            profile_publications = await page.locator('section[aria-labelledby="profile-publications-title"] .mr-profile-publications li').evaluate_all("(nodes) => nodes.map(n => ({title:n.querySelector('strong').textContent,doi:n.querySelector('a[href^=\\\"https://doi.org/\\\"]').getAttribute('href'),entry:n.querySelector('a[href^=\\\"/research-notes/publications\\\"]').getAttribute('href')}))")
                            expected_publications = [{"title": item["title"], "doi": item["doi"], "entry": publication_path+"#"+item["id"]} for item in archived]
                            if not archived or profile_publications != expected_publications:
                                errors.append("Research profile archived publications differ from registry")
                        finally:
                            await registry.close()
                        toc_targets = await page.locator(".mr-profile-toc a").evaluate_all("(nodes) => nodes.map(n => ({href:n.getAttribute('href'),count:[...document.querySelectorAll('[id]')].filter(e => '#'+e.id===n.getAttribute('href')).length}))")
                        expected_toc = ["#scientific-record","#mission-title","#profile-fields-title","#antrieb","#interessen","#haltung","#research-profile","#research-discovery","#profile-publications-title","#vernetzen"]
                        if [t["href"] for t in toc_targets] != expected_toc or any(t["count"] != 1 for t in toc_targets):
                            errors.append("Research profile navigation targets missing or ambiguous")
                    dimensions = await page.evaluate("""() => ({
                        viewport: document.documentElement.clientWidth,
                        document: document.documentElement.scrollWidth
                    })""")
                    if dimensions["document"] > dimensions["viewport"] + 4:
                        warnings.append("Horizontal overflow: " + str(dimensions))
                        offenders = await page.evaluate("""() => [...document.querySelectorAll('body *')]
                            .filter(e => {const r=e.getBoundingClientRect();return r.width>0 && r.right>innerWidth+4 && !e.closest('.table-wrap,.mr-calculator-table')})
                            .slice(0,12).map(e => ({tag:e.tagName,id:e.id,width:Math.round(e.getBoundingClientRect().width)}))""")
                        warnings.append("Overflow element candidates: " + str(offenders))
                    if path.startswith("/research-notes/?"):
                        await page.locator("#MOL-ECS-001").wait_for(state="attached", timeout=5000)
                        lang = "de" if "lang=de" in path else "en"
                        await page.locator("#open-research-data > summary").click()
                        active = page.locator("#integrated-data-"+lang)
                        await active.wait_for(state="visible",timeout=5000)
                        other = "en" if lang=="de" else "de"
                        if await page.locator("#integrated-data-"+other).is_visible():
                            errors.append("Integrated data language visibility mismatch")
                        catalogue = await context.new_page()
                        try:
                            await catalogue.goto(BASE+"/research-fields/data"+("-de" if lang=="de" else "")+".html",wait_until="domcontentloaded")
                            for name, count in (("gpr55",9),("enzymes",4),("cb2",20)):
                                section = active.locator("#data-"+name+"-"+lang)
                                canonical = catalogue.locator("#"+name)
                                if await section.locator("table").count():
                                    errors.append("Integrated data duplicates canonical table: "+name)
                                if await canonical.locator("table tbody tr").count() != count:
                                    errors.append("Canonical data table row count mismatch: "+name)
                                if await canonical.locator(".table-scroll").get_attribute("tabindex", timeout=5000) != "0":
                                    errors.append("Canonical table keyboard navigation missing: "+name)
                                if not (await section.locator("h2 + p").inner_text()).strip():
                                    errors.append("Integrated data method note missing: "+name)
                                json_links = await section.locator('a[href$=".json"]').evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))")
                                canonical_json = await canonical.locator('a[href$=".json"]').evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))")
                                if len(json_links) != 1 or json_links != canonical_json:
                                    errors.append("Integrated data JSON source differs from catalogue: "+name)
                                reports = await section.locator('a[href$=".html"]').evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))")
                                canonical_reports = await canonical.locator('a[href$=".md"],a[href$=".html"]').evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))")
                                if len(reports) != 1 or reports[0].rsplit(".",1)[0] not in [url.rsplit(".",1)[0] for url in canonical_reports]:
                                    errors.append("Integrated data report differs from catalogue: "+name)
                            if await page.evaluate("()=>document.documentElement.scrollWidth > innerWidth+2"):
                                errors.append("Integrated data causes horizontal page overflow")
                        finally:
                            await catalogue.close()
                        for key in ("gpr55","enzymes","cb2"):
                            await page.evaluate("(hash)=>location.hash=hash", "#data-"+key+"-"+other)
                            await page.locator("#data-"+key+"-"+lang).wait_for(state="visible",timeout=5000)
                            if await page.evaluate("()=>location.hash") != "#data-"+key+"-"+lang:
                                errors.append("Integrated result language deep link mismatch")
                            route = page.locator("#data-"+key+"-"+lang+" .mr-integrated-data-route a")
                            if await route.get_attribute("href") != "/research-fields/data"+("-de" if lang=="de" else "")+".html#"+key:
                                errors.append("Integrated result catalogue route mismatch")
                        if await active.locator(".mr-integrated-nav a").evaluate_all("(nodes)=>nodes.map(n=>n.getAttribute('href'))") != ["#data-"+key+"-"+lang for key in ("gpr55","enzymes","cb2")]:
                            errors.append("Integrated result navigation mismatch")
                        await page.evaluate("()=>history.replaceState(null,'',location.pathname+location.search)")
                        await page.locator("#open-research-data > summary").click()
                    if path in NAPEPLD_FAAH_REPORT_PAGES.values():
                        lang = "de" if path == NAPEPLD_FAAH_REPORT_PAGES["de"] else "en"
                        other = "en" if lang == "de" else "de"
                        from urllib.parse import urlparse
                        async def check_enzyme_report(active):
                            if await page.locator("html").get_attribute("lang") != active:
                                errors.append("MOL-PUB-005 document language mismatch")
                            main = page.locator("#mr-report-content")
                            await main.locator("h1").wait_for(state="visible", timeout=5000)
                            if "NAPEPLD" not in await main.locator("h1").inner_text() or "FAAH" not in await main.locator("h1").inner_text():
                                errors.append("MOL-PUB-005 title mismatch")
                            rows = main.locator("table").first.locator("tbody tr")
                            if await rows.count() != 8:
                                errors.append("MOL-PUB-005 result table incomplete")
                            elif "0.9289" not in await rows.first.inner_text():
                                errors.append("MOL-PUB-005 primary result mismatch")
                            if await page.evaluate("()=>document.documentElement.scrollWidth > innerWidth+4"):
                                errors.append("MOL-PUB-005 horizontal page overflow")
                            if device != "desktop":
                                wraps = main.locator(".table-wrap")
                                if not await wraps.count() or not await wraps.first.evaluate("(e)=>e.scrollWidth>e.clientWidth && ['auto','scroll'].includes(getComputedStyle(e).overflowX)"):
                                    errors.append("MOL-PUB-005 mobile result table not scrollable")
                            if await main.locator('a[href="/research-notes/napepld-faah-abschlussbericht-de-en.md"]').count() != 1:
                                errors.append("MOL-PUB-005 full source link missing")
                        await check_enzyme_report(lang)
                        await page.screenshot(path=str(OUT / f"mol-pub-005-{device}-{lang}.png"),
                                              timeout=10000, animations="disabled")
                        switch = page.locator('#molitor-corporate-header .mch-language a[hreflang="'+other+'"]')
                        dest = await switch.get_attribute("href")
                        if not dest or urlparse(dest).path != NAPEPLD_FAAH_REPORT_PAGES[other]:
                            errors.append("MOL-PUB-005 corporate language link mismatch")
                        else:
                            # The audit intentionally routes public-site URLs to local copies.
                            await page.goto(BASE + NAPEPLD_FAAH_REPORT_PAGES[other], wait_until="domcontentloaded")
                            await check_enzyme_report(other)
                        catalog = "/research-notes/publications-de.html" if lang == "de" else "/research-notes/publications.html"
                        await page.goto(BASE + catalog + "#MOL-PUB-005", wait_until="domcontentloaded")
                        card = page.locator("#MOL-PUB-005")
                        if await card.count() != 1:
                            errors.append("MOL-PUB-005 catalogue entry missing or duplicated")
                        else:
                            href = await card.locator("a").first.get_attribute("href")
                            if not href or urlparse(href).path != path:
                                errors.append("MOL-PUB-005 catalogue report URL mismatch")
                        await page.goto(BASE + path, wait_until="domcontentloaded")
                        print("MOL-PUB-005", device, lang, "errors:", len(errors))
                    if path in MOL_ECS_002_REPORT_PAGES:
                        lang = "de" if "lang=de" in path else "en"
                        other = "en" if lang == "de" else "de"
                        title = {"de": "CB2- und GPR55-Aktivität in Mikroglia",
                                 "en": "CB2 and GPR55 activity in microglia"}
                        verdict = {"de": "Biologische Validierung offen",
                                   "en": "Biological validation outstanding"}
                        async def check_report(active, inactive):
                            section = page.locator("#"+active)
                            await section.locator("h1").wait_for(state="visible", timeout=5000)
                            if await page.locator("html").get_attribute("lang") != active:
                                errors.append("MOL-ECS-002 document language mismatch")
                            if await page.locator("#"+inactive).is_visible():
                                errors.append("MOL-ECS-002 inactive language visible")
                            if await section.locator("h1").inner_text() != title[active]:
                                errors.append("MOL-ECS-002 heading mismatch")
                            if verdict[active] not in await section.locator(".badge.warning").inner_text():
                                errors.append("MOL-ECS-002 biological status mismatch")
                            if await section.locator("table tbody tr").count() != 6:
                                errors.append("MOL-ECS-002 model table incomplete")
                            if await page.evaluate("()=>document.documentElement.scrollWidth > innerWidth+4"):
                                errors.append("MOL-ECS-002 horizontal page overflow")
                            await section.locator("details summary").click()
                            if "def power(n,d)" not in await section.locator("details pre").inner_text():
                                errors.append("MOL-ECS-002 executable code missing")
                            await section.locator("details summary").click()
                        await check_report(lang, other)
                        await page.screenshot(path=str(OUT / f"mol-ecs-002-{device}-{lang}.png"),
                                              timeout=10000, animations="disabled")
                        await page.locator("#"+lang+' .hero a[hreflang="'+other+'"]').click()
                        await check_report(other, lang)
                        if await page.locator("#"+other+' a[href="/research-notes/?lang='+other+'#MOL-ECS-002"]').count() != 1:
                            errors.append("MOL-ECS-002 return link missing")
                        await page.locator("#"+other+' a[href="/research-notes/?lang='+other+'#MOL-ECS-002"]').click()
                        closure = page.locator("#MOL-ECS-002 .hypothesis-closure-link")
                        await closure.wait_for(state="visible", timeout=5000)
                        if await closure.get_attribute("href") != "mol-ecs-002-abschlussbericht.html?lang="+other+"#"+other:
                            errors.append("MOL-ECS-002 hypothesis registry link mismatch")
                        await closure.click()
                        await check_report(other, lang)
                        print("MOL-ECS-002", device, lang, "errors:", len(errors))
                    await page.screenshot(path=str(OUT / f"{device}-{i:02d}.png"), timeout=10000, animations="disabled")
                    if path == "/research-notes/tools.html":
                        cards = page.locator("main article:visible")
                        total = await cards.count()
                        await page.locator("#q").fill("zz_no_matching_tool_zz")
                        if await cards.count() or not await page.locator("#empty-tools").is_visible():
                            errors.append("Tool search did not display empty state")
                        await page.locator("#reset-filters").click()
                        if await cards.count() != total or total == 0:
                            errors.append("Tool reset did not restore catalog")
                        await page.locator("#cat").select_option(label="Statistik / Statistics")
                        if not await cards.count() or await cards.count() >= total:
                            errors.append("Tool category filter failed")
                        await page.locator("#reset-filters").click()
                        catalog = await page.locator("main article").evaluate_all("(nodes) => nodes.map(n => ({type:n.dataset.type,cat:n.dataset.cat,text:n.textContent.toLowerCase(),title:n.querySelector('h2').textContent}))")
                        if any(row["type"] not in ("browser", "python") for row in catalog):
                            errors.append("Unclassified research tool")
                        await page.locator(".mr-tool-overview").wait_for(state="visible", timeout=5000)
                        runtime_buttons = page.locator(".mr-tool-overview button")
                        if await runtime_buttons.count() != 3:
                            errors.append("Tool runtime overview button count mismatch")
                        for runtime in ("", "browser", "python"):
                            button = page.locator(f'.mr-tool-overview button[data-runtime="{runtime}"]')
                            expected = [row["title"] for row in catalog if not runtime or row["type"] == runtime]
                            if await button.locator("strong").inner_text() != str(len(expected)):
                                errors.append("Tool runtime overview total mismatch")
                            await button.click()
                            if await page.locator("#tool-type").input_value() != runtime or await cards.locator("h2").all_text_contents() != expected or await button.get_attribute("aria-pressed") != "true" or await page.locator('.mr-tool-overview button[aria-pressed="true"]').count() != 1:
                                errors.append("Tool runtime overview selection mismatch")
                        await page.locator("#reset-filters").click()
                        await page.locator(".mr-category-overview").wait_for(state="visible", timeout=5000)
                        categories = await page.locator("#cat option").evaluate_all("(nodes) => nodes.map(n => n.value)")
                        if await page.locator("#category-shortcuts button").count() != len(categories):
                            errors.append("Research category shortcut count mismatch")
                        for category in categories:
                            button = page.locator("#category-shortcuts button").filter(has_text=category or "Alle / All")
                            if await button.count() != 1:
                                errors.append("Research category shortcut missing")
                                continue
                            expected = [row["title"] for row in catalog if not category or row["cat"] == category]
                            if await button.locator("strong").inner_text() != str(len(expected)):
                                errors.append("Research category shortcut total mismatch")
                            await button.click()
                            if await page.locator("#cat").input_value() != category or await cards.locator("h2").all_text_contents() != expected or await button.get_attribute("aria-pressed") != "true" or await page.locator('#category-shortcuts button[aria-pressed="true"]').count() != 1:
                                errors.append("Research category shortcut selection mismatch")
                        await page.locator("#reset-filters").click()
                        if await page.locator('.mr-tool-overview button[data-runtime=""]').get_attribute("aria-pressed") != "true" or await page.locator('#category-shortcuts button[data-category=""]').get_attribute("aria-pressed") != "true":
                            errors.append("Overview selection did not reset")
                        for runtime in ("browser", "python"):
                            await page.locator("#tool-type").select_option(runtime)
                            expected = [row["title"] for row in catalog if row["type"] == runtime]
                            if await cards.locator("h2").all_text_contents() != expected or not expected:
                                errors.append("Tool runtime filter mismatch: " + runtime)
                        for category in ("Statistik / Statistics", "Datenqualität / Data quality", "Bioinformatik / Bioinformatics"):
                            await page.locator("#cat").select_option(label=category)
                            for runtime in ("browser", "python"):
                                await page.locator("#tool-type").select_option(runtime)
                                await page.locator("#q").fill("GPR55")
                                expected = [row["title"] for row in catalog if row["type"] == runtime and row["cat"] == category and "gpr55" in row["text"]]
                                if await cards.locator("h2").all_text_contents() != expected:
                                    errors.append("Combined search/category/runtime mismatch")
                                if await page.locator("#empty-tools").is_visible() != (not expected):
                                    errors.append("Combined filter empty state mismatch")
                                if await page.locator("#count").inner_text() != f"{len(expected)} / {total} Werkzeuge / tools":
                                    errors.append("Combined filter result count mismatch")
                        await page.locator("#reset-filters").click()
                        if await cards.count() != total or any([await page.locator("#q").input_value(), await page.locator("#cat").input_value(), await page.locator("#tool-type").input_value()]):
                            errors.append("Tool reset did not clear all three filters")
                        await page.locator("#q").fill("GPR55")
                        await page.locator("#cat").select_option(label="Bioinformatik / Bioinformatics")
                        await page.locator("#tool-type").select_option("browser")
                        expected_params = {"q": "GPR55", "category": "Bioinformatik / Bioinformatics", "runtime": "browser"}
                        if await page.evaluate("() => Object.fromEntries(new URL(location.href).searchParams)") != expected_params:
                            errors.append("Tool filter URL does not encode current selection")
                        saved_titles = await cards.locator("h2").all_text_contents()
                        await page.reload(wait_until="domcontentloaded")
                        if await page.locator("#q").input_value() != "GPR55" or await page.locator("#cat").input_value() != expected_params["category"] or await page.locator("#tool-type").input_value() != "browser" or await cards.locator("h2").all_text_contents() != saved_titles:
                            errors.append("Tool filter URL reload did not restore selection")
                        await page.evaluate("() => Object.defineProperty(navigator, 'clipboard', {configurable:true,value:{writeText:async()=>{throw new Error('test denial')}}})")
                        await page.locator("#share-filters").click()
                        await page.locator("#filter-link").wait_for(state="visible", timeout=5000)
                        if await page.locator("#filter-link").input_value() != page.url:
                            errors.append("Tool share link fallback differs from current URL")
                        await page.locator("#reset-filters").click()
                        if await page.evaluate("() => ['q','category','runtime'].some(k=>new URL(location.href).searchParams.has(k))") or await cards.count() != total or await page.locator("#filter-link").is_visible():
                            errors.append("Tool reset did not clear shared URL or fallback")
                        await page.goto(page.url.split("?")[0]+"?runtime=invalid&category=invalid", wait_until="domcontentloaded")
                        if await page.locator("#tool-type").input_value() or await page.locator("#cat").input_value() or await cards.count() != total:
                            errors.append("Invalid shared filter parameters were not ignored")
                        await page.locator("#reset-filters").click()
                    if path == CONTACT_REPORT:
                        await page.locator("#common-overlap-figure").wait_for(state="visible", timeout=5000)
                        common_rows = await page.locator("table:has(#five-structure-table) tbody tr").evaluate_all("(rows) => rows.map(r => [...r.cells].map(c => c.textContent.trim()))")
                        common_lines = await page.locator("#common-overlap-chart polyline").evaluate_all("(lines) => lines.map(l => l.getAttribute('points'))")
                        if len(common_lines) != 3 or not common_rows:
                            errors.append("Common-position chart series or source rows missing")
                        else:
                            for k, line in enumerate(common_lines):
                                points = [tuple(map(float, p.split(","))) for p in line.split()]
                                fractions = [tuple(map(int, row[k+1].split("/"))) for row in common_rows]
                                if len(points) != len(fractions) or any(abs(y-(190-165*a/b))>0.000001 or abs(x-(45+i*285/max(1,len(fractions)-1)))>0.000001 for i, ((x,y),(a,b)) in enumerate(zip(points,fractions))):
                                    errors.append("Common-position chart differs from documented fractions")
                        await page.locator("#common-pair-explorer").wait_for(state="visible", timeout=5000)
                        pair_selector = page.locator("#common-pair-threshold")
                        if await pair_selector.input_value() != "4":
                            errors.append("Common-position explorer default threshold mismatch")
                        pair_names = await page.locator("table:has(#five-structure-table) thead th").all_text_contents()
                        for row in common_rows:
                            await pair_selector.select_option(row[0])
                            cards = page.locator("#common-pair-results .mr-pair-result")
                            if await cards.count() != len(row)-1:
                                errors.append("Common-position explorer card count mismatch")
                                continue
                            for k, fraction in enumerate(row[1:]):
                                a,b = map(int, fraction.split("/"))
                                card = cards.nth(k)
                                if await card.locator("strong").inner_text() != pair_names[k+1].strip():
                                    errors.append("Common-position explorer pair label mismatch")
                                label = await card.locator("small").inner_text()
                                if label.split(" · ")[0] != fraction or abs(float(label.split(" · ")[1].replace(" %", ""))-100*a/b)>0.005001:
                                    errors.append("Common-position explorer fraction or percentage mismatch")
                                if abs(await card.locator("meter").evaluate("(el) => el.value")-a/b)>0.000001:
                                    errors.append("Common-position explorer meter mismatch")
                        await pair_selector.select_option("4")
                        expected_common = []
                        for row in common_rows:
                            for k, fraction in enumerate(row[1:]):
                                a,b = map(int, fraction.split("/"))
                                expected_common.append({"pair": pair_names[k+1].strip(), "threshold_angstrom": float(row[0]), "common_positions": 263, "shared": a, "union": b, "jaccard": a/b})
                        async with page.expect_download() as common_json_info:
                            await page.locator("#common-export-json").click()
                        common_json = await common_json_info.value
                        common_payload = json.loads(Path(await common_json.path()).read_text(encoding="utf-8"))
                        if common_payload.get("schema_version") != 1 or common_payload.get("records") != expected_common:
                            errors.append("Common-position JSON export differs from source table")
                        if common_payload.get("source") != "https://marcelmolitor.github.io/ecs-bioinformatik/gpr55-contact-comparison.html#common-positions" or common_payload.get("method") != "jaccard_from_recorded_common_position_fractions" or "no causal activation inference" not in common_payload.get("limitation", ""):
                            errors.append("Common-position export provenance or limitations missing")
                        async with page.expect_download() as common_csv_info:
                            await page.locator("#common-export-csv").click()
                        common_csv = await common_csv_info.value
                        with Path(await common_csv.path()).open(encoding="utf-8", newline="") as stream:
                            common_exported = list(csv.DictReader(stream))
                        if len(common_exported) != len(expected_common):
                            errors.append("Common-position CSV row count mismatch")
                        else:
                            for actual, expected in zip(common_exported, expected_common):
                                if actual.get("pair") != expected["pair"] or any(float(actual[k]) != v for k,v in expected.items() if k != "pair"):
                                    errors.append("Common-position CSV values differ from source table")
                                if any(actual.get(k) != common_payload.get(k) for k in ("source", "method", "limitation")):
                                    errors.append("Common-position CSV provenance differs from JSON")
                        toc_links = await page.locator(".mr-method-toc a").evaluate_all("(links) => links.map(a => ({href:a.getAttribute('href'), targets:[...document.querySelectorAll('[id]')].filter(e => '#'+e.id===a.getAttribute('href')).length}))")
                        if len(toc_links) != 10 or len({link["href"] for link in toc_links}) != 10 or any(link["targets"] != 1 for link in toc_links):
                            errors.append("Methods contents links missing or ambiguous")
                        await page.locator("#threshold-figure").wait_for(state="visible", timeout=5000)
                        rows = await page.locator("table:has(#threshold-table-title) tbody tr").evaluate_all("(rows) => rows.map(r => [...r.cells].map(c => Number(c.textContent.trim())))")
                        lines = await page.locator("#threshold-chart polyline").evaluate_all("(lines) => lines.map(l => l.getAttribute('points'))")
                        maximum = max(5, ((int(max(max(r[1:]) for r in rows)) + 4) // 5) * 5)
                        if len(lines) != 3:
                            errors.append("Threshold chart series count mismatch")
                        else:
                            for k, line in enumerate(lines):
                                points = [tuple(map(float, p.split(","))) for p in line.split()]
                                if len(points) != len(rows) or any(abs(y - (190 - row[k+1]*165/maximum)) > 0.000001 or abs(x - (45 + i*285/max(1,len(rows)-1))) > 0.000001 for i, ((x,y),row) in enumerate(zip(points,rows))):
                                    errors.append("Threshold chart geometry differs from table")
                        await page.locator("#contact-summary").wait_for(state="visible", timeout=5000)
                        if await page.locator("#contact-threshold").input_value() != "4":
                            errors.append("Contact explorer default threshold differs from 4 Angstrom")
                        for threshold, a_count, b_count, shared_count in rows:
                            await page.locator("#contact-threshold").select_option(str(threshold) if threshold % 1 else str(int(threshold)))
                            union = a_count+b_count-shared_count
                            expected_metrics = [str(int(a_count-shared_count)), str(int(shared_count)), str(int(b_count-shared_count)), f"{shared_count/union:.2f}" if union else "—"]
                            actual_metrics = [await page.locator("#"+key).inner_text() for key in ("metric-a", "metric-shared", "metric-b", "metric-jaccard")]
                            if actual_metrics != expected_metrics:
                                errors.append("Contact explorer metrics mismatch at " + str(threshold))
                            widths = await page.locator("#contact-overlap-bar span").evaluate_all("(nodes) => nodes.map(n => parseFloat(n.style.width))")
                            expected_widths = [100*v/union if union else 0 for v in (a_count-shared_count, shared_count, b_count-shared_count)]
                            if len(widths) != 3 or any(abs(x-y)>0.001 for x,y in zip(widths,expected_widths)):
                                errors.append("Contact overlap bar mismatch at " + str(threshold))
                        await page.locator("#contact-threshold").select_option("4")
                        expected_export = []
                        for threshold, a_count, b_count, shared_count in rows:
                            union = a_count+b_count-shared_count
                            expected_export.append({"threshold_angstrom": threshold, "contacts_9TC8": a_count, "contacts_9GE3": b_count, "shared": shared_count, "only_9TC8": a_count-shared_count, "only_9GE3": b_count-shared_count, "union": union, "jaccard": shared_count/union if union else None})
                        async with page.expect_download() as contact_json_info:
                            await page.locator("#contact-export-json").click()
                        contact_json = await contact_json_info.value
                        payload = json.loads(Path(await contact_json.path()).read_text(encoding="utf-8"))
                        if payload.get("schema_version") != 1 or payload.get("structures") != ["9TC8", "9GE3"] or payload.get("records") != expected_export:
                            errors.append("Contact JSON export differs from source table")
                        if payload.get("source") != "https://marcelmolitor.github.io/ecs-bioinformatik/gpr55-contact-comparison.html" or payload.get("method") != "derived_from_recorded_threshold_counts" or "no causal activation inference" not in payload.get("limitation", ""):
                            errors.append("Contact JSON provenance or limitation missing")
                        async with page.expect_download() as contact_csv_info:
                            await page.locator("#contact-export-csv").click()
                        contact_csv = await contact_csv_info.value
                        with Path(await contact_csv.path()).open(encoding="utf-8", newline="") as stream:
                            exported_contacts = list(csv.DictReader(stream))
                        if len(exported_contacts) != len(expected_export):
                            errors.append("Contact CSV row count mismatch")
                        else:
                            for record, expected in zip(exported_contacts, expected_export):
                                if any((record.get(k) != "" if v is None else float(record[k]) != v) for k,v in expected.items()):
                                    errors.append("Contact CSV values differ from source table")
                                if any(record.get(k) != payload.get(k) for k in ("source", "method", "limitation")):
                                    errors.append("Contact CSV provenance differs from JSON")
                        with Path("ecs-bioinformatik/gpr55-contact-union.csv").open(encoding="utf-8", newline="") as stream:
                            contacts = list(csv.DictReader(stream))
                        a = sum(float(r["min_distance_A_9TC8"]) <= 4 for r in contacts)
                        b = sum(float(r["min_distance_A_9GE3"]) <= 4 for r in contacts)
                        shared = sum(float(r["min_distance_A_9TC8"]) <= 4 and float(r["min_distance_A_9GE3"]) <= 4 for r in contacts)
                        if [4,a,b,shared] not in rows or len(contacts) != a+b-shared:
                            errors.append("4 Angstrom threshold counts differ from archived contact union")
                        if await page.locator("table:has(#contact-table-title) tbody tr").count() != len(contacts):
                            errors.append("Contact union table count differs from CSV")
                    if path == STRUCTURE_LIBRARY:
                        records = json.loads(Path("research-notes/bio-008-structure-register.json").read_text(encoding="utf-8"))["records"]
                        cards = page.locator("#cards article")
                        await cards.first.wait_for(state="visible", timeout=10000)
                        if await cards.count() != len(records):
                            errors.append("Structure library card count differs from source")
                        if await page.locator("#cmp-a option").count() != len(records) or await page.locator("#cmp-b option").count() != len(records):
                            errors.append("Structure comparison selector count mismatch")
                        for receptor in ("CB1", "CB2", "GPR55", "GPR18", "GPR119"):
                            await page.locator("#filter").select_option(receptor)
                            expected = [r["receptor"] + " · " + r["pdb"] for r in records if r["receptor"] == receptor]
                            if await cards.locator("h2").all_text_contents() != expected:
                                errors.append("Structure library filter mismatch: " + receptor)
                        await page.locator("#filter").select_option("all")
                        await cards.first.locator("button").click()
                        await page.wait_for_function("document.querySelector('#viewer-status').textContent.includes('Load failed')", timeout=10000)
                        if not await page.locator("#cartoon").is_disabled():
                            errors.append("Unavailable molecular viewer controls enabled")
                        if await page.locator("#viewer-source").get_attribute("href") != "https://www.rcsb.org/3d-view/" + records[0]["pdb"]:
                            errors.append("Molecular viewer fallback link mismatch")
                        await page.locator("#compare-load").click()
                        await page.wait_for_function("['a','b'].every(k => document.querySelector('#cmp-status-'+k).textContent.includes('Load failed'))", timeout=10000)
                        await page.locator("#molitor-corporate-header .mch-language a:not([aria-current])").click()
                        if await page.locator("html").get_attribute("lang") != "de":
                            errors.append("Structure library language switch failed")
                    if path == RECEPTOR_COMPARISON:
                        source = json.loads(Path("research-notes/bio-003-complete-results.json").read_text(encoding="utf-8"))
                        names = [row["name"] for row in source["records"]]
                        expected = {(row["a"], row["b"]): row["identity_all_columns_percent"] for row in source["comparisons"]}
                        for a in names:
                            for b in names:
                                value = 100.0 if a == b else expected.get((a,b), expected.get((b,a)))
                                await page.locator("#pair-a").select_option(a)
                                await page.locator("#pair-b").select_option(b)
                                if f"{value:.3f} %" not in await page.locator("#pair-out").inner_text():
                                    errors.append("Receptor pair value mismatch: " + a + "/" + b)
                                meter = await page.locator("#pair-meter").evaluate("(el) => el.value")
                                if abs(meter - value) > 0.000001:
                                    errors.append("Receptor meter mismatch: " + a + "/" + b)
                        await page.locator("#pair-a").select_option("CB1")
                        await page.locator("#pair-b").select_option("CB2")
                        async with page.expect_download() as pair_info:
                            await page.locator("#pair-export").click()
                        pair_download = await pair_info.value
                        with Path(await pair_download.path()).open(encoding="utf-8", newline="") as stream:
                            pair_rows = list(csv.DictReader(stream))
                        if len(pair_rows) != 1 or pair_rows[0]["receptor_a"] != "CB1" or pair_rows[0]["receptor_b"] != "CB2" or float(pair_rows[0]["identity_percent"]) != expected[("CB1","CB2")]:
                            errors.append("Receptor pair CSV export mismatch")
                        await page.locator("#molitor-corporate-header .mch-language a:not([aria-current])").click()
                        if await page.locator("html").get_attribute("lang") != "de":
                            errors.append("Receptor comparison language switch failed")
                    if path == GPR55_DASHBOARD:
                        register = json.loads(Path("research-notes/gpr55-quality-register.json").read_text(encoding="utf-8"))["structures"]
                        await page.locator("#tbody tr").first.wait_for(state="visible", timeout=10000)
                        table = page.locator("#tbody tr")
                        if await table.count() != len(register):
                            errors.append("Dashboard row count differs from source register")
                        expected = sorted(register, key=lambda row: row["pdb"])
                        actual = await table.locator("td:first-child").all_text_contents()
                        if actual != [row["pdb"] for row in expected]:
                            errors.append("Dashboard PDB ordering differs from register")
                        for state in ("reported_complete", "incomplete", "unknown"):
                            await page.locator("#filter").select_option(state)
                            subset = [row for row in register if row["target_completeness"] == state]
                            if await table.count() != len(subset):
                                errors.append("Dashboard filter mismatch: " + state)
                        await page.locator("#filter").select_option("all")
                        await page.locator("#sort").select_option("d")
                        actual = await table.locator("td:nth-child(3)").all_text_contents()
                        if [float(v) for v in actual] != sorted([round(row["d_angstrom"], 6) for row in register], reverse=True):
                            errors.append("Dashboard distance sorting or display mismatch")
                        if await page.locator("#chart svg rect").count() != len(register):
                            errors.append("Dashboard chart bar count differs from register")
                        await page.locator("#molitor-corporate-header .mch-language a:not([aria-current])").click()
                        if await page.locator("html").get_attribute("lang") != "de" or "Strukturqualitätsdashboard" not in await page.locator("#title").inner_text():
                            errors.append("Dashboard language switch failed")
                    if path == CALCULATOR:
                        result = page.locator("#result")
                        if "298" not in await result.inner_text() or "373" not in await result.inner_text():
                            errors.append("Unexpected default sample size or recruitment scenario")
                        await page.locator("#d1").fill("0.4")
                        if "75" not in await result.inner_text() or "94" not in await result.inner_text():
                            errors.append("Sample size did not update for changed margin")
                        await page.locator("#molitor-corporate-header .mch-language a:not([aria-current])").click()
                        if await page.locator("html").get_attribute("lang") != "en" or "Complete validation units" not in await result.inner_text():
                            errors.append("Calculator language switch failed")
                        await page.locator("#power-n").fill("500")
                        if not await page.locator("#power-plot polyline").count():
                            errors.append("Power plot missing")
                        async with page.expect_download() as download_info:
                            await page.locator("#export-json").click()
                        download = await download_info.value
                        exported = json.loads(Path(await download.path()).read_text(encoding="utf-8"))
                        if exported["required_complete"] != 75 or exported["recruitment_scenario"] != 94 or len(exported["curve"]) != 101:
                            errors.append("Unexpected calculator JSON export")
                        async with page.expect_download() as csv_info:
                            await page.locator("#export-csv").click()
                        csv_download = await csv_info.value
                        with Path(await csv_download.path()).open(encoding="utf-8", newline="") as stream:
                            records = list(csv.DictReader(stream))
                        if len(records) != 102 or records[0]["record_type"] != "selected" or any(row["record_type"] != "curve" for row in records[1:]):
                            errors.append("Unexpected calculator CSV record structure")
                        elif int(records[0]["n"]) != 500 or int(records[0]["required_complete"]) != 75:
                            errors.append("Unexpected calculator CSV planning values")
                        await page.locator("#d1").fill("0")
                        if "Invalid input" not in await result.inner_text():
                            errors.append("Calculator accepted invalid margin")
                        if await page.locator("#power-plot polyline").count():
                            errors.append("Power plot retained invalid calculation")
                        await page.locator("#export-json").click()
                        if "Invalid input" not in await page.locator("#export-status").inner_text():
                            errors.append("Calculator did not reject invalid export")
                        await page.locator("#d1").fill("0.4")
                        if "75" not in await result.inner_text():
                            errors.append("Calculator did not recover after valid input")

                    if path.startswith("/ecs-forschungslabor/"):
                        search = page.locator("#query")
                        await search.fill("zz_no_matching_study_zz")
                        if await page.locator("#cards article:visible").count():
                            errors.append("Study library search did not hide nonmatching cards")
                        await search.fill("")
                        if not await page.locator("#cards article:visible").count():
                            errors.append("Study library search did not restore cards")
                except Exception as exc:
                    errors.append(str(exc))
                finally:
                    results.append({"path": path, "device": device, "errors": errors, "warnings": warnings,
                                    "navigation_timing": navigation_timing})
                    await page.close()
            await context.close()
        await audit_analytics_consent(browser, results)
        await audit_report_contrast(browser, results)
        await browser.close()
    report = {"checks": results, "errors": sum(len(r["errors"]) for r in results),
              "warnings": sum(len(r["warnings"]) for r in results)}
    (OUT / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Browser checks: {len(results)}, errors: {report['errors']}, warnings: {report['warnings']}")
    for row in results:
        for level in ("errors", "warnings"):
            for msg in row[level]:
                print(f"{level.upper()} {row['device']} {row['path']}: {msg}")
    return 1 if report["errors"] else 0

if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
