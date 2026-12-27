"""3.21 燃煤机械采样装置投入率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class SamplingUtilization(BaseIndicator):
    """计算机械采样投入时间占输煤皮带运行小时的百分比。"""

    indicator_id = "fuel.sampling_utilization"

    def calculate_sampling_utilization_rate(self) -> Decimal:
        """按公式（26）计算：Ljc = Tjc / Tpl × 100。"""

        if not isinstance(self.Tjc, Decimal) or not isinstance(self.Tpl, Decimal):
            return Decimal("NaN")
        if self.Tjc < Decimal("0") or self.Tpl <= Decimal("0"):
            return Decimal("NaN")
        return self.Tjc / self.Tpl * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查采样投入时间及皮带运行小时边界。"""
        issues = []
        for name in ("Tjc", "Tpl"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Tpl, Decimal) and self.Tpl == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="输煤皮带运行小时 Tpl 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()

        value = self.calculate_sampling_utilization_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "燃煤机械采样装置投入率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["SamplingUtilization"]
