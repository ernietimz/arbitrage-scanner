from dataclasses import dataclass


@dataclass
class ArbitrageOpportunity:
    home_bookmaker: str
    draw_bookmaker: str
    away_bookmaker: str

    home_odds: float
    draw_odds: float
    away_odds: float

    profit_percent: float

    home_stake: float
    draw_stake: float
    away_stake: float

    guaranteed_return: float
    guaranteed_profit: float


def calculate_arbitrage(best_market, bankroll=100000):

    home_match = best_market["home_match"]
    draw_match = best_market["draw_match"]
    away_match = best_market["away_match"]

    home_odds = best_market["home_odds"]
    draw_odds = best_market["draw_odds"]
    away_odds = best_market["away_odds"]

    if draw_odds is None:
        return None

    total = (
        (1 / home_odds)
        + (1 / draw_odds)
        + (1 / away_odds)
    )

    if total >= 1:
        return None

    profit_percent = (1 - total) * 100

    guaranteed_return = bankroll / total

    home_stake = guaranteed_return / home_odds
    draw_stake = guaranteed_return / draw_odds
    away_stake = guaranteed_return / away_odds

    guaranteed_profit = guaranteed_return - bankroll

    return ArbitrageOpportunity(
        home_bookmaker=home_match.bookmaker,
        draw_bookmaker=draw_match.bookmaker,
        away_bookmaker=away_match.bookmaker,

        home_odds=home_odds,
        draw_odds=draw_odds,
        away_odds=away_odds,

        profit_percent=profit_percent,

        home_stake=home_stake,
        draw_stake=draw_stake,
        away_stake=away_stake,

        guaranteed_return=guaranteed_return,
        guaranteed_profit=guaranteed_profit,
    )