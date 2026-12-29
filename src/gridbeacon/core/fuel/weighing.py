"""兼容导出：3.4 燃料检斤量、检斤率、过衡率。"""

from .weighing_1 import Weighing1
from .weighing_2 import Weighing2
from .weighing_3 import Weighing3

__all__ = ["Weighing1", "Weighing2", "Weighing3"]
