import pandas as pd

def generate_alerts():
    df = pd.read_csv("data/cleaned_expenses.csv")

    alerts = []

    total_income = df[df['Type'] == 'Income']['Amount'].sum()
    total_expense = df[df['Type'] == 'Expense']['Amount'].sum()

    if total_expense > total_income:
        alerts.append("🚨 Overspending Alert!")

    # Category threshold
    category_spend = df.groupby('Category')['Amount'].sum()
    high_spend_category = category_spend.idxmax()

    alerts.append(f"⚠️ Highest spending on: {high_spend_category}")

    # Weekend overspending
    weekend = df[df['Weekday'].isin(['Saturday', 'Sunday'])]['Amount'].sum()
    weekday = df[~df['Weekday'].isin(['Saturday', 'Sunday'])]['Amount'].sum()

    if weekend > weekday:
        alerts.append("⚠️ High weekend spending detected")

    return alerts