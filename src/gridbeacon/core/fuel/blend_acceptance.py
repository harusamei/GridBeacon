"""3.14 配煤合格率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BlendAcceptance(BaseIndicator):
    """计算配煤合格煤量占入炉煤量的百分比。"""

    indicator_id = "fuel.blend_acceptance"

    def calculate_blend_acceptance_rate(self) -> Decimal:
        """按公式（18）计算：Lpm = Bpm / Brl × 100。"""

        if not isinstance(self.Bpm, Decimal) or not isinstance(self.Brl, Decimal):
            return Decimal("NaN")
        if self.Bpm < Decimal("0") or self.Brl <= Decimal("0"):
            return Decimal("NaN")
        return self.Bpm / self.Brl * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查配煤合格量和入炉煤量边界。"""
        issues = []
        for name in ("Bpm", "Brl"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Brl, Decimal) and self.Brl == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="入炉煤量 Brl 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()

        value = self.calculate_blend_acceptance_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "配煤合格率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["BlendAcceptance"]
