"""6.12.1 机组平均负荷。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class AverageLoad(BaseIndicator):
    indicator_id = "turbine.average_load"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组发电量 Wf 不可为负值"))
        if self.h < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="运行小时 h 不可为负值"))
        if self.h == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="运行小时 h 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Wf / self.h

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kW"
        self.output.description = "机组平均负荷"
        return self.output


UnitAverageLoad = AverageLoad

__all__ = ["AverageLoad", "UnitAverageLoad"]
