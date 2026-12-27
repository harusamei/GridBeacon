"""8.4.4 联合循环投入率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CCAvailability(BaseIndicator):
    indicator_id = "combined_cycle.cc_availability"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Thr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="余热锅炉运行时间 Thr 不可为负值"))
        if self.Tgt < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃气轮机运行时间 Tgt 不可为负值"))
        if self.Tgt == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃气轮机运行时间 Tgt 不可为零"))
        if self.Thr > self.Tgt:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="余热锅炉运行时间不得大于燃气轮机运行时间"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Thr / self.Tgt * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "联合循环投入率"
        return self.output


__all__ = ["CCAvailability"]
