"""9.1.1a 直接供热量。使用公式（125）计算。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatingQuantityA(BaseIndicator):
    indicator_id = "integrated.heating_quantity_a"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Di", "Dj", "Dk"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        for name in ("hi", "hj", "hk"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        heat_kj = (
            self.Di * self.hi
            - self.Dj * self.hj
            - self.Dk * self.hk
        )
        value = heat_kj / Decimal("1000000")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "GJ"
        self.output.description = "直接供热量"
        return self.output


__all__ = ["HeatingQuantityA"]
