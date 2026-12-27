"""8.2.11 余热锅炉烟气侧压损。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGPressureDrop(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_pressure_drop"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.pgt_in < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="余热锅炉入口烟气压力不可为负值"))
        if self.pgt_out < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="余热锅炉出口烟气压力不可为负值"))
        if self.pgt_out > self.pgt_in:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="余热锅炉出口烟气压力不得大于入口压力"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.pgt_in - self.pgt_out
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kPa"
        self.output.description = "余热锅炉烟气侧压损"
        return self.output


__all__ = ["HRSGPressureDrop"]
