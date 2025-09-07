import pandas as pd
from fastapi import FastAPI
from agents.price_agent import suggest_price
from agents.chat_agent import moderate_chat

app = FastAPI()

# Load dataset once
df = pd.read_csv("dataset.csv")

@app.post("/negotiate")
def negotiate(product: dict):
    return suggest_price(product)

@app.post("/moderate")
def moderate(data: dict):
    return moderate_chat(data["message"])

@app.get("/negotiate/{product_id}")
def negotiate_by_id(product_id: int):
    product = df[df["id"] == product_id].iloc[0]
    product_json = {
        "category": product["category"],
        "age_months": int(product["age_months"]),
        "condition": product["condition"],
        "asking_price": int(product["asking_price"])
    }
    return suggest_price(product_json)
