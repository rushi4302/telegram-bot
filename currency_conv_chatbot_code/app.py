from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/', methods=['POST'])
def index():
    data = request.get_json()

    # Extract parameters from Dialogflow
    unit_currency = data['queryResult']['parameters']['unit-currency']
    amount = unit_currency.get('amount')
    source_currency = unit_currency.get('currency')
    target_currency = data['queryResult']['parameters']['currency-name']

    # Fetch conversion rate
    try:
        cf = fetch_conversion_factor(source_currency, target_currency)
        final_amount = round(amount * cf, 2)
        response_text = f"{amount} {source_currency} is {final_amount} {target_currency}"
    except Exception as e:
        response_text = f"Sorry, I couldn't convert {source_currency} to {target_currency}."

    return jsonify({'fulfillmentText': response_text})


def fetch_conversion_factor(source, target):
    # Free API (no API key needed)
    url = f"https://api.frankfurter.app/latest?from={source}&to={target}"
    response = requests.get(url).json()

    # API returns: {"amount":1,"base":"USD","date":"2020-01-01","rates":{"INR":71.4}}
    return response["rates"][target]


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
