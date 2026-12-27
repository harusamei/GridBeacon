"""6.10 排汽温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class ExhaustTemperature(BaseIndicator):
    indicator_id = "turbine.exhaust_temperature"

    def calculate_temperature(self) -> Decimal:
        values = normalize_decimal_values(getattr(self, "tpx", None))
        if values is None or any(v.is_nan() for v in values):
            return Decimal("NaN")
        return sum(values, Decimal("0")) / Decimal(len(values))

    def _calculate(self) -> CalculationResult:
        value = self.calculate_temperature()
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "排汽温度"
        return self.output

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查排汽温度不得低于绝对零度。"""
        values = normalize_decimal_values(getattr(self, "tpx", None))
        if values is None:
            return ()
        for value in values:
            if not value.is_nan() and value < Decimal("-273.15"):
                return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="排汽温度 tpx 不得低于绝对零度"),)
        return ()


__all__ = ["ExhaustTemperature"]
