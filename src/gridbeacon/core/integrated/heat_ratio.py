"""9.1.2 供热比。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatRatio(BaseIndicator):
    indicator_id = "integrated.heat_ratio"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Qgr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="供热量 Qgr 不可为负值"))
        if self.Qsr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽轮机热耗量 Qsr 不可为负值"))
        if self.Qsr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="汽轮机热耗量 Qsr 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Qgr / self.Qsr * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "供热比"
        return self.output


__all__ = ["HeatRatio"]
