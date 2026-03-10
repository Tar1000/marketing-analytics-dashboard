from pathlib import Path
from src.data_loader import load_marketing_data

def test_load_marketing_data():
    df = load_marketing_data(Path("data/raw/marketing_data.csv"))
    assert not df.empty
    assert "campaign_name" in df.columns
