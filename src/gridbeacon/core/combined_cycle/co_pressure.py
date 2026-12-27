"""8.1.4 压气机排气压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CompressorOutPressure(BaseIndicator):
    indicator_id = "combined_cycle.co_pressure"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.pyp < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="压气机排气压力 pyp 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.pyp
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kPa"
        self.output.description = "压气机排气压力"
        return self.output


__all__ = ["CompressorOutPressure"]
