"""3.4 燃料检斤量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class Weighing1(BaseIndicator):
    """计算燃料检斤量。"""

    indicator_id = "fuel.weighing_1"

    def calculate_weighing_quantity(self) -> Decimal:
        """按公式（5）计算：Bjj = Bgh + Bjc。"""
        if not isinstance(self.Bgh, Decimal) or not isinstance(self.Bjc, Decimal):
            return Decimal("NaN")
        if self.Bgh < Decimal("0") or self.Bjc < Decimal("0"):
            return Decimal("NaN")
        return self.Bgh + self.Bjc

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Bgh", "Bjc"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_weighing_quantity()
        self.output.unit = "t"
        self.output.description = "燃料检斤量"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["Weighing1"]
