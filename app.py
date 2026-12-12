
from ai_model import analyze_climate
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")

@app.route("/script.js")
def js():
    return send_from_directory(".", "script.js")


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json()

    rainfall = data["rainfall"]
    slope = data["slope"]
    change = data["change"]

    # Temporary demo logic, NOT a real hazard model
    score = 0

    if rainfall > 50:
        score += 1

    if slope > 30:
        score += 1

    if change:
        score += 1

    if score >= 3:
        risk = "High"
    elif score == 2:
        risk = "Elevated"
    else:
        risk = "Lower"

    return jsonify({
        "risk_level": risk,
        "score": score,
        "explanation": "Demo result based on rainfall, slope and surface change."
    })


if __name__ == "__main__":
    app.run(debug=True)
