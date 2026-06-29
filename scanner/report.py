import time


class ScannerReport:

    def __init__(self):
        self.start = time.perf_counter()

    def summary(
        self,
        sporty_matches,
        msport_matches,
        matched,
        opportunities,
    ):

        elapsed = time.perf_counter() - self.start

        print()
        print("=" * 80)
        print("SCAN SUMMARY")
        print("=" * 80)

        print(f"SportyBet matches      : {len(sporty_matches)}")
        print(f"MSport matches         : {len(msport_matches)}")
        print(f"Matched fixtures       : {len(matched)}")
        print(f"Arbitrage opportunities: {len(opportunities)}")

        if opportunities:

            best = max(
                opportunities,
                key=lambda x: x[3].profit_percent,
            )

            print(
                f"Best profit            : {best[3].profit_percent:.2f}%"
            )

        print(f"Processing time        : {elapsed:.2f} sec")
        print("=" * 80)