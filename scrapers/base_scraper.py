from abc import ABC, abstractmethod
from models.match import Match


class BaseScraper(ABC):

    @abstractmethod
    def scrape(self) -> list[Match]:
        """
        Return a list of Match objects.
        """
        raise NotImplementedError