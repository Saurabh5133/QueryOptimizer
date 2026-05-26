# # import os
# # import joblib
# # import pandas as pd
# # import matplotlib.pyplot as plt
# # import seaborn as sns

# # from sklearn.model_selection import train_test_split
# # from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
# # from sklearn.metrics import mean_squared_error, accuracy_score

# # from src.synthetic_generator import generate_dataset

# # # Create folders if not exist
# # os.makedirs("data", exist_ok=True)
# # os.makedirs("models", exist_ok=True)
# # os.makedirs("outputs", exist_ok=True)

# # print("Generating dataset...")
# # df = generate_dataset(8000)

# # df.to_csv("data/query_dataset.csv", index=False)

# # X = df.drop(["estimated_cost", "strategy"], axis=1)
# # y_cost = df["estimated_cost"]
# # y_strategy = df["strategy"]

# # X_train, X_test, y_cost_train, y_cost_test = train_test_split(
# #     X, y_cost, test_size=0.2, random_state=42
# # )

# # _, _, y_strategy_train, y_strategy_test = train_test_split(
# #     X, y_strategy, test_size=0.2, random_state=42
# # )

# # print("Training cost model...")
# # cost_model = RandomForestRegressor(n_estimators=100, random_state=42)
# # cost_model.fit(X_train, y_cost_train)

# # print("Training strategy model...")
# # strategy_model = RandomForestClassifier(n_estimators=100, random_state=42)
# # strategy_model.fit(X_train, y_strategy_train)

# # # Save models
# # # joblib.dump(cost_model, "models/cost_model.pkl")
# # # joblib.dump(strategy_model, "models/strategy_model.pkl")

# # # Save models
# # joblib.dump(cost_model, "models/cost_model.pkl")
# # joblib.dump(strategy_model, "models/strategy_model.pkl")

# # # Save feature column names
# # joblib.dump(list(X.columns), "models/feature_columns.pkl")


# # # Evaluation
# # cost_predictions = cost_model.predict(X_test)
# # mse = mean_squared_error(y_cost_test, cost_predictions)

# # strategy_predictions = strategy_model.predict(X_test)
# # accuracy = accuracy_score(y_strategy_test, strategy_predictions)

# # print("Cost Model MSE:", mse)
# # print("Strategy Model Accuracy:", accuracy)

# # # Graph 1: Cost vs Joins
# # plt.figure()
# # sns.scatterplot(x=df["joins"], y=df["estimated_cost"])
# # plt.title("Cost vs Number of Joins")
# # plt.savefig("outputs/cost_vs_joins.png")

# # # Graph 2: Table Size vs Cost
# # plt.figure()
# # sns.scatterplot(x=df["table_size"], y=df["estimated_cost"])
# # plt.title("Cost vs Table Size")
# # plt.savefig("outputs/cost_vs_table_size.png")

# # print("Training completed successfully.")
















# import os
# import joblib
# import numpy as np
# import pandas as pd

# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
# from sklearn.preprocessing import StandardScaler, LabelEncoder
# from sklearn.metrics import mean_squared_error, accuracy_score

# from src.synthetic_generator import generate_dataset


# MODEL_DIR = "models"
# os.makedirs(MODEL_DIR, exist_ok=True)


# def main():
#     print("Generating dataset...")
#     df = generate_dataset(3000)

#     # -----------------------------
#     # Define Targets
#     # -----------------------------
#     y_cost = df["estimated_cost"]
#     y_strategy = df["strategy"]

#     # -----------------------------
#     # Feature Selection
#     # -----------------------------
#     feature_columns = [
#         col for col in df.columns
#         if col not in ["estimated_cost", "strategy"]
#     ]

#     X = df[feature_columns]

#     # -----------------------------
#     # Log transform cost (stability)
#     # -----------------------------
#     y_cost_log = np.log1p(y_cost)

