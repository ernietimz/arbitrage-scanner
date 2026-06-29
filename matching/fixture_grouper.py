from matching.team_normalizer import normalize_team_name
from rapidfuzz import fuzz


class FixtureGrouper:

    def __init__(self, threshold=90):
        self.threshold = threshold

    def group(self, matches):

        groups = []

        for match in matches:

            added = False

            home = normalize_team_name(match.home_team)
            away = normalize_team_name(match.away_team)

            for group in groups:

                sample = group[0]

                # kickoff must match
                if sample.start_time != match.start_time:
                    continue

                sample_home = normalize_team_name(sample.home_team)
                sample_away = normalize_team_name(sample.away_team)

                score = (
                    fuzz.ratio(home, sample_home)
                    + fuzz.ratio(away, sample_away)
                ) / 2

                if score >= self.threshold:
                    group.append(match)
                    added = True
                    break

            if not added:
                groups.append([match])

        return groups