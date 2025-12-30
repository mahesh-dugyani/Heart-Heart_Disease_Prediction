import streamlit as st
import pickle
import numpy as np

# ===============================
# Load Model
# ===============================
model = pickle.load(open("Heart_Disease_prediction.pkl", "rb"))

st.set_page_config(page_title="Heart Disease Prediction", layout="centered")

st.title("❤️ Heart Disease Prediction App")
st.write("Enter patient details to predict heart disease")

# ===============================
# Inputs (NO DEFAULT VALUES)
# ===============================

age = st.number_input("Age", min_value=1, max_value=120)

sex_label = st.selectbox(
    "Sex",
    ["Male", "Female"],
    index=None,
    placeholder="Select sex"
)

cp_label = st.selectbox(
    "Chest Pain Type",
    ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"],
    index=None,
    placeholder="Select chest pain type"
)

trestbps = st.number_input("Resting Blood Pressure (mm Hg)", min_value=50, max_value=250)

chol = st.number_input("Serum Cholesterol (mg/dl)", min_value=100, max_value=600)

fbs_label = st.selectbox(
    "Fasting Blood Sugar > 120 mg/dl",
    ["No", "Yes"],
    index=None,
    placeholder="Select option"
)

restecg_label = st.selectbox(
    "Resting ECG",
    ["Normal", "ST-T Wave Abnormality", "Left Ventricular Hypertrophy"],
    index=None,
    placeholder="Select ECG result"
)

thalach = st.number_input("Maximum Heart Rate Achieved", min_value=60, max_value=220)

exang_label = st.selectbox(
    "Exercise Induced Angina",
    ["No", "Yes"],
    index=None,
    placeholder="Select option"
)

oldpeak = st.number_input("Oldpeak (ST Depression)", min_value=0.0, max_value=10.0)

slope_label = st.selectbox(
    "Slope of Peak Exercise ST Segment",
    ["Upsloping", "Flat", "Downsloping"],
    index=None,
    placeholder="Select slope"
)

ca = st.selectbox(
    "Number of Major Vessels (0–3)",
    [0, 1, 2, 3],
    index=None,
    placeholder="Select number"
)

thal_label = st.selectbox(
    "Thalassemia",
    ["Normal", "Fixed Defect", "Reversible Defect", "Unknown"],
    index=None,
    placeholder="Select thal type"
)

# ===============================
# Predict Button with Validation
# ===============================
if st.button("🔍 Predict"):

    if (
        sex_label is None or
        cp_label is None or
        fbs_label is None or
        restecg_label is None or
        exang_label is None or
        slope_label is None or
        ca is None or
        thal_label is None
    ):
        st.warning("⚠️ Please fill all fields before predicting")

    else:
        # Encode categorical values
        sex = 1 if sex_label == "Male" else 0
        cp = ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"].index(cp_label)
        fbs = 1 if fbs_label == "Yes" else 0
        restecg = ["Normal", "ST-T Wave Abnormality", "Left Ventricular Hypertrophy"].index(restecg_label)
        exang = 1 if exang_label == "Yes" else 0
        slope = ["Upsloping", "Flat", "Downsloping"].index(slope_label)
        thal = ["Normal", "Fixed Defect", "Reversible Defect", "Unknown"].index(thal_label)

        data = np.array([[age, sex, cp, trestbps, chol,
                          fbs, restecg, thalach,
                          exang, oldpeak, slope, ca, thal]])

        prediction = model.predict(data)[0]

        if prediction == 1:
            st.error("⚠️ Heart Disease Detected")
        else:
            st.success("✅ No Heart Disease Detected")
