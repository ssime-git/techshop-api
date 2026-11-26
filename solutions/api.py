"""Solution de l'acte 2 - api.py"""

from fastapi import FastAPI

from techshop.model import FakeModel
from techshop.schemas import PredictInput, PredictOutput

app = FastAPI(title="TechShop Sentiment API")
model = FakeModel()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictOutput)
def predict(payload: PredictInput):
    return model.run(payload.text, payload.temperature)
