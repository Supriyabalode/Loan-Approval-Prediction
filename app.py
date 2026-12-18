
import streamlit as st
import pandas as pd
import joblib

# Load trained files
model = joblib.load("loan_model.pkl")
scaler = joblib.load("loan_scaler.pkl")
model_columns = joblib.load("model_columns.pkl")

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦"
)

st.title("🏦 Loan Approval Prediction")
st.write("Enter applicant details below.")

# Input fields
gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed = st.selectbox("Self Employed", ["Yes", "No"])

applicant_income = st.number_input("Applicant Income", min_value=0, value=5000)
coapplicant_income = st.number_input("Coapplicant Income", min_value=0, value=2000)
loan_amount = st.number_input("Loan Amount (thousands)", min_value=0, value=150)
loan_term = st.number_input("Loan Amount Term (days)", min_value=0, value=360)

credit_history = st.selectbox("Credit History", [1.0, 0.0])
property_area = st.selectbox("Property Area", ["Urban", "Rural", "Semiurban"])

if st.button("Predict Loan Status"):

    applicant = pd.DataFrame({
        "Gender": [gender],
        "Married": [married],
        "Dependents": [dependents],
        "Education": [education],
        "Self_Employed": [self_employed],
        "ApplicantIncome": [applicant_income],
        "CoapplicantIncome": [coapplicant_income],
        "LoanAmount": [loan_amount],
        "Loan_Amount_Term": [loan_term],
        "Credit_History": [credit_history],
        "Property_Area": [property_area]
    })

    # Encode categorical variables
    applicant_encoded = pd.get_dummies(
        applicant,
        drop_first=True,
        dtype=int
    )

    # Match training features
    applicant_encoded = applicant_encoded.reindex(
        columns=model_columns,
        fill_value=0
    )

    # Scale numerical features
    num_cols = [
        "ApplicantIncome",
        "CoapplicantIncome",
        "LoanAmount",
        "Loan_Amount_Term"
    ]

    applicant_encoded[num_cols] = scaler.transform(
        applicant_encoded[num_cols]
    )

    # Predict
    prediction = model.predict(applicant_encoded)[0]
    probabilities = model.predict_proba(applicant_encoded)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("Loan Status: Approved")
    else:
        st.error("Loan Status: Rejected")

    st.write(f"Approved Probability: {probabilities[1] * 100:.2f}%")
    st.write(f"Rejected Probability: {probabilities[0] * 100:.2f}%")

    st.caption("Educational demonstration only. Not an actual loan decision.")
