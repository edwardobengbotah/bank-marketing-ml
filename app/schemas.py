from typing import Literal

from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    age: int = Field(ge=18, le=120)
    job: str
    marital: str
    education: str
    default: Literal['yes', 'no']
    balance: int
    housing: Literal['yes', 'no']
    loan: Literal['yes', 'no']
    contact: str
    day: int = Field(ge=1, le=31)
    month: str
    campaign: int = Field(ge=1)
    pdays: int = Field(ge=-1)
    previous: int = Field(ge=0)
    poutcome: str

class PredictionResponse(BaseModel):
    subscription_probability: float
    prediction: int
    threshold: float
    model_version: str