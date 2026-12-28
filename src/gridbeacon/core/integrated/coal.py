"""兼容导出：9.4 发电、供热煤耗指标。"""

from .standard_coal import StandardCoalQuantity
from .generation_coal import GenerationCoalConsumption
from .heating_coal import HeatingCoalConsumption

__all__ = [
    "StandardCoalQuantity",
    "GenerationCoalConsumption",
    "HeatingCoalConsumption",
]
