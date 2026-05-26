# import joblib
# import numpy as np
# import os

# BASE_DIR = os.path.dirname(os.path.dirname(__file__))
# MODEL_PATH = os.path.join(BASE_DIR, "models")

# cost_model = joblib.load(os.path.join(MODEL_PATH, "cost_model.pkl"))
# strategy_model = joblib.load(os.path.join(MODEL_PATH, "strategy_model.pkl"))

# def predict_cost_and_strategy(features):

#     feature_array = np.array([[
#         features["joins"],
#         features["filters"],
#         features["group_by"],
#         features["order_by"],
#         features["select_star"],
#         features["table_size"],
#         features["index_present"]
#     ]])

#     predicted_cost = cost_model.predict(feature_array)[0]
#     predicted_strategy = strategy_model.predict(feature_array)[0]

#     return predicted_cost, predicted_strategy













# import joblib
# import pandas as pd
# import os

# BASE_DIR = os.path.dirname(os.path.dirname(__file__))
# MODEL_PATH = os.path.join(BASE_DIR, "models")

# # Load models
# cost_model = joblib.load(os.path.join(MODEL_PATH, "cost_model.pkl"))
# strategy_model = joblib.load(os.path.join(MODEL_PATH, "strategy_model.pkl"))

# # Load exact feature order used in training
# feature_columns = joblib.load(os.path.join(MODEL_PATH, "feature_columns.pkl"))


# def predict_cost_and_strategy(features: dict):

#     # Create DataFrame with correct feature order
#     input_df = pd.DataFrame([[features.get(col, 0) for col in feature_columns]],
#                             columns=feature_columns)

#     predicted_cost = cost_model.predict(input_df)[0]
#     predicted_strategy = strategy_model.predict(input_df)[0]

#     return predicted_cost, predicted_strategy












import os
import joblib
import numpy as np


MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models")

# -----------------------------
# Load Models & Metadata Once
# -----------------------------
cost_model = joblib.load(os.path.join(MODEL_DIR, "cost_model.pkl"))
strategy_model = joblib.load(os.path.join(MODEL_DIR, "strategy_model.pkl"))
scaler = joblib.load(os.path.join(MODEL_DIR, "scaler.pkl"))
feature_columns = joblib.load(os.path.join(MODEL_DIR, "feature_columns.pkl"))
label_encoder = joblib.load(os.path.join(MODEL_DIR, "label_encoder.pkl"))


# -----------------------------
# Prepare Feature Vector
# -----------------------------
def _prepare_features(feature_dict: dict):
    """
    Ensures correct feature order and handles missing keys safely.
    """
    feature_vector = []

    for col in feature_columns:
        value = feature_dict.get(col, 0)
        feature_vector.append(value)

    feature_array = np.array(feature_vector).reshape(1, -1)
    feature_array_scaled = scaler.transform(feature_array)

    return feature_array_scaled


# -----------------------------
# Predict Cost
# -----------------------------
def predict_cost(feature_dict: dict):
    X = _prepare_features(feature_dict)

    # Predict log(cost)
    log_cost = cost_model.predict(X)[0]

    # Reverse log transform
    cost = np.expm1(log_cost)

    return float(max(cost, 1))


# -----------------------------
# Predict Strategy
# -----------------------------
def predict_strategy(feature_dict: dict):
    X = _prepare_features(feature_dict)

    pred_encoded = strategy_model.predict(X)[0]
    strategy = label_encoder.inverse_transform([pred_encoded])[0]

    # Confidence (probability)
    if hasattr(strategy_model, "predict_proba"):
        probs = strategy_model.predict_proba(X)[0]
        confidence = float(np.max(probs))
    else:
        confidence = None

    return strategy, confidence


# -----------------------------
# Combined Prediction
# -----------------------------
def predict_all(feature_dict: dict):
    cost = predict_cost(feature_dict)
    strategy, confidence = predict_strategy(feature_dict)

    return {
        "estimated_cost": cost,
        "strategy": strategy,
        "strategy_confidence": confidence
    }