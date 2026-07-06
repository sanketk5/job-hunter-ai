import requests

from app.agents.career_discovery.base_strategy import CareerDiscoveryStrategy


class CommonPathStrategy(CareerDiscoveryStrategy):

    COMMON_PATHS = [

        "/careers",

        "/career",

        "/jobs",

        "/join-us",

        "/join",

        "/work-with-us"

    ]

    def discover(self, website: str):

        for path in self.COMMON_PATHS:

            url = website.rstrip("/") + path

            try:

                response = requests.get(
                    url,
                    timeout=5
                )

                if response.status_code == 200:

                    return url

            except Exception:

                continue

        return None