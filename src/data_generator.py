import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_expense_data(num_records=500):
    categories = ['Food', 'Travel', 'Shopping', 'Bills', 'Entertainment', 'Health']
    payment_methods = ['Cash', 'UPI', 'Card']
    types = ['Expense', 'Income']

    data = []

    start_date = datetime(2024, 1, 1)

    for _ in range(num_records):
        date = start_date + timedelta(days=random.randint(0, 120))

        if random.random() > 0.8:
            category = 'Salary'
            amount = random.randint(20000, 80000)
            txn_type = 'Income'
        else:
            category = random.choice(categories)
            amount = random.randint(50, 3000)
            txn_type = 'Expense'

        data.append([
            date.strftime('%Y-%m-%d'),
            category,
            amount,
            txn_type,
            random.choice(payment_methods)
        ])

    df = pd.DataFrame(data, columns=['Date', 'Category', 'Amount', 'Type', 'Payment_Method'])

    return df


if __name__ == "__main__":
    df = generate_expense_data(500)
    df.to_csv("data/expenses.csv", index=False)
    print("✅ Synthetic data generated: data/expenses.csv")