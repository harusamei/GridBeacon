"""3.19 入厂煤与入炉煤水分差。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class IncomingMoistureDiff(BaseIndicator):
    """计算入厂煤与入炉煤收到基全水分差。"""

    indicator_id = "fuel.incoming_moisture_diff"

    def calculate_moisture_difference(self) -> Decimal:
        """按公式（23）计算：ΔM = Mrc - Mrl。"""

        if not isinstance(self.Mrc, Decimal) or not isinstance(self.Mrl, Decimal):
            return Decimal("NaN")
        if self.Mrc < Decimal("0") or self.Mrl < Decimal("0"):
            return Decimal("NaN")
        if self.Mrc > Decimal("100") or self.Mrl > Decimal("100"):
            return Decimal("NaN")
        return self.Mrc - self.Mrl

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查入厂煤和入炉煤水分应在 0～100 之间。"""
        issues = []
        for name in ("Mrc", "Mrl"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
            if isinstance(value, Decimal) and value > Decimal("100"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 须在 0～100 之间"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()

        value = self.calculate_moisture_difference()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "入厂煤与入炉煤水分差"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["IncomingMoistureDiff"]
