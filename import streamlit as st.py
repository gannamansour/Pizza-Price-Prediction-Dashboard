import streamlit as st

# ---------------- Streamlit Config ----------------
st.set_page_config(page_title=" Pizza Price Predictor", page_icon="🍕")
st.title(" Pizza Price Prediction")
st.markdown("Enter pizza details to predict the total price.")


size_prices = {"S": 5, "M": 8, "L": 12, "XL": 15, "XXL": 18}
category_extra = {"Classic": 0, "Veggie": 2, "Chicken": 3, "Supreme": 4, "Cheese": 1}
name_extra = {"Margherita": 0, "Pepperoni": 2, "BBQ_Chicken": 3, "Vegetarian": 2, "Hawaiian": 3}


pizza_size = st.selectbox(" Select Pizza Size", list(size_prices.keys()))
pizza_category = st.selectbox(" Select Pizza Category", list(category_extra.keys()))
pizza_name = st.selectbox("Select Pizza Name", list(name_extra.keys()))
quantity = st.number_input(" Quantity", min_value=1, max_value=100, value=1)

# Prediction 
if st.button("Predict Price"):
    base = size_prices.get(pizza_size, 10)   # default base price 10
    extra_cat = category_extra.get(pizza_category, 0)
    extra_name = name_extra.get(pizza_name, 0)
    total_price = (base + extra_cat + extra_name) * quantity

    st.success(f"Predicted Total Price: **${total_price:.2f}**")
