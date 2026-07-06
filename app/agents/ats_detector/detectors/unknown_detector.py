from app.agents.ats_detector.base_detector import ATSDetector


class UnknownDetector(ATSDetector):

    def detect(self, url, html):

        return {
            "matched": True,
            "ats": "unknown",
            "confidence": 0.20,
            "job_board_url": url,
        }
