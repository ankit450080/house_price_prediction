
import streamlit as st
import pandas as pd
import pickle

st.set_page_config(
    page_title="House Price Prediction App",
    page_icon="🏠",
    layout="centered",
)

# Load trained model
with open("hpm.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🏠 House Price Prediction App")
st.write("Enter the details below to predict the price")

floors = st.number_input(
    "Enter the number of floors",
    min_value=1,
    max_value=10,
    value=1,
    step=1
)

bedrooms = st.number_input(
    "Enter the number of bedrooms",
    min_value=1,
    max_value=20,
    value=2,
    step=1
)

bathrooms = st.number_input(
    "Enter the number of bathrooms",
    min_value=1,
    max_value=20,
    value=1,
    step=1
)

sqft_living = st.number_input(
    "Enter the Living area (sq ft)",
    min_value=500,
    max_value=20000,
    value=1000,
    step=100
)

if st.button("Predict House Price"):

    input_data = pd.DataFrame({
        "floors": [floors],
        "bedrooms": [bedrooms],
        "bathrooms": [bathrooms],
        "sqft_living": [sqft_living]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted House Price: {prediction[0]:.2f}")
    st.balloons()
