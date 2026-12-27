"""7.2.3 电动给水泵单耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class MotorFeedPumpUnit(BaseIndicator):
    indicator_id = "turbine_aux.motor_fp_unit"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Wdb < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="电动给水泵耗电量 Wdb 不可为负值"))
        if self.Ddb < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="出口流量累计值 Ddb 不可为负值"))
        if self.Ddb == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="出口流量累计值 Ddb 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Wdb / self.Ddb

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kW·h/t"
        self.output.description = "电动给水泵单耗"
        return self.output


__all__ = ["MotorFeedPumpUnit"]
