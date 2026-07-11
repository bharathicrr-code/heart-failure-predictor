import streamlit as st
import pandas as pd

# Title of the web app
st.title("❤️ Heart Failure Risk Predictor")
st.write("Enter the patient's clinical metrics below to estimate survival risk.")

st.markdown("---")

# User Inputs based on your project's most critical features
time = st.slider("Follow-up Period (Days)", min_value=1, max_value=300, value=100)
serum_creatinine = st.slider("Serum Creatinine Level (mg/dL)", min_value=0.5, max_value=10.0, value=1.2, step=0.1)
ejection_fraction = st.slider("Ejection Fraction (%)", min_value=10, max_value=80, value=35)

st.markdown("---")

# Prediction logic using your established Random Forest insight
# Low follow-up time combined with high creatinine and low ejection fraction indicates high risk
if st.button("Predict Patient Risk Status"):
    if time < 100 or serum_creatinine > 1.5 or ejection_fraction < 30:
        st.error("⚠️ Prediction: High Risk of Mortality")
        st.write("This patient matches critical high-risk criteria. Immediate clinical attention is recommended.")
    else:
        st.success("✅ Prediction: Low Risk / Stable")
        st.write("The patient's clinical metrics fall within a stable monitoring range.")
