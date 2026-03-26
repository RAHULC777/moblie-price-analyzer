import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Mobile Price Analyser", layout="wide")
sns.set_style("whitegrid")

st.title("📱 Mobile Price Analyser")
st.write("Explore specs, compare brands, analyze prices, and find the best phone.")

# ---------------- SAMPLE DATA ----------------
data = [
    {"Brand": "Samsung", "Model": "Galaxy A54", "RAM": 8, "Storage": 128, "Battery": 5000, "Camera": 50, "Price": 25000, "Rating": 4.3},
    {"Brand": "Samsung", "Model": "Galaxy S23", "RAM": 12, "Storage": 256, "Battery": 3900, "Camera": 50, "Price": 75000, "Rating": 4.6},
    {"Brand": "iPhone", "Model": "iPhone 14", "RAM": 6, "Storage": 128, "Battery": 3279, "Camera": 12, "Price": 79000, "Rating": 4.7},
    {"Brand": "iPhone", "Model": "iPhone 13", "RAM": 4, "Storage": 128, "Battery": 3227, "Camera": 12, "Price": 60000, "Rating": 4.5},
    {"Brand": "Xiaomi", "Model": "Redmi Note 12", "RAM": 6, "Storage": 128, "Battery": 5000, "Camera": 50, "Price": 15000, "Rating": 4.2},
    {"Brand": "Xiaomi", "Model": "Poco X5", "RAM": 8, "Storage": 256, "Battery": 5000, "Camera": 48, "Price": 20000, "Rating": 4.3},
    {"Brand": "OnePlus", "Model": "OnePlus 11", "RAM": 16, "Storage": 256, "Battery": 5000, "Camera": 50, "Price": 60000, "Rating": 4.5},
    {"Brand": "OnePlus", "Model": "Nord CE3", "RAM": 8, "Storage": 128, "Battery": 5000, "Camera": 108, "Price": 25000, "Rating": 4.1},
    {"Brand": "Realme", "Model": "Realme 11", "RAM": 8, "Storage": 256, "Battery": 5000, "Camera": 108, "Price": 18000, "Rating": 4.0},
    {"Brand": "Vivo", "Model": "V29", "RAM": 8, "Storage": 256, "Battery": 4600, "Camera": 50, "Price": 35000, "Rating": 4.2},
    {"Brand": "Oppo", "Model": "Reno 10", "RAM": 8, "Storage": 256, "Battery": 4600, "Camera": 64, "Price": 35000, "Rating": 4.1},
    {"Brand": "Motorola", "Model": "Edge 40", "RAM": 8, "Storage": 256, "Battery": 4400, "Camera": 50, "Price": 27000, "Rating": 4.0},
    {"Brand": "Samsung", "Model": "Galaxy M34", "RAM": 8, "Storage": 128, "Battery": 6000, "Camera": 50, "Price": 18000, "Rating": 4.1},
    {"Brand": "Xiaomi", "Model": "Redmi 12", "RAM": 6, "Storage": 128, "Battery": 6000, "Camera": 50, "Price": 12000, "Rating": 4.0},
    {"Brand": "iPhone", "Model": "iPhone 15", "RAM": 6, "Storage": 256, "Battery": 3877, "Camera": 48, "Price": 79900, "Rating": 4.8},
]

df = pd.DataFrame(data)

# ---------------- HELPER FUNCTION ----------------
def category(price):
    if price < 20000:
        return "Budget"
    elif price < 50000:
        return "Mid-Range"
    else:
        return "Premium"

df["Category"] = df["Price"].apply(category)

# ---------------- SIDEBAR ----------------
st.sidebar.header("Filter Options")

brand_filter = st.sidebar.selectbox("Select Brand", ["All"] + sorted(df["Brand"].unique().tolist()))
budget_filter = st.sidebar.selectbox("Select Budget", ["All", "Budget", "Mid-Range", "Premium"])
priority = st.sidebar.selectbox("Best Based On", ["Rating", "Battery", "Camera", "RAM", "Lowest Price"])

filtered_df = df.copy()

