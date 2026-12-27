"""8.1.3 压气机排气温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CompressorOutTemp(BaseIndicator):
    indicator_id = "combined_cycle.co_temp"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.T2 < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="压气机排气温度 T2 不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.T2
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "压气机排气温度"
        return self.output


__all__ = ["CompressorOutTemp"]
