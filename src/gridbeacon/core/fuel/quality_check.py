"""3.11 燃料检质率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class QualityCheck(BaseIndicator):
    """计算燃料检质量占燃料收入量的百分比。"""

    indicator_id = "fuel.quality_check"

    def calculate_quality_check_rate(self) -> Decimal:
        """按公式（15）计算：Ljz = Bjz / Bsr × 100。"""

        if not isinstance(self.Bjz, Decimal) or not isinstance(self.Bsr, Decimal):
            return Decimal("NaN")
        if self.Bjz < Decimal("0") or self.Bsr <= Decimal("0"):
            return Decimal("NaN")
        return self.Bjz / self.Bsr * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查检质量和收入量边界。"""
        issues = []
        for name in ("Bjz", "Bsr"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bsr, Decimal) and self.Bsr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料收入量 Bsr 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()

        value = self.calculate_quality_check_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "燃料检质率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["QualityCheck"]
