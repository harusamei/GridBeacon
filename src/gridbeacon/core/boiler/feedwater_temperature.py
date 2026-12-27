"""4.6 锅炉给水温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FeedwaterTemperature(BaseIndicator):
    indicator_id = "boiler.feedwater_temperature"

    def calculate_feedwater_temperature(self) -> Decimal:
        value = getattr(self, "tgs", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        value = getattr(self, "tgs", None)
        if isinstance(value, Decimal) and value < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="锅炉给水温度低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = self.calculate_feedwater_temperature()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="锅炉给水温度 tgs 缺失或无效"),)
        self.output.value = value
        self.output.unit = "℃"
        self.output.description = "锅炉给水温度"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["FeedwaterTemperature"]
