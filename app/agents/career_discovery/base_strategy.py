from abc import ABC, abstractmethod


class CareerDiscoveryStrategy(ABC):

    @abstractmethod
    def discover(self, website: str):
        pass
