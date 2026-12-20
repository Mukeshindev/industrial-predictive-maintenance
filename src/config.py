from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    app_name: str = "Industrial Predictive Maintenance API"
    app_version: str = "1.0.0"
    debug: bool = False
    database_url: str = "postgresql+psycopg://pm_user:pm_password@localhost:5433/predictive_maintenance"
    model_path: Path = PROJECT_ROOT / "models" / "predictive_maintenance_v1.joblib"
    failure_threshold: float = 0.5

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

settings = Settings()