#     # -----------------------------
#     # Train/Test Split
#     # -----------------------------
#     X_train, X_test, y_cost_train, y_cost_test, y_strat_train, y_strat_test = train_test_split(
#         X, y_cost_log, y_strategy,
#         test_size=0.2,
#         random_state=42
#     )

#     # -----------------------------
#     # Feature Scaling
#     # -----------------------------
#     scaler = StandardScaler()
#     X_train_scaled = scaler.fit_transform(X_train)
#     X_test_scaled = scaler.transform(X_test)

#     # -----------------------------
#     # Regression Model (Cost)
#     # -----------------------------
#     print("Training cost model...")
#     cost_model = RandomForestRegressor(
#         n_estimators=200,
#         max_depth=12,
#         random_state=42,
#         n_jobs=-1
#     )
#     cost_model.fit(X_train_scaled, y_cost_train)

#     y_pred_log = cost_model.predict(X_test_scaled)
#     y_pred = np.expm1(y_pred_log)
#     y_actual = np.expm1(y_cost_test)

#     mse = mean_squared_error(y_actual, y_pred)
#     print(f"Cost Model MSE: {mse:.4f}")

#     # -----------------------------
#     # Classification Model (Strategy)
#     # -----------------------------
#     print("Training strategy model...")
#     label_encoder = LabelEncoder()
#     y_strat_train_enc = label_encoder.fit_transform(y_strat_train)
#     y_strat_test_enc = label_encoder.transform(y_strat_test)

#     strategy_model = RandomForestClassifier(
#         n_estimators=200,
#         max_depth=10,
#         random_state=42,
#         n_jobs=-1
#     )
#     strategy_model.fit(X_train_scaled, y_strat_train_enc)

#     y_strat_pred = strategy_model.predict(X_test_scaled)
#     accuracy = accuracy_score(y_strat_test_enc, y_strat_pred)

#     print(f"Strategy Model Accuracy: {accuracy:.4f}")

#     # -----------------------------
#     # Save Everything
#     # -----------------------------
#     joblib.dump(cost_model, os.path.join(MODEL_DIR, "cost_model.pkl"))
#     joblib.dump(strategy_model, os.path.join(MODEL_DIR, "strategy_model.pkl"))
#     joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))
#     joblib.dump(feature_columns, os.path.join(MODEL_DIR, "feature_columns.pkl"))
#     joblib.dump(label_encoder, os.path.join(MODEL_DIR, "label_encoder.pkl"))

#     print("Models and metadata saved successfully.")


# if __name__ == "__main__":
#     main()




# import os
# import joblib
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
# from sklearn.preprocessing import StandardScaler, LabelEncoder
# from sklearn.metrics import (
#     mean_squared_error,
#     r2_score,
#     accuracy_score,
#     confusion_matrix
# )

# from src.synthetic_generator import generate_dataset


# MODEL_DIR = "models"
# DATA_DIR = "data"
# OUTPUT_DIR = "outputs"

# os.makedirs(MODEL_DIR, exist_ok=True)
# os.makedirs(DATA_DIR, exist_ok=True)
# os.makedirs(OUTPUT_DIR, exist_ok=True)


# def main():
#     print("Generating dataset...")
#     df = generate_dataset(3000)

#     df.to_csv(os.path.join(DATA_DIR, "synthetic_dataset.csv"), index=False)

#     # Targets
#     y_cost = df["estimated_cost"]
#     y_strategy = df["strategy"]

#     # Features
#     feature_columns = [
#         col for col in df.columns
#         if col not in ["estimated_cost", "strategy"]
#     ]

#     X = df[feature_columns]

#     # Log transform
#     y_cost_log = np.log1p(y_cost)

#     # Split
#     X_train, X_test, y_cost_train, y_cost_test, y_strat_train, y_strat_test = train_test_split(
#         X, y_cost_log, y_strategy,
#         test_size=0.2,
#         random_state=42
#     )

#     # Scale
#     scaler = StandardScaler()
#     X_train_scaled = scaler.fit_transform(X_train)
#     X_test_scaled = scaler.transform(X_test)

