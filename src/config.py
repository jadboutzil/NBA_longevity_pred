from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_ARTIFACT_DIR = BASE_DIR / "artifacts"


def load_config(artifact_dir: Path | str = DEFAULT_ARTIFACT_DIR) -> dict:
    artifact_dir = Path(artifact_dir)
    config_path = artifact_dir / "config.json"

    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)