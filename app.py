import streamlit as st
import pandas as pd
import pickle

# Load model files
model = pickle.load(open("loan_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
model_columns = pickle.load(open("model_columns.pkl", "rb"))

st.title("🏦 Loan Eligibility Predictor")

st.write("Enter applicant details to check loan approval")

# User Inputs
gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox("Dependents", [0, 1, 2, 3])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed = st.selectbox("Self Employed", ["Yes", "No"])

app_income_input = st.number_input("Applicant Income (₹)", min_value=1000)
app_income = app_income_input / 1000
coapp_income_input = st.number_input("Coapplicant Income (₹)", min_value=1000)
coapp_income = coapp_income_input / 1000
loan_amount_input = st.number_input("Loan Amount (₹)", min_value=1000)
loan_amount = loan_amount_input / 1000
loan_term = st.number_input("Loan Amount Term(in months)")
credit_history = st.selectbox("Credit History", [1, 0])

property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])


# Prediction button
if st.button("Predict Loan Status"):

    input_data = pd.DataFrame({
        'Gender': [gender],
        'Married': [married],
        'Dependents': [dependents],
        'Education': [education],
        'Self_Employed': [self_employed],
        'ApplicantIncome': [app_income],
        'CoapplicantIncome': [coapp_income],
        'LoanAmount': [loan_amount],
        'Loan_Amount_Term': [loan_term],
        'Credit_History': [credit_history],
        'Property_Area': [property_area]
    })

    # Apply same encoding as training
    input_data = pd.get_dummies(input_data)

    # Add missing columns
    for col in model_columns:
        if col not in input_data:
            input_data[col] = 0

    input_data = input_data[model_columns]

    # Scale data
    input_data = scaler.transform(input_data)

    # Prediction
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("✅ Eligible for loan")
    else:
        st.error("❌ Not eligible for loan")