from rapidfuzz import fuzz

from matching.normalizer import normalize_team_name


def match_score(match1, match2):
    """
    Returns a similarity score (0-100)
    between two football matches.
    """

    home_score = fuzz.ratio(
        normalize_team_name(match1.home_team),
        normalize_team_name(match2.home_team),
    )

    away_score = fuzz.ratio(
        normalize_team_name(match1.away_team),
        normalize_team_name(match2.away_team),
    )

    return (home_score + away_score) / 2