from app.utils.html_loader import HTMLLoader

from app.agents.ats_detector.detectors.greenhouse_detector import GreenhouseDetector
from app.agents.ats_detector.detectors.lever_detector import LeverDetector
from app.agents.ats_detector.detectors.workday_detector import WorkdayDetector
from app.agents.ats_detector.detectors.unknown_detector import UnknownDetector


class ATSDetectionEngine:

    def __init__(self):

        self.loader = HTMLLoader()

        self.detectors = [
            GreenhouseDetector(),
            LeverDetector(),
            WorkdayDetector(),
        ]

        self.fallback = UnknownDetector()

    def detect(self, url):

        html = self.loader.load(url)

        for detector in self.detectors:

            result = detector.detect(url, html)

            if result["matched"]:

                return result

        return self.fallback.detect(url, html)
