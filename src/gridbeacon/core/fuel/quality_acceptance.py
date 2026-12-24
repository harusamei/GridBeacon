"""3.13 煤质合格率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class QualityAcceptance(BaseIndicator):
    """计算煤质合格煤量占燃料检质量的百分比。"""

    indicator_id = "fuel.quality_acceptance"

    def calculate_quality_acceptance_rate(self) -> Decimal:
        """按公式（17）计算：Lhg = Bhg / Bjz × 100。"""

        if not isinstance(self.Bhg, Decimal) or not isinstance(self.Bjz, Decimal):
            return Decimal("NaN")
        if self.Bhg < Decimal("0") or self.Bjz <= Decimal("0"):
            return Decimal("NaN")
        return self.Bhg / self.Bjz * Decimal("100")

    def _calculate(self) -> CalculationResult:
        issues = []
        for name in ("Bhg", "Bjz"):
            value = getattr(self, name)
            if value is not None and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bjz, Decimal) and self.Bjz == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料检质量 Bjz 不可为零"))

        value = self.calculate_quality_acceptance_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "煤质合格率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["QualityAcceptance"]
