import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.calibration import CalibratedClassifierCV

# -------------------------------
# 1. Load dataset
# -------------------------------
data = pd.read_csv("dataset/riding_data.csv")

# Normalize column names (safety)
data.columns = data.columns.str.strip().str.lower()

# -------------------------------
# 2. Split features & label
# -------------------------------
X = data.drop("label", axis=1)
y = data["label"]

# -------------------------------
# 3. Train / Test split (stratified)
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# -------------------------------
# 4. Base Random Forest model
# -------------------------------
base_model = RandomForestClassifier(
    n_estimators=600,
    max_depth=14,
    min_samples_leaf=2,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

# -------------------------------
# 5. Probability calibration
# -------------------------------
model = CalibratedClassifierCV(
    base_model,
    method="isotonic",
    cv=3
)

# -------------------------------
# 6. Train model
# -------------------------------
model.fit(X_train, y_train)

# -------------------------------
# 7. Evaluate
# -------------------------------
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model accuracy:", round(accuracy, 3))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# -------------------------------
# 8. Save trained model
# -------------------------------
joblib.dump(model, "model/fuel_model.pkl")

# -------------------------------
# 9. Save feature importance
# -------------------------------
# CalibratedClassifierCV wraps the model
rf_model = model.base_estimator_

feature_importance = dict(
    zip(X.columns, rf_model.feature_importances_)
)

joblib.dump(feature_importance, "model/feature_importance.pkl")

print("\nTraining completed successfully.")
print("Model and feature importance saved.")
