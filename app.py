import streamlit as st
import pandas as pd
from features import build_features
from model import predict

st.set_page_config(page_title="Swiggy Care Copilot")
st.title("Swiggy Care Copilot")
st.write("Customer support agent ke liye AI copilot - order issue ko samjho aur sahi solution suggest karo.")

order_id = st.text_input("Order ID")
issue = st.selectbox("Issue kya hai?", ["Late delivery", "Wrong item", "Cold food", "Missing item", "Payment issue"])
message = st.text_area("Customer ka message likho")

if st.button("Solution Batao"):
    if message:
        result = predict(message, issue)
        st.success(f"Suggested Solution: {result}")
    else:
        st.warning("Pehle customer ka message likho")
