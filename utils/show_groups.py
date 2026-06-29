import json

with open("data/onexbet.json", "r", encoding="utf-8") as f:
    data = json.load(f)

event = data["Value"][0]

print("Groups found in AE:\n")

for group in event["AE"]:
    print(group["G"])