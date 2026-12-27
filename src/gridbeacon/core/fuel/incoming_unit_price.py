"""3.17 入厂标煤单价。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class IncomingUnitPrice(BaseIndicator):
    """计算入厂标准煤单价。"""

    indicator_id = "fuel.incoming_unit_price"

    def calculate_incoming_unit_price(self) -> Decimal:
        """按公式（21）计算：Rrc = (Km + Ky + Kz) / Bb。"""

        if not all(isinstance(getattr(self, name), Decimal) for name in ("Km", "Ky", "Kz", "Bb")):
            return Decimal("NaN")
        if any(getattr(self, name) < Decimal("0") for name in ("Km", "Ky", "Kz")):
            return Decimal("NaN")
        if self.Bb <= Decimal("0"):
            return Decimal("NaN")
        return (self.Km + self.Ky + self.Kz) / self.Bb

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查费用和标准煤量边界。"""
        issues = []
        for name in ("Km", "Ky", "Kz", "Bb"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bb, Decimal) and self.Bb == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="入厂标准煤量 Bb 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()

        value = self.calculate_incoming_unit_price()
        self.output.value = value
        self.output.unit = "元/t标煤"
        self.output.description = "入厂标煤单价"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["IncomingUnitPrice"]
