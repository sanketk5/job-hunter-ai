from bs4 import BeautifulSoup


class ButtonDetector:

    def detect(self, html):

        soup = BeautifulSoup(html, "lxml")

        buttons = []

        for button in soup.find_all(["button", "a"]):

            text = button.get_text(strip=True)

            if text:

                buttons.append(text)

        return list(set(buttons))
