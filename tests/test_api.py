import json
import joblib
import numpy as np
import pytest

from fastapi.testclient import TestClient
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from src.app import app
from src import service


@pytest.fixture
def fake_artifacts(tmp_path):
    """
    Build fake artifacts for API tests.
    """
    rng = np.random.default_rng(42)

    # 13 features finales attendues par le modèle
    X = rng.normal(size=(100, 13))
    y = (X[:, 0] + 0.5 * X[:, 1] > 0).astype(int)

    scaler = StandardScaler().fit(X)
    X_scaled = scaler.transform(X)

    model = LogisticRegression(max_iter=1000)
    model.fit(X_scaled, y)

    config = {
        "model": {
            "type": "logistic_regression",
            "params": {
                "C": 0.1,
                "penalty": "l2",
                "solver": "lbfgs",
                "max_iter": 1000
            }
        },
        "threshold": 0.6,
        "features": [
            "GP",
            "MIN",
            "PTS",
            "FG%",
            "FT%",
            "REB",
            "AST",
            "STL",
            "BLK",
            "TOV",
            "3P%_eff",
            "EFF",
            "TP"
        ]
    }

    artifact_dir = tmp_path / "artifacts"
    artifact_dir.mkdir()

    joblib.dump(model, artifact_dir / "model_logreg.pkl")
    joblib.dump(scaler, artifact_dir / "scaler.pkl")

    with open(artifact_dir / "config.json", "w", encoding="utf-8") as f:
        json.dump(config, f)

    return artifact_dir


@pytest.fixture
def client(fake_artifacts):
    """
    Override the model service with test artifacts.
    """
    app.state.model_service = service.ModelService.load(str(fake_artifacts))
    return TestClient(app)


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200

    body = response.json()
    assert "service" in body
    assert "endpoints" in body
    assert "/predict" in body["endpoints"]


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_predict_success(client):
    payload = {
        "GP": 60,
        "MIN": 24.5,
        "PTS": 8.3,
        "FGM": 3.2,
        "FGA": 7.1,
        "FG%": 45.0,
        "FTM": 1.2,
        "FTA": 1.8,
        "FT%": 73.0,
        "REB": 3.1,
        "AST": 2.0,
        "STL": 0.8,
        "BLK": 0.4,
        "TOV": 1.2,
        "3PA": 3.2,
        "3P%": 36.0
    }

    response = client.post("/predict", json=payload)
    assert response.status_code == 200

    body = response.json()
    assert "probability_long_career" in body
    assert "threshold" in body
    assert "decision" in body
    assert "predicted_label" in body

    assert isinstance(body["probability_long_career"], float)
    assert body["decision"] in ["invest", "pass"]
    assert body["predicted_label"] in [">=5yrs", "<5yrs"]


def test_predict_validation_error(client):
    """
    Invalid payload: negative GP should fail validation.
    """
    payload = {
        "GP": -1,
        "MIN": 24.5,
        "PTS": 8.3,
        "FGM": 3.2,
        "FGA": 7.1,
        "FG%": 45.0,
        "FTM": 1.2,
        "FTA": 1.8,
        "FT%": 73.0,
        "REB": 3.1,
        "AST": 2.0,
        "STL": 0.8,
        "BLK": 0.4,
        "TOV": 1.2,
        "3PA": 3.2,
        "3P%": 36.0
    }

    response = client.post("/predict", json=payload)
    assert response.status_code == 422