"""兼容导出：9.4 发电、供热煤耗指标。"""

from .positive_standard_coal import PositiveStandardCoalQuantity
from .reverse_standard_coal import ReverseStandardCoalQuantity
from .generation_coal_a import GenerationCoalConsumptionA
from .generation_coal_b import GenerationCoalConsumptionB
from .heating_coal import HeatingCoalConsumption

__all__ = [
    "PositiveStandardCoalQuantity",
    "ReverseStandardCoalQuantity",
    "GenerationCoalConsumptionA",
    "GenerationCoalConsumptionB",
    "HeatingCoalConsumption",
]
