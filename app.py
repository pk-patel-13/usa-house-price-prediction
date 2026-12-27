# app.py : run with  ->  python -m streamlit run app.py
import joblib
import numpy as np
import pandas as pd
import streamlit as st

# Load the model and data once, then reuse them on every click
@st.cache_resource
def load_model():
    return joblib.load("house_price_model.joblib")   # only load files you made yourself

@st.cache_data
def load_data():
    # zip must be text, the same as in training
    return pd.read_csv("data/processed/homes_clean.csv", dtype={"zip": str})

model, data = load_model(), load_data()

st.title("House Price Predictor")
st.caption("Estimates the asking price, not the final sale price.")

# Location: each list only shows choices that fit the one above it
state = st.selectbox("State", sorted(data["state"].unique()))
in_state = data[data["state"] == state]
city = st.selectbox("City", sorted(in_state["city"].unique()))
in_city = in_state[in_state["city"] == city]
zip_code = st.selectbox("ZIP", sorted(in_city["zip"].unique()))
area = in_city[in_city["zip"] == zip_code]           # used for latitude and longitude

# Home details
ptype = st.selectbox("Property type", sorted(data["propertyType"].unique()))
left, right = st.columns(2)
sqft = left.number_input("Size (sqft)", 100, 40000, 1300)
year = right.number_input("Year built", 1800, 2027, 1990)
beds = left.number_input("Beds", 0, 20, 2)
baths = right.number_input("Baths", 0.0, 20.0, 2.0, step=0.5)
lot = left.number_input("Lot size (sqft, 0 = unknown)", 0, 1_000_000, 0)
hoa = right.number_input("HOA per month ($)", 0, 20000, 0)
new = st.checkbox("New construction")

if st.button("Predict price"):
    # One row with the same column names the model was trained on
    row = pd.DataFrame([{
        "state": state, "city": city, "zip": zip_code,
        "latitude": area["latitude"].median(), "longitude": area["longitude"].median(),
        "propertyType": ptype, "status": "Active",
        "sqft": sqft, "logSqft": np.log(sqft), "beds": beds, "baths": baths,
        "yearBuilt": year, "hoaPerMonth": hoa,
        "lotSqft": lot if lot > 0 else data["lotSqft"].median(),
        "daysOnMarket": data["daysOnMarket"].median(),
        "newConstruction": new, "openHouse": False, "hotHome": False,
        "hoaMissing": 0, "lotMissing": int(lot == 0), "domMissing": 0,
    }])
    price = np.expm1(model.predict(row)[0])           # undo the log
    st.success(f"Estimated asking price: ${price:,.0f}")
    st.caption("Typical error on test homes was about 13%.")