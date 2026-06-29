import json

with open("data/onexbet.json", "r", encoding="utf-8") as f:
    data = json.load(f)

events = data["Value"]

for event in events[:3]:
    print("=" * 60)
    print(f"{event['O1']} vs {event['O2']}")
    print(f"League: {event['L']}")
    print()

    for market in sorted(event["E"], key=lambda x: x["T"]):
        print(market)