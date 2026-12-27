"""3.12 煤炭质级不符率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class QualityMismatch(BaseIndicator):
    """计算煤炭质级不符部分占燃料检质量的百分比。"""

    indicator_id = "fuel.quality_mismatch"

    def calculate_quality_mismatch_rate(self) -> Decimal:
        """按公式（16）计算：Lbf = Bbf / Bjz × 100。"""

        if not isinstance(self.Bbf, Decimal) or not isinstance(self.Bjz, Decimal):
            return Decimal("NaN")
        if self.Bbf < Decimal("0") or self.Bjz <= Decimal("0"):
            return Decimal("NaN")
        return self.Bbf / self.Bjz * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查质级不符煤量和检质量边界。"""
        issues = []
        for name in ("Bbf", "Bjz"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bjz, Decimal) and self.Bjz == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料检质量 Bjz 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = self.calculate_quality_mismatch_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "煤炭质级不符率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["QualityMismatch"]
