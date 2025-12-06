

# 🚀 Telegram Currency Converter Chatbot

### Powered by Flask + Dialogflow + Cloudflare Tunnel + Frankfurter API

This project is a **real-time currency converter Telegram bot**.
It uses **Dialogflow** for NLP, **Flask** as backend, **Cloudflare Quick Tunnel** for HTTPS webhook, and **Frankfurter API** for currency conversion.

---

## ⭐ 1. Features

* Convert any currency to any currency
* Works on Telegram
* Dialogflow handles user intent
* Flask receives webhook and returns response
* Cloudflare Tunnel gives public HTTPS URL
* Free forever API (Frankfurter) – no API key needed

---

## ⭐ 2. Project Flow (How everything works)

1. Created **Dialogflow agent** and built the **currency intent**
2. Backend built using **Flask (Python)**
3. Created a **Quick Tunnel** using Cloudflare:

   ```
   cloudflared tunnel --url http://localhost:8000
   ```
4. Pasted this URL inside **Dialogflow → Fulfillment**
5. Used **Frankfurter API** for conversion:

   ```
   https://api.frankfurter.app/latest?from=USD&to=INR
   ```
6. Added API call inside Flask backend
7. Created a **Telegram bot** using **BotFather**
8. Added Telegram token inside Dialogflow → Integrations
9. Final bot replies instantly with converted currency

---

## ⭐ 3. Folder Structure

```
currency-bot/
│
├── app.py          # Flask backend (webhook)
├── requirements.txt
└── README.md
```

---

## ⭐ 4. Flask Code (Backend)

```python
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/', methods=['POST'])
def index():
    data = request.get_json()

    source_currency = data['queryResult']['parameters']['unit-currency']['currency']
    amount = data['queryResult']['parameters']['unit-currency']['amount']
    target_currency = data['queryResult']['parameters']['currency-name']

    url = f"https://api.frankfurter.app/latest?amount={amount}&from={source_currency}&to={target_currency}"
    res = requests.get(url).json()

    final_value = list(res["rates"].values())[0]

    reply_text = f"{amount} {source_currency} = {final_value} {target_currency}"

    return jsonify({"fulfillmentText": reply_text})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000)
```

---

## ⭐ 5. Install Dependencies

```
pip install flask requests
```

---

## ⭐ 6. Run The Backend

```
python3 app.py
```

Flask runs at:

```
http://0.0.0.0:8000
```

---

## ⭐ 7. Create Tunnel (Public URL)

```
cloudflared tunnel --url http://localhost:8000
```

It generates:

```
https://random-subdomain.trycloudflare.com
```

Copy this and paste into:

**Dialogflow → Fulfillment → Webhook URL**

---

## ⭐ 8. Connect Telegram

1. Open Telegram → BotFather
2. Create bot → get token
3. Go to **Dialogflow → Integrations → Telegram**
4. Paste your token
5. Enable it

🎉 Your Telegram bot is now live!

---

## ⭐ 9. Testing

Send a message to your Telegram bot:

```
Convert 10 USD to INR
```

Bot will reply:

```
10 USD = 832 INR
```

---

## ⭐ 10. Notes

* Port **5000** was blocked on macOS by AirPlay
* You switched to **port 8000**
* Cloudflare Quick Tunnel does not require login
* Frankfurter API is free and stable

---

## 🎉 Final Result

A production-ready Telegram bot with:

