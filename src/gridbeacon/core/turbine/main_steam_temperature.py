"""6.3 汽轮机主蒸汽温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class MainSteamTemperature(BaseIndicator):
    indicator_id = "turbine.main_steam_temperature"

    def calculate_temperature(self) -> Decimal:
        values = normalize_decimal_values(getattr(self, "tzq", None))
        if values is None or any(value.is_nan() for value in values):
            return Decimal("NaN")
        return sum(values, Decimal("0")) / Decimal(len(values))

    def _calculate(self) -> CalculationResult:
        value = self.calculate_temperature()
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "汽轮机主蒸汽温度"
        return self.output

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查主蒸汽温度不得低于绝对零度。"""
        values = normalize_decimal_values(getattr(self, "tzq", None))
        if values is None:
            return ()
        for value in values:
            if not value.is_nan() and value < Decimal("-273.15"):
                return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="主蒸汽温度 tzq 不得低于绝对零度"),)
        return ()


__all__ = ["MainSteamTemperature"]
