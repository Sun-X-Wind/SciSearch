from playwright.async_api import async_playwright
from app.config import BROWSER_DATA_DIR, PLATFORMS
import os

class BrowserManager:
    def __init__(self):
        self.playwright = None
        self.contexts = {}
        self.pages = {}

    async def start(self):
        self.playwright = await async_playwright().start()
        for platform in PLATFORMS:
            profile_path = os.path.join(BROWSER_DATA_DIR, platform)
            os.makedirs(profile_path, exist_ok=True)

            context = await self.playwright.chromium.launch_persistent_context(
                user_data_dir=profile_path,
                headless=False
            )

            page = await context.new_page()
            self.contexts[platform] = context
            self.pages[platform] = page

    async def goto(self, platform, url):
        page = self.pages[platform]
        await page.goto(url)
        return {"status": "ok", "url": page.url}

    async def get_page(self, platform):
        return self.pages[platform]

browser_manager = BrowserManager()