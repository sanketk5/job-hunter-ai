from bs4 import BeautifulSoup


class JobListingDetector:

    JOB_KEYWORDS = [
        "software engineer",
        "backend",
        "python",
        "apply",
        "location",
        "department",
        "employment type",
    ]

    def detect(self, html):

        soup = BeautifulSoup(html, "lxml")

        text = soup.get_text().lower()

        score = 0

        for keyword in self.JOB_KEYWORDS:

            if keyword in text:

                score += 1

        return score >= 3
