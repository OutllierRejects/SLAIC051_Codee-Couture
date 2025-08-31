from decimal import Decimal, ROUND_HALF_UP

LKR = "LKR"

def lkr(amount: float | int | str) -> str:
    d = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"{LKR} {d}"
