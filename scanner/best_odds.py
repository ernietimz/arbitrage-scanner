class BestOddsFinder:

    def find(self, matches):

        if not matches:
            return None

        home_match = max(
            matches,
            key=lambda m: m.home_odds,
        )

        away_match = max(
            matches,
            key=lambda m: m.away_odds,
        )

        draw_match = None

        draw_matches = [
            m for m in matches
            if m.draw_odds is not None
        ]

        if draw_matches:

            draw_match = max(
                draw_matches,
                key=lambda m: m.draw_odds,
            )

        return {
            "home": home_match,
            "draw": draw_match,
            "away": away_match,
        }