# main.py
from typing import List


def add_product(order: List[float], price: float) -> None:
    if price < 0:
        raise ValueError("price must be >= 0")
    order.append(price)


def subtotal(order: List[float]) -> float:
    return sum(order)


def apply_coupon(subtotal_value: float, percent: float) -> float:
    if percent < 0 or percent > 100:
        raise ValueError("percent must be in [0, 100]")
    return subtotal_value * (1 - percent / 100.0)


def apply_threshold_discount(subtotal_value: float, threshold: float, percent: float) -> float:
    if subtotal_value >= threshold:
        return apply_coupon(subtotal_value, percent)
    return subtotal_value


def final_price(order: List[float], coupon_percent: float = 0.0, threshold: float = 100.0, threshold_percent: float = 5.0) -> float:
    base = subtotal(order)
    after_coupon = apply_coupon(base, coupon_percent)
    return apply_threshold_discount(after_coupon, threshold, threshold_percent)
