from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy import text
from src.api.routers import machines, predictions
from src.config import settings
from src.database import engine
from src.db_models import MachineDB, PredictionDB  # registers all ORM tables
from src.logger import logger
from src.model_loader import load_model
from src.api.schemas import HealthResponse

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting %s", settings.app_name)
    app.state.model = load_model()
    try:
        yield
    finally:
        engine.dispose()
        logger.info("Application shutdown complete.")

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
)

app.include_router(machines.router)
app.include_router(predictions.router)

@app.get("/", tags=["General"])
def home():
    return {"message": "Industrial Predictive Maintenance API is running."}

@app.get("/health", response_model=HealthResponse, tags=["General"])
def health():
    return {
        "status": "ok",
        "model_loaded": getattr(app.state, "model", None) is not None,
    }

@app.get("/health/database", tags=["General"])
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"database": "connected"}
    except Exception:
        logger.exception("Database health check failed.")
        return {"database": "unavailable"}
