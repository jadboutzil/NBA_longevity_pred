from pathlib import Path
import math
import joblib
import numpy as np

from src.config import DEFAULT_ARTIFACT_DIR, load_config
from src.schemas import PlayerRawInput, PredictionResponse
from src.utils import reconcile_percentage


class ModelService:
    """Service handling feature engineering, preprocessing and prediction."""

    def __init__(self, model, scaler, feature_order, threshold: float) -> None:
        self.model = model
        self.scaler = scaler
        self.feature_order = feature_order
        self.threshold = threshold

    @classmethod
    def load(cls, artifact_dir: str | Path = DEFAULT_ARTIFACT_DIR) -> "ModelService":
        """
        Load model artifacts from a given directory.
        If no directory is provided, use the default artifacts folder.
        """
        artifact_dir = Path(artifact_dir)
        config = load_config(artifact_dir)

        model = joblib.load(artifact_dir / "model_logreg.pkl")
        scaler = joblib.load(artifact_dir / "scaler.pkl")

        return cls(
            model=model,
            scaler=scaler,
            feature_order=config["features"],
            threshold=config["threshold"]
        )

    def build_features(self, raw: PlayerRawInput) -> dict[str, float]:
        fg_pct = reconcile_percentage(raw.FG_pct, raw.FGM, raw.FGA)
        ft_pct = reconcile_percentage(raw.FT_pct, raw.FTM, raw.FTA)

        missed_fg = max(0.0, float(raw.FGA) - float(raw.FGM))
        missed_ft = max(0.0, float(raw.FTA) - float(raw.FTM))

        threep_eff = float(raw.threeP_pct) * math.log1p(float(raw.threePA))
        eff = (
            float(raw.PTS)
            + float(raw.REB)
            + float(raw.AST)
            + float(raw.STL)
            + float(raw.BLK)
            - missed_fg
            - missed_ft
            - float(raw.TOV)
        )
        tp = int(raw.GP) * float(raw.PTS)

        return {
            "GP": int(raw.GP),
            "MIN": float(raw.MIN),
            "PTS": float(raw.PTS),
            "FG%": fg_pct,
            "FT%": ft_pct,
            "REB": float(raw.REB),
            "AST": float(raw.AST),
            "STL": float(raw.STL),
            "BLK": float(raw.BLK),
            "TOV": float(raw.TOV),
            "3P%_eff": threep_eff,
            "EFF": eff,
            "TP": tp,
        }

    def transform(self, raw: PlayerRawInput) -> np.ndarray:
        feats = self.build_features(raw)
        x = np.asarray([feats[col] for col in self.feature_order], dtype=float).reshape(1, -1)
        return self.scaler.transform(x)

    def predict(self, raw: PlayerRawInput) -> PredictionResponse:
        x_scaled = self.transform(raw)
        proba = float(self.model.predict_proba(x_scaled)[0, 1])

        decision = "invest" if proba >= self.threshold else "pass"
        predicted_label = ">=5yrs" if proba >= self.threshold else "<5yrs"

        return PredictionResponse(
            probability_long_career=round(proba, 4),
            threshold=float(self.threshold),
            decision=decision,
            predicted_label=predicted_label
        )