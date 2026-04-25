import streamlit as st
import pandas as pd
st.write("✅ App is running")
from model import predict_crop

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(page_title="AgriSmart", layout="wide")

# ==============================
# CUSTOM CSS (PREMIUM LOOK)
# ==============================
st.markdown("""
    <style>
    body {
        background-color: #f5f7fa;
    }
    .main {
        background-color: #f5f7fa;
    }
    h1, h2, h3 {
        color: #2E7D32;
    }
    .stButton>button {
        background-color: #2E7D32;
        color: white;
        border-radius: 8px;
        padding: 10px;
    }
    .stButton>button:hover {
        background-color: #1B5E20;
    }
    </style>
""", unsafe_allow_html=True)

# ==============================
# TITLE
# ==============================
st.title("🌾 AgriSmart Dashboard")
st.markdown("### Smart Agriculture Decision System")

# ==============================
# LAYOUT (COLUMNS)
# ==============================
col1, col2 = st.columns(2)

# ==============================
# LEFT SIDE → CROP PREDICTION
# ==============================
with col1:
    st.subheader("🌱 Crop Recommendation")

    N = st.number_input("Nitrogen", 0)
    P = st.number_input("Phosphorus", 0)
    K = st.number_input("Potassium", 0)
    temp = st.number_input("Temperature", 0.0)
    humidity = st.number_input("Humidity", 0.0)
    ph = st.number_input("pH", 0.0)
    rainfall = st.number_input("Rainfall", 0.0)

    if st.button("Predict Crop"):
        result = predict_crop([N,P,K,temp,humidity,ph,rainfall])
        st.success(f"🌾 Recommended Crop: {result}")

# ==============================
# RIGHT SIDE → SELL CROP
# ==============================
with col2:
    st.subheader("🛒 Sell Your Crop")

    crop_name = st.text_input("Crop Name")
    quantity = st.number_input("Quantity", 0)
    price = st.number_input("Price", 0)

    if st.button("Add Crop"):
        new_data = pd.DataFrame([[crop_name, quantity, price]], columns=["Crop","Qty","Price"])
        new_data.to_csv("market.csv", mode='a', header=False, index=False)
        st.success("✅ Crop Added Successfully!")

# ==============================
# MARKET TABLE
# ==============================
st.markdown("---")
st.subheader("📊 Market Listings")

try:
    df = pd.read_csv("market.csv")
    st.dataframe(df, use_container_width=True)
except:
    st.warning("No crops available")

# ==============================
# PROFIT CALCULATOR
# ==============================
st.markdown("---")
st.subheader("💰 Best Market Recommendation")

df_market = pd.DataFrame({
    "Market":["Mumbai","Pune","Nashik","Delhi"],
    "Price":[25,30,28,35],
    "Distance":[10,50,40,1400]
})

cost = st.slider("Transport Cost per km", 0.01, 0.2, 0.05)

df_market["Profit"] = df_market["Price"] - (df_market["Distance"] * cost)

df_market = df_market.sort_values(by="Profit", ascending=False)

col3, col4 = st.columns(2)

with col3:
    st.metric("🏆 Best Market", df_market.iloc[0]["Market"])

with col4:
    st.metric("💰 Profit per kg", round(df_market.iloc[0]["Profit"],2))

st.dataframe(df_market, use_container_width=True)

# ==============================
# PRICE TREND
# ==============================
st.markdown("---")
st.subheader("📈 Price Trend Analysis")

price_df = pd.read_csv("price_data.csv")

st.line_chart(price_df.set_index("day"))

if price_df["price"].iloc[-1] > price_df["price"].iloc[0]:
    st.success("📊 Prices increasing → Better to WAIT")
else:
    st.error("📉 Prices dropping → SELL NOW")

# ==============================
# FOOTER
# ==============================
st.markdown("---")
st.markdown("Built with ❤️ for Smart Agriculture")