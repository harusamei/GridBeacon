"""4.7 过热器减温水流量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class SuperheaterAttemperatorFlow(BaseIndicator):
    indicator_id = "boiler.superheater_attemperator_flow"

    def calculate_superheater_attemperator_flow(self) -> Decimal:
        value = getattr(self, "dgj", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        value = getattr(self, "dgj", None)
        if isinstance(value, Decimal) and value < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="过热器减温水流量 dgj 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = self.calculate_superheater_attemperator_flow()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="过热器减温水流量 dgj 缺失或无效"),)
        elif value < Decimal("0"):
            issues = (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="过热器减温水流量 dgj 不可为负值"),)
            value = Decimal("NaN")
        self.output.value = value
        self.output.unit = "kg/h"
        self.output.description = "过热器减温水流量"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["SuperheaterAttemperatorFlow"]
