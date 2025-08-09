import os
import pandas as pd
import streamlit as st
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="Finance Dashboard", page_icon="💸", layout="wide")

@st.cache_data
def load_transactions(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    # Basic normalization
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M').dt.to_timestamp()
    # Ensure expected columns
    expected = {'Date','Account','Type','Category','Description','Amount'}
    missing = expected - set(df.columns)
    if missing:
        st.warning(f"Your CSV is missing columns: {missing}")
    return df

def kpi_card(label, value):
    st.metric(label, value)

# Sidebar controls
st.sidebar.header("Data Source")
default_csv = os.path.join('data', 'sample_transactions.csv')
uploaded = st.sidebar.file_uploader("Upload CSV", type=['csv'])
if uploaded:
    df = load_transactions(uploaded)
else:
    df = load_transactions(default_csv)

st.sidebar.header("Filters")
accounts = sorted(df['Account'].dropna().unique().tolist())
selected_accounts = st.sidebar.multiselect("Accounts", accounts, default=accounts)
types = ['Income', 'Expense', 'Transfer']
selected_types = st.sidebar.multiselect("Types", types, default=types)

date_min = df['Date'].min()
date_max = df['Date'].max()
start, end = st.sidebar.date_input("Date range", [date_min, date_max])

# Filtered view
mask = (
    df['Account'].isin(selected_accounts) &
    df['Type'].isin(selected_types) &
    (df['Date'].dt.date >= start) &
    (df['Date'].dt.date <= end)
)
fdf = df.loc[mask].copy()

st.title("Personal Finance Dashboard 💸")

total_income = fdf.loc[fdf['Type'] == 'Income', 'Amount'].sum()
total_expenses = fdf.loc[fdf['Type'] == 'Expense', 'Amount'].sum()
net_cash = fdf['Amount'].sum()

c1, c2, c3 = st.columns(3)
with c1: kpi_card("Income (selected)", f"${total_income:,.2f}")
with c2: kpi_card("Expenses (selected)", f"${total_expenses:,.2f}")
with c3: kpi_card("Net Cash (selected)", f"${net_cash:,.2f}")

st.divider()

# Cash flow over time (monthly)
monthly = fdf.groupby(['Month','Type'])['Amount'].sum().reset_index()
monthly_pivot = monthly.pivot(index='Month', columns='Type', values='Amount').fillna(0.0)
monthly_pivot['Net'] = monthly_pivot.sum(axis=1)

st.subheader("Cash Flow Over Time")
line_df = monthly_pivot.reset_index().melt(id_vars='Month', value_vars=['Income','Expense','Net'], var_name='Flow', value_name='Amount')
fig1 = px.line(line_df, x='Month', y='Amount', color='Flow', markers=True)
st.plotly_chart(fig1, use_container_width=True)

# Spending by category
st.subheader("Spending by Category")
spend = fdf[fdf['Type'] == 'Expense'].groupby('Category')['Amount'].sum().reset_index()
if not spend.empty:
    spend['Amount'] = spend['Amount'].abs()
    fig2 = px.bar(spend.sort_values('Amount', ascending=False), x='Category', y='Amount')
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.info("No expenses in the selected range.")

st.subheader("Recent Transactions")
st.dataframe(fdf.sort_values('Date', ascending=False), use_container_width=True)

st.caption("Tip: Upload your own CSV or connect an API in Settings (coming soon).")