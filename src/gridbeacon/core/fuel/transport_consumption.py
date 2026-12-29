"""兼容导出：3.20 输煤（油）单耗、输煤（油）耗电率。"""

from .transport_consumption_1 import TransportConsumption1
from .transport_consumption_2 import TransportConsumption2

__all__ = ["TransportConsumption1", "TransportConsumption2"]
