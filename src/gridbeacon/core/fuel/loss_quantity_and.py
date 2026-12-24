"""3.7 燃料亏吨量、亏吨率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class LossQuantityAnd(BaseIndicator):
    """计算燃料亏吨量和亏吨率。"""

    indicator_id = "fuel.loss_quantity_and"

    def calculate_loss_quantity(self) -> Decimal:
        """按公式（11）计算：Bkd = Bjj - Bhp × (1 - Lys)。"""

        if not isinstance(self.Bjj, Decimal) or not isinstance(self.Bhp, Decimal) or not isinstance(self.Lys, Decimal):
            return Decimal("NaN")
        if self.Bjj < Decimal("0") or self.Bhp < Decimal("0") or self.Lys < Decimal("0"):
            return Decimal("NaN")
        loss = self.Bjj - self.Bhp * (Decimal("1") - self.Lys / Decimal("100"))
        return loss if loss > Decimal("0") else Decimal("0")

    def calculate_loss_rate(self) -> Decimal:
        """按公式（12）计算亏吨率：Lkd = Bkd / Bjj × 100。"""

        if not isinstance(self.Bjj, Decimal) or self.Bjj == Decimal("0"):
            return Decimal("NaN")
        loss = self.calculate_loss_quantity()
        if loss.is_nan():
            return Decimal("NaN")
        return loss / self.Bjj * Decimal("100")

    def _calculate(self) -> CalculationResult:
        issues = []
        for name in ("Bjj", "Bhp", "Lys"):
            value = getattr(self, name)
            if value is not None and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bjj, Decimal) and self.Bjj == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料检斤量 Bjj 不可为零"))

        value = self.calculate_loss_quantity()
        self.output.unit = "t"
        self.output.description = "燃料亏吨量"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.value = value
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["LossQuantityAnd"]
