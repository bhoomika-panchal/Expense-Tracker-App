from src.data_generator import generate_expense_data
from src.data_cleaning import clean_data
from src.analysis import run_analysis

def run_pipeline():
    print("🚀 Generating data...")
    df = generate_expense_data(500)
    df.to_csv("data/expenses.csv", index=False)

    print("🧹 Cleaning data...")
    clean_data()

    print("📊 Running analysis...")
    run_analysis()

    print("✅ FULL PIPELINE COMPLETED")

if __name__ == "__main__":
    run_pipeline()