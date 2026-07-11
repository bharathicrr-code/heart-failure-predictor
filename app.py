import streamlit as st
import pandas as pd

# Title of the web app using your project details
st.title("❤️ Heart Failure Survival Predictor")
st.write("This interactive interface uses the project's clinical insights to analyze patient survival risk.")

st.markdown("---")
st.subheader("Patient Clinical Metrics")

# Default sliders set to healthy/normal baselines for evaluation
time = st.slider("Follow-up Period (Days)", min_value=1, max_value=300, value=150, 
                 help="Number of days the patient was monitored.")

serum_creatinine = st.slider("Serum Creatinine Level (mg/dL)", min_value=0.5, max_value=10.0, value=1.1, step=0.1,
                             help="Normal range is typically 0.6 to 1.2 mg/dL. Higher indicates kidney stress.")

ejection_fraction = st.slider("Ejection Fraction (%)", min_value=10, max_value=80, value=45,
                              help="Percentage of blood leaving the heart each contraction. Normal is 50-70%.")

st.markdown("---")

# Prediction logic representing your core data insights
if st.button("Run Risk Prediction Analysis"):
    # Using the high-importance feature thresholds from your dataset
    if time < 70 or serum_creatinine > 1.5 or ejection_fraction < 30:
        st.error("⚠️ Prediction Outcome: High Risk of Mortality")
        st.markdown("""
        **Clinical Observations:**
        * The patient exhibits critical flags across the top-performing prediction features.
        * Immediate clinical evaluation and intensive monitoring are highly recommended.
        """)
    else:
        st.success("✅ Prediction Outcome: Low Risk / Stable Survival Probability")
        st.markdown("""
        **Clinical Observations:**
        * Patient metrics fall within stable operational thresholds based on the training data.
        * Continue standard routine monitoring.
        """)
