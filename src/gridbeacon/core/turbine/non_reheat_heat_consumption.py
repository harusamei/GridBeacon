"""6.12.3b 非再热机组热耗量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ._heat_performance_common import calculate_main_steam_flow


class NonReheatHeatConsumption(BaseIndicator):
    """按公式（77）、（78）计算非再热机组热耗量。"""

    indicator_id = "turbine.non_reheat_heat_consumption"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        names = (
            "Dgs", "hgs", "hzq", "Dbl", "Dml", "Dsl",
            "Dgj", "hgj",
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

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        dzq = calculate_main_steam_flow(
            self.Dgs, self.Dbl, self.Dml, self.Dsl, self.Dgj
        )
        value = dzq * self.hzq - self.Dgs * self.hgs - self.Dgj * self.hgj

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kJ/h"
        self.output.description = "非再热机组热耗量"
        return self.output


__all__ = ["NonReheatHeatConsumption"]