#     # ---------------- COST MODEL ----------------
#     cost_model = RandomForestRegressor(
#         n_estimators=200,
#         max_depth=12,
#         random_state=42,
#         n_jobs=-1
#     )

#     cost_model.fit(X_train_scaled, y_cost_train)

#     y_pred_log = cost_model.predict(X_test_scaled)
#     y_pred = np.expm1(y_pred_log)
#     y_actual = np.expm1(y_cost_test)

#     mse = mean_squared_error(y_actual, y_pred)
#     r2 = r2_score(y_actual, y_pred)

#     print(f"Cost Model MSE: {mse:.4f}")
#     print(f"Cost Model R2: {r2:.4f}")

#     # ---------------- STRATEGY MODEL ----------------
#     label_encoder = LabelEncoder()
#     y_train_enc = label_encoder.fit_transform(y_strat_train)
#     y_test_enc = label_encoder.transform(y_strat_test)

#     strategy_model = RandomForestClassifier(
#         n_estimators=200,
#         max_depth=10,
#         random_state=42,
#         n_jobs=-1
#     )

#     strategy_model.fit(X_train_scaled, y_train_enc)

#     y_pred_strat = strategy_model.predict(X_test_scaled)

#     accuracy = accuracy_score(y_test_enc, y_pred_strat)

#     print(f"Strategy Model Accuracy: {accuracy:.4f}")

#     # ---------------- GRAPHS ----------------

#     # Actual vs Predicted
#     plt.figure()
#     plt.scatter(y_actual, y_pred)
#     plt.xlabel("Actual Cost")
#     plt.ylabel("Predicted Cost")
#     plt.title("Actual vs Predicted Cost")
#     plt.savefig(os.path.join(OUTPUT_DIR, "actual_vs_predicted_cost.png"))

#     # Residual
#     residuals = y_actual - y_pred
#     plt.figure()
#     plt.scatter(y_pred, residuals)
#     plt.xlabel("Predicted Cost")
#     plt.ylabel("Residuals")
#     plt.title("Residual Plot")
#     plt.savefig(os.path.join(OUTPUT_DIR, "residual_plot.png"))

#     # Confusion Matrix
#     cm = confusion_matrix(y_test_enc, y_pred_strat)
#     plt.figure()
#     plt.imshow(cm)
#     plt.title("Confusion Matrix")
#     plt.xlabel("Predicted")
#     plt.ylabel("Actual")
#     plt.colorbar()
#     plt.savefig(os.path.join(OUTPUT_DIR, "confusion_matrix.png"))

#     # Feature Importance
#     importances = cost_model.feature_importances_
#     plt.figure()
#     plt.barh(feature_columns, importances)
#     plt.xlabel("Importance")
#     plt.ylabel("Features")
#     plt.title("Feature Importance")
#     plt.savefig(os.path.join(OUTPUT_DIR, "feature_importance.png"))

#     # Save models
#     joblib.dump(cost_model, os.path.join(MODEL_DIR, "cost_model.pkl"))
#     joblib.dump(strategy_model, os.path.join(MODEL_DIR, "strategy_model.pkl"))
#     joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))
#     joblib.dump(feature_columns, os.path.join(MODEL_DIR, "feature_columns.pkl"))
#     joblib.dump(label_encoder, os.path.join(MODEL_DIR, "label_encoder.pkl"))

#     print("Training complete.")


# if __name__ == "__main__":
#     main()









import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import (
    mean_squared_error,
    r2_score,
    accuracy_score,
    confusion_matrix
)

from src.synthetic_generator import generate_dataset


