"""6.12.5 汽轮发电机组热效率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ThermalEfficiency(BaseIndicator):
    indicator_id = "turbine.thermal_efficiency"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []

        if self.q < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="热耗率 q 不可为负值"))
        if self.q == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="热耗率 q 不可为零"))

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = Decimal("3600") / self.q * Decimal("100")

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "汽轮发电机组热效率"
        return self.output


__all__ = ["ThermalEfficiency"]
