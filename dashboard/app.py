from flask import Flask, render_template, jsonify
from flask_cors import CORS
import json
import time
from datetime import datetime
import threading
import schedule

# Import your scanner
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import BANKROLL, MIN_PROFIT_PERCENT
from scrapers.sportybet_scraper import load_matches
from scrapers.msport_scraper import MSportScraper
from matching.fixture_matcher import match_bookmakers
from scanner.opportunity_finder import OpportunityFinder
from scanner.report import ScannerReport

app = Flask(__name__)
CORS(app)

# Global cache for opportunities
cache = {
    "opportunities": [],
    "last_scan": None,
    "scanning": False,
    "stats": {
        "total_matches": 0,
        "matched_fixtures": 0,
        "opportunities_found": 0,
        "best_profit": 0
    }
}

def scan_for_opportunities():
    """Run the scanner and update cache"""
    
    if cache["scanning"]:
        return
    
    cache["scanning"] = True
    
    try:
        print("\n" + "=" * 80)
        print("DASHBOARD SCAN STARTED")
        print("=" * 80)
        
        # Load matches
        print("\nLoading SportyBet matches...")
        sporty_matches = load_matches()
        
        print("\nLoading MSport matches...")
        msport_matches = MSportScraper().scrape()
        
        # Match fixtures
        print("\nMatching fixtures...")
        matched = match_bookmakers(
            sporty_matches,
            msport_matches,
            threshold=90,
        )
        
        # Find opportunities
        finder = OpportunityFinder()
        opportunities = finder.find(matched)
        
        # Update cache
        cache["opportunities"] = []
        
        for match_a, match_b, score, arb in opportunities:
            cache["opportunities"].append({
                "home_team": match_a.home_team,
                "away_team": match_a.away_team,
                "league": match_a.league,
                "score": score,
                "home_bookmaker": arb.home_bookmaker,
                "draw_bookmaker": arb.draw_bookmaker,
                "away_bookmaker": arb.away_bookmaker,
                "home_odds": arb.home_odds,
                "draw_odds": arb.draw_odds,
                "away_odds": arb.away_odds,
                "profit_percent": arb.profit_percent,
                "home_stake": arb.home_stake,
                "draw_stake": arb.draw_stake,
                "away_stake": arb.away_stake,
                "guaranteed_return": arb.guaranteed_return,
                "guaranteed_profit": arb.guaranteed_profit,
                "implied_probability": (1/arb.home_odds + 1/arb.draw_odds + 1/arb.away_odds) * 100
            })
        
        # Update stats
        cache["stats"] = {
            "total_matches": len(sporty_matches) + len(msport_matches),
            "matched_fixtures": len(matched),
            "opportunities_found": len(opportunities),
            "best_profit": max([o[3].profit_percent for o in opportunities]) if opportunities else 0
        }
        
        cache["last_scan"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"\n✅ Scan complete! Found {len(opportunities)} opportunities")
        print("=" * 80)
        
    except Exception as e:
        print(f"❌ Scan error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        cache["scanning"] = False

def scheduled_scan():
    """Run scan in background thread"""
    thread = threading.Thread(target=scan_for_opportunities)
    thread.daemon = True
    thread.start()

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/api/opportunities')
def get_opportunities():
    """API endpoint for opportunities"""
    return jsonify({
        "opportunities": cache["opportunities"],
        "stats": cache["stats"],
        "last_scan": cache["last_scan"],
        "scanning": cache["scanning"]
    })

@app.route('/api/scan')
def trigger_scan():
    """Trigger a new scan"""
    if not cache["scanning"]:
        threading.Thread(target=scan_for_opportunities).start()
        return jsonify({"status": "Scan started"})
    return jsonify({"status": "Scan already in progress"})

if __name__ == '__main__':
    # Run initial scan
    print("🚀 Starting Arbitrage Dashboard...")
    print("⏳ Running initial scan...")
    scan_for_opportunities()
    
    # Schedule scans every 2 minutes
    schedule.every(2).minutes.do(scheduled_scan)
    
    # Start scheduler in background
    def run_scheduler():
        while True:
            schedule.run_pending()
            time.sleep(1)
    
    scheduler_thread = threading.Thread(target=run_scheduler)
    scheduler_thread.daemon = True
    scheduler_thread.start()
    
    print(f"🌐 Dashboard available at: http://localhost:5000")
    print(f"⏰ Auto-scanning every 2 minutes")
    app.run(debug=True, host='0.0.0.0', port=5000)