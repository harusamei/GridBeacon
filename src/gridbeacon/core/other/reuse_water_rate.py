"""10.10.2 水的重复利用率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ReuseWaterRate(BaseIndicator):
    indicator_id = "other.reuse_water_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Dcf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="重复利用水量 Dcf 不可为负值"))
        if self.Dzs < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="电厂总用水量 Dzs 不可为负值"))
        if self.Dzs == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="电厂总用水量 Dzs 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Dcf / self.Dzs * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "水的重复利用率"
        return self.output


__all__ = ["ReuseWaterRate"]
