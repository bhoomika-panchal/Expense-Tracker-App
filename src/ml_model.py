import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib
import os

MODEL_PATH = "outputs/model.pkl"

def load_data():
    df = pd.read_csv("data/cleaned_expenses.csv")
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def preprocess(df):
    df = df[df['Type'] == 'Expense'].copy()

    df['Month'] = df['Date'].dt.month
    df['Day'] = df['Date'].dt.day

    df = pd.get_dummies(df, columns=['Category', 'Payment_Method'], drop_first=True)

    X = df.drop(columns=['Amount', 'Date', 'Type', 'Weekday'])
    y = df['Amount']

    return X, y


def train_model():
    df = load_data()
    X, y = preprocess(df)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    model = RandomForestRegressor(n_estimators=100)
    model.fit(X_train, y_train)

    os.makedirs("outputs", exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print("✅ Model trained and saved")


if __name__ == "__main__":
    train_model()