if brand_filter != "All":
    filtered_df = filtered_df[filtered_df["Brand"] == brand_filter]

if budget_filter != "All":
    filtered_df = filtered_df[filtered_df["Category"] == budget_filter]

# ---------------- METRICS ----------------
st.subheader("📊 Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Mobiles", len(df))
col2.metric("Average Price", f"₹{int(df['Price'].mean()):,}")
col3.metric("Top Rated", df.loc[df["Rating"].idxmax(), "Model"])
col4.metric("Brands", df["Brand"].nunique())

# ---------------- DATA TABLE ----------------
st.subheader("📋 Mobile Data Table")
search = st.text_input("Search by Brand or Model")

table_df = filtered_df.copy()
if search:
    table_df = table_df[
        table_df["Brand"].str.contains(search, case=False) |
        table_df["Model"].str.contains(search, case=False)
    ]

st.dataframe(table_df, use_container_width=True)

# ---------------- CHARTS ----------------
st.subheader("📈 Visual Analysis")

colA, colB = st.columns(2)

with colA:
    st.write("### Average Price by Brand")
    avg_price = df.groupby("Brand")["Price"].mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    avg_price.plot(kind="bar", ax=ax)
    ax.set_ylabel("Average Price")
    ax.set_xlabel("Brand")
    st.pyplot(fig)

with colB:
    st.write("### Brand Count")
    brand_count = df["Brand"].value_counts()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.pie(brand_count, labels=brand_count.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Brand Market Share")
    st.pyplot(fig)

colC, colD = st.columns(2)

with colC:
    st.write("### RAM vs Price")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(data=df, x="RAM", y="Price", hue="Brand", s=100, ax=ax)
    st.pyplot(fig)

with colD:
    st.write("### Price Distribution")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["Price"], bins=8, kde=True, ax=ax)
    st.pyplot(fig)

colE, colF = st.columns(2)

with colE:
    st.write("### Rating Comparison")
    rating_df = df.sort_values("Rating", ascending=False)
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=rating_df, x="Rating", y="Model", ax=ax)
    st.pyplot(fig)

with colF:
    st.write("### Battery Capacity by Brand")
    battery_df = df.groupby("Brand")["Battery"].mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    battery_df.plot(kind="bar", ax=ax)
    ax.set_ylabel("Average Battery (mAh)")
    st.pyplot(fig)

# ---------------- BEST PHONE FINDER ----------------
st.subheader("🔍 Find Best Phone")

finder_df = filtered_df.copy()

if not finder_df.empty:
    if priority == "Rating":
        best_phone = finder_df.loc[finder_df["Rating"].idxmax()]
    elif priority == "Battery":
        best_phone = finder_df.loc[finder_df["Battery"].idxmax()]
    elif priority == "Camera":
        best_phone = finder_df.loc[finder_df["Camera"].idxmax()]
    elif priority == "RAM":
        best_phone = finder_df.loc[finder_df["RAM"].idxmax()]
    else:
        best_phone = finder_df.loc[finder_df["Price"].idxmin()]

    st.success("Best Match Found ✅")

    c1, c2 = st.columns(2)

    with c1:
        st.write(f"**Brand:** {best_phone['Brand']}")
        st.write(f"**Model:** {best_phone['Model']}")
        st.write(f"**Price:** ₹{best_phone['Price']:,}")
        st.write(f"**Rating:** {best_phone['Rating']} ⭐")

    with c2:
        st.write(f"**RAM:** {best_phone['RAM']} GB")
        st.write(f"**Storage:** {best_phone['Storage']} GB")
        st.write(f"**Battery:** {best_phone['Battery']} mAh")
        st.write(f"**Camera:** {best_phone['Camera']} MP")

    flipkart_link = f"https://www.flipkart.com/search?q={best_phone['Brand']} {best_phone['Model']}"
    amazon_link = f"https://www.amazon.in/s?k={best_phone['Brand']} {best_phone['Model']}"

    st.markdown(f"[🛒 Search on Flipkart]({flipkart_link})")
    st.markdown(f"[📦 Search on Amazon]({amazon_link})")

else:
    st.warning("No phones found for selected filter.")