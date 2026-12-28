"""兼容导出：9.5 供电煤耗指标。"""

from .supply_coal_consumption import SupplyCoalConsumption
from .comprehensive_supply_coal import ComprehensiveSupplyCoal

__all__ = [
    "SupplyCoalConsumption",
    "ComprehensiveSupplyCoal",
]
