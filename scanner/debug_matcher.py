from rapidfuzz import fuzz
from matching.team_normalizer import normalize_team_name


def print_unmatched(msport_matches, sporty_matches, matched_pairs):
    """
    Prints every unmatched MSport fixture together with
    the closest SportyBet fixture.
    """

    matched_ids = {
        id(match_b)
        for _, match_b, _ in matched_pairs
    }

    unmatched = [
        match
        for match in msport_matches
        if id(match) not in matched_ids
    ]

    print()
    print("=" * 80)
    print("UNMATCHED MSPORT FIXTURES")
    print("=" * 80)

    if not unmatched:
        print("\nAll MSport fixtures were matched.\n")
        return

    print(f"\nTotal unmatched: {len(unmatched)}\n")

    for number, match in enumerate(unmatched, start=1):

        best_match = None
        best_score = 0

        home = normalize_team_name(match.home_team)
        away = normalize_team_name(match.away_team)

        for sporty in sporty_matches:

            sporty_home = normalize_team_name(sporty.home_team)
            sporty_away = normalize_team_name(sporty.away_team)

            score = (
                fuzz.ratio(home, sporty_home)
                + fuzz.ratio(away, sporty_away)
            ) / 2

            if score > best_score:
                best_score = score
                best_match = sporty

        print("-" * 80)
        print(f"{number}. {match.home_team} vs {match.away_team}")
        print(f"League : {match.league}")
        print(f"Kickoff: {match.start_time}")

        if best_match:
            print(
                f"Closest SportyBet: "
                f"{best_match.home_team} vs {best_match.away_team}"
            )
            print(f"Similarity: {best_score:.1f}%")

        print("-" * 80)

    print()