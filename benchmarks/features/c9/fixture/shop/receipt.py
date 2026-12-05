from shop.money import parse_price


def receipt_line(name: str, price: str) -> str:
    return f"{name}: {parse_price(price):.2f}"
