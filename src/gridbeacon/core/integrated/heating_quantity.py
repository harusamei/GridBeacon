"""9.1.1 供热量。使用公式（124）计算。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatingQuantity(BaseIndicator):
    indicator_id = "integrated.heating_quantity"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Qgr1 < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="直接供热量 Qgr1 不可为负值"))
        if self.Qgr2 < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="间接供热量 Qgr2 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Qgr1 + self.Qgr2
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "GJ"
        self.output.description = "供热量"
        return self.output


__all__ = ["HeatingQuantity"]
