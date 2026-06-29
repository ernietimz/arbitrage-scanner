import requests

from models.match import Match


class OneXBetScraper:

    URL = (
        "https://1xbet.ng/service-api/LiveFeed/Get1x2_VZip"
        "?sports=1"
        "&count=40"
        "&lng=en"
        "&gr=412"
        "&mode=4"
        "&country=132"
        "&partner=159"
        "&getEmpty=true"
        "&virtualSports=true"
        "&noFilterBlockEvent=true"
    )

    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/137.0 Safari/537.36"
        )
    }

    def scrape(self):

        matches = []

        response = requests.get(
            self.URL,
            headers=self.HEADERS,
            timeout=20,
        )

        response.raise_for_status()

        data = response.json()

        events = data.get("Value", [])

        print(f"\nDownloaded {len(events)} events from 1xBet\n")

        for event in events:

            home_team = event.get("O1")
            away_team = event.get("O2")

            if not home_team or not away_team:
                continue

            league = event.get("L", "Unknown League")

            odds = {}

            for market in event.get("E", []):

                t = market.get("T")
                c = market.get("C")

                if t is not None and c is not None:
                    odds[t] = float(c)

            if (
                1 not in odds
                or 2 not in odds
                or 3 not in odds
            ):
                continue

            matches.append(
                Match(
                    bookmaker="1xBet",
                    sport="Football",
                    league=league,
                    home_team=home_team,
                    away_team=away_team,
                    home_odds=odds[3],
                    draw_odds=odds[2],
                    away_odds=odds[1],
                )
            )

        print(f"Usable matches: {len(matches)}")

        return matches


def load_matches():
    scraper = OneXBetScraper()
    return scraper.scrape()


if __name__ == "__main__":

    matches = load_matches()

    print(f"\nFound {len(matches)} matches\n")

    for match in matches[:10]:
        print(match)