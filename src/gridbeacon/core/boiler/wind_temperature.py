"""4.9 锅炉送风温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class WindTemperature(BaseIndicator):
    indicator_id = "boiler.wind_temperature"

    def calculate_wind_temperature(self) -> Decimal:
        value = getattr(self, "tsf", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        value = getattr(self, "tsf", None)
        if isinstance(value, Decimal) and value < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="送风温度低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = self.calculate_wind_temperature()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="送风温度 tsf 缺失或无效"),)
        self.output.value = value
        self.output.unit = "℃"
        self.output.description = "送风温度"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["WindTemperature"]
