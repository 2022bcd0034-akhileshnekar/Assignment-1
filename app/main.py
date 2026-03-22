from fastapi import FastAPI
from app.schemas import CustomerRequest
from app.risk_engine import compute_risk
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Churn Risk API Running"}

@app.post("/predict-risk")
def predict_risk(request: CustomerRequest):
    logging.info(f"Received request for customer: {request.customer_id}")

    risk = compute_risk(request)

    logging.info(f"Predicted risk: {risk}")

    return {"risk_category": risk}