from flask import Flask, jsonify
from flask_cors import CORS

from backend.data_aggregator import (
    get_device_count,
    get_message_count,
    get_alerts,
    get_attack_count,
    get_risk_score
)

app = Flask(__name__)
CORS(app)


@app.route("/api/devices")
def devices():

    return jsonify({
        "devices": get_device_count()
    })


@app.route("/api/messages")
def messages():

    return jsonify({
        "messages": get_message_count()
    })


@app.route("/api/alerts")
def alerts():

    return jsonify({
        "alerts": get_alerts()
    })


@app.route("/api/risk")
def risk():

    return jsonify({
        "risk_score": get_risk_score()
    })


@app.route("/api/network")
def network():

    return jsonify({
        "devices": get_device_count(),
        "messages": get_message_count(),
        "attacks": get_attack_count(),
        "risk_score": get_risk_score()
    })


if __name__ == "__main__":

    print("Starting API Server...")

    app.run(host="0.0.0.0", port=5000)