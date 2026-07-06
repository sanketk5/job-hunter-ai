from abc import ABC
from abc import abstractmethod


class BrowserAction(ABC):
    """Defines the common interface for browser actions."""

    @abstractmethod
    def execute(self, page, action):
        """Execute a browser action against the supplied Playwright page."""

        pass
