from app.agents.ats_detector.base_detector import ATSDetector


class LeverDetector(ATSDetector):

    KEYWORDS = ["jobs.lever.co", "lever.co"]

    def detect(self, url, html):

        text = html.lower()

        for keyword in self.KEYWORDS:

            if keyword in text or keyword in url.lower():

                return {
                    "matched": True,
                    "ats": "lever",
                    "confidence": 0.99,
                    "job_board_url": url,
                }

        return {"matched": False}
