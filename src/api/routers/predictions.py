import pandas as pd
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from src.api.dependencies import get_model
from src.api.schemas import MachineInput, PredictionListResponse, PredictionResponse
from src.database import get_db
from src.db_models import MachineDB, PredictionDB
from src.features import build_features
from src.config import settings
from src.logger import logger

router = APIRouter(tags=["Predictions"])

@router.post(
    "/machines/{machine_id}/predict",
    response_model=PredictionResponse,
    status_code=201,
)
def predict_machine_failure(
    machine_id: int,
    machine_input: MachineInput,
    db: Session = Depends(get_db),
    model=Depends(get_model),
):
    machine = db.get(MachineDB, machine_id)
    if machine is None:
        raise HTTPException(status_code=404, detail="Machine not found.")

    raw = pd.DataFrame([{
        "Type": machine_input.machine_type,
        "Air temperature [K]": machine_input.air_temperature,
        "Process temperature [K]": machine_input.process_temperature,
        "Rotational speed [rpm]": machine_input.rotational_speed,
        "Torque [Nm]": machine_input.torque,
        "Tool wear [min]": machine_input.tool_wear,
    }])
    try:
        features = build_features(raw)
        probability = float(model.predict_proba(features)[0][1])
        prediction = int(probability >= settings.failure_threshold)
    except Exception:
        logger.exception("Prediction failed for machine_id=%s", machine_id)
        raise HTTPException(status_code=500, detail="Prediction could not be completed.")

    result = PredictionDB(
        machine_id=machine_id,
        prediction=prediction,
        failure_probability=probability,
        status="HIGH_RISK" if prediction else "NORMAL",
    )
    db.add(result)
    try:
        db.commit()
        db.refresh(result)
    except Exception:
        db.rollback()
        logger.exception("Could not save prediction for machine_id=%s", machine_id)
        raise HTTPException(status_code=500, detail="Prediction was generated but could not be saved.")
    return result

@router.get(
    "/machines/{machine_id}/predictions",
    response_model=PredictionListResponse,
)
def list_machine_predictions(
    machine_id: int,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    prediction: int | None = Query(default=None, ge=0, le=1),
    min_probability: float | None = Query(default=None, ge=0, le=1),
    db: Session = Depends(get_db),
):
    if db.get(MachineDB, machine_id) is None:
        raise HTTPException(status_code=404, detail="Machine not found.")

    filters = [PredictionDB.machine_id == machine_id]
    if prediction is not None:
        filters.append(PredictionDB.prediction == prediction)
    if min_probability is not None:
        filters.append(PredictionDB.failure_probability >= min_probability)

    total = db.scalar(
        select(func.count()).select_from(PredictionDB).where(*filters)
    ) or 0
    items = db.scalars(
        select(PredictionDB)
        .where(*filters)
        .order_by(PredictionDB.created_at.desc())
        .offset(skip)
        .limit(limit)
    ).all()
    return {"total": total, "items": items}

@router.get("/machines/{machine_id}/predictions/count")
def count_machine_predictions(machine_id: int, db: Session = Depends(get_db)):
    if db.get(MachineDB, machine_id) is None:
        raise HTTPException(status_code=404, detail="Machine not found.")
    total = db.scalar(
        select(func.count()).select_from(PredictionDB)
        .where(PredictionDB.machine_id == machine_id)
    ) or 0
    failures = db.scalar(
        select(func.count()).select_from(PredictionDB)
        .where(
            PredictionDB.machine_id == machine_id,
            PredictionDB.prediction == 1,
        )
    ) or 0
    return {"machine_id": machine_id, "total_predictions": total, "predicted_failures": failures}
