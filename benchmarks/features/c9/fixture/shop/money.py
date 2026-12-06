from decimal import Decimal


def parse_price(text: str) -> Decimal:
    """'$12.50' -> Decimal('12.50')."""
    return Decimal(text.strip().lstrip("$"))
