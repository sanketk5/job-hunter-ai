from app.agents.career_discovery.strategies.common_path_strategy import (
    CommonPathStrategy,
)

from app.agents.career_discovery.strategies.homepage_strategy import HomepageStrategy

from app.agents.career_discovery.strategies.sitemap_strategy import SitemapStrategy


class CareerDiscoveryEngine:

    def __init__(self):

        self.strategies = [CommonPathStrategy(), HomepageStrategy(), SitemapStrategy()]

    def discover(self, website):

        for strategy in self.strategies:

            result = strategy.discover(website)

            if result:

                return result

        return None
