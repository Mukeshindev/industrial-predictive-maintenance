from fastapi import Request
from src.database import get_db

def get_model(request: Request):
    model = getattr(request.app.state, "model", None)
    if model is None:
        raise RuntimeError("ML model is not available.")
    return model
