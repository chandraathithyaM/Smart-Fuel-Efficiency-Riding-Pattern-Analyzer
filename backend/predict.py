import joblib
import numpy as np

model = joblib.load("model/fuel_efficiency_model.pkl")

user_input = np.array([[
    50,     # avg_speed_kmph
    3000,   # avg_rpm
    3,      # gear_change_per_km
    4,      # sudden_brakes_per_10km
    8,      # idle_time_percent
    0.30,   # throttle_variance
    20,     # trip_distance_km
    30      # riding_time_minutes
]])

prediction = model.predict(user_input)

labels = {
    0: "❌ Fuel Waster",
    1: "⚠️ Average Rider",
    2: "✅ Fuel Efficient Rider"
}

print("Result:", labels[prediction[0]])

score = int(max(model.predict_proba(user_input)[0]) * 100)
print("Fuel Efficiency Score:", score)

if user_input[0][1] > 4000:
    print("Suggestion: Reduce RPM by shifting gears earlier.")

if user_input[0][3] > 8:
    print("Suggestion: Avoid sudden braking to improve mileage.")
