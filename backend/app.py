import json
from pathlib import Path
from fastapi import FastAPI

app = FastAPI(title="Anatomical Models API")

MODELS_FILE = Path(__file__).parent / "models.json"


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/api/models")
def get_models():
    with open(MODELS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)