"""9.1.1b 间接供热量。使用公式（126） 计算。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatingQuantityB(BaseIndicator):
    indicator_id = "integrated.heating_quantity_b"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Di", "Dj", "Dk"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        for name in ("hi", "hj", "hk"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        if self.eta_rw < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="热网加热器效率 eta_rw 不可为负值"))
        if self.eta_rw == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="热网加热器效率 eta_rw 不可为零"))
        if self.eta_rw > Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="热网加热器效率 eta_rw 不可超过 100%"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        heat_kj = (self.Di * self.hi - self.Dj * self.hj - self.Dk * self.hk) / self.eta_rw
        value = heat_kj / Decimal("1000000")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "GJ"
        self.output.description = "间接供热量"
        return self.output


__all__ = ["HeatingQuantityB"]
