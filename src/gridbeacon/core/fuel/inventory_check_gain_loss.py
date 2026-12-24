"""3.10 燃料盘点盈亏量。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class InventoryCheckGainLoss(BaseIndicator):
    """计算燃料盘点库存量与帐面库存量的盈亏差。"""

    indicator_id = "fuel.inventory_check_gain_loss"

    def calculate_gain_loss_quantity(self) -> Decimal:
        """按公式（14）计算：Byk = Bpd - Bkc。正值为盈，负值为亏。"""

        if not isinstance(self.Bpd, Decimal) or not isinstance(self.Bkc, Decimal):
            return Decimal("NaN")
        if self.Bpd < Decimal("0") or self.Bkc < Decimal("0"):
            return Decimal("NaN")
        return self.Bpd - self.Bkc

    def _calculate(self) -> CalculationResult:
        issues = []
        for name in ("Bpd", "Bkc"):
            value = getattr(self, name)
            if value is not None and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))

        value = self.calculate_gain_loss_quantity()
        self.output.unit = "t"
        self.output.description = "燃料盘点盈亏量"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.value = value
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["InventoryCheckGainLoss"]
