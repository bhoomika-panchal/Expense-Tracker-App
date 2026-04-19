import pandas as pd

def clean_data(input_path="data/expenses.csv", output_path="data/cleaned_expenses.csv"):
    df = pd.read_csv(input_path)

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna()

    # Convert types
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')

    # Standardize text
    df['Category'] = df['Category'].str.strip().str.title()
    df['Type'] = df['Type'].str.strip().str.title()

    # Feature engineering
    df['Month'] = df['Date'].dt.month_name()
    df['Day'] = df['Date'].dt.day
    df['Weekday'] = df['Date'].dt.day_name()

    # Save cleaned file
    df.to_csv(output_path, index=False)

    print("✅ Cleaned data saved:", output_path)

    return df


if __name__ == "__main__":
    clean_data()