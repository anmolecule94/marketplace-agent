import re
import requests

# Hugging Face API setup
API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct"
HEADERS = {"Authorization": "Bearer YOUR_HF_API_KEY"}   # Replace with your HF API key

def moderate_chat(message: str):
    """
    message: str
    returns: dict with status + reason
    """
    abusive_words = ["scam", "fraud", "idiot", "stupid", "cheat", "abuse"]

    # Rule 1: Abusive
    if any(word in message.lower() for word in abusive_words):
        return {"status": "Abusive", "reason": "Contains abusive words (rule-based)"}

    # Rule 2: Phone number
    if re.search(r"\b\d{10,}\b", message):
        return {"status": "Unsafe", "reason": "Contains phone number (rule-based)"}

    # Rule 3: Links
    if re.search(r"(http|www\.)", message.lower()):
        return {"status": "Spam", "reason": "Contains link (rule-based)"}

    # Rule 4: Payment keywords
    if "payment" in message.lower() or "upi" in message.lower():
        return {"status": "Unsafe", "reason": "Contains payment info (rule-based)"}

    # If no match → ask LLM
    return moderate_chat_llm(message)


def moderate_chat_llm(message: str):
    """
    Uses Hugging Face LLM to classify message if rules don't catch it.
    """
    prompt = f"""
    Classify this marketplace chat message into one of these categories:
    - Safe
    - Abusive
    - Spam
    - Unsafe (contains phone numbers or payment info)

    Message: "{message}"
    """

    response = requests.post(API_URL, headers=HEADERS, json={"inputs": prompt})

    if response.status_code == 200:
        result = response.json()[0]["generated_text"]
        return {"status": result.strip(), "reason": "Classified by LLM"}
    else:
        return {"status": "Safe", "reason": "Fallback – LLM not available"}
