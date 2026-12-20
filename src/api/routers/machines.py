from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from src.database import get_db
from src.db_models import MachineDB
from src.api.schemas import MachineCreate, MachineResponse, MachineUpdate

router = APIRouter(prefix="/machines", tags=["Machines"])

@router.post("/", response_model=MachineResponse, status_code=status.HTTP_201_CREATED)
def create_machine(machine_data: MachineCreate, db: Session = Depends(get_db)):
    machine = MachineDB(
        name=machine_data.name,
        machine_type=machine_data.machine_type,
    )
    db.add(machine)
    try:
        db.commit()
        db.refresh(machine)
    except Exception:
        db.rollback()
        raise
    return machine

@router.get("/", response_model=list[MachineResponse])
def list_machines(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    if skip < 0 or not 1 <= limit <= 100:
        raise HTTPException(status_code=400, detail="skip must be >= 0 and limit must be 1-100.")
    return db.scalars(select(MachineDB).offset(skip).limit(limit)).all()

@router.get("/{machine_id}", response_model=MachineResponse)
def get_machine(machine_id: int, db: Session = Depends(get_db)):
    machine = db.get(MachineDB, machine_id)
    if machine is None:
        raise HTTPException(status_code=404, detail="Machine not found.")
    return machine

@router.patch("/{machine_id}", response_model=MachineResponse)
def update_machine(
    machine_id: int,
    changes: MachineUpdate,
    db: Session = Depends(get_db),
):
    machine = db.get(MachineDB, machine_id)
    if machine is None:
        raise HTTPException(status_code=404, detail="Machine not found.")
    values = changes.model_dump(exclude_unset=True)
    for field, value in values.items():
        setattr(machine, field, value)
    try:
        db.commit()
        db.refresh(machine)
    except Exception:
        db.rollback()
        raise
    return machine

@router.delete("/{machine_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_machine(machine_id: int, db: Session = Depends(get_db)):
    machine = db.get(MachineDB, machine_id)
    if machine is None:
        raise HTTPException(status_code=404, detail="Machine not found.")
    db.delete(machine)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
