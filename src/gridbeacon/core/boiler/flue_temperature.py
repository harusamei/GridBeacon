"""4.10 锅炉排烟温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FlueTemperature(BaseIndicator):
    indicator_id = "boiler.flue_temperature"

    def calculate_flue_temperature(self) -> Decimal:
        value = getattr(self, "tpy", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        value = getattr(self, "tpy", None)
        if isinstance(value, Decimal) and value < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="排烟温度低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = self.calculate_flue_temperature()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="排烟温度 tpy 缺失或无效"),)
        self.output.value = value
        self.output.unit = "℃"
        self.output.description = "排烟温度"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["FlueTemperature"]
