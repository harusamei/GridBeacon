"""9.1.3 热电比。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatPowerRatio(BaseIndicator):
    indicator_id = "integrated.heat_power_ratio"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Qgr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="供热量 Qgr 不可为负值"))
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电量 Wf 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="发电量 Wf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Qgr / self.Wf
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "GJ/(MW·h)"
        self.output.description = "热电比"
        return self.output


__all__ = ["HeatPowerRatio"]
