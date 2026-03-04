class BaseSource:

    def __init__(self, platform, browser_manager):
        self.platform = platform
        self.browser = browser_manager

    async def search(self, query, limit=10):
        raise NotImplementedError

    async def extract_fulltext(self, url):
        raise NotImplementedError