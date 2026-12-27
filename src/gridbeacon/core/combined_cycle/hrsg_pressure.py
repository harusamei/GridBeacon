"""8.2.2 余热锅炉主蒸汽压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class HRSGPressure(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_pressure"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        values = normalize_decimal_values(self.P)
        if values is not None:
            for value in values:
                if value < Decimal("0"):
                    return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="余热锅炉蒸汽压力 P 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        values = normalize_decimal_values(self.P)
        value = sum(values, Decimal("0")) / Decimal(len(values)) if values else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "MPa"
        self.output.description = "余热锅炉主蒸汽压力"
        return self.output


__all__ = ["HRSGPressure"]
