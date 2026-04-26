import streamlit as st
import requests

# Page config
st.set_page_config(page_title="Health Dashboard", layout="wide")

# Title
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>💊 Health Risk Prediction Dashboard</h1>", unsafe_allow_html=True)

st.markdown("---")

# Layout with columns
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 1, 100)
    sex = st.selectbox("Sex (0=Female, 1=Male)", [0, 1])
    cp = st.selectbox("Chest Pain Type", [0,1,2,3])
    trestbps = st.number_input("Resting Blood Pressure")

with col2:
    chol = st.number_input("Cholesterol")
    fbs = st.selectbox("Fasting Blood Sugar >120", [0,1])
    restecg = st.selectbox("Rest ECG", [0,1,2])
    thalach = st.number_input("Max Heart Rate")

col3, col4 = st.columns(2)

with col3:
    exang = st.selectbox("Exercise Induced Angina", [0,1])
    oldpeak = st.number_input("Oldpeak")
    slope = st.selectbox("Slope", [0,1,2])

with col4:
    ca = st.selectbox("CA", [0,1,2,3])
    thal = st.selectbox("Thal", [0,1,2,3])

st.markdown("---")

# Center button
if st.button("🔍 Predict Health Risk"):

    data = {
        "age": age,
        "sex": sex,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalach": thalach,
        "exang": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }

    try:
        response = requests.post("http://127.0.0.1:8000/predict/", json=data)

        if response.status_code == 200:
            result = response.json()

            st.markdown("## 🩺 Prediction Result")

            if result["prediction"] == 1:
                st.error(f"⚠️ HIGH RISK")
            else:
                st.success(f"✅ LOW RISK")

        else:
            st.warning("Something went wrong")

    except:
        st.error("⚠️ Backend not running. Start FastAPI server!")