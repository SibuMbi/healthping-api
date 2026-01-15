from fastapi import FastAPI
import random

app = FastAPI(title="HealthPing API")

heart_tips = [
    "Regular walking helps improve heart health.",
    "Reducing salt intake can lower blood pressure.",
    "Staying hydrated supports heart function.",
    "Managing stress is important for heart health."
]

@app.get("/")
def root():
    return {"message": "Welcome to HealthPing API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/tip")
def get_tip():
    return {"tip": random.choice(heart_tips)}
