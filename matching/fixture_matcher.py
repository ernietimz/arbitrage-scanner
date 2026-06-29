from rapidfuzz import fuzz

from matching.team_normalizer import normalize_team_name


def match_bookmakers(matches_a, matches_b, threshold=90):

    matched = []

    for match_a in matches_a:

        home_a = normalize_team_name(match_a.home_team)
        away_a = normalize_team_name(match_a.away_team)

        best_match = None
        best_score = 0

        for match_b in matches_b:

            # Skip immediately if kickoff times differ
            if match_a.start_time != match_b.start_time:
                continue

            home_b = normalize_team_name(match_b.home_team)
            away_b = normalize_team_name(match_b.away_team)

            score1 = fuzz.ratio(home_a, home_b)
            score2 = fuzz.ratio(away_a, away_b)

            score = (score1 + score2) / 2

            if score > best_score:
                best_score = score
                best_match = match_b

        if best_match is not None and best_score >= threshold:

            matched.append(
                (
                    match_a,
                    best_match,
                    best_score,
                )
            )

    return matched