import requests
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from app.browser.page_loader import PageLoader


class CareerDiscoveryService:

    COMMON_PATHS = ["/careers", "/career", "/jobs", "/join-us", "/join"]

    KEYWORDS = ["career", "careers", "job", "jobs", "join us", "join"]

    def find(self, website):

        career = self.try_common_paths(website)

        if career:

            return career

        return self.find_from_homepage(website)

    def try_common_paths(self, website):

        for path in self.COMMON_PATHS:

            url = website.rstrip("/") + path

            try:

                response = requests.get(url, timeout=5)

                if response.status_code == 200:

                    return url

            except:

                pass

        return None

    def find_from_homepage(self, website):
        loader = PageLoader()

        html = loader.load(website)
        # response = requests.get(website)

        # soup = BeautifulSoup(response.text, "lxml")
        soup = BeautifulSoup(html, "lxml")

        links = soup.find_all("a")

        for link in links:

            text = link.text.lower()

            href = link.get("href")

            if not href:

                continue

            if any(keyword in text for keyword in self.KEYWORDS):

                return urljoin(website, href)

        return None
