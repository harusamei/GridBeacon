"""9.4.1 标准煤量反平衡法。按公式 (138)"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ReverseStandardCoalQuantity(BaseIndicator):
    indicator_id = "integrated.reverse_standard_coal"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []

        if self.sum_Q1 < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="sum_Q1 不可为负值"))

        if self.eta_g <= Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="eta_g 必须大于 0"))
        elif self.eta_g > Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="eta_g 不可超过 100%"))

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = Decimal("100000") * self.sum_Q1 / (Decimal("29271") * self.eta_g)
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "t"
        self.output.description = "标准煤量"
        return self.output


__all__ = ["ReverseStandardCoalQuantity"]
