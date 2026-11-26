"""Solution de l'acte 2 - schemas.py"""

from pydantic import BaseModel, Field, field_validator


class PredictInput(BaseModel):
    text: str = Field(min_length=1, max_length=2000)
    temperature: float = Field(ge=0.0, le=2.0)

    @field_validator("temperature")
    @classmethod
    def temperature_par_paliers(cls, v: float) -> float:
        if (v * 2) % 1 != 0:
            raise ValueError("temperature doit être un palier de 0.5 (ex : 0.5, 1.0)")
        return v


class PredictOutput(BaseModel):
    answer: str
    confidence: float
    budget_tokens: int
