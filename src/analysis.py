import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set(style="whitegrid")

OUTPUT_DIR = "outputs"

def load_data(path="data/cleaned_expenses.csv"):
    return pd.read_csv(path)


def create_output_dir():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)


def category_analysis(df):
    category_sum = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)

    plt.figure(figsize=(10, 5))
    sns.barplot(x=category_sum.index, y=category_sum.values)
    plt.xticks(rotation=45)
    plt.title("Total Amount by Category")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/category_bar.png")
    plt.close()

    return category_sum


def expense_distribution(df):
    expense_df = df[df['Type'] == 'Expense']
    category_expense = expense_df.groupby('Category')['Amount'].sum()

    plt.figure(figsize=(7, 7))
    plt.pie(category_expense, labels=category_expense.index, autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/expense_pie.png")
    plt.close()

    return category_expense


def monthly_trend(df):
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month_Num'] = df['Date'].dt.month

    monthly_expense = df[df['Type'] == 'Expense'].groupby('Month_Num')['Amount'].sum()
    monthly_income = df[df['Type'] == 'Income'].groupby('Month_Num')['Amount'].sum()

    plt.figure(figsize=(10, 5))
    plt.plot(monthly_expense.index, monthly_expense.values, marker='o', label='Expense')
    plt.plot(monthly_income.index, monthly_income.values, marker='o', label='Income')
    plt.legend()
    plt.title("Monthly Income vs Expense")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/monthly_trend.png")
    plt.close()

    return monthly_expense, monthly_income


def weekday_pattern(df):
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    plt.figure(figsize=(8, 4))
    sns.countplot(x='Weekday', data=df, order=order)
    plt.xticks(rotation=30)
    plt.title("Transactions by Weekday")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/weekday_count.png")
    plt.close()


def generate_insights(df):
    insights = []

    # Highest category
    category_sum = df.groupby('Category')['Amount'].sum()
    top_category = category_sum.idxmax()
    insights.append(f"Highest spending category: {top_category}")

    # Income vs Expense
    total_income = df[df['Type'] == 'Income']['Amount'].sum()
    total_expense = df[df['Type'] == 'Expense']['Amount'].sum()

    if total_expense > total_income:
        insights.append("Overspending detected: Expenses exceed income")
    else:
        insights.append("Healthy balance: Income exceeds expenses")

    # Weekend spending
    weekend = df[df['Weekday'].isin(['Saturday', 'Sunday'])]['Amount'].sum()
    weekday = df[~df['Weekday'].isin(['Saturday', 'Sunday'])]['Amount'].sum()

    if weekend > weekday:
        insights.append("Higher spending on weekends")
    else:
        insights.append("Higher spending on weekdays")

    return insights


def run_analysis():
    create_output_dir()

    df = load_data()

    print("📊 Running Analysis...")

    category_analysis(df)
    expense_distribution(df)
    monthly_trend(df)
    weekday_pattern(df)

    insights = generate_insights(df)

    with open(f"{OUTPUT_DIR}/insights.txt", "w") as f:
        for i in insights:
            f.write(i + "\n")

    print("✅ Analysis complete. Outputs saved in /outputs")


if __name__ == "__main__":
    run_analysis()