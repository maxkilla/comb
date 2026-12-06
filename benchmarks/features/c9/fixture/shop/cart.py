from decimal import Decimal

from shop.money import parse_price


def cart_total(prices: list[str]) -> Decimal:
    return sum((parse_price(p) for p in prices), Decimal("0"))
