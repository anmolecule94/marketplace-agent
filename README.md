# Resellpur Agents – AI Intern Project Assessment

This project implements two AI-powered agents for a second-hand marketplace (**Resellpur**) using **FastAPI**.

- 🛒 **Price Suggestor Agent** – suggests a fair market price range for second-hand products based on dataset details.  
- 💬 **Chat Moderation Agent** – detects if a chat message is safe, abusive, spam, or contains a phone number.  

---

## 📦 Features
- Suggests price range based on:
  - Product **category**
  - **Age** in months
  - **Condition** (Like New / Good / Fair)
  - Asking price from dataset
- Moderates chat messages:
  - Detects **abusive words**
  - Detects **mobile numbers**
  - Detects **spam links**
- Exposes FastAPI endpoints:
  - `POST /negotiate` → Price suggestion via JSON input
  - `GET /negotiate/{id}` → Price suggestion directly from dataset
  - `POST /moderate` → Chat moderation

---

## 📂 Project Structure
resellpur-agents/
├── agents/
│ ├── price_agent.py # Price Suggestor logic
│ ├── chat_agent.py # Chat Moderation logic
├── dataset.csv # Marketplace dataset
├── main.py # FastAPI app
├── load_data.py # Script to test dataset rows
├── requirements.txt # Dependencies
├── README.md # Project documentation

yaml
Copy code

---

## ⚙️ Setup Instructions

### 1. Clone the repo
```bash
git clone <your-repo-url>
cd resellpur-agents
2. Create virtual environment
bash
Copy code
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate  # Mac/Linux
3. Install dependencies
bash
Copy code
pip install -r requirements.txt
4. Run FastAPI server
bash
Copy code
uvicorn main:app --reload
You will see:

nginx
Copy code
Uvicorn running on http://127.0.0.1:8000
🚀 Usage
Open API Docs
Visit: http://127.0.0.1:8000/docs

🔹 Price Suggestor Agent
(a) JSON input
POST /negotiate

Example body:

json
Copy code
{
  "category": "Mobile",
  "age_months": 24,
  "condition": "Good",
  "asking_price": 35000
}
Example response:

json
Copy code
{
  "suggested_price_range": [13104, 16016],
  "reasoning": "Adjusted from asking price 35000 based on age 24 months and condition Good."
}
(b) From dataset
GET /negotiate/{id}

Example:

bash
Copy code
GET /negotiate/1
Response:

json
Copy code
{
  "suggested_price_range": [13104, 16016],
  "reasoning": "Adjusted from asking price 35000 based on age 24 months and condition Good."
}
🔹 Chat Moderation Agent
POST /moderate

Example body:

json
Copy code
{
  "message": "This is a scam, call me at 9876543210"
}
Response:

json
Copy code
{
  "status": "Abusive",
  "reason": "Contains abusive words"
}
🔹 Test with Dataset Script
Run:

bash
Copy code
python load_data.py
Output:

yaml
Copy code
Product: iPhone 12
API Response: {'suggested_price_range': [13104, 16016], 'reasoning': 'Adjusted from asking price 35000 based on age 24 months and condition Good.'}

### Hugging Face LLM Setup (Optional)
To enable LLM-powered moderation:

1. Get a free API key from [Hugging Face](https://huggingface.co/settings/tokens).
2. Open `agents/chat_agent.py`.
3. Replace:
   ```python
   HEADERS = {"Authorization": "Bearer YOUR_HF_API_KEY"}
with your key.
4. Run the FastAPI server again.

Now /moderate will:

Use fast regex checks first.

If unclear, fall back to Mistral-7B-Instruct via Hugging Face.

yaml
Copy code

---

# 🟢 Step 3: Test
In Swagger `/moderate`, try:

```json
{
  "message": "Hello, I can deliver tomorrow"
}
Without LLM → classified as Safe (rule-based).

With LLM enabled → it will say Safe (LLM classified).

