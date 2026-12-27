"""兼容导出：6.12.3 再热与非再热机组热耗量指标。"""

from .reheat_heat_consumption import ReheatHeatConsumption
from .non_reheat_heat_consumption import NonReheatHeatConsumption

__all__ = [
    "ReheatHeatConsumption",
    "NonReheatHeatConsumption",
]
