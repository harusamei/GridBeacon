"""3.8 煤场存损率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CoalYardStorageLoss(BaseIndicator):
    """计算煤场存损数量占实际库存燃煤量的百分比。"""

    indicator_id = "fuel.coal_yard_storage_loss"

    def calculate_storage_loss_rate(self) -> Decimal:
        """按公式（13）计算：Lcs = Bcs / Bkc × 100。"""

        if not isinstance(self.Bcs, Decimal) or not isinstance(self.Bkc, Decimal):
            return Decimal("NaN")
        if self.Bcs < Decimal("0") or self.Bkc <= Decimal("0"):
            return Decimal("NaN")
        return self.Bcs / self.Bkc * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查存损量及实际库存量分母边界。"""
        issues = []
        if isinstance(self.Bcs, Decimal) and self.Bcs < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃煤存损数量 Bcs 不可为负值"))
        if isinstance(self.Bkc, Decimal) and self.Bkc == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="实际库存燃煤量 Bkc 不可为零"))
        elif isinstance(self.Bkc, Decimal) and self.Bkc < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="实际库存燃煤量 Bkc 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = self.calculate_storage_loss_rate()
        self.output.unit = "%"
        self.output.description = "煤场存损率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.value = value
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["CoalYardStorageLoss"]
