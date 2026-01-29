import joblib
import streamlit as st

model = joblib.load('model.joblib')

st.title("News Categories Prediction")
input_text = st.text_area(label="Enter News you want to predict",max_chars=1000)


if st.button("Predict"):
  prediction = model.predict([input_text])
  st.success(f"Predicted article is {prediction[0]}")