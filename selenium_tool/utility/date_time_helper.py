from datetime import datetime
from zoneinfo import ZoneInfo



def get_current_bangkok_time() -> datetime:
    bangkok_time = datetime.now(ZoneInfo("Asia/Bangkok"))
    return bangkok_time


def price_extract_to_float(price_str: str) -> float:
    if not price_str:
        return 0.0

    # Strip leading non-alphanumeric characters
    while price_str and not price_str[0].isalnum():
        price_str = price_str[1:]

    # Remove commas
    price_str = price_str.replace(",", "")

    # Keep only digits and dot
    cleaned_price = ''.join(c for c in price_str if c.isdigit() or c == '.')

    try:
        return float(cleaned_price)
    except ValueError:
        return 0.0