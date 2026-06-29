from matching.fixture_matcher import match_bookmakers
from scanner.arbitrage_calculator import calculate_arbitrage
from models.opportunity import Opportunity


class ScannerEngine:

    def __init__(
        self,
        bankroll,
        match_threshold,
        min_profit,
    ):

        self.bankroll = bankroll
        self.match_threshold = match_threshold
        self.min_profit = min_profit

    def compare(self, matches_a, matches_b):

        matched = match_bookmakers(
            matches_a,
            matches_b,
            threshold=self.match_threshold,
        )

        opportunities = []

        for match_a, match_b, score in matched:

            arb = calculate_arbitrage(
                match_a,
                match_b,
                bankroll=self.bankroll,
            )

            if arb is None:
                continue

            if arb.profit_percent < self.min_profit:
                continue

            opportunities.append(
                Opportunity(
                    bookmaker_a=match_a,
                    bookmaker_b=match_b,
                    similarity=score,
                    arbitrage=arb,
                )
            )

        opportunities.sort(
            key=lambda opportunity: opportunity.arbitrage.profit_percent,
            reverse=True,
        )

        return opportunities