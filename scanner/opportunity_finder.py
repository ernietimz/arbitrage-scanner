from config import (
    BANKROLL,
    MIN_PROFIT_PERCENT,
)

from scanner.universal_arbitrage import UniversalArbitrageEngine
from scanner.arbitrage_calculator import calculate_arbitrage


class OpportunityFinder:

    def __init__(self):
        self.engine = UniversalArbitrageEngine()

    def find(self, matched):

        opportunities = []

        for match_a, match_b, score in matched:

            market = self.engine.build_market(
                [
                    match_a,
                    match_b,
                ]
            )

            if market is None:
                continue

            arb = calculate_arbitrage(
                market,
                bankroll=BANKROLL,
            )

            if arb is None:
                continue

            if arb.profit_percent < MIN_PROFIT_PERCENT:
                continue

            # ========== DEBUG: Check values right after calculation ==========
            print(f"\nDEBUG OPPORTUNITY FINDER - After calculate_arbitrage:")
            print(f"  Home stake: {arb.home_stake:.2f}")
            print(f"  Draw stake: {arb.draw_stake:.2f}")
            print(f"  Away stake: {arb.away_stake:.2f}")
            print(f"  Total stake: {arb.home_stake + arb.draw_stake + arb.away_stake:.2f}")
            print(f"  Draw * 3.09: {arb.draw_stake * 3.09:.2f}")
            print(f"  Guaranteed return: {arb.guaranteed_return:.2f}")
            print(f"  Guaranteed profit: {arb.guaranteed_profit:.2f}")
            # ================================================================

            opportunities.append(
                (
                    match_a,
                    match_b,
                    score,
                    arb,
                )
            )

        opportunities.sort(
            key=lambda x: x[3].profit_percent,
            reverse=True,
        )

        return opportunities