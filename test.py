import requests

# Test Price Agent
url = "http://127.0.0.1:8000/negotiate"
product = {
    "category": "Mobile",
    "age_months": 24,
    "condition": "Good",
    "asking_price": 35000
}
res = requests.post(url, json=product)
print("Price Agent Response:", res.json())

# Test Chat Agent
url = "http://127.0.0.1:8000/moderate"
message = {"message": "This is a scam, call me at 9876543210"}
res = requests.post(url, json=message)
print("Chat Agent Response:", res.json())
