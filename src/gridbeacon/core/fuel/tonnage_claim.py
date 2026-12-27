"""3.15 燃料亏吨索赔率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class TonnageClaim(BaseIndicator):
    """计算实际索回亏吨量占全部亏吨量的百分比。"""

    indicator_id = "fuel.tonnage_claim"

    def calculate_tonnage_claim_rate(self) -> Decimal:
        """按公式（19）计算：Lds = Bds / Bkd × 100。"""

        if not isinstance(self.Bds, Decimal) or not isinstance(self.Bkd, Decimal):
            return Decimal("NaN")
        if self.Bds < Decimal("0") or self.Bkd <= Decimal("0"):
            return Decimal("NaN")
        return self.Bds / self.Bkd * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查索赔亏吨量和全部亏吨量边界。"""
        issues = []
        for name in ("Bds", "Bkd"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bkd, Decimal) and self.Bkd == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="全部亏吨量 Bkd 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()

        value = self.calculate_tonnage_claim_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "燃料亏吨索赔率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["TonnageClaim"]
