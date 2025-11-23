import streamlit as st
import pandas as pd
import joblib

# -------------------- LOAD MODEL --------------------
model = joblib.load("cars_price_model.pkl")

st.title(" Car Price Prediction App (UK Used Cars)")
st.write("Enter your car's specifications to predict its price.")

# -------------------- USER INPUTS --------------------

fuel_type = st.selectbox("Fuel Type", [
    "Petrol", "Diesel", "Hybrid", "Electric", "Other Fuel"
])

body_type = st.selectbox("Body Type", [
    "Hatchback", "Sedan", "SUV", "Coupe", "Estate", "Other Body"
])

gearbox = st.selectbox("Gearbox", ["Manual", "Automatic"])

engine = st.number_input("Engine Size (L)", min_value=0.5, max_value=6.5, step=0.1)

previous_owners = st.number_input("Previous Owners", min_value=0, max_value=10, step=1)

doors = st.selectbox("Doors", [2, 3, 4, 5])

seats = st.selectbox("Seats", [2, 4, 5, 7])

emission_class = st.selectbox("EU Emission Class", [1, 2, 3, 4, 5, 6])

car_age = st.number_input("Car Age (years)", min_value=0, max_value=30, step=1)

mileage = st.number_input("Mileage (km)", min_value=0, max_value=500000, step=500)

# -------------------- CREATE DATAFRAME --------------------

input_df = pd.DataFrame([{
    'Engine': engine,
    'car_age': car_age,
    'Mileage(km)': mileage,
    'Fuel type': fuel_type,
    'Body type': body_type,
    'Gearbox': gearbox,
    'Previous Owners': previous_owners,
    'Doors': doors,
    'Seats': seats,
    'Emission Class': emission_class
}])

# Convert categorical columns string (important for CatBoost)
cat_features = ['Fuel type', 'Body type', 'Gearbox']
input_df[cat_features] = input_df[cat_features].astype(str)

# -------------------- PREDICTION --------------------
if st.button("Predict Price "):
    from catboost import Pool

    cat_features = ['Fuel type', 'Body type', 'Gearbox']
    input_df[cat_features] = input_df[cat_features].astype(str)

    prediction = model.predict(Pool(input_df, cat_features=cat_features))[0]

    st.subheader(f" Estimated selling price of the car: **£{int(prediction):,}**")
