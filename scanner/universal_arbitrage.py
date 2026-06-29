from scanner.best_odds import BestOddsFinder


class UniversalArbitrageEngine:

    def __init__(self):
        self.best_odds = BestOddsFinder()

    def build_market(self, matches):

        best = self.best_odds.find(matches)

        if best is None:
            return None

        home = best["home"]
        draw = best["draw"]
        away = best["away"]

        return {
            "home_match": home,
            "draw_match": draw,
            "away_match": away,
            "home_odds": home.home_odds,
            "draw_odds": (
                draw.draw_odds
                if draw is not None
                else None
            ),
            "away_odds": away.away_odds,
        }