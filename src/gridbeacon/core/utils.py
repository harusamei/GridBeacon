"""GridBeacon 核心公共工具函数。"""

from decimal import Decimal

__all__ = ["normalize_decimal_values"]


def normalize_decimal_values(value: object) -> tuple[Decimal, ...] | None:
    """将单个 Decimal 或非空 Decimal 元组统一转换为 Decimal 元组。"""

    if isinstance(value, Decimal):
        return (value,)
    if isinstance(value, tuple) and value:
        if all(isinstance(item, Decimal) for item in value):
            return value
    return None
