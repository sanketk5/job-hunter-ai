import requests

from bs4 import BeautifulSoup

from app.agents.career_discovery.base_strategy import CareerDiscoveryStrategy


class SitemapStrategy(CareerDiscoveryStrategy):

    KEYWORDS = [

        "career",

        "job",

        "join"

    ]

    def discover(self, website):

        try:

            response = requests.get(

                website.rstrip("/") + "/sitemap.xml",

                timeout=5

            )

            if response.status_code != 200:

                return None

            soup = BeautifulSoup(

                response.text,

                "xml"

            )

            urls = soup.find_all("loc")

            for url in urls:

                value = url.text.lower()

                if any(k in value for k in self.KEYWORDS):

                    return url.text

        except Exception:

            return None

        return None