from bs4 import BeautifulSoup


class ActionSelector:

    BUTTON_KEYWORDS = [
        "explore open roles",
        "view open roles",
        "open roles",
        "view jobs",
        "search jobs",
        "see jobs",
        "browse jobs",
        "careers",
        "jobs",
        "join us",
    ]

    def next_action(self, html):

        soup = BeautifulSoup(html, "lxml")

        buttons = soup.find_all(["button", "a"])

        for button in buttons:

            text = button.text.lower()

            if any(keyword in text for keyword in self.BUTTON_KEYWORDS):

                return {"action": "click", "text": button.text.strip()}

        return None
