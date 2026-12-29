"""4.15.2.1 锅炉热效率（热损失法）。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BoilerEfficiencyReverse1(BaseIndicator):
    """按公式（34）计算热损失法锅炉热效率。"""

    indicator_id = "boiler.efficiency2"

    def calculate_efficiency(self) -> Decimal:
        values = (self.q2, self.q3, self.q4, self.q5, self.q6)
        if not all(isinstance(value, Decimal) for value in values):
            return Decimal("NaN")
        if any(value.is_nan() or value < Decimal("0") for value in values):
            return Decimal("NaN")
        return Decimal("100") - sum(values, Decimal("0"))

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("q2", "q3", "q4", "q5", "q6"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_efficiency()
        self.output.unit = "%"
        self.output.description = "锅炉热效率（热损失法）"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BoilerEfficiencyReverse1"]
