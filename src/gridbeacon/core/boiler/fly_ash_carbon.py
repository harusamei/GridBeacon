"""4.13 飞灰含碳量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FlyAshCarbon(BaseIndicator):
    indicator_id = "boiler.fly_ash_carbon"

    def calculate_fly_ash_carbon(self) -> Decimal:
        value = getattr(self, "Cfh", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        value = getattr(self, "Cfh", None)
        if isinstance(value, Decimal) and (value < Decimal("0") or value > Decimal("100")):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="飞灰含碳量 Cfh 须在 0～100％ 之间"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = self.calculate_fly_ash_carbon()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="飞灰含碳量 Cfh 缺失或无效"),)
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "飞灰含碳量"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["FlyAshCarbon"]
