from pathlib import Path
import pandas as pd
from config.settings import RAW_DATA_PATH, TARGETS_DATA_PATH
from utils.validators import validate_required_columns

def load_marketing_data(path: str | Path | None = None) -> pd.DataFrame:
    csv_path = Path(path) if path else RAW_DATA_PATH
    df = pd.read_csv(csv_path)
    missing = validate_required_columns(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df

def load_targets_data(path: str | Path | None = None) -> pd.DataFrame:
    csv_path = Path(path) if path else TARGETS_DATA_PATH
    return pd.read_csv(csv_path)
