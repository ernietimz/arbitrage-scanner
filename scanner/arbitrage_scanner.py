from scrapers.onexbet_scraper import OneXBetScraper
from scanner.arbitrage_calculator import ArbitrageCalculator


class ArbitrageScanner:

    def __init__(self):
        self.scrapers = [
            OneXBetScraper(),
        ]

        self.calculator = ArbitrageCalculator()

    def load_matches(self):

        matches = []

        for scraper in self.scrapers:

            try:
                matches.extend(scraper.scrape())

            except Exception as e:

                print(f"Error loading {scraper.__class__.__name__}: {e}")

        return matches

    def scan(self):

        matches = self.load_matches()

        opportunities = self.calculator.calculate(matches)

        print(f"\nLoaded {len(matches)} matches")
        print(f"Found {len(opportunities)} arbitrage opportunities\n")

        if not opportunities:
            print("No arbitrage opportunities found.")
            return

        for opportunity in opportunities:

            print("=" * 60)

            print(opportunity.match)

            print()

            print(
                f"Home ({opportunity.home_match.bookmaker}) : {opportunity.home_odds}"
            )

            print(
                f"Draw ({opportunity.draw_match.bookmaker}) : {opportunity.draw_odds}"
            )

            print(
                f"Away ({opportunity.away_match.bookmaker}) : {opportunity.away_odds}"
            )

            print(f"\nProfit: {opportunity.percentage:.2f}%")


if __name__ == "__main__":

    scanner = ArbitrageScanner()

    scanner.scan()