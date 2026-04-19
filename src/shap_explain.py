import shap
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

OUTPUT_PATH = "outputs/shap_summary.png"


def explain_model():
    print("🚀 Running SHAP...")

    # Ensure outputs folder exists
    os.makedirs("outputs", exist_ok=True)

    # -----------------------
    # LOAD DATA
    # -----------------------
    df = pd.read_csv("data/cleaned_expenses.csv")

    # Keep only Expense rows
    df = df[df['Type'] == 'Expense'].copy()

    # -----------------------
    # FEATURE ENGINEERING (same as training)
    # -----------------------
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month
    df['Day'] = df['Date'].dt.day

    # One-hot encoding
    df = pd.get_dummies(df, columns=['Category', 'Payment_Method'], drop_first=True)

    # Drop unused columns
    X = df.drop(columns=['Amount', 'Date', 'Type', 'Weekday'], errors='ignore')

    # -----------------------
    # LOAD MODEL
    # -----------------------
    model = joblib.load("outputs/model.pkl")

    # -----------------------
    # MATCH MODEL FEATURES
    # -----------------------
    model_features = model.feature_names_in_

    # Add missing columns
    for col in model_features:
        if col not in X.columns:
            X[col] = 0

    # Keep only model columns in same order
    X = X[model_features]

    # -----------------------
    # CLEAN DATA
    # -----------------------
    X = X.fillna(0)
    X = X.astype(float)

    print("✅ Data ready for SHAP")

    # -----------------------
    # SHAP EXPLAINER
    # -----------------------
    explainer = shap.TreeExplainer(model)

    # Use small sample (faster + stable)
    X_sample = X.sample(min(200, len(X)), random_state=42)

    shap_values = explainer.shap_values(X_sample)

    # -----------------------
    # SAVE PLOT
    # -----------------------
    plt.figure()
    shap.summary_plot(shap_values, X_sample, show=False)
    plt.tight_layout()
    plt.savefig(OUTPUT_PATH)
    plt.close()

    print(f"✅ SHAP saved at: {OUTPUT_PATH}")


if __name__ == "__main__":
    explain_model()