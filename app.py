import streamlit as st 
from model import train_model, predict

st.title("AI Phishing Detector")
model, vectorizer=train_model()
user_input=st.text_area("Enter your message here: ")
if st.button("Check"):
    result, prob= predict(user_input, model, vectorizer)
    st.write(f"Results: {result}")
    st.write(f"Confidence: {prob*100:.2F}%")