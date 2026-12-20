from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class MachineInput(BaseModel):
    machine_type: Literal["L", "M", "H"] = Field(alias="Type")
    air_temperature: float = Field(gt=0, alias="Air temperature [K]")
    process_temperature: float = Field(gt=0, alias="Process temperature [K]")
    rotational_speed: float = Field(gt=0, alias="Rotational speed [rpm]")
    torque: float = Field(gt=0, alias="Torque [Nm]")
    tool_wear: float = Field(ge=0, alias="Tool wear [min]")

    model_config = ConfigDict(populate_by_name=True)

class MachineCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    machine_type: Literal["L", "M", "H"]

class MachineUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    machine_type: Literal["L", "M", "H"] | None = None

class MachineResponse(BaseModel):
    id: int
    name: str
    machine_type: str
    installation_date: datetime | None = None
    model_config = ConfigDict(from_attributes=True)

class PredictionResponse(BaseModel):
    id: int
    machine_id: int
    prediction: int
    failure_probability: float
    status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class PredictionListResponse(BaseModel):
    total: int
    items: list[PredictionResponse]

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
