"""8.1.8 燃料流量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class FuelFlow(BaseIndicator):
    indicator_id = "combined_cycle.fuel_flow"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        values = normalize_decimal_values(self.Gf)
        if values is None:
            return ()
        for value in values:
            if value < Decimal("0"):
                return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃料流量 Gf 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        values = normalize_decimal_values(self.Gf)
        value = sum(values, Decimal("0")) if values else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kg/h 或 m³/h"
        self.output.description = "燃料流量"
        return self.output


__all__ = ["FuelFlow"]
