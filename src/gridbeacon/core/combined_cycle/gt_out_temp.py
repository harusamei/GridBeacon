"""8.1.5 燃气轮机排气温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class GTOutTemp(BaseIndicator):
    indicator_id = "combined_cycle.gt_out_temp"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        values = normalize_decimal_values(self.Trj)
        if values is None:
            return ()
        for value in values:
            if value < Decimal("-273.15"):
                return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="燃气轮机排气温度不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        values = normalize_decimal_values(self.Trj)
        value = sum(values, Decimal("0")) / Decimal(len(values)) if values else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "燃气轮机排气温度"
        return self.output


__all__ = ["GTOutTemp"]
