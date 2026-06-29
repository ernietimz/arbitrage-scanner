import requests

from models.match import Match

URL = "https://sportsapicdn-desktop.betking.com/api/feeds/prematch/mostpopularsports/en/1/7/3/"


def load_matches():
    response = requests.get(URL)

    if response.status_code != 200:
        print("Failed to load BetKing data")
        return []

    data = response.json()

    matches = []

    for area in data:
        for group in area.get("AreaMatches", []):

            for item in group.get("Items", []):

                item_name = item.get("ItemName", "")

                if " - " not in item_name:
                    continue

                home_team, away_team = item_name.split(" - ", 1)

                home_odds = None
                draw_odds = None
                away_odds = None

                for market in item.get("OddsCollection", []):

                    odds_type = market.get("OddsType", {})

                    if odds_type.get("OddsTypeID") != 110:
                        continue

                    for selection in market.get("MatchOdds", []):

                        odd_name = selection.get("OddAttribute", {}).get("OddName")
                        odd_value = selection.get("Outcome", {}).get("OddOutcome")

                        if odd_name == "1":
                            home_odds = odd_value

                        elif odd_name == "X":
                            draw_odds = odd_value

                        elif odd_name == "2":
                            away_odds = odd_value

                if (
                    home_odds is not None
                    and draw_odds is not None
                    and away_odds is not None
                ):
                    matches.append(
                        Match(
                            bookmaker="BetKing",
                            sport="Football",
                            home_team=home_team,
                            away_team=away_team,
                            home_odds=float(home_odds),
                            draw_odds=float(draw_odds),
                            away_odds=float(away_odds),
                        )
                    )

    return matches


if __name__ == "__main__":
    matches = load_matches()

    print(f"Loaded {len(matches)} matches\n")

    for match in matches[:20]:
        print(match)