from dataclasses import dataclass
from typing import Optional


@dataclass
class Match:
    bookmaker: str
    sport: str
    league: str

    home_team: str
    away_team: str

    start_time: str

    home_odds: float
    away_odds: float
    draw_odds: Optional[float] = None