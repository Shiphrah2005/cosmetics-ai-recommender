import streamlit as st
import pandas as pd

# Load data
df = pd.read_csv("data/product_info.csv", encoding="latin1")

# Feature engineering
df["final_score"] = (
    df["rating"].fillna(0) * 0.7 +
    (df["loves_count"] / df["loves_count"].max()) * 0.3
)

def price_segment(price):
    if price <= 30:
        return "Budget"
    elif price <= 80:
        return "Mid-range"
    else:
        return "Luxury"

df["price_segment"] = df["price_usd"].apply(price_segment)

# App UI
st.title("💄 AI Cosmetic Product Recommender")

category = st.selectbox("Select Category", df["primary_category"].unique())
segment = st.selectbox("Select Price Segment", ["Budget", "Mid-range", "Luxury"])
min_rating = st.slider("Minimum Rating", 3.0, 5.0, 4.0)

recs = df[
    (df["primary_category"] == category) &
    (df["price_segment"] == segment) &
    (df["rating"] >= min_rating)
].sort_values("final_score", ascending=False)

st.subheader("Recommended Products")
st.dataframe(
    recs[["product_name", "brand_name", "rating", "price_usd"]].head(10)
)
