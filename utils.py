from datetime import datetime


def format_currency(value: float) -> str:
    """Format a float as a currency string."""
    return f"${value:,.2f}"


def format_datetime(ts: str | None) -> str:
    """Nicely format an ISO timestamp string."""
    if not ts:
        return "N/A"
    try:
        dt = datetime.fromisoformat(ts)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return ts

