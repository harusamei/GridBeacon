"""8.4.1 燃气—蒸汽联合循环功率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CCPower(BaseIndicator):
    indicator_id = "combined_cycle.cc_power"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Prj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃气轮机功率 Prj 不可为负值"))
        if self.Pqj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽轮机功率 Pqj 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Prj + self.Pqj * Decimal("1000")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kW"
        self.output.description = "燃气—蒸汽联合循环功率"
        return self.output


__all__ = ["CCPower"]
