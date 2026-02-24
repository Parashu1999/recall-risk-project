from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Recall Risk Predictor API Running 🚀"}

@app.get("/predict/{vehicle_id}")
def predict(vehicle_id: str):
    return {
        "vehicle_id": vehicle_id,
        "recall_risk_score": 0.75,
        "status": "High Risk"
    }