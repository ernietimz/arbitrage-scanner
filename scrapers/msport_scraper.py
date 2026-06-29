import json
from pathlib import Path

from models.match import Match
from scrapers.base_scraper import BaseScraper


class MSportScraper(BaseScraper):

    def scrape(self):

        file_path = Path(
            "msport_api/www.msport.com_api_ng_facts-center_query_frontend_sports-matches-list_sportId=sr_sport_1.json"
        )

        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)

        tournaments = data["data"]["tournaments"]

        matches = []

        for tournament in tournaments:

            events = tournament.get("events", [])

            for event in events:

                market_1x2 = None

                for market in event.get("markets", []):

                    if market.get("name") == "1x2":
                        market_1x2 = market
                        break

                if market_1x2 is None:
                    continue

                outcomes = market_1x2["outcomes"]

                if len(outcomes) != 3:
                    continue

                match = Match(
                    bookmaker="MSport",
                    sport=event["sport"],
                    league=event["tournament"],
                    home_team=event["homeTeam"],
                    away_team=event["awayTeam"],
                    start_time=event.get("startTime", ""),
                    home_odds=float(outcomes[0]["odds"]),
                    draw_odds=float(outcomes[1]["odds"]),
                    away_odds=float(outcomes[2]["odds"]),
                )

                matches.append(match)

        print(f"Total matches parsed: {len(matches)}")

        if matches:
            print()
            print(matches[0])

        return matches


if __name__ == "__main__":
    scraper = MSportScraper()
    scraper.scrape()