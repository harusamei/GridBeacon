"""4.13 飞灰含碳量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FlyAshCarbon(BaseIndicator):
    indicator_id = "boiler.fly_ash_carbon"

    def calculate_fly_ash_carbon(self) -> Decimal:
        value = getattr(self, "Cfh", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _calculate(self) -> CalculationResult:
        value = self.calculate_fly_ash_carbon()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="飞灰含碳量 Cfh 缺失或无效"),)
        elif value < Decimal("0") or value > Decimal("100"):
            issues = (Issue(category=ErrorCategory.OUT_OF_RANGE, message="飞灰含碳量 Cfh 须在 0～100％ 之间"),)
            value = Decimal("NaN")
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "飞灰含碳量"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["FlyAshCarbon"]
