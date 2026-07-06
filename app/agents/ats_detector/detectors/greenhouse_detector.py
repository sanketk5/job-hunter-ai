from app.agents.ats_detector.base_detector import ATSDetector


class GreenhouseDetector(ATSDetector):

    KEYWORDS = ["greenhouse", "boards.greenhouse.io"]

    def detect(self, url, html):

        text = html.lower()

        for keyword in self.KEYWORDS:

            if keyword in text or keyword in url.lower():

                return {
                    "matched": True,
                    "ats": "greenhouse",
                    "confidence": 0.99,
                    "job_board_url": url,
                }

        return {"matched": False}
