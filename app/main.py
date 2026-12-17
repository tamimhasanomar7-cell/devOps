import os

from flask import Flask, jsonify, request

from app.limits import check_transfer

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok", version=os.getenv("APP_VERSION", "dev"))


@app.post("/transfers/check")
def transfers_check():
    body = request.get_json(silent=True) or {}
    try:
        amount = int(body["amount_cents"])
        spent = int(body.get("spent_today_cents", 0))
    except (KeyError, TypeError, ValueError):
        return jsonify(error="amount_cents must be a whole number"), 400
    return jsonify(check_transfer(amount, spent))
