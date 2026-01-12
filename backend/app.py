from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

# Load ML model and feature importance
model = joblib.load("model/fuel_model.pkl")
feature_importance = joblib.load("model/feature_importance.pkl")

labels = {
    0: "Fuel Waster",
    1: "Average Rider",
    2: "Fuel Efficient Rider"
}

@app.route("/health", methods=["GET"])
def health():
    return "OK"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    features = np.array([[
        float(data["avg_speed"]),
        float(data["avg_rpm"]),
        float(data["gear_changes"]),
        float(data["sudden_brakes"]),
        float(data["idle_time"]),
        float(data["throttle_variance"]),
        float(data["distance"]),
        float(data["ride_time"])
    ]])

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]
    score = int(max(probability) * 100)

    suggestions = []
    if float(data["avg_rpm"]) > 3500:
        suggestions.append("Reduce RPM by shifting earlier.")
    if float(data["sudden_brakes"]) > 6:
        suggestions.append("Avoid sudden braking.")
    if float(data["throttle_variance"]) > 0.5:
        suggestions.append("Maintain smooth throttle input.")

    return jsonify({
        "category": labels[prediction],
        "score": score,
        "feature_importance": feature_importance,
        "suggestions": suggestions
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)
