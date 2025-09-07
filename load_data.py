import pandas as pd
import requests

# Load dataset
df = pd.read_csv("dataset.csv")

# Pick one product (example: first row)
product = df.iloc[0]

# Prepare JSON for API
product_json = {
    "category": product["category"],
    "age_months": int(product["age_months"]),
    "condition": product["condition"],
    "asking_price": int(product["asking_price"])
}

# Call the FastAPI endpoint
url = "http://127.0.0.1:8000/negotiate"
res = requests.post(url, json=product_json)

print("Product:", product["title"])
print("API Response:", res.json())
