"""3.4 燃料检斤量、检斤率、过衡率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class Weighing(BaseIndicator):
    """计算燃料检斤量、检斤率和过衡率。"""

    indicator_id = "fuel.weighing"

    def calculate_weighing_quantity(self) -> Decimal:
        """按公式（5）计算检斤量：Bjj = Bgh + Bjc。"""

        if not isinstance(self.Bgh, Decimal) or not isinstance(self.Bjc, Decimal):
            return Decimal("NaN")
        if self.Bgh < Decimal("0") or self.Bjc < Decimal("0"):
            return Decimal("NaN")
        return self.Bgh + self.Bjc

    def calculate_weighing_rate(self) -> Decimal:
        """按公式（6）计算检斤率：Ljj = Bjj / Bsr × 100。"""

        if not isinstance(self.Bsr, Decimal) or self.Bsr == Decimal("0"):
            return Decimal("NaN")
        quantity = self.calculate_weighing_quantity()
        if quantity.is_nan():
            return Decimal("NaN")
        return quantity / self.Bsr * Decimal("100")

    def calculate_over_weight_rate(self) -> Decimal:
        """按公式（7）计算过衡率：Lgh = Bgh / Bsr × 100。"""

        if not isinstance(self.Bgh, Decimal) or not isinstance(self.Bsr, Decimal):
            return Decimal("NaN")
        if self.Bsr == Decimal("0"):
            return Decimal("NaN")
        if self.Bgh < Decimal("0") or self.Bsr < Decimal("0"):
            return Decimal("NaN")
        return self.Bgh / self.Bsr * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查检斤量输入及分母边界。"""
        issues = []
        for name in ("Bgh", "Bjc", "Bsr"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bsr, Decimal) and self.Bsr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料收入量 Bsr 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = self.calculate_weighing_quantity()
        self.output.unit = "t"
        self.output.description = "燃料检斤量"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.value = value
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["Weighing"]
