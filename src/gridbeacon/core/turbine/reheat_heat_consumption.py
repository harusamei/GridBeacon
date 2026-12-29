"""6.12.3a 再热机组热耗量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ._heat_performance_common import (
    calculate_main_steam_flow,
    calculate_reheat_steam_flow,
)


class ReheatHeatConsumption(BaseIndicator):
    """按公式（76）、（78）、（79）计算再热机组热耗量。"""

    indicator_id = "turbine.reheat_heat_consumption"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        names = (
            "Dgs", "hgs", "hzq", "Dbl", "Dml", "Dsl", "Dgj", "hgj",
            "Dlzr", "hlzr", "hzr", "Dzj", "hzj", "Dgl", "Dgn", "Dhe",
            "Dx", "Dzqt",
        )
        for name in names:
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))

        dzq = calculate_main_steam_flow(
            self.Dgs, self.Dbl, self.Dml, self.Dsl, self.Dgj
        )
        if dzq < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="按公式（78）计算得到的 Dzq 不可为负值"))

        dzr = calculate_reheat_steam_flow(
            dzq, self.Dgl, self.Dgn, self.Dhe, self.Dx, self.Dzj, self.Dzqt
        )
        if dzr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="按公式（79）计算得到的 Dzr 不可为负值"))

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        dzq = calculate_main_steam_flow(
            self.Dgs, self.Dbl, self.Dml, self.Dsl, self.Dgj
        )
        dzr = calculate_reheat_steam_flow(
            dzq, self.Dgl, self.Dgn, self.Dhe, self.Dx, self.Dzj, self.Dzqt
        )
        value = (
            dzq * self.hzq
            - self.Dgs * self.hgs
            + dzr * self.hzr
            - self.Dlzr * self.hlzr
            - self.Dgj * self.hgj
            - self.Dzj * self.hzj
        )

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kJ/h"
        self.output.description = "再热机组热耗量"
        return self.output

    def notes(self) -> tuple[str, ...]:
        return (
            "一般来说，“原因不明”的泄漏量不应超过额定负荷下主蒸汽流量0.5％。可按GB/T 8117执行。"
        )

__all__ = ["ReheatHeatConsumption"]
