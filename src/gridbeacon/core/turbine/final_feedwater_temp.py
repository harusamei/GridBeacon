"""6.7 最终给水温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FinalFeedwaterTemperature(BaseIndicator):
    indicator_id = "turbine.final_feedwater_temp"

    def calculate_temperature(self) -> Decimal:
        if not isinstance(self.tgs, Decimal) or self.tgs.is_nan():
            return Decimal("NaN")
        return self.tgs

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查最终给水温度不得低于绝对零度。"""
        if isinstance(self.tgs, Decimal) and not self.tgs.is_nan() and self.tgs < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="最终给水温度 tgs 不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = Decimal("NaN") if issues else self.calculate_temperature()
        self.output.value = value
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "℃"
        self.output.description = "最终给水温度"
        return self.output


__all__ = ["FinalFeedwaterTemperature"]
