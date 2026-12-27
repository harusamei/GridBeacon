"""4.8 再热器减温水流量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ReheaterAttemperatorFlow(BaseIndicator):
    indicator_id = "boiler.reheater_attemperator_flow"

    def calculate_reheater_attemperator_flow(self) -> Decimal:
        value = getattr(self, "dzj", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        value = getattr(self, "dzj", None)
        if isinstance(value, Decimal) and value < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="再热器减温水流量 dzj 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = self.calculate_reheater_attemperator_flow()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="再热器减温水流量 dzj 缺失或无效"),)
        self.output.value = value
        self.output.unit = "kg/h"
        self.output.description = "再热器减温水流量"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["ReheaterAttemperatorFlow"]
