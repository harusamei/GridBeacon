"""6.12.4 热耗率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatRate(BaseIndicator):
    indicator_id = "turbine.heat_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []

        if self.Qsr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽轮发电机组热耗量 Qsr 不可为负值"))
        if self.Qgr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组供热量 Qgr 不可为负值"))
        if self.Pqj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="出线端电功率 Pqj 不可为负值"))
        if self.Pqj == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="出线端电功率 Pqj 不可为零"))
        if self.Qsr < self.Qgr:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="机组供热量 Qgr 不可大于热耗量 Qsr"))

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = (self.Qsr - self.Qgr) / self.Pqj

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kJ/(kW·h)"
        self.output.description = "热耗率"
        return self.output


__all__ = ["HeatRate"]
