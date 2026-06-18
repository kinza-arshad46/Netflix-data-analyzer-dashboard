import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(page_title="Netflix Dashboard", layout="wide")

# Load data
df = pd.read_csv("netflix_titles_cleaned.csv")

# Title
st.title("🎬 Netflix Data Analysis Dashboard")

# ---------------- KPI CARDS ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Titles", len(df))
col2.metric("Movies", len(df[df["type"] == "Movie"]))
col3.metric("TV Shows", len(df[df["type"] == "TV Show"]))
col4.metric("Countries", df["country"].nunique())

st.markdown("---")

# ---------------- SIDEBAR FILTER ----------------
st.sidebar.title("🔍 Filters")

country = st.sidebar.selectbox("Select Country", ["All"] + list(df["country"].unique()))

if country != "All":
    df = df[df["country"] == country]

# ---------------- PIE CHART ----------------
col1, col2 = st.columns(2)

with col1:
    type_count = df["type"].value_counts().reset_index()
    fig1 = px.pie(type_count, names="type", values="count", title="Movies vs TV Shows")
    st.plotly_chart(fig1, use_container_width=True)

# ---------------- TOP COUNTRIES ----------------
with col2:
    top_countries = df["country"].value_counts().head(10).reset_index()
    top_countries.columns = ["country", "count"]

    fig2 = px.bar(top_countries, x="country", y="count", title="Top 10 Countries")
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# ---------------- RELEASE YEAR TREND ----------------
year_data = df["release_year"].value_counts().sort_index().reset_index()
year_data.columns = ["year", "count"]

fig3 = px.line(year_data, x="year", y="count", title="Content Added Over Years")
st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

# ---------------- RATING ANALYSIS ----------------
rating_data = df["rating"].value_counts().reset_index()
rating_data.columns = ["rating", "count"]

fig4 = px.bar(rating_data, x="rating", y="count", title="Ratings Distribution")
st.plotly_chart(fig4, use_container_width=True)