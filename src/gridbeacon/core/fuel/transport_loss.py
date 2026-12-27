"""3.5 燃料运损率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class TransportLoss(BaseIndicator):
    """计算燃料运输过程中实际损失数量占货票量的百分比。"""

    indicator_id = "fuel.transport_loss"

    def calculate_transport_loss_rate(self) -> Decimal:
        """按公式（8）计算：Lys = Bys / Bhp × 100。"""

        if not isinstance(self.Bys, Decimal) or not isinstance(self.Bhp, Decimal):
            return Decimal("NaN")
        if self.Bys < Decimal("0") or self.Bhp <= Decimal("0"):
            return Decimal("NaN")
        return self.Bys / self.Bhp * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查运损量及货票量分母边界。"""
        issues = []
        if isinstance(self.Bys, Decimal) and self.Bys < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃料运损量 Bys 不可为负值"))
        if isinstance(self.Bhp, Decimal) and self.Bhp == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料货票量 Bhp 不可为零"))
        elif isinstance(self.Bhp, Decimal) and self.Bhp < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃料货票量 Bhp 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = self.calculate_transport_loss_rate()
        self.output.unit = "%"
        self.output.description = "燃料运损率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.value = value
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["TransportLoss"]
