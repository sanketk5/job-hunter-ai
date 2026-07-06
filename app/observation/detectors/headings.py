from bs4 import BeautifulSoup


class HeadingDetector:

    def detect(self, html):

        soup = BeautifulSoup(html, "lxml")

        headings = []

        for tag in soup.find_all(["h1", "h2", "h3"]):

            text = tag.get_text(strip=True)

            if text:

                headings.append(text)

        return headings
