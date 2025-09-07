import pandas as pd
import requests

df = pd.read_csv("dataset.csv")

url = "http://127.0.0.1:8000/negotiate"

for idx, product in df.iterrows():
    product_json = {
        "category": product["category"],
        "age_months": int(product["age_months"]),
        "condition": product["condition"],
        "asking_price": int(product["asking_price"])
    }
    res = requests.post(url, json=product_json)
    print(f"Product {product['id']} - {product['title']}")
    print("Response:", res.json())
    print("-" * 50)
