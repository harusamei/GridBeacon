"""3.6 燃料盈吨量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GainQuantityAnd1(BaseIndicator):
    indicator_id = "fuel.gain_quantity_and_1"

    def calculate_gain_quantity(self) -> Decimal:
        """按公式（9）计算：Byd = max(Bjj - Bhp, 0)。"""
        if not isinstance(self.Bjj, Decimal) or not isinstance(self.Bhp, Decimal):
            return Decimal("NaN")
        if self.Bjj < Decimal("0") or self.Bhp < Decimal("0"):
            return Decimal("NaN")
        gain = self.Bjj - self.Bhp
        return gain if gain > Decimal("0") else Decimal("0")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Bjj", "Bhp"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_gain_quantity()
        self.output.unit = "t"
        self.output.description = "燃料盈吨量"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["GainQuantityAnd1"]
