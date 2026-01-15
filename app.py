from flask import Flask, request, jsonify
from services.yahoo_service import fetch_stock
from storage.repository import save, get_last, get_all

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Stock Market Data Service is running 🚀"})

@app.route("/fetch", methods=["GET", "POST"])
def fetch():
    ticker = request.args.get("ticker")

    if not ticker:
        return jsonify({"error": "Ticker symbol is required"}), 400

    data = fetch_stock(ticker.upper())

    if not data:
        return jsonify({"error": "Invalid ticker symbol"}), 400

    save(data)
    return jsonify({"message": "Stock data stored successfully", "data": data})

@app.route("/last")
def last():
    row = get_last()
    if not row:
        return jsonify({"message": "No stock data found yet"})
    return jsonify({
        "ticker": row[0],
        "open": row[1],
        "high": row[2],
        "low": row[3],
        "close": row[4],
        "volume": row[5],
        "date": row[6]
    })

@app.route("/history")
def history():
    rows = get_all()
    return jsonify([
        {
            "ticker": r[0],
            "open": r[1],
            "high": r[2],
            "low": r[3],
            "close": r[4],
            "volume": r[5],
            "date": r[6]
        } for r in rows
    ])

if __name__ == "__main__":
    app.run(debug=True)
