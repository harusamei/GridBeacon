"""3.6 燃料盈吨量、盈吨率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GainQuantityAnd(BaseIndicator):
    """计算燃料盈吨量和盈吨率。"""

    indicator_id = "fuel.gain_quantity_and"

    def calculate_gain_quantity(self) -> Decimal:
        """按公式（9）计算：Byd = Bjj - Bhp。"""

        if not isinstance(self.Bjj, Decimal) or not isinstance(self.Bhp, Decimal):
            return Decimal("NaN")
        if self.Bjj < Decimal("0") or self.Bhp < Decimal("0"):
            return Decimal("NaN")
        gain = self.Bjj - self.Bhp
        return gain if gain > Decimal("0") else Decimal("0")

    def calculate_gain_rate(self) -> Decimal:
        """按公式（10）计算盈吨率：Lyd = Byd / Bjj × 100。"""

        if not isinstance(self.Bjj, Decimal) or self.Bjj == Decimal("0"):
            return Decimal("NaN")
        gain = self.calculate_gain_quantity()
        if gain.is_nan():
            return Decimal("NaN")
        return gain / self.Bjj * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查盈吨量输入及检斤量分母边界。"""
        issues = []
        for name in ("Bjj", "Bhp"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bjj, Decimal) and self.Bjj == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料检斤量 Bjj 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = self.calculate_gain_quantity()
        self.output.unit = "t"
        self.output.description = "燃料盈吨量"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.value = value
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["GainQuantityAnd"]
