"""L'API de scoring de TechShop.

ETAT DE DEPART : l'endpoint /predict accepte un dict brut.
FastAPI ne valide RIEN. Le code métier accède aux clés à l'aveugle.

Vous modifierez ce fichier au chapitre 2, après avoir écrit le schéma
dans schemas.py.
"""

from fastapi import FastAPI

from techshop.model import FakeModel

app = FastAPI(title="TechShop Sentiment API")
model = FakeModel()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(payload: dict):
    result = model.run(payload["text"], payload["temperature"])
    return {"answer": result}
