"""3.4 燃料过衡率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class Weighing3(BaseIndicator):
    """计算燃料过衡率。"""

    indicator_id = "fuel.weighing_3"

    def calculate_over_weight_rate(self) -> Decimal:
        """按公式（7）计算：Lgh = Bgh / Bsr × 100。"""
        if not isinstance(self.Bgh, Decimal) or not isinstance(self.Bsr, Decimal):
            return Decimal("NaN")
        if self.Bgh < Decimal("0") or self.Bsr <= Decimal("0"):
            return Decimal("NaN")
        return self.Bgh / self.Bsr * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Bgh", "Bsr"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Bsr, Decimal) and self.Bsr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料收入量 Bsr 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_over_weight_rate()
        self.output.unit = "%"
        self.output.description = "燃料过衡率"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["Weighing3"]
