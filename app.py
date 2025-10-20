import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open('medical_insurance_model.pkl', 'rb'))

# App title
st.title("Medical Insurance Cost Prediction")

# User Inputs
age = st.number_input('Age', min_value=0, max_value=100, value=25)
bmi = st.number_input('BMI (Body Mass Index)', min_value=10.0, max_value=60.0, value=25.0)
children = st.number_input('Number of Children', min_value=0, max_value=10, value=0)

# Encoded Inputs
sex = st.selectbox('Sex', ['Male', 'Female'])
sex_encoded = 0 if sex == 'Male' else 1

smoker = st.selectbox('Are you a smoker?', ['Yes', 'No'])
smoker_encoded = 0 if smoker == 'Yes' else 1

region = st.selectbox('Region', ['southeast', 'southwest', 'northeast', 'northwest'])
region_mapping = {'southeast': 0, 'southwest': 1, 'northeast': 2, 'northwest': 3}
region_encoded = region_mapping[region]

# Final input array
input_data = np.array([[age, bmi, children, sex_encoded, smoker_encoded, region_encoded]])

# Predict
if st.button("Predict Insurance Cost"):
    prediction = model.predict(input_data)
    st.success(f"Estimated Insurance Cost: ₹{round(prediction[0], 2)}")
