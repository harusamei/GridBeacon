"""8.1.2 压气机进气压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CompressorInPressure(BaseIndicator):
    indicator_id = "combined_cycle.ci_pressure"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.pyj < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="压气机进气压力 pyj 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.pyj
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kPa"
        self.output.description = "压气机进气压力"
        return self.output


__all__ = ["CompressorInPressure"]
