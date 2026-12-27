"""3.16 燃料亏卡索赔率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CardClaim(BaseIndicator):
    """计算实际索回质价不符金额占应索回金额的百分比。"""

    indicator_id = "fuel.card_claim"

    def calculate_card_claim_rate(self) -> Decimal:
        """按公式（20）计算：Lks = Jsk / Jyk × 100。"""

        if not isinstance(self.Jsk, Decimal) or not isinstance(self.Jyk, Decimal):
            return Decimal("NaN")
        if self.Jsk < Decimal("0") or self.Jyk <= Decimal("0"):
            return Decimal("NaN")
        return self.Jsk / self.Jyk * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查实际索回和应索回金额边界。"""
        issues = []
        for name in ("Jsk", "Jyk"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Jyk, Decimal) and self.Jyk == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="应索回金额 Jyk 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()

        value = self.calculate_card_claim_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "燃料亏卡索赔率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["CardClaim"]
