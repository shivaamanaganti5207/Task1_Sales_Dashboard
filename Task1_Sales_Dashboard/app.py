import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set page title
st.set_page_config(page_title="Sales & Revenue Dashboard", layout="wide")
st.title("📊 Sales & Revenue Analysis Dashboard")

# 1. Load Data
@st.cache_data() # This keeps the dashboard running fast!
def load_data():
    df = pd.read_csv(r"C:\Users\chenn\OneDrive\Documents\train.csv\train.csv")
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y', errors='coerce')
    df['Year'] = df['Order Date'].dt.year
    return df

df = load_data()

# 2. Sidebar Filters (Interactive Slicers)
st.sidebar.header("Filter Options")
selected_year = st.sidebar.selectbox("Select Year", options=["All"] + sorted(list(df['Year'].dropna().unique())))

# Filter the data based on user selection
if selected_year != "All":
    filtered_df = df[df['Year'] == selected_year]
else:
    filtered_df = df

# 3. Top Row: Key Metrics (KPI Cards)
total_sales = filtered_df['Sales'].sum()
total_orders = filtered_df['Order ID'].nunique()

col1, col2 = st.columns(2)
with col1:
    st.metric(label="Total Revenue", value=f"${total_sales:,.2f}")
with col2:
    st.metric(label="Total Orders Placed", value=f"{total_orders:,}")

# 4. Middle Row: Charts
st.subheader("Visual Sales Analysis")
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.write("### Sales Revenue by Category")
    cat_sales = filtered_df.groupby('Category')['Sales'].sum().reset_index()
    
    fig, ax = plt.subplots()
    sns.barplot(data=cat_sales, x='Category', y='Sales', ax=ax, palette='Blues_r')
    plt.xticks(rotation=15)
    st.pyplot(fig)

with chart_col2:
    st.write("### Yearly Sales Trend")
    yearly_sales = df.groupby('Year')['Sales'].sum().reset_index()
    
    fig, ax = plt.subplots()
    sns.lineplot(data=yearly_sales, x='Year', y='Sales', marker='o', color='green', ax=ax)
    ax.set_xticks(yearly_sales['Year']) # clean integer years on X-axis
    st.pyplot(fig)