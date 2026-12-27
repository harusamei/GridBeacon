"""3.18 入厂煤与入炉煤热量差。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class IncomingHeatDiff(BaseIndicator):
    """计算入厂煤与入炉煤收到基低位发热量差。"""

    indicator_id = "fuel.incoming_heat_diff"

    def calculate_heat_difference(self) -> Decimal:
        """按公式（22）计算：ΔQ = Qrc - Qrl。"""

        if not isinstance(self.Qrc, Decimal) or not isinstance(self.Qrl, Decimal):
            return Decimal("NaN")
        if self.Qrc < Decimal("0") or self.Qrl < Decimal("0"):
            return Decimal("NaN")
        return self.Qrc - self.Qrl

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查入厂煤和入炉煤发热量不能为负数。"""
        issues = []
        for name in ("Qrc", "Qrl"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = self.calculate_heat_difference()
        self.output.value = value
        self.output.unit = "kJ/kg"
        self.output.description = "入厂煤与入炉煤热量差"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["IncomingHeatDiff"]
