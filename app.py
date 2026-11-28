
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Books Data Analytics",
    page_icon="📚",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("dataset/books_dataset.csv")

    df["Price"] = pd.to_numeric(
        df["Price"].astype(str).str.replace(
            r"[^\d.]", "", regex=True
        ),
        errors="coerce"
    )

    return df.dropna(subset=["Price"])

df = load_data()

# Dashboard title
st.title("📚 Books Data Visualization Dashboard")
st.write("Explore book prices, ratings and availability through interactive charts.")

# Sidebar
st.sidebar.header("Dashboard Filters")

ratings = sorted(df["Rating"].dropna().unique())

selected_ratings = st.sidebar.multiselect(
    "Select Book Ratings",
    ratings,
    default=ratings
)

filtered_df = df[df["Rating"].isin(selected_ratings)]

# KPI cards
col1, col2, col3 = st.columns(3)

col1.metric("Total Books", len(filtered_df))

col2.metric(
    "Average Price",
    f"{filtered_df['Price'].mean():.2f}" if not filtered_df.empty else "N/A"
)

col3.metric(
    "Highest Price",
    f"{filtered_df['Price'].max():.2f}" if not filtered_df.empty else "N/A"
)

st.divider()

# Price distribution
st.subheader("📊 Book Price Distribution")

fig1 = px.histogram(
    filtered_df,
    x="Price",
    nbins=20,
    title="Distribution of Book Prices"
)

st.plotly_chart(fig1, use_container_width=True)

# Top expensive books
st.subheader("🏆 Top 10 Expensive Books")

top_books = filtered_df.nlargest(10, "Price")

fig2 = px.bar(
    top_books,
    x="Price",
    y="Title",
    orientation="h",
    title="Top 10 Most Expensive Books"
)

fig2.update_layout(yaxis={"categoryorder": "total ascending"})

st.plotly_chart(fig2, use_container_width=True)

# Rating distribution
st.subheader("⭐ Book Rating Distribution")

rating_counts = filtered_df["Rating"].value_counts().reset_index()
rating_counts.columns = ["Rating", "Count"]

fig3 = px.pie(
    rating_counts,
    names="Rating",
    values="Count",
    title="Books by Rating"
)

st.plotly_chart(fig3, use_container_width=True)

# Availability
st.subheader("📦 Book Availability")

availability_counts = filtered_df["Availability"].value_counts().reset_index()
availability_counts.columns = ["Availability", "Count"]

fig4 = px.bar(
    availability_counts,
    x="Availability",
    y="Count",
    title="Book Availability Analysis"
)

st.plotly_chart(fig4, use_container_width=True)

# Data table
st.subheader("📖 Books Dataset")

st.dataframe(filtered_df, use_container_width=True)

st.success("Dashboard loaded successfully!")
