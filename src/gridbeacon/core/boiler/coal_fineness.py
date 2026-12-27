"""4.14 煤粉细度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CoalFineness(BaseIndicator):
    indicator_id = "boiler.coal_fineness"

    def calculate_coal_fineness(self) -> Decimal:
        bxm = getattr(self, "Bxm", None)
        bxz = getattr(self, "Bxz", None)
        if not isinstance(bxm, Decimal) or not isinstance(bxz, Decimal):
            return Decimal("NaN")
        if bxm.is_nan() or bxz.is_nan() or bxm < Decimal("0") or bxz <= Decimal("0"):
            return Decimal("NaN")
        if bxm > bxz:
            return Decimal("NaN")
        return bxm / bxz * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查筛分质量、分母及筛上量不得超过总量。"""
        issues = []
        bxm = getattr(self, "Bxm", None)
        bxz = getattr(self, "Bxz", None)
        if isinstance(bxm, Decimal) and bxm < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="筛上煤粉质量 Bxm 不可为负值"))
        if isinstance(bxz, Decimal) and bxz == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="煤粉筛分总质量 Bxz 不可为零"))
        elif isinstance(bxz, Decimal) and bxz < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="煤粉筛分总质量 Bxz 不可为负值"))
        if isinstance(bxm, Decimal) and isinstance(bxz, Decimal) and bxm > bxz:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="筛上煤粉质量 Bxm 不得大于筛分总质量 Bxz"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = self.calculate_coal_fineness()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "煤粉细度"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["CoalFineness"]
