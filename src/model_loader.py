import joblib
from pathlib import Path
from src.config import settings
from src.logger import logger

def load_model(model_path: Path | None = None):
    path = Path(model_path or settings.model_path)
    if not path.is_file():
        raise FileNotFoundError(
            f"Model artifact not found: {path}. Train and save the final pipeline first."
        )
    model = joblib.load(path)
    if not hasattr(model, "predict") or not hasattr(model, "predict_proba"):
        raise TypeError("Loaded artifact must support predict() and predict_proba().")
    logger.info("ML model loaded from %s", path)
    return model
