from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()

# Load model
model = joblib.load("saved_models/health_model.pkl")

@app.get("/")
def home():
    return {"message": "Health Prediction API Running"}

@app.post("/predict/")
def predict(data: dict):
    try:
        # Maintain exact feature order
        feature_order = [
            "age","sex","cp","trestbps","chol","fbs","restecg",
            "thalach","exang","oldpeak","slope","ca","thal"
        ]

        values = [data[i] for i in feature_order]
        features = np.array(values).reshape(1, -1)

        prediction = model.predict(features)[0]

        return {
            "prediction": int(prediction),
            "result": "High Risk" if prediction == 1 else "Low Risk"
        }

    except Exception as e:
        return {"error": str(e)}