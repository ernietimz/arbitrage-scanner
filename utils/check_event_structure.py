import json

with open("data/onexbet.json", "r", encoding="utf-8") as f:
    data = json.load(f)

events = data["Value"]

print("Total events:", len(events))

for i, event in enumerate(events):
    print(f"\n===== EVENT {i} =====")
    print(list(event.keys()))

    if i == 4:   # Only inspect the first 5 events
        break