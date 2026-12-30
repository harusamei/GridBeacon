"""兼容导出：8.2.12 余热锅炉热效率指标。"""

from .hrsg_efficiency import HRSGEfficiency
from .hrsg_efficiency_approx import HRSGEfficiencyApprox

__all__ = ["HRSGEfficiency", "HRSGEfficiencyApprox"]
