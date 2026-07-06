from app.browser.browser import Browser


class PageLoader:

    def load(self, url):

        with Browser() as browser:

            page = browser.new_page()

            page.goto(url, wait_until="networkidle")

            html = page.content()

            page.close()

            return html
