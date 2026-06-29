from scrapers.base_scraper import BaseScraper
from models.match import Match


class DummyScraper(BaseScraper):

    def scrape(self):

        return [

            Match(
                bookmaker="Bet9ja",
                sport="Football",
                home_team="Arsenal",
                away_team="Chelsea",
                home_odds=2.30,
                draw_odds=3.50,
                away_odds=3.40,
            ),

            Match(
                bookmaker="SportyBet",
                sport="Football",
                home_team="Arsenal",
                away_team="Chelsea",
                home_odds=2.20,
                draw_odds=3.70,
                away_odds=3.55,
            ),

            Match(
                bookmaker="BetKing",
                sport="Football",
                home_team="Arsenal",
                away_team="Chelsea",
                home_odds=2.40,
                draw_odds=3.45,
                away_odds=3.30,
            ),

            Match(
                bookmaker="Bet9ja",
                sport="Basketball",
                home_team="Lakers",
                away_team="Celtics",
                home_odds=1.88,
                away_odds=2.00,
            ),

            Match(
                bookmaker="SportyBet",
                sport="Basketball",
                home_team="Lakers",
                away_team="Celtics",
                home_odds=1.95,
                away_odds=1.92,
            ),
        ]