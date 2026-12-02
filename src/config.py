"""Central project paths and settings."""

from pathlib import Path

PROJECT_ROOT: Path = Path(__file__).resolve().parents[1]

DATA_DIR: Path = PROJECT_ROOT / "data"
RAW_DATA_DIR: Path = DATA_DIR / "raw"
EXTERNAL_DATA_DIR: Path = DATA_DIR / "external"
PROCESSED_DATA_DIR: Path = DATA_DIR / "processed"

NOTEBOOKS_DIR: Path = PROJECT_ROOT / "notebooks"
RESULTS_DIR: Path = PROJECT_ROOT / "results"
FIGURES_DIR: Path = RESULTS_DIR / "figures"
METRICS_DIR: Path = RESULTS_DIR / "metrics"
MODELS_DIR: Path = RESULTS_DIR / "models"
APP_DIR: Path = PROJECT_ROOT / "app"

IMAGE_SIZE: tuple[int, int] = (256, 256)
SEED: int = 42
HF_DATASET_ID: str = "Project-AgML/fresh_rotten_fruit_classification"
