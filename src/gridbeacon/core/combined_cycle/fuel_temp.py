"""8.1.9 燃料温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FuelTemp(BaseIndicator):
    indicator_id = "combined_cycle.fuel_temp"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.Tf < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="燃料温度 Tf 不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.Tf
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "燃料温度"
        return self.output


__all__ = ["FuelTemp"]
