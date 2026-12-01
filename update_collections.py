
import os
import json
from datetime import datetime, timezone

import requests

API = "https://portal-market.com/partners/collections/preview"
KEY = os.environ["PORTALS_KEY"]

response = requests.get(
    API,
    headers={"Authorization": f"partners {KEY}"},
    timeout=30
)
response.raise_for_status()

data = response.json()
collections = []

for item in data.get("collections", []):
    collections.append({
        "id": item.get("id"),
        "name": item.get("name"),
        "floor_price": item.get("floor_price")
    })

result = {
    "updated_at": datetime.now(timezone.utc).isoformat(),
    "collections": collections
}

with open("collections.json", "w", encoding="utf-8") as file:
    json.dump(result, file, ensure_ascii=False, indent=2)

print(f"Обновлено коллекций: {len(collections)}")
