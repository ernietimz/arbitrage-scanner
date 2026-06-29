import json

with open("data/onexbet_output.txt", "r", encoding="utf-16") as f:
    data = json.load(f)

event = data["Value"][0]

for group in event["AE"]:
    print("\n==============================")
    print("GROUP:", group["G"])

    for market in group.get("ME", []):
        print(market)