import json

with open("data/onexbet.json", "r", encoding="utf-8") as f:
    data = json.load(f)

event = data["Value"][0]

for key in ["E", "AE", "SC", "MS"]:
    print(f"\n========== {key} ==========")

    value = event.get(key)

    print("Type:", type(value).__name__)

    if isinstance(value, dict):
        print("Keys:", list(value.keys()))

    elif isinstance(value, list):
        print("Length:", len(value))

        if value:
            print("First item:")
            print(json.dumps(value[0], indent=2)[:2000])

    else:
        print(value)