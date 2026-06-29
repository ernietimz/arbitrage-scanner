import requests

from models.match import Match

BASE_URL = "https://www.sportybet.com/api/ng/factsCenter/pcUpcomingEvents"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def load_matches():
    matches = []

    page = 1

    while True:

        params = {
            "sportId": "sr:sport:1",
            "marketId": "1,18,10,29,11,26,36,14,60100",
            "pageSize": 100,
            "pageNum": page,
            "option": 1,
        }

        response = requests.get(
            BASE_URL,
            params=params,
            headers=HEADERS,
            timeout=20,
        )

        response.raise_for_status()

        data = response.json()

        tournaments = data.get("data", {}).get("tournaments", [])

        if not tournaments:
            print(f"No tournaments on page {page}.")
            break

        page_matches = 0

        for tournament in tournaments:

            league = tournament.get("name", "Unknown League")

            for event in tournament.get("events", []):

                home = event.get("homeTeamName")
                away = event.get("awayTeamName")
                start_time = event.get("estimateStartTime", "")

                if not home or not away:
                    continue

                home_odds = None
                draw_odds = None
                away_odds = None

                for market in event.get("markets", []):

                    if market.get("name") != "1X2":
                        continue

                    for outcome in market.get("outcomes", []):

                        desc = outcome.get("desc")
                        odd = outcome.get("odds")

                        if odd is None:
                            continue

                        odd = float(odd)

                        if desc == "Home":
                            home_odds = odd
                        elif desc == "Draw":
                            draw_odds = odd
                        elif desc == "Away":
                            away_odds = odd

                if (
                    home_odds is None
                    or draw_odds is None
                    or away_odds is None
                ):
                    continue

                matches.append(
                    Match(
                        bookmaker="SportyBet",
                        sport="Football",
                        league=league,
                        home_team=home,
                        away_team=away,
                        start_time=start_time,
                        home_odds=home_odds,
                        draw_odds=draw_odds,
                        away_odds=away_odds,
                    )
                )

                page_matches += 1

        print(f"Page {page}: {page_matches} matches")

        page += 1

    print(f"\nLoaded {len(matches)} SportyBet matches\n")

    return matches


if __name__ == "__main__":
    load_matches()