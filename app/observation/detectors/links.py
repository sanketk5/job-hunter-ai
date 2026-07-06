from bs4 import BeautifulSoup


class LinkDetector:

    def detect(self, html):

        soup = BeautifulSoup(html, "lxml")

        links = []

        for link in soup.find_all("a"):

            text = link.get_text(strip=True)

            if text:

                links.append(text)

        return links
