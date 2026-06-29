import json
import requests

url = (
    "https://1xbet.ng/service-api/LiveFeed/Get1x2_VZip"
    "?sports=1"
    "&count=40"
    "&lng=en"
    "&gr=412"
    "&mode=4"
    "&country=132"
    "&partner=159"
    "&getEmpty=true"
    "&virtualSports=true"
    "&noFilterBlockEvent=true"
)

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/137.0 Safari/537.36"
    )
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)

response.raise_for_status()

data = response.json()

# Save the FULL JSON response
with open("data/onexbet.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print("Saved JSON to data/onexbet.json")

print("\nTop level keys:")
print(list(data.keys()))

value = data.get("Value")

if isinstance(value, list):
    print(f"\nTotal events: {len(value)}")

    first = value[0]

    print("\nKeys inside first event:")
    print(list(first.keys()))

    print("\nFirst event preview:")
    print(json.dumps(first, indent=2)[:3000])

else:
    print("\nValue is not a list.")
    print(value)