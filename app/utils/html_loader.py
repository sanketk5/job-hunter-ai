from app.browser.page_loader import PageLoader


class HTMLLoader:

    def load(self, url: str):

        loader = PageLoader()

        return loader.load(url)
