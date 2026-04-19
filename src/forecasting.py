import pandas as pd

def forecast_next_month():
    df = pd.read_csv("data/cleaned_expenses.csv")
    df['Date'] = pd.to_datetime(df['Date'])

    df['Month'] = df['Date'].dt.month

    monthly_expense = df[df['Type'] == 'Expense'].groupby('Month')['Amount'].sum()

    avg_growth = monthly_expense.pct_change().mean()

    last_month = monthly_expense.iloc[-1]

    forecast = last_month * (1 + avg_growth)

    return round(forecast, 2)