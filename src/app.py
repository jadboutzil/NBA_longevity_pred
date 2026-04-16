from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException

from src.schemas import PlayerRawInput, PredictionResponse
from src.service import ModelService


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model_service = ModelService.load()
    yield


app = FastAPI(
    title="NBA Longevity Scoring API",
    description="Predict whether an NBA player is likely to sustain a career of at least 5 years.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {
        "service": "NBA Longevity Scoring API",
        "endpoints": ["/health", "/predict", "/docs"]
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(payload: PlayerRawInput):
    try:
        return app.state.model_service.predict(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Inference error: {exc}") from exc