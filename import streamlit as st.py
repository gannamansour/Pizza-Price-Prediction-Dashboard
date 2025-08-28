import streamlit as st
import pandas as pd
import joblib
import numpy as np


st.set_page_config(page_title="🍕 Pizza Price Predictor", page_icon="🍕")
st.title("🍕 Pizza Price Prediction")
st.markdown("Enter pizza details to predict the total price.")

# Load model & preprocessing tools
try:
    model = joblib.load("pizza_model.joblib")
    scaler = joblib.load("pizza_scaler.joblib")
    le_size = joblib.load("le_size.joblib")
    le_category = joblib.load("le_category.joblib")
    le_name = joblib.load("le_name.joblib")
except FileNotFoundError:
    st.error("❌ Required model or encoder files not found.")
    st.stop()


pizza_sizes = ["S", "M", "L", "XL", "XXL"]
pizza_categories = ["Classic", "Veggie", "Chicken", "Supreme", "Cheese"]
pizza_names = ["Margherita", "Pepperoni", "BBQ_Chicken", "Vegetarian", "Hawaiian"]


pizza_size = st.selectbox("Pizza Size", pizza_sizes)
pizza_category = st.selectbox("Pizza Category", pizza_categories)
pizza_name = st.selectbox("Pizza Name", pizza_names)
quantity = st.number_input("Quantity", min_value=1, max_value=100, value=1)


if st.button("Predict Total Price"):
    try:
        
        size_encoded = le_size.transform([pizza_size])[0]
        category_encoded = le_category.transform([pizza_category])[0]
        name_encoded = le_name.transform([pizza_name])[0]

        
        input_data = pd.DataFrame([{
            "pizza_size": size_encoded,
            "pizza_category": category_encoded,
            "pizza_name": name_encoded,
            "quantity": quantity
        }])

        
        input_scaled = scaler.transform(input_data)

        # Predict
        prediction = model.predict(input_scaled)[0]
        prediction = max(prediction, 0) 

        st.success(f"💰 Predicted Total Price: *${prediction:.2f}*")
    except Exception as e:
        st.error("Prediction failed. Check your input and encoders.")
        st.code(str(e))