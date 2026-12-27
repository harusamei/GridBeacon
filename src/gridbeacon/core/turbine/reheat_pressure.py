"""6.4 汽轮机再热蒸汽压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class ReheatPressure(BaseIndicator):
    indicator_id = "turbine.reheat_pressure"

    def calculate_pressure(self) -> Decimal:
        values = normalize_decimal_values(getattr(self, "pzr", None))
        if values is None or any(v.is_nan() or v < 0 for v in values):
            return Decimal("NaN")
        return sum(values, Decimal("0")) / Decimal(len(values))

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = Decimal("NaN") if issues else self.calculate_pressure()
        self.output.value = value
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "MPa"
        self.output.description = "汽轮机再热蒸汽压力"
        return self.output

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查再热蒸汽压力不能为负数。"""
        values = normalize_decimal_values(getattr(self, "pzr", None))
        if values is None:
            return ()
        for value in values:
            if not value.is_nan() and value < Decimal("0"):
                return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="再热蒸汽压力 pzr 不可为负值"),)
        return ()


__all__ = ["ReheatPressure"]
