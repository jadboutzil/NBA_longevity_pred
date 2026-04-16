from pydantic import BaseModel, Field, ConfigDict, confloat, conint
from typing import Literal


class PlayerRawInput(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    GP: conint(ge=0)
    MIN: confloat(ge=0)
    PTS: confloat(ge=0)

    FGM: confloat(ge=0)
    FGA: confloat(ge=0)
    FG_pct: confloat(ge=0, le=100) = Field(..., alias="FG%")

    FTM: confloat(ge=0)
    FTA: confloat(ge=0)
    FT_pct: confloat(ge=0, le=100) = Field(..., alias="FT%")

    REB: confloat(ge=0)
    AST: confloat(ge=0)
    STL: confloat(ge=0)
    BLK: confloat(ge=0)
    TOV: confloat(ge=0)

    threePA: confloat(ge=0) = Field(..., alias="3PA")
    threeP_pct: confloat(ge=0, le=100) = Field(..., alias="3P%")


class PredictionResponse(BaseModel):
    probability_long_career: float
    threshold: float
    decision: Literal["invest", "pass"]
    predicted_label: Literal[">=5yrs", "<5yrs"]