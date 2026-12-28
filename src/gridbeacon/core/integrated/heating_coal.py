"""9.4.3 供热煤耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatingCoalConsumption(BaseIndicator):
    indicator_id = "integrated.heating_coal"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Bb", "alpha", "Qr"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        if self.alpha > Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="供热标准煤量分配系数 alpha 不可超过 100%"))
        if self.Qr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="供热量 Qr 不可为零"))
        return tuple(issues)

    def calculate_heating_coal_consumption(self) -> Decimal:
        """公式（141）：b_r = B_b × alpha / ΣQ_gr × 10。"""
        return self.Bb * self.alpha / self.Qr * Decimal("10")

    def _calculate(self) -> CalculationResult:
        value = self.calculate_heating_coal_consumption()
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "g/GJ"
        self.output.description = "供热标准煤耗"
        return self.output


__all__ = ["HeatingCoalConsumption"]
