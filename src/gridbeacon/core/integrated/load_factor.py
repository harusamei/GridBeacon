"""9.6 负荷系数。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class LoadFactor(BaseIndicator):
    indicator_id = "integrated.load_factor"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Ppj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组平均负荷 Ppj 不可为负值"))
        if self.Pe < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组额定容量 Pe 不可为负值"))
        if self.Pe == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="机组额定容量 Pe 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Ppj / self.Pe
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "MW/MW"
        self.output.description = "负荷系数"
        return self.output


__all__ = ["LoadFactor"]
