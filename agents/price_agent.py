import requests

def generate_reasoning_with_llm(product, suggested_price):
    """
    Uses Hugging Face free inference API to generate reasoning.
    """
    API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct"
    headers = {"Authorization": "Bearer YOUR_HF_API_KEY"}

    prompt = f"""
    A user is selling a {product['condition']} {product['category']} 
    (asking price: {product['asking_price']}, age: {product['age_months']} months).
    The fair price suggestion is {suggested_price}.
    Explain why in simple terms.
    """

    response = requests.post(API_URL, headers=headers, json={"inputs": prompt})
    if response.status_code == 200:
        return response.json()[0]["generated_text"]
    else:
        return f"Reasoning based on rules. Asking {product['asking_price']} → Suggested {suggested_price}."

def suggest_price(product):
    base_price = product["asking_price"]

    age_factor = max(0.3, 1 - (product["age_months"] * 0.02))  
    condition_factor = {
        "Like New": 1.0,
        "Good": 0.8,
        "Fair": 0.6
    }[product["condition"]]

    suggested_price = int(base_price * age_factor * condition_factor)

    # Call LLM for reasoning
    reasoning = generate_reasoning_with_llm(product, suggested_price)

    return {
        "suggested_price_range": [int(suggested_price*0.9), int(suggested_price*1.1)],
        "reasoning": reasoning
    }

