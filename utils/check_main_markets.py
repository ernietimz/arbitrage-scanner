import json

with open("data/onexbet.json", "r", encoding="utf-8") as f:
    data = json.load(f)

event = data["Value"][0]

print(event["O1"], "vs", event["O2"])
print()

for market in event["E"]:
    print(market)