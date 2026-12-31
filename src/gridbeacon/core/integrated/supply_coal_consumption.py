"""9.5.1 供电煤耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class SupplyCoalConsumption(BaseIndicator):
    indicator_id = "integrated.supply_coal_consumption"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.bf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电标准煤耗 bf 不可为负值"))
        if self.Lfcy < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电厂用电率 Lfcy 不可为负值"))
        if self.Lfcy >= Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="发电厂用电率 Lfcy 不可大于或等于 100%"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.bf / (Decimal("1") - self.Lfcy / Decimal("100"))
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "g/(kW·h)"
        self.output.description = "供电煤耗"
        return self.output


__all__ = ["SupplyCoalConsumption"]
