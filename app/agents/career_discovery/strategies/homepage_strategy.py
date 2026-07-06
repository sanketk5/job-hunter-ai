from bs4 import BeautifulSoup

from urllib.parse import urljoin

from app.browser.page_loader import PageLoader

from app.agents.career_discovery.base_strategy import CareerDiscoveryStrategy


class HomepageStrategy(CareerDiscoveryStrategy):

    KEYWORDS = ["career", "careers", "job", "jobs", "join us", "join"]

    def discover(self, website: str):

        loader = PageLoader()

        html = loader.load(website)

        soup = BeautifulSoup(html, "lxml")

        links = soup.find_all("a")

        for link in links:

            href = link.get("href")

            if not href:

                continue

            text = link.text.lower()

            if any(keyword in text for keyword in self.KEYWORDS):

                return urljoin(website, href)

        return None
