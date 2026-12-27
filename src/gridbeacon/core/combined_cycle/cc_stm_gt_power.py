"""8.4.2 联合循环蒸燃功比。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CCSteamGTPower(BaseIndicator):
    indicator_id = "combined_cycle.cc_stm_gt_power"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Pqj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽轮机功率 Pqj 不可为负值"))
        if self.Prj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃气轮机功率 Prj 不可为负值"))
        if self.Prj == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃气轮机功率 Prj 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Pqj / self.Prj * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "联合循环蒸燃功比"
        return self.output


__all__ = ["CCSteamGTPower"]
