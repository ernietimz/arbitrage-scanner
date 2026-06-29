import json

with open("data/onexbet.json", "r", encoding="utf-8") as f:
    data = json.load(f)

event = data["Value"][1]   # Senegal vs Iraq

print(json.dumps(event, indent=2))