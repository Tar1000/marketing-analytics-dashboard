from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = BASE_DIR / os.getenv("DATA_FILE", "data/raw/marketing_data.csv")
PROCESSED_DATA_PATH = BASE_DIR / "data/processed/cleaned_marketing_data.csv"
TARGETS_DATA_PATH = BASE_DIR / "data/external/campaign_targets.csv"
APP_TITLE = "Marketing Analytics Dashboard"
APP_ICON = "📈"
DEFAULT_PAGE_LAYOUT = "wide"
