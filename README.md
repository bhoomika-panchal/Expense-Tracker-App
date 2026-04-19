# 💰 Expense Tracker ML Dashboard

<p align="center">
  <img src="outputs/Screenshot 2026-04-19 222737.png" width="45%" />
  <img src="outputs/Screenshot 2026-04-19 222626.png" width="45%" />
</p>

<p align="center">
  <img src="outputs/Screenshot 2026-04-19 222442.png" width="45%" />
  <img src="outputs/Screenshot 2026-04-19 222408.png" width="45%" />
</p>

<p align="center">
  <img src="outputs/Screenshot 2026-04-19 222047.png" width="45%" />
</p>

---

## 📌 Overview
An end-to-end Expense Tracker built using Data Science and Machine Learning.  
It analyzes expenses, visualizes patterns, and predicts future spending.

---

## 🚀 Features

- 📊 Interactive Streamlit Dashboard  
- 📈 Expense Analysis & Visualization  
- 🤖 Machine Learning Prediction (Random Forest)  
- 🔮 Monthly Forecasting  
- 🚨 Smart Alerts (Overspending detection)  
- 🧠 SHAP Explainability  

---

## 🛠️ Tech Stack

- Python  
- Pandas, NumPy  
- Plotly, Matplotlib, Seaborn  
- Streamlit  
- Scikit-learn  
- SHAP  

---

## 📊 Outputs

### Category Analysis
![Category](outputs/category_bar.png)

### Expense Distribution
![Pie](outputs/expense_pie.png)

### Monthly Trend
![Trend](outputs/monthly_trend.png)

### Weekday Pattern
![Weekday](outputs/weekday_count.png)

### SHAP Explainability
![SHAP](outputs/shap_summary.png)

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python main.py
python src/ml_model.py
streamlit run app/app.py