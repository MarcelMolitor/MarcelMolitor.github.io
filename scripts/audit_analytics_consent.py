"""Focused, fast regression test for the analytics consent lifecycle."""
import asyncio
import json
from pathlib import Path
from playwright.async_api import async_playwright
from audit_research_browser import audit_analytics_consent

OUT = Path("consent-quality")

async def main():
    OUT.mkdir(exist_ok=True)
    results = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        await audit_analytics_consent(browser, results)
        await browser.close()
    report = {
        "checks": results,
        "errors": sum(len(row["errors"]) for row in results),
        "warnings": sum(len(row["warnings"]) for row in results),
    }
    (OUT / "report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Analytics consent checks: {len(results)}, errors: {report['errors']}, warnings: {report['warnings']}")
    for row in results:
        for error in row["errors"]:
            print(f"ERROR {row['device']} {row['path']}: {error}")
    return 1 if report["errors"] else 0

if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
