from config.constants import REQUIRED_COLUMNS

def validate_required_columns(columns) -> list[str]:
    missing = [col for col in REQUIRED_COLUMNS if col not in list(columns)]
    return missing
