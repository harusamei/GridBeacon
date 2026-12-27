"""7.2.4 电动给水泵耗电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class MotorFeedPumpRate(BaseIndicator):
    indicator_id = "turbine_aux.motor_fp_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Wdb < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="电动给水泵耗电量 Wdb 不可为负值"))
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组发电量 Wf 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="机组发电量 Wf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Wdb / self.Wf * Decimal("100")

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "电动给水泵耗电率"
        return self.output


__all__ = ["MotorFeedPumpRate"]
