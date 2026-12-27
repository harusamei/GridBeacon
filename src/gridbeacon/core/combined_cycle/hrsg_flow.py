"""8.2.1 余热锅炉主蒸汽流量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class HRSGFlow(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_flow"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        values = normalize_decimal_values(self.D)
        if values is not None:
            for value in values:
                if value < Decimal("0"):
                    return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="余热锅炉蒸汽流量 D 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        values = normalize_decimal_values(self.D)
        value = sum(values, Decimal("0")) if values else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kg/h"
        self.output.description = "余热锅炉主蒸汽流量"
        return self.output


__all__ = ["HRSGFlow"]
