import pandas as pd
import requests
import json

# Load dataset
df = pd.read_csv("dataset.csv")

url = "http://127.0.0.1:8000/negotiate"

all_results = []

for idx, product in df.iterrows():
    product_json = {
        "category": product["category"],
        "age_months": int(product["age_months"]),
        "condition": product["condition"],
        "asking_price": int(product["asking_price"])
    }
    res = requests.post(url, json=product_json)
    result = res.json()

    all_results.append({
        "id": int(product["id"]),
        "title": product["title"],
        "category": product["category"],
        "condition": product["condition"],
        "age_months": int(product["age_months"]),
        "asking_price": int(product["asking_price"]),
        "suggested_price_range": result["suggested_price_range"],
        "reasoning": result["reasoning"]
    })

# Save results to JSON
with open("results.json", "w") as f:
    json.dump(all_results, f, indent=4)

print("✅ Exported results to results.json")
