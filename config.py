"""Central configuration for AgroAI.

Every path, threshold and model-layer name used by more than one file lives
here, so the training script, the predictor, Grad-CAM and the UI always agree.
"""
from __future__ import annotations

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

try:  # .env is optional – the app works without it
    from dotenv import load_dotenv

    load_dotenv(BASE_DIR / ".env")
except ImportError:  # pragma: no cover
    pass

# ----------------------------------------------------------------------------
# Paths
# ----------------------------------------------------------------------------
DATA_DIR = BASE_DIR / "data"
DATASET_DIR = DATA_DIR / "PlantVillage"  # prepare_dataset.py puts images here
ARTIFACTS_DIR = BASE_DIR / "models" / "artifacts"
MODEL_PATH = ARTIFACTS_DIR / "agroai_model.keras"
CLASS_NAMES_PATH = ARTIFACTS_DIR / "class_names.json"
EVAL_REPORT_PATH = ARTIFACTS_DIR / "evaluation_report.json"
TRAINING_HISTORY_PATH = ARTIFACTS_DIR / "training_history.json"
CONFUSION_MATRIX_PNG = ARTIFACTS_DIR / "confusion_matrix.png"
TRAINING_CURVES_PNG = ARTIFACTS_DIR / "training_curves.png"
TEST_SPLIT_CSV = ARTIFACTS_DIR / "test_split.csv"
DB_PATH = BASE_DIR / "database" / "agroai.db"
STYLE_PATH = BASE_DIR / "assets" / "style.css"
EXPERT_TREATMENTS_PATH = DATA_DIR / "expert_treatments.json"

# ----------------------------------------------------------------------------
# Model / image settings
# ----------------------------------------------------------------------------
IMG_SIZE = 224
ALLOWED_EXTENSIONS = ["jpg", "jpeg", "png"]
MAX_UPLOAD_MB = 10
RANDOM_SEED = 42

# Names of layers inside the saved Keras model (train_model.py creates them,
# gradcam.py looks them up).
LAYER_RESCALE = "rescale"
LAYER_BASE = "mobilenetv2_base"
LAYER_GAP = "gap"
LAYER_DROPOUT = "dropout"
LAYER_OUTPUT = "predictions"

# ----------------------------------------------------------------------------
# Safety thresholds for "unclear / unsupported image" handling
# ----------------------------------------------------------------------------
CONFIDENCE_THRESHOLD = 0.60   # below this the app refuses to name a disease
CROP_MASS_MIN = 0.25          # if the AI gives the selected crop less than this share, warn about a crop mismatch
MIN_VEGETATION_RATIO = 0.08   # share of leaf-coloured pixels needed to try a prediction
BLUR_THRESHOLD = 60.0         # Laplacian variance below this = blurry warning
MIN_IMAGE_SIDE = 96           # pixels
DARK_THRESHOLD = 40           # mean brightness (0-255)
BRIGHT_THRESHOLD = 225

# ----------------------------------------------------------------------------
# Optional Gemini integration (chatbot). The app works without a key.
# ----------------------------------------------------------------------------
def get_gemini_key() -> str:
    return os.getenv("GEMINI_API_KEY", "").strip()


def get_gemini_model() -> str:
    return os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()


# ----------------------------------------------------------------------------
# Project information shown on the About page (edit in .env)
# ----------------------------------------------------------------------------
APP_NAME = "AgroAI"
APP_TAGLINE = "AI-Based Smart Crop Disease Detection and Advisory System"
PROJECT_AUTHOR = os.getenv("PROJECT_AUTHOR", "B.Tech CSE (AI & ML) Student")
PROJECT_GUIDE = os.getenv("PROJECT_GUIDE", "Project Guide")
PROJECT_INSTITUTE = os.getenv("PROJECT_INSTITUTE", "Your Institute")


def ensure_dirs() -> None:
    """Create folders the app writes to."""
    for folder in (DATA_DIR, ARTIFACTS_DIR, DB_PATH.parent):
        folder.mkdir(parents=True, exist_ok=True)
