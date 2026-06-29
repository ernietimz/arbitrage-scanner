def print_report(opportunities):
    """
    Print detailed arbitrage report.
    opportunities: list of tuples (match_a, match_b, score, arb)
    """
    
    print()
    print("=" * 80)
    print("DETAILED ARBITRAGE REPORT")
    print("=" * 80)

    if not opportunities:
        print("\nNo arbitrage opportunities found.\n")
        return

    print(f"\nFound {len(opportunities)} arbitrage opportunity(s).\n")

    for number, (match_a, match_b, score, arb) in enumerate(opportunities, start=1):
        
        print("=" * 80)
        print(f"ARBITRAGE #{number}")
        print("=" * 80)
        print()
        
        # Fixture Details
        print(f"Fixture")
        print(f"{match_a.home_team} vs {match_a.away_team}")
        print()
        
        # Match Score
        print(f"MATCH SCORE")
        print(f"{score:.1f}%")
        print()
        
        # Odds with their actual bookmakers
        print(f"{arb.home_bookmaker.upper()}")
        print(f"Home : {arb.home_odds:.2f}")
        print()
        
        print(f"{arb.draw_bookmaker.upper()}")
        print(f"Draw : {arb.draw_odds:.2f}")
        print()
        
        print(f"{arb.away_bookmaker.upper()}")
        print(f"Away : {arb.away_odds:.2f}")
        print()
        
        # Implied Probability
        total_implied = (1/arb.home_odds) + (1/arb.draw_odds) + (1/arb.away_odds)
        implied_prob = total_implied * 100
        print(f"Implied Probability")
        print(f"{implied_prob:.2f}%")
        print()
        
        # Profit
        print(f"Profit")
        print(f"{arb.profit_percent:.2f}%")
        print()
        
        # Stake Distribution with bookmaker names
        print(f"Stake Distribution")
        print()
        print(f"Home ({arb.home_bookmaker}) : ₦{arb.home_stake:,.2f}")
        print(f"Draw ({arb.draw_bookmaker}) : ₦{arb.draw_stake:,.2f}")
        print(f"Away ({arb.away_bookmaker}) : ₦{arb.away_stake:,.2f}")
        print()
        
        # Expected Return and Profit
        print(f"Expected Return")
        print(f"₦{arb.guaranteed_return:,.2f}")
        print()
        
        print(f"Expected Profit")
        print(f"₦{arb.guaranteed_profit:,.2f}")
        print()
        
        print("=" * 80)
        print()