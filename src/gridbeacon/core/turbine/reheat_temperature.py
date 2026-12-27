"""6.5 汽轮机再热蒸汽温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class ReheatTemperature(BaseIndicator):
    indicator_id = "turbine.reheat_temperature"

    def calculate_temperature(self) -> Decimal:
        values = normalize_decimal_values(getattr(self, "tzr", None))
        if values is None or any(v.is_nan() for v in values):
            return Decimal("NaN")
        return sum(values, Decimal("0")) / Decimal(len(values))

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = Decimal("NaN") if issues else self.calculate_temperature()
        self.output.value = value
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "℃"
        self.output.description = "汽轮机再热蒸汽温度"
        return self.output

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查再热蒸汽温度不得低于绝对零度。"""
        values = normalize_decimal_values(getattr(self, "tzr", None))
        if values is None:
            return ()
        for value in values:
            if not value.is_nan() and value < Decimal("-273.15"):
                return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="再热蒸汽温度 tzr 不得低于绝对零度"),)
        return ()


__all__ = ["ReheatTemperature"]
