from dataclasses import dataclass

from models.match import Match
from models.arbitrage_result import ArbitrageResult


@dataclass
class Opportunity:

    bookmaker_a: Match
    bookmaker_b: Match

    similarity: float

    arbitrage: ArbitrageResult