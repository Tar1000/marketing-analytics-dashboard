def format_currency(value: float, symbol: str = "XAF") -> str:
    return f"{symbol} {value:,.0f}"

def format_number(value: float) -> str:
    return f"{value:,.0f}"

def format_percentage(value: float) -> str:
    return f"{value:.2%}"

def format_ratio(value: float) -> str:
    return f"{value:.2f}x"