MODEL_DIR = "models"
DATA_DIR = "data"
OUTPUT_DIR = "outputs"

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def main():
    print("Generating dataset...")
    df = generate_dataset(3000)

    df.to_csv(os.path.join(DATA_DIR, "synthetic_dataset.csv"), index=False)

    # Targets
    y_cost = df["estimated_cost"]
    y_strategy = df["strategy"]

    # Features
    feature_columns = [
        col for col in df.columns
        if col not in ["estimated_cost", "strategy"]
    ]

    X = df[feature_columns]

    # Log transform
    y_cost_log = np.log1p(y_cost)

    # Split
    X_train, X_test, y_cost_train, y_cost_test, y_strat_train, y_strat_test = train_test_split(
        X, y_cost_log, y_strategy,
        test_size=0.2,
        random_state=42
    )

    # Scale
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # ---------------- COST MODEL ----------------
    cost_model = RandomForestRegressor(
        n_estimators=200,
        max_depth=12,
        random_state=42,
        n_jobs=-1
    )

    cost_model.fit(X_train_scaled, y_cost_train)

    y_pred_log = cost_model.predict(X_test_scaled)
    y_pred = np.expm1(y_pred_log)
    y_actual = np.expm1(y_cost_test)

    mse = mean_squared_error(y_actual, y_pred)
    r2 = r2_score(y_actual, y_pred)

    print(f"Cost Model MSE: {mse:.4f}")
    print(f"Cost Model R2: {r2:.4f}")

    # ---------------- STRATEGY MODEL ----------------
    label_encoder = LabelEncoder()
    y_train_enc = label_encoder.fit_transform(y_strat_train)
    y_test_enc = label_encoder.transform(y_strat_test)

    strategy_model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )

    strategy_model.fit(X_train_scaled, y_train_enc)

    y_pred_strat = strategy_model.predict(X_test_scaled)

    accuracy = accuracy_score(y_test_enc, y_pred_strat)

    print(f"Strategy Model Accuracy: {accuracy:.4f}")

    # ---------------- GRAPHS ----------------

    # 1. Actual vs Predicted
    plt.figure()
    plt.scatter(y_actual, y_pred)
    plt.xlabel("Actual Cost")
    plt.ylabel("Predicted Cost")
    plt.title("Actual vs Predicted Cost")
    plt.savefig(os.path.join(OUTPUT_DIR, "actual_vs_predicted_cost.png"))

    # 2. Residual Plot
    residuals = y_actual - y_pred
    plt.figure()
    plt.scatter(y_pred, residuals)
    plt.xlabel("Predicted Cost")
    plt.ylabel("Residuals")
    plt.title("Residual Plot")
    plt.savefig(os.path.join(OUTPUT_DIR, "residual_plot.png"))

    # 3. IMPROVED CONFUSION MATRIX
    cm = confusion_matrix(y_test_enc, y_pred_strat)
    class_names = label_encoder.classes_

    plt.figure(figsize=(6, 5))
    plt.imshow(cm, cmap='Blues')
    plt.title("Confusion Matrix")

    plt.xlabel("Predicted")
    plt.ylabel("Actual")

    tick_marks = np.arange(len(class_names))
    plt.xticks(tick_marks, class_names, rotation=45)
    plt.yticks(tick_marks, class_names)

    # Add numbers inside cells
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            plt.text(j, i, cm[i, j],
                     ha="center",
                     va="center",
                     color="white" if cm[i, j] > cm.max()/2 else "black")

    plt.colorbar()
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "confusion_matrix.png"))

    # 4. Feature Importance
    importances = cost_model.feature_importances_

    plt.figure()
    plt.barh(feature_columns, importances)
    plt.xlabel("Importance")
    plt.ylabel("Features")
    plt.title("Feature Importance")
    plt.savefig(os.path.join(OUTPUT_DIR, "feature_importance.png"))

    # ---------------- SAVE MODELS ----------------
    joblib.dump(cost_model, os.path.join(MODEL_DIR, "cost_model.pkl"))
    joblib.dump(strategy_model, os.path.join(MODEL_DIR, "strategy_model.pkl"))
    joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))
    joblib.dump(feature_columns, os.path.join(MODEL_DIR, "feature_columns.pkl"))
    joblib.dump(label_encoder, os.path.join(MODEL_DIR, "label_encoder.pkl"))

    print("Training complete.")


if __name__ == "__main__":
    main()