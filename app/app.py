import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

from src.forecasting import forecast_next_month
from src.alerts import generate_alerts

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(page_title="Expense Dashboard", layout="wide")

# -----------------------
# LOAD DATA
# -----------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/cleaned_expenses.csv")
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# -----------------------
# SIDEBAR FILTERS
# -----------------------
st.sidebar.title("Filters")

category_filter = st.sidebar.multiselect(
    "Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

type_filter = st.sidebar.selectbox("Type", ["All", "Expense", "Income"])

date_range = st.sidebar.date_input(
    "Date Range",
    [df['Date'].min(), df['Date'].max()]
)

# -----------------------
# FILTER DATA
# -----------------------
filtered_df = df[df['Category'].isin(category_filter)]

if type_filter != "All":
    filtered_df = filtered_df[filtered_df['Type'] == type_filter]

filtered_df = filtered_df[
    (filtered_df['Date'] >= pd.to_datetime(date_range[0])) &
    (filtered_df['Date'] <= pd.to_datetime(date_range[1]))
]

# -----------------------
# TITLE
# -----------------------
st.title("💰 Expense Tracker Dashboard")

# -----------------------
# KPIs (SIDE BY SIDE)
# -----------------------
total_income = filtered_df[filtered_df['Type'] == 'Income']['Amount'].sum()
total_expense = filtered_df[filtered_df['Type'] == 'Expense']['Amount'].sum()
net = total_income - total_expense

col1, col2, col3, col4 = st.columns(4)

col1.metric("Income", f"₹ {total_income:,.0f}")
col2.metric("Expense", f"₹ {total_expense:,.0f}")
col3.metric("Net", f"₹ {net:,.0f}")

forecast = forecast_next_month()
col4.metric("Forecast", f"₹ {forecast:,.0f}")

st.divider()

# -----------------------
# CHARTS ROW 1
# -----------------------
col1, col2 = st.columns(2)

# Category Bar
with col1:
    st.subheader("Category Spending")
    category_data = filtered_df.groupby('Category')['Amount'].sum().reset_index()
    fig_bar = px.bar(category_data, x='Category', y='Amount', color='Category')
    st.plotly_chart(fig_bar, use_container_width=True)

# Pie Chart
with col2:
    st.subheader("Expense Distribution")
    expense_df = filtered_df[filtered_df['Type'] == 'Expense']
    pie_data = expense_df.groupby('Category')['Amount'].sum().reset_index()
    fig_pie = px.pie(pie_data, names='Category', values='Amount', hole=0.4)
    st.plotly_chart(fig_pie, use_container_width=True)

# -----------------------
# CHARTS ROW 2
# -----------------------
col3, col4 = st.columns(2)

# Monthly Trend
with col3:
    st.subheader("Monthly Trend")
    filtered_df['Month'] = filtered_df['Date'].dt.to_period("M").astype(str)
    monthly_data = filtered_df.groupby(['Month', 'Type'])['Amount'].sum().reset_index()
    fig_line = px.line(monthly_data, x='Month', y='Amount', color='Type', markers=True)
    st.plotly_chart(fig_line, use_container_width=True)

# Weekday Chart
with col4:
    st.subheader("Weekday Pattern")
    weekday_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    weekday_data = filtered_df.groupby('Weekday')['Amount'].sum().reindex(weekday_order).reset_index()
    fig_week = px.bar(weekday_data, x='Weekday', y='Amount', color='Weekday')
    st.plotly_chart(fig_week, use_container_width=True)

st.divider()

# -----------------------
# PREDICTION + ALERTS SIDE BY SIDE
# -----------------------
col5, col6 = st.columns(2)

# ML Prediction
with col5:
    st.subheader("Predict Expense")

    with st.form("predict_form"):
        category = st.selectbox("Category", df['Category'].unique())
        payment = st.selectbox("Payment", df['Payment_Method'].unique())
        month = st.slider("Month", 1, 12, 6)
        day = st.slider("Day", 1, 31, 15)

        submit = st.form_submit_button("Predict")

    if submit:
        try:
            model = joblib.load("outputs/model.pkl")

            input_df = pd.DataFrame({'Month':[month],'Day':[day]})

            for col in model.feature_names_in_:
                if col not in input_df.columns:
                    input_df[col] = 0

            input_df = input_df[model.feature_names_in_]

            pred = model.predict(input_df)[0]
            st.success(f"Predicted: ₹ {pred:.2f}")

        except:
            st.error("Train model first")

# Alerts
with col6:
    st.subheader("Alerts")

    alerts = generate_alerts()
    for a in alerts:
        st.warning(a)

st.divider()

# -----------------------
# RAW DATA
# -----------------------
with st.expander("View Data"):
    st.dataframe(filtered_df)

# -----------------------
# DOWNLOAD
# -----------------------
csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    "Download CSV",
    data=csv,
    file_name="data.csv",
    mime="text/csv"
)

# -----------------------
# FOOTER
# -----------------------
st.markdown("---")
st.markdown("Built with Streamlit + ML")