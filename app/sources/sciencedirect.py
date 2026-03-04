from app.sources.base import BaseSource
from app.browser.detectors import detect_block

class ScienceDirectSource(BaseSource):

    BASE_URL = "https://www.sciencedirect.com"

    async def search(self, query, limit=10):
        page = await self.browser.get_page("sciencedirect")
        await page.goto(f"{self.BASE_URL}/search?qs={query}")

        block = await detect_block(page)
        if block["blocked"]:
            return {"needs_human_action": True, "reason": block["reason"]}

        results = []

        articles = await page.query_selector_all("a.result-list-title-link")
        for a in articles[:limit]:
            title = await a.inner_text()
            url = await a.get_attribute("href")
            results.append({
                "platform": "sciencedirect",
                "title": title,
                "url": self.BASE_URL + url
            })

        return {"results": results}

    async def extract_fulltext(self, url):
        page = await self.browser.get_page("sciencedirect")
        await page.goto(url)

        block = await detect_block(page)
        if block["blocked"]:
            return {"needs_human_action": True, "reason": block["reason"]}

        text = await page.inner_text("body")

        return {
            "url": url,
            "text": text[:200000]  # ограничение для MVP
        